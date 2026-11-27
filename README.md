# Tagthose GTM — website

Static multi-page site in plain HTML, CSS and JavaScript. No build step needed to deploy; `build.py` only regenerates the HTML when you edit copy.

## Structure
```
site/
  index.html  solutions.html  systems.html  about.html  insights.html  contact.html
  privacy.html  terms.html  cookies.html  404.html
  sitemap.xml  robots.txt  favicon.svg
  assets/css/style.css     design system + all components
  assets/js/config.js      Cal.com, form endpoint, analytics IDs (all empty by default)
  assets/js/main.js        nav, animations, diagrams, form validation, consent, tracking
build.py                   page generator (shared header/footer, all copy)
```

## Before launch
1. `build.py` → set `SITE_URL` to the real domain, then run `python3 build.py` (updates canonical, OG, sitemap, robots).
2. `site/assets/js/config.js` → add `CAL_LINK` and/or `FORM_ENDPOINT` (any URL accepting JSON POST: HubSpot/Attio webhook, n8n, Make, Formspree…). Until set, the form validates but honestly tells visitors their details were **not** sent.
3. Add `GA4_ID` / `GTM_ID` / `LINKEDIN_PARTNER_ID` if wanted. Trackers load only after consent; the banner appears only once an ID exists.
4. Add `site/og-image.png` (1200×630).
5. Replace placeholders: case studies (home), founder bio/photo (about), insights articles, legal pages (need legal review), contact email/socials.

Events pushed to `dataLayer`: `booking_cta_click`, `cta_click`, `form_start`, `form_validation_error`, `form_submit_success`, `form_submit_error`, `form_submit_unconfigured`, `scroll_depth`, `section_view`, `faq_open`, `solution_expand`, `architecture_layer_view`.

## Deploy
Upload the `site/` folder to any static host. Vercel: `cd site && npx vercel --prod`. Netlify: drag `site/` into the dashboard. Cloudflare Pages / GitHub Pages: publish directory `site`.
