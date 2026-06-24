# Google AdSense activation checklist

The website is legally and technically prepared for advertising disclosures, but advertising is intentionally inactive. Do not paste AdSense code into the site until every item below is complete.

## Required before activation

1. Obtain AdSense approval and the real `ca-pub-...` publisher ID.
2. Configure Google Privacy & Messaging or another Google-certified CMP supporting the required IAB TCF integration for UK/EEA/Swiss visitors.
3. Provide equally clear accept, reject and manage choices and a persistent way to reopen privacy choices.
4. Verify through browser testing that no AdSense, DoubleClick or advertising storage is requested before the legally required consent.
5. Replace the placeholder in `ads.txt.example` with the exact AdSense seller line, rename it to `ads.txt`, publish it at `https://drsyedkazmi.co.uk/ads.txt`, and remove the comments.
6. Add the genuine AdSense script only after the CMP loads in the correct sequence.
7. Update the Content Security Policy in `_headers` with only the Google domains actually required by the final implementation.
8. Run a live cookie scan and update `cookies.html` with actual cookies, providers, purposes and durations.
9. Confirm `privacy.html` names every enabled advertising party or makes the certified CMP vendor list prominently accessible.
10. Keep enquiry and clinical information out of advertising tags, URLs, segments and data feeds.
11. Review ad placements: no ads beside emergency instructions, inside the enquiry form, disguised as navigation, or in a way that encourages accidental clicks.
12. Re-run accessibility, mobile, performance and policy checks after ads and the CMP are active.

## Important medical-site safeguard

Health is a sensitive-interest category under Google advertising policy. Do not build advertiser-curated audiences or remarketing lists from visitors’ medical-content activity or private enquiries. Prefer contextual or appropriately consented advertising configured within current Google rules.

## Official references

- Google consent management requirements: https://support.google.com/adsense/answer/13554116
- Google AdSense privacy-policy content: https://support.google.com/adsense/answer/1348695
- Google EU user consent policy: https://www.google.com/about/company/user-consent-policy/
- Google ads.txt guide: https://support.google.com/adsense/answer/12171612
- ICO cookies guidance: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/cookies-and-similar-technologies/
