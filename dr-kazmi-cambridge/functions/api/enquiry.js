const allowedTypes = new Set([
  "new-appointment",
  "existing-appointment",
  "fees-insurance",
  "privacy-request",
  "other-admin",
]);

const labels = {
  "new-appointment": "New appointment",
  "existing-appointment": "Existing appointment",
  "fees-insurance": "Fees or insurance",
  "privacy-request": "Data protection request",
  "other-admin": "Other administrative enquiry",
};

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
    },
  });

const normalise = (value, max) =>
  typeof value === "string"
    ? value.replace(/[\u0000-\u001F\u007F]/g, " ").trim().slice(0, max)
    : "";

export async function onRequestPost({ request, env }) {
  if (!env.RESEND_API_KEY || !env.CONTACT_TO || !env.CONTACT_FROM) {
    return json({ error: "The private enquiry service is not configured yet." }, 503);
  }

  const origin = request.headers.get("origin");
  if (origin && origin !== new URL(request.url).origin) {
    return json({ error: "Request origin not allowed." }, 403);
  }

  const contentLength = Number(request.headers.get("content-length") || 0);
  if (contentLength > 8192) {
    return json({ error: "Request is too large." }, 413);
  }

  let data;
  try {
    const contentType = request.headers.get("content-type") || "";
    data = contentType.includes("application/json")
      ? await request.json()
      : Object.fromEntries(await request.formData());
  } catch {
    return json({ error: "Invalid request." }, 400);
  }

  if (normalise(data.website, 100)) {
    return json({ ok: true });
  }

  const name = normalise(data.name, 100);
  const enquiryType = normalise(data.enquiryType, 40);
  const replyMethod = normalise(data.replyMethod, 10);
  const email = normalise(data.email, 160);
  const phone = normalise(data.phone, 30);
  const accepted = data.privacyAccepted === "yes";
  const startedAt = Number(data.startedAt);

  if (
    name.length < 2 ||
    !allowedTypes.has(enquiryType) ||
    !["email", "phone"].includes(replyMethod) ||
    !accepted
  ) {
    return json({ error: "Please complete all required fields." }, 400);
  }

  if (Number.isFinite(startedAt) && Date.now() - startedAt < 2000) {
    return json({ error: "Please wait a moment and try again." }, 429);
  }

  if (replyMethod === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return json({ error: "Please provide a valid email address." }, 400);
  }

  if (replyMethod === "phone" && !/^[+()\d\s.-]{7,30}$/.test(phone)) {
    return json({ error: "Please provide a valid telephone number." }, 400);
  }

  const contact = replyMethod === "email" ? email : phone;
  const subject = `Private website enquiry: ${labels[enquiryType]}`;
  const text = [
    "A patient has submitted a private administrative enquiry.",
    "",
    `Name: ${name}`,
    `Enquiry: ${labels[enquiryType]}`,
    `Preferred reply method: ${replyMethod}`,
    `Patient contact: ${contact}`,
    "",
    "The form does not ask for clinical or medical information.",
    "Reply only for legitimate appointment or administrative purposes.",
  ].join("\n");

  const delivery = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${env.RESEND_API_KEY}`,
      "Content-Type": "application/json",
      "Idempotency-Key": crypto.randomUUID(),
    },
    body: JSON.stringify({
      from: env.CONTACT_FROM,
      to: [env.CONTACT_TO],
      reply_to: replyMethod === "email" ? email : undefined,
      subject,
      text,
    }),
  });

  if (!delivery.ok) {
    return json({ error: "Your enquiry could not be delivered at present." }, 502);
  }

  return json({ ok: true });
}

export function onRequestGet() {
  return json({ error: "Method not allowed." }, 405);
}
