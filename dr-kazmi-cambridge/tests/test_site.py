import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
SERVICE_PAGES = {
    "endocrinologist-cambridge.html": "Private Consultant Endocrinologist in Cambridge",
    "diabetes-specialist-cambridge.html": "Private Diabetes Specialist in Cambridge",
    "obesity-specialist-cambridge.html": "Obesity Specialist in Cambridge",
    "thyroid-specialist-cambridge.html": "Private Thyroid Specialist in Cambridge",
    "hormone-specialist-cambridge.html": "Private Hormone Specialist in Cambridge",
    "glp1-weight-loss-cambridge.html": "GLP-1 Medicines and Medical Weight Management in Cambridge",
    "testosterone-deficiency-cambridge.html": "Testosterone Deficiency and Hypogonadism Specialist in Cambridge",
    "pcos-specialist-cambridge.html": "PCOS and Reproductive Endocrinology Specialist in Cambridge",
    "adrenal-pituitary-specialist-cambridge.html": "Adrenal and Pituitary Specialist in Cambridge",
    "osteoporosis-endocrinologist-cambridge.html": "Osteoporosis and Metabolic Bone Specialist in Cambridge",
}
ENTERPRISE_PAGES = {
    "about.html": "About Dr Syed Kashif Hussain Kazmi",
    "endocrinology.html": "Private Endocrinology in Cambridge",
    "diabetes.html": "Private Diabetes Care in Cambridge",
    "thyroid-disorders.html": "Thyroid Specialist Care in Cambridge",
    "obesity-metabolic-health.html": "Obesity & Metabolic Health in Cambridge",
    "hormone-problems.html": "Hormone Problems Specialist in Cambridge",
    "fatigue-tiredness.html": "Fatigue & Tiredness Assessment in Cambridge",
    "osteoporosis-calcium-disorders.html": "Osteoporosis, Calcium & Parathyroid Care",
    "pituitary-adrenal-disorders.html": "Pituitary & Adrenal Specialist Care",
    "testosterone-erectile-dysfunction.html": "Testosterone & Erectile Dysfunction Assessment",
    "conditions-treated.html": "Conditions Treated by Dr Kazmi",
    "fees-appointments.html": "Fees & Appointments",
    "gp-referrals.html": "GP Referrals",
    "faq.html": "Private Endocrinology FAQ",
    "contact.html": "Contact Dr Kazmi’s Private Practice",
}
AREA_PAGES = {
    "endocrinologist-peterborough.html": "Private Endocrinologist near Peterborough",
    "endocrinologist-huntingdon.html": "Private Endocrinologist near Huntingdon",
    "endocrinologist-ely.html": "Private Endocrinologist near Ely",
    "endocrinologist-newmarket.html": "Private Endocrinologist near Newmarket",
    "endocrinologist-st-neots.html": "Private Endocrinologist near St Neots",
    "endocrinologist-bedford.html": "Private Endocrinologist near Bedford",
}
HTML_FILES = sorted(
    path
    for path in ROOT.rglob("*.html")
    if "node_modules" not in path.parts
    and "dist" not in path.parts
    and "backups" not in path.parts
)


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.h1_count = 0
        self.titles = []
        self._in_title = False
        self._title_parts = []
        self.canonicals = []
        self.descriptions = []
        self.json_ld = []
        self._in_json_ld = False
        self._json_ld_parts = []
        self.forms = []
        self.inputs = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.add(values["id"])
        if tag == "a" and "href" in values:
            self.links.append(values["href"])
        if tag == "h1":
            self.h1_count += 1
        if tag == "title":
            self._in_title = True
        if tag == "link" and values.get("rel") == "canonical":
            self.canonicals.append(values.get("href", ""))
        if tag == "meta" and values.get("name") == "description":
            self.descriptions.append(values.get("content", ""))
        if tag == "script" and values.get("type") == "application/ld+json":
            self._in_json_ld = True
        if tag == "form":
            self.forms.append(values)
        if tag in {"input", "select", "textarea"}:
            self.inputs.append((tag, values))

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
            self.titles.append("".join(self._title_parts).strip())
            self._title_parts = []
        if tag == "script" and self._in_json_ld:
            self._in_json_ld = False
            self.json_ld.append("".join(self._json_ld_parts).strip())
            self._json_ld_parts = []

    def handle_data(self, data):
        if self._in_title:
            self._title_parts.append(data)
        if self._in_json_ld:
            self._json_ld_parts.append(data)


def parse(path):
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


