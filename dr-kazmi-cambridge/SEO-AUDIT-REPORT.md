# SEO, GEO and AEO implementation report

Date: 22 June 2026  
Website: https://drsyedkazmi.co.uk/  
Clinician: Dr Syed Kashif Hussain Kazmi, Consultant Endocrinologist, Diabetologist and Obesity Specialist

## Outcome

The website now has a Cambridge-focused search architecture while retaining the established visual design, typography, colours and privacy-first appointment journey. The content avoids exaggerated claims, patient testimonials, guaranteed outcomes and public promotion of prescription-only medicine brands.

Automated quality assurance completed successfully:

- 19 website tests passed.
- Structured data parsed successfully across all 25 HTML files.
- All public page titles and meta descriptions are unique.
- All internal links and local assets resolve.
- The sitemap contains every indexable public HTML page and excludes the 404 page.
- No private clinician email address or telephone number is exposed in public files.

## Main weaknesses corrected

- The homepage had a broad headline rather than a clear Cambridge endocrinology search intent.
- Cambridge Tuesday availability was not prominent enough for local search and patient decision-making.
- The site lacked focused pages for its principal clinical services.
- Structured data did not fully connect the clinician, clinic, website, page, breadcrumbs and FAQs.
- There was no custom 404 page, favicon or clean-URL routing configuration.
- Important topics were present mainly as general content rather than a coherent service-and-article architecture.
- Social-sharing metadata was inconsistent across the site.
- Internal linking between the homepage, services and patient information needed strengthening.

## Homepage changes

- Primary H1 changed to `Private Consultant Endocrinologist in Cambridge`.
- Title and description now target private endocrinology in Cambridge without keyword stuffing.
- Dr Kazmi is consistently described as a Consultant Endocrinologist, Diabetologist and Obesity Specialist.
- Cambridge Tuesday consultations are visible in the hero, trust content, location content and appointment section.
- Added a concise AI-readable summary of the practice.
- Added links to all ten core service pages.
- Expanded visible patient FAQs and matched them with FAQPage structured data.
- Added entity-rich schema for the clinician, clinic, website, homepage and breadcrumbs.
- Retained the existing design and private enquiry approach.

## New Cambridge service pages

| Search intent | Clean URL |
|---|---|
| Consultant endocrinologist | `/endocrinologist-cambridge` |
| Diabetes specialist | `/diabetes-specialist-cambridge` |
| Obesity specialist | `/obesity-specialist-cambridge` |
| Thyroid specialist | `/thyroid-specialist-cambridge` |
| Hormone specialist | `/hormone-specialist-cambridge` |
| GLP-1 weight management information | `/glp1-weight-loss-cambridge` |
| Testosterone deficiency and hypogonadism | `/testosterone-deficiency-cambridge` |
| PCOS and reproductive endocrinology | `/pcos-specialist-cambridge` |
| Adrenal and pituitary conditions | `/adrenal-pituitary-specialist-cambridge` |
| Osteoporosis and metabolic bone health | `/osteoporosis-endocrinologist-cambridge` |

Each page includes:

- A unique title, description, H1 and patient-focused introduction.
- Cambridge Tuesday clinic information and the verified clinic address.
- Who may benefit from assessment, what a consultation may cover, possible tests and safety notes.
- A concise AI-readable answer block.
- Three visible FAQs that match the page's FAQPage schema.
- Breadcrumbs and related-service links.
- A private appointment call to action and Top Doctors alternative.
- A medical-information and emergency disclaimer.

## Structured data added

The homepage uses an `@graph` connecting:

- Person
- Physician and LocalBusiness
- MedicalClinic
- WebSite
- WebPage
- BreadcrumbList
- FAQPage

Service pages use:

- WebPage
- BreadcrumbList
- FAQPage

Patient articles retain BlogPosting schema. Exact clinic hours were not invented; opening-hours schema should be added only after the Tuesday start and finish times are confirmed.

