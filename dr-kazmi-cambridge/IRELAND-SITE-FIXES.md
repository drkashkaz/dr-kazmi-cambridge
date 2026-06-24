# Ireland Site — SEO/GEO Fixes for naascardioendocrineclinic.ie

Instructions for the webmaster of naascardioendocrineclinic.ie.
Prepared following a two-site SEO/GEO audit, June 2026.

---

## Why these changes matter

Dr Kazmi now has two legitimate websites serving different geographic markets:
- **drsyedkazmi.co.uk** — Cambridge, UK (en-GB)
- **naascardioendocrineclinic.ie** — Naas, Ireland (en-IE)

Google and Bing handle two-site setups well when each site declares its geographic target and links the two as the same professional. Without the changes below, the Ireland site risks:
- Failing to rank in Irish searches because Google doesn't know it targets Ireland
- Being treated as a duplicate of the UK site
- Losing structured-data-powered rich results (e.g. Knowledge Panel)

---

## Fix 1 — Add canonical tags (ALL pages)

Every HTML page on the site must have a `<link rel="canonical">` in its `<head>`.

```html
<!-- On the homepage: -->
<link rel="canonical" href="https://www.naascardioendocrineclinic.ie/">

<!-- On the Dr Kazmi bio page: -->
<link rel="canonical" href="https://www.naascardioendocrineclinic.ie/dr-kazmi.html">

<!-- On blog/article pages: -->
<link rel="canonical" href="https://www.naascardioendocrineclinic.ie/blog/YOUR-ARTICLE-SLUG.html">
```

**Rule:** the canonical URL must be the exact URL of that page (no www/non-www mismatch, no trailing-slash inconsistency).

---

## Fix 2 — Add hreflang tags (ALL pages)

Every HTML page must declare its language/region and cross-reference the UK site.
Add these inside the `<head>` of each page, after the canonical tag.

```html
<!-- Tell search engines this page is for Irish English readers -->
<link rel="alternate" hreflang="en-IE" href="https://www.naascardioendocrineclinic.ie/">

<!-- Tell search engines the UK English equivalent -->
<link rel="alternate" hreflang="en-GB" href="https://drsyedkazmi.co.uk/">

<!-- Default fallback for all other locales -->
<link rel="alternate" hreflang="x-default" href="https://www.naascardioendocrineclinic.ie/">
```

**Note:** The `en-GB` alternate should point to the Cambridge homepage, not a specific page.
On the Dr Kazmi bio page, you may point `en-GB` to `https://drsyedkazmi.co.uk/` directly.

---

## Fix 3 — Add JSON-LD structured data to the homepage

Paste this inside a `<script type="application/ld+json">` block in the `<head>` of the homepage.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Person",
      "name": "Dr Syed Kashif Hussain Kazmi",
      "jobTitle": "Consultant Endocrinologist and Diabetologist",
      "identifier": {
        "@type": "PropertyValue",
        "name": "IMC Registration Number",
        "value": "213626"
      },
      "url": "https://www.naascardioendocrineclinic.ie/dr-kazmi.html",
      "sameAs": [
        "https://drsyedkazmi.co.uk/",
        "https://www.topdoctors.co.uk/doctor/syed-kazmi/"
      ]
    },
    {
      "@type": ["MedicalClinic", "LocalBusiness"],
      "name": "Naas Cardiology & Endocrinology Clinic",
      "url": "https://www.naascardioendocrineclinic.ie/",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Suite 5, Vista Primary Care Clinic, Ballymore Road",
        "addressLocality": "Naas",
        "addressRegion": "County Kildare",
        "addressCountry": "IE"
      },
      "openingHoursSpecification": {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": "Sunday",
        "opens": "09:00",
        "closes": "17:00"
      },
      "medicalSpecialty": "Endocrinology"
    }
  ]
}
```

---

## Fix 4 — Add sameAs back-link on Dr Kazmi bio page

On `dr-kazmi.html`, add or update the Person JSON-LD to include the Cambridge site in `sameAs`:

```json
"sameAs": [
  "https://drsyedkazmi.co.uk/",
  "https://www.topdoctors.co.uk/doctor/syed-kazmi/"
]
```

This entity-links both sites to the same professional, which strengthens the Knowledge Panel and confirms to Google that these are the same person, not competing entities.

---

## Fix 5 — Remove personal contact details from public HTML

The following appear in plain HTML and are at risk of spam harvesting:

- Email: `Syed.Kazmi@healthmail.ie` (healthmail is a clinical messaging system, not a public inbox — it should never appear on public web pages)
- Phone: `089 656 7597`

**Recommended:** replace direct contact details with a contact form, or display them as images, or use JavaScript obfuscation. At minimum, protect the email behind a `mailto:` link wrapped in an `onclick` handler so bots cannot harvest it in a simple crawl.

---

## Fix 6 — Check meta descriptions (all pages)

Every page needs a unique `<meta name="description">` of 140–160 characters.

Check the following pages:
- Homepage
- Dr Kazmi bio page
- Each blog/article page
- Any services or conditions pages

If a page is missing a description, add one that describes what the page is specifically about and includes the clinic name and location (Naas / County Kildare / Ireland).

---

## Priority order

| Priority | Fix | Effort |
|----------|-----|--------|
| 1 (do first) | Add canonical tags to all pages | Low — one line per page |
| 2 | Add hreflang tags to all pages | Low — three lines per page |
| 3 | Add JSON-LD structured data to homepage | Medium — paste and adjust |
| 4 | Add sameAs to Dr Kazmi bio page JSON-LD | Low — add two URLs |
| 5 | Remove/protect personal email and phone | Medium — depends on site CMS |
| 6 | Check and add meta descriptions | Low-Medium |

Fixes 1–4 can all be done in a single editing session and deployed together.

---

## What NOT to change on the Ireland site

- Do NOT copy or paste articles from the Cambridge site — the content is already independent
- Do NOT add a Cambridge address to the Ireland site — NAP consistency matters
- Do NOT add `drsyedkazmi.co.uk` as the canonical URL for Ireland pages — each site should self-reference
- Do NOT change the clinic name, URL structure, or existing page content

---

## Verifying the fixes

After deploying:

1. Visit [search.google.com/structured-data/testing-tool](https://search.google.com/structured-data/testing-tool) → paste the homepage URL → confirm JSON-LD is valid
2. Visit [https://www.google.com/webmasters/tools/richresults](https://search.google.com/test/rich-results) → test the homepage for rich result eligibility
3. In Google Search Console, submit the sitemap and request indexing of the homepage
4. Check that `<link rel="canonical">` is present on every page using your browser developer tools (View Source → search for "canonical")