class SiteChecks(unittest.TestCase):
    def test_all_pages_have_core_metadata(self):
        for page in HTML_FILES:
            with self.subTest(page=page.name):
                parsed = parse(page)
                self.assertEqual(parsed.h1_count, 1)
                self.assertEqual(len(parsed.titles), 1)
                self.assertTrue(parsed.titles[0])
                self.assertEqual(len(parsed.canonicals), 1)
                self.assertEqual(len(parsed.descriptions), 1)
                self.assertGreaterEqual(len(parsed.descriptions[0]), 70)

    def test_internal_links_resolve(self):
        for page in HTML_FILES:
            parsed = parse(page)
            for href in parsed.links:
                target = urlparse(href)
                if target.scheme or href.startswith(("mailto:", "tel:", "#")):
                    continue
                target_file = page.parent / (target.path or page.name)
                target_file = target_file.resolve()
                with self.subTest(page=page.name, href=href):
                    self.assertTrue(target_file.exists(), f"Missing internal target: {href}")
                    if target.fragment:
                        self.assertIn(target.fragment, parse(target_file).ids)

    def test_homepage_structured_data_is_valid(self):
        parsed = parse(ROOT / "index.html")
        self.assertEqual(len(parsed.json_ld), 2)
        data = json.loads(parsed.json_ld[0])
        faq = json.loads(parsed.json_ld[1])
        self.assertIn("@graph", data)
        self.assertEqual(faq["@type"], "FAQPage")
        graph = data["@graph"]
        flattened_types = set()
        for item in graph:
            item_type = item.get("@type")
            if isinstance(item_type, list):
                flattened_types.update(item_type)
            else:
                flattened_types.add(item_type)
        self.assertTrue(
            {"Person", "Physician", "MedicalClinic", "LocalBusiness", "WebSite", "WebPage", "BreadcrumbList"}.issubset(flattened_types)
        )
        physician = next(item for item in graph if "Physician" in (item["@type"] if isinstance(item["@type"], list) else [item["@type"]]))
        self.assertEqual(physician["identifier"]["value"], "6117450")
        self.assertEqual(physician["url"], "https://drsyedkazmi.co.uk/")
        self.assertEqual(physician["address"]["postalCode"], "CB1 2FP")
        self.assertNotIn("telephone", physician)
        self.assertNotIn("email", physician)
        self.assertIn("https://www.topdoctors.co.uk/doctor/syed-kazmi/", physician["sameAs"])
        area_names = {area["name"] for area in physician["areaServed"]}
        self.assertTrue({"Cambridge", "Cambridgeshire", "Peterborough", "Huntingdon"}.issubset(area_names))
        self.assertGreaterEqual(len(faq["mainEntity"]), 15)
        self.assertNotIn("aggregateRating", json.dumps(data))
    def test_priority_search_topics_are_in_visible_content(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8").lower()
        topics = [
            "weight management",
            "erectile dysfunction",
            "fatigue",
            "thyroid",
            "diabetes",
            "cambridge",
            "peterborough",
            "huntingdon",
        ]
        for topic in topics:
            with self.subTest(topic=topic):
                self.assertIn(topic, homepage)

    def test_insight_articles_have_valid_blog_schema(self):
        article_files = sorted((ROOT / "insights").glob("*.html"))
        article_files = [path for path in article_files if path.name != "index.html"]
        self.assertGreaterEqual(len(article_files), 10)
        for page in article_files:
            with self.subTest(page=page.name):
                parsed = parse(page)
                self.assertEqual(len(parsed.json_ld), 1)
                data = json.loads(parsed.json_ld[0])
                self.assertEqual(data["@type"], "BlogPosting")
                self.assertEqual(data["author"]["name"], "Dr Syed Kashif Hussain Kazmi")
                self.assertRegex(data["dateModified"], r"^\d{4}-\d{2}-\d{2}$")
                self.assertTrue(data["mainEntityOfPage"].startswith("https://drsyedkazmi.co.uk/insights/"))

    def test_sitemap_contains_every_public_html_page(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        expected = {
            "index.html": "https://drsyedkazmi.co.uk/",
            "privacy.html": "https://drsyedkazmi.co.uk/privacy.html",
            "cookies.html": "https://drsyedkazmi.co.uk/cookies.html",
            "terms.html": "https://drsyedkazmi.co.uk/terms.html",
            "advertising.html": "https://drsyedkazmi.co.uk/advertising.html",
            "accessibility.html": "https://drsyedkazmi.co.uk/accessibility.html",
            "blog.html": "https://drsyedkazmi.co.uk/blog.html",
        }
        for page in HTML_FILES:
            relative = page.relative_to(ROOT).as_posix()
            if page.name == "404.html":
                self.assertNotIn("<loc>https://drsyedkazmi.co.uk/404", sitemap)
                continue
            if page.name in SERVICE_PAGES:
                url = f"https://drsyedkazmi.co.uk/{page.stem}"
            else:
                url = expected.get(relative, f"https://drsyedkazmi.co.uk/{relative}")
            with self.subTest(page=relative):
                self.assertIn(f"<loc>{url}</loc>", sitemap)
    def test_canonical_domain_is_consistent(self):
        for page in HTML_FILES:
            with self.subTest(page=page.name):
                parsed = parse(page)
                self.assertTrue(
                    parsed.canonicals[0].startswith("https://drsyedkazmi.co.uk/"),
                    parsed.canonicals[0],
                )
        public_files = [
            *HTML_FILES,
            ROOT / "robots.txt",
            ROOT / "sitemap.xml",
        ]
        copy = "\n".join(path.read_text(encoding="utf-8") for path in public_files)
        self.assertNotIn("example.com", copy)
        self.assertNotIn("www.drsyedkazmi.co.uk", copy)

    def test_no_prescription_medicine_promotion(self):
        public_copy = "\n".join(path.read_text(encoding="utf-8") for path in HTML_FILES)
        prohibited_names = ("wegovy", "mounjaro", "ozempic")
        for name in prohibited_names:
            self.assertNotIn(name, public_copy.lower())

    def test_no_tracking_and_private_contact_form(self):
        public_copy = "\n".join(path.read_text(encoding="utf-8") for path in HTML_FILES)
        self.assertNotRegex(public_copy.lower(), r"google-analytics|googletagmanager|facebook\\.net")
        homepage = parse(ROOT / "index.html")
        self.assertEqual(len(homepage.forms), 1)
        self.assertEqual(homepage.forms[0].get("action"), "/api/enquiry")
        field_names = {attrs.get("name") for _, attrs in homepage.inputs}
        self.assertIn("replyMethod", field_names)
        self.assertIn("privacyAccepted", field_names)
        self.assertNotIn("medicalHistory", field_names)

    def test_google_map_is_click_to_load_and_disclosed(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        script = (ROOT / "script.js").read_text(encoding="utf-8")
        cookies = (ROOT / "cookies.html").read_text(encoding="utf-8")
        privacy = (ROOT / "privacy.html").read_text(encoding="utf-8")
        headers = (ROOT / "_headers").read_text(encoding="utf-8")
        self.assertIn('class="clinic-map"', homepage)
        self.assertIn('data-map-src="https://www.google.com/maps?', homepage)
        self.assertNotRegex(homepage, r'<iframe[^>]+google\.com')
        self.assertIn('document.createElement("iframe")', script)
        self.assertIn("The map is not requested from Google when the page first opens", cookies)
        self.assertIn("embedded clinic map is not loaded automatically", privacy)
        self.assertIn("frame-src https://www.google.com", headers)

    def test_adsense_is_inactive_but_legal_disclosures_are_ready(self):
        public_copy = "\n".join(path.read_text(encoding="utf-8") for path in HTML_FILES)
        self.assertNotRegex(
            public_copy.lower(),
            r"pagead2\.googlesyndication\.com|adsbygoogle|ca-pub-\d+",
        )
        privacy = (ROOT / "privacy.html").read_text(encoding="utf-8")
        cookies = (ROOT / "cookies.html").read_text(encoding="utf-8")
        advertising = (ROOT / "advertising.html").read_text(encoding="utf-8")
        self.assertIn("Google-certified consent management platform", privacy)
        self.assertIn("Google AdSense cookies", cookies)
        self.assertIn("advertising cookies will remain blocked", privacy.lower())
        self.assertIn("Personally identifiable information", advertising)
        self.assertTrue((ROOT / "ads.txt.example").exists())
        self.assertFalse((ROOT / "ads.txt").exists())

    def test_legal_pages_are_linked_from_homepage(self):
        home = parse(ROOT / "index.html")
        for href in (
            "privacy.html",
            "cookies.html",
            "terms.html",
            "advertising.html",
            "accessibility.html",
        ):
            with self.subTest(href=href):
                self.assertIn(href, home.links)

    def test_private_clinician_contacts_are_not_public(self):
        public_files = [
            *HTML_FILES,
            ROOT / "script.js",
            ROOT / "robots.txt",
            ROOT / "sitemap.xml",
        ]
        public_copy = "\n".join(path.read_text(encoding="utf-8") for path in public_files)
        self.assertNotRegex(public_copy.lower(), r"mailto:|tel:")

    def test_local_assets_exist(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for asset in re.findall(r'(?:href|src)="([^"]+)"', html):
            if asset.startswith(("http:", "https:", "mailto:", "tel:", "#")):
                continue
            target = ROOT / urlparse(asset).path
            self.assertTrue(target.exists(), f"Missing asset: {asset}")


    def test_cambridge_service_landing_pages_are_complete(self):
        for filename, expected_h1 in SERVICE_PAGES.items():
            page = ROOT / filename
            with self.subTest(page=filename):
                self.assertTrue(page.exists())
                html = page.read_text(encoding="utf-8")
                parsed = parse(page)
                self.assertIn(expected_h1, html)
                self.assertIn("Cambridge Tuesday clinic", html)
                self.assertIn('class="breadcrumbs"', html)
                self.assertIn('class="ai-summary"', html)
                self.assertIn('service-faq', html)
                self.assertIn("Top Doctors", html)
                self.assertIn("GMC 6117450", html)
                self.assertGreaterEqual(len(parsed.json_ld), 1)
                data = json.loads(parsed.json_ld[0])
                graph = data["@graph"]
                graph_types = {item["@type"] for item in graph}
                self.assertIn("WebPage", graph_types)
                self.assertIn("BreadcrumbList", graph_types)
                self.assertIn("FAQPage", graph_types)

    def test_homepage_targets_private_endocrinologist_and_links_services(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        parsed = parse(ROOT / "index.html")
        self.assertIn("Private Consultant Endocrinologist &amp; Diabetes Specialist in Cambridge", homepage)
        self.assertIn("Specialist Endocrinology Without Compromise", homepage)
        self.assertIn("Tailored Endocrine &amp; Diabetes Care", homepage)
        self.assertIn("Expert Hormone, Diabetes, Thyroid &amp; Metabolic Care", homepage)
        self.assertIn('class="specialist-care-strip"', homepage)
        self.assertIn('class="enterprise-service-board"', homepage)
        self.assertIn("Tuesday", homepage)
        self.assertIn("Obesity Specialist", homepage)
        self.assertEqual(parsed.titles[0], "Private Endocrinologist Cambridge | Dr Syed Kazmi")
        for filename in SERVICE_PAGES:
            with self.subTest(page=filename):
                self.assertIn(filename, parsed.links)
        for filename in ENTERPRISE_PAGES:
            with self.subTest(page=filename):
                self.assertIn(filename, parsed.links)

    def test_enterprise_pages_are_complete_and_compliant(self):
        for filename, expected_h1 in ENTERPRISE_PAGES.items():
            page = ROOT / filename
            with self.subTest(page=filename):
                self.assertTrue(page.exists())
                html = page.read_text(encoding="utf-8")
                parsed = parse(page)
                self.assertIn(expected_h1, html)
                self.assertIn("Cambridge", html)
                self.assertIn("Book an appointment", html)
                self.assertIn("general educational information", html)
                self.assertIn("999", html)
                self.assertIn("Top Doctors", html)
                self.assertGreaterEqual(len(parsed.json_ld), 1)

    def test_local_area_landing_pages_are_complete(self):
        for filename, expected_h1 in AREA_PAGES.items():
            page = ROOT / filename
            with self.subTest(page=filename):
                self.assertTrue(page.exists())
                html = page.read_text(encoding="utf-8")
                parsed = parse(page)
                self.assertIn(expected_h1, html)
                self.assertIn("Cambridge Tuesday clinic", html)
                self.assertIn("No separate clinic location is claimed", html)
                self.assertIn("private endocrinologist", html.lower())
                self.assertGreaterEqual(len(parsed.json_ld), 1)

    def test_favicon_404_and_clean_url_rules_exist(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('rel="icon"', homepage)
        self.assertTrue((ROOT / "assets/favicon.svg").exists())
        self.assertTrue((ROOT / "404.html").exists())
        redirects = (ROOT / "_redirects").read_text(encoding="utf-8")
        for filename in SERVICE_PAGES:
            slug = Path(filename).stem
            self.assertIn(f"/{slug} /{filename} 200", redirects)

    def test_no_fake_reviews_or_prescription_brand_promotion(self):
        public_copy = "\n".join(path.read_text(encoding="utf-8") for path in HTML_FILES)
        self.assertNotRegex(public_copy.lower(), r"mounjaro|wegovy|ozempic")
        self.assertNotRegex(public_copy, r'"aggregateRating"|"Review"')
        self.assertNotRegex(public_copy.lower(), r"guaranteed (weight loss|prescription|result)")

    def test_titles_and_descriptions_are_unique_and_concise(self):
        titles = []
        descriptions = []
        for page in HTML_FILES:
            parsed = parse(page)
            titles.extend(parsed.titles)
            descriptions.extend(parsed.descriptions)
            self.assertLessEqual(len(parsed.titles[0]), 65, page.name)
            self.assertLessEqual(len(parsed.descriptions[0]), 170, page.name)
        self.assertEqual(len(titles), len(set(titles)), "Duplicate title tags found")
        self.assertEqual(len(descriptions), len(set(descriptions)), "Duplicate meta descriptions found")
if __name__ == "__main__":
    unittest.main()