FAQ schema improves machine readability and answer-engine understanding. Google currently limits visible FAQ rich results mainly to authoritative government and health websites, so enhanced search-result display is not guaranteed.

## Medical advertising and privacy safeguards

- No patient testimonials, aggregate rating claims or invented reviews were added.
- No guaranteed outcome, guaranteed prescription or “best specialist” claim was added.
- Public prescription-only medicine brand promotion was intentionally excluded.
- The GLP-1 page provides balanced, generic information about assessment, suitability, safety, monitoring and follow-up.
- The website continues to avoid displaying Dr Kazmi's personal telephone number or email address.
- The private enquiry form requests administrative contact details only and tells patients not to submit clinical information.
- No advertising, analytics or tracking scripts are active.
- The map remains click-to-load so it is not embedded before the visitor chooses to load it.

Final publication should still receive clinical review and, where needed, advice from an appropriately qualified UK legal/privacy professional.

## Technical SEO delivered

- Consistent canonical domain: `https://drsyedkazmi.co.uk`
- Unique metadata on all public pages
- Open Graph and Twitter metadata on all HTML pages
- Semantic page headings
- Clean service routes through `_redirects`
- XML sitemap with 24 indexable URLs
- robots.txt sitemap declaration
- Custom noindex 404 page
- SVG favicon
- Descriptive image alternative text
- Responsive layouts and reduced-motion support
- Internal links between the homepage, services, patient articles and appointment section

## Google Search Console actions after deployment

1. Verify the domain property for `drsyedkazmi.co.uk`.
2. Confirm that HTTPS and the non-`www` hostname are the single canonical version.
3. Submit `https://drsyedkazmi.co.uk/sitemap.xml`.
4. Inspect the homepage and each of the ten clean service URLs.
5. Request indexing after the production deployment has been checked.
6. Monitor Page Indexing, Core Web Vitals, HTTPS and Search Results reports.
7. Review queries by page rather than repeatedly changing headings to chase short-term ranking movement.

## Bing Webmaster Tools actions

1. Import the verified Google Search Console property or verify the domain separately.
2. Submit the same sitemap.
3. Inspect the homepage and service URLs.
4. Enable IndexNow only through the final hosting integration or a securely managed key.

## Google Business Profile actions

Only create or optimise a profile if the clinic and clinician meet Google's eligibility rules for a patient-facing location or practitioner profile.

- Use the exact professional name; do not add keywords to the business name.
- Use the verified clinic address consistently.
- Add the genuine Tuesday clinic hours once confirmed.
- Use the website appointment section as the appointment link.
- Add accurate services and current professional photographs.
- Keep the address, clinic naming and appointment availability aligned with the website and Top Doctors.

## Top Doctors alignment

The website uses verified public profile information including the Cambridge clinic address, GMC number and professional areas. After deployment:

- Confirm the exact name, role, GMC number and clinic address match on both properties.
- Add or confirm Tuesday Cambridge availability where the profile permits.
- Ensure the new website URL is linked from the profile.
- Keep consultation format, fees, insurer participation and clinic information current.
- Do not copy profile text verbatim; keep both pages factually aligned but independently written.

## Remaining manual decisions

- Confirm exact Tuesday consultation hours before adding opening-hours schema.
- Confirm whether an official LinkedIn profile should be added to `sameAs`.
- Complete the private form deployment and secret environment variables.
- Confirm final clinic fees, complaints procedure and any relevant CQC information.
- Clinically review all service and patient-information pages before publication.

## Important files

- `index.html` — optimised homepage
- `styles.css` — original design plus service-page layout layer
- `sitemap.xml` — public URL inventory
- `robots.txt` — crawler guidance
- `_redirects` — clean service routes and custom 404 handling
- `404.html` — custom noindex error page
- `tests/test_site.py` — repeatable SEO, privacy, safety and link checks
