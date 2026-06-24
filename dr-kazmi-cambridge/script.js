const menuButton = document.querySelector(".menu-button");
const navigation = document.querySelector(".nav-links");
const header = document.querySelector(".site-header");

if (menuButton && navigation) {
  menuButton.addEventListener("click", () => {
    const isOpen = navigation.classList.toggle("open");
    menuButton.setAttribute("aria-expanded", String(isOpen));
  });

  navigation.addEventListener("click", (event) => {
    if (event.target.closest("a")) {
      navigation.classList.remove("open");
      menuButton.setAttribute("aria-expanded", "false");
    }
  });
}

if (header) {
  const updateHeader = () => header.classList.toggle("scrolled", window.scrollY > 12);
  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });
}

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const revealItems = document.querySelectorAll(".reveal");

if (reducedMotion || !("IntersectionObserver" in window)) {
  revealItems.forEach((item) => item.classList.add("visible"));
} else {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );

  revealItems.forEach((item) => observer.observe(item));
}

document.querySelectorAll("[data-year]").forEach((node) => {
  node.textContent = new Date().getFullYear();
});

const enquiryForm = document.querySelector("#enquiry-form");

if (enquiryForm) {
  const status = document.querySelector("#enquiry-status");
  const submitButton = enquiryForm.querySelector('button[type="submit"]');
  const emailField = enquiryForm.querySelector('[data-contact-field="email"]');
  const phoneField = enquiryForm.querySelector('[data-contact-field="phone"]');
  const emailInput = enquiryForm.querySelector('input[name="email"]');
  const phoneInput = enquiryForm.querySelector('input[name="phone"]');
  const startedAt = enquiryForm.querySelector('input[name="startedAt"]');

  startedAt.value = String(Date.now());

  const updateReplyFields = () => {
    const method = enquiryForm.querySelector('input[name="replyMethod"]:checked').value;
    const wantsEmail = method === "email";
    emailField.hidden = !wantsEmail;
    phoneField.hidden = wantsEmail;
    emailInput.required = wantsEmail;
    phoneInput.required = !wantsEmail;
    if (wantsEmail) {
      phoneInput.value = "";
    } else {
      emailInput.value = "";
    }
  };

  enquiryForm.querySelectorAll('input[name="replyMethod"]').forEach((radio) => {
    radio.addEventListener("change", updateReplyFields);
  });

  enquiryForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    status.className = "form-status";

    if (!enquiryForm.checkValidity()) {
      enquiryForm.reportValidity();
      status.textContent = "Please complete the required fields.";
      status.classList.add("error");
      return;
    }

    if (window.location.protocol === "file:") {
      status.textContent = "The private form becomes active when the website is published. You can use Top Doctors meanwhile.";
      status.classList.add("error");
      return;
    }

    submitButton.disabled = true;
    status.textContent = "Sending your enquiry…";

    try {
      const response = await fetch(enquiryForm.action, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Accept": "application/json"
        },
        body: JSON.stringify(Object.fromEntries(new FormData(enquiryForm)))
      });
      const result = await response.json().catch(() => ({}));

      if (!response.ok) {
        throw new Error(result.error || "Your enquiry could not be sent.");
      }

      enquiryForm.reset();
      startedAt.value = String(Date.now());
      updateReplyFields();
      status.textContent = "Thank you. Your private enquiry has been sent. The practice will respond using your chosen method.";
      status.classList.add("success");
    } catch (error) {
      status.textContent = `${error.message} Please use the Top Doctors booking link instead.`;
      status.classList.add("error");
    } finally {
      submitButton.disabled = false;
    }
  });
}

document.querySelectorAll(".clinic-map").forEach((mapSection) => {
  const loadButton = mapSection.querySelector(".map-load-button");
  const frame = mapSection.querySelector(".map-frame");
  const mapSource = mapSection.dataset.mapSrc;

  if (!loadButton || !frame || !mapSource) return;

  loadButton.addEventListener("click", () => {
    const iframe = document.createElement("iframe");
    iframe.src = mapSource;
    iframe.title = "Google Map showing Clove at Well:o Studio, 25 Station Place, Cambridge";
    iframe.loading = "lazy";
    iframe.referrerPolicy = "no-referrer-when-downgrade";
    iframe.allowFullscreen = true;
    frame.replaceChildren(iframe);
  }, { once: true });
});
