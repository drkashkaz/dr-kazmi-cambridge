# Dr Kazmi Cambridge website

A privacy-first professional website built from the supplied CV documents, with a serverless private-enquiry endpoint.

The site includes a medically reviewed patient-insights hub covering medical weight management, fatigue, erectile dysfunction and hormones, thyroid testing, and type 2 diabetes review. Each article has a canonical URL, BlogPosting schema, internal links, review date and authoritative UK sources.

The search architecture also includes ten Cambridge service pages covering endocrinology, diabetes, obesity, thyroid conditions, hormone concerns, GLP-1 weight management information, testosterone deficiency, PCOS, adrenal and pituitary conditions, and osteoporosis. See [SEO-AUDIT-REPORT.md](SEO-AUDIT-REPORT.md) for the implementation and publication handover.

## Preview

Open `index.html` directly, or run a local static server from this folder:

```powershell
python -m http.server 8080
```

Then visit `http://localhost:8080`.

## Required before publication

1. Configure `https://drsyedkazmi.co.uk/` as the primary hostname and permanently redirect `www.drsyedkazmi.co.uk` to it.
2. Confirm the Cambridge clinic name, full postal address, appointment format and fees.
3. Deploy on Cloudflare Pages through Git integration or Wrangler so the `/functions/api/enquiry.js` endpoint is active. Cloudflare dashboard Direct Upload does not deploy Pages Functions.
4. Configure the encrypted environment variables `RESEND_API_KEY`, `CONTACT_TO`, and `CONTACT_FROM`. `CONTACT_TO` is the private destination and is never included in public website files.
5. Verify the sending domain in Resend and use an address on that domain for `CONTACT_FROM`.
6. Complete the privacy notice with the controller address, Cloudflare/Resend details, international-transfer position and final retention schedule.
7. Add abuse protection such as Cloudflare Turnstile before public launch if spam becomes a risk.
8. Add the clinic complaints procedure and relevant clinic/CQC information where applicable.
9. Obtain a final review from the responsible clinician and, for legal certainty, an appropriately qualified UK privacy/healthcare adviser.
10. If analytics, embedded maps, videos, booking widgets or chat tools are added, complete a cookie and privacy review before enabling them.

## Advertising status

Google AdSense is not active in the delivered build. The privacy notice, cookie policy, advertising/editorial policy and deployment safeguards are prepared for a future implementation. Follow [ADSENSE-SETUP.md](ADSENSE-SETUP.md) before adding any advertising script.

Do not publish `ads.txt.example` unchanged. AdSense must provide the genuine publisher ID, and a Google-certified CMP must be active for applicable UK/EEA/Swiss traffic before personalised advertising is served.

## Private enquiry configuration

The browser submits only administrative contact details to `/api/enquiry`. The Cloudflare Pages Function validates the request and sends it through Resend.

Required Cloudflare Pages environment variables:

```text
RESEND_API_KEY=re_...
CONTACT_TO=private-destination@example.com
CONTACT_FROM=Website Enquiries <enquiries@drsyedkazmi.co.uk>
```

Do not place these values in HTML, JavaScript, Git, or the ZIP package. Until the website is deployed and these variables are configured, the local preview explains that the form is not yet active and provides Top Doctors as the fallback.

## Design and compliance choices

- No patient testimonials or outcome claims
- No named prescription-only medicines
- No analytics, ad pixels, third-party fonts or embedded maps
- Minimal private enquiry form that explicitly excludes health information
- Privacy-gated Google Map that loads only after an explicit visitor action
- Personal clinician email address and telephone number are absent from public files
- Semantic HTML, keyboard support, reduced-motion support and responsive layouts
- SEO metadata, structured data, robots.txt and sitemap included
- UK GDPR/PECR privacy and cookie disclosures
- Advertising/editorial independence policy and accessibility statement
- AdSense activation checklist with certified-CMP and ads.txt safeguards


- Added enterprise-style consultant pages, local area pages and premium navigation on 2026-06-24 while keeping privacy-first booking and UK medical advertising safeguards.
