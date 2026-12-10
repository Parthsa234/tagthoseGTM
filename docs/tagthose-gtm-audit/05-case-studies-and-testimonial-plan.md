# 05. Case Study Inventory, Missing Assets & Testimonial Plan

## Case Study Inventory
Inspection of all 59 committed files, `data/proof.json`, `site-v2/assets/img/`, and `https://tagthosegtm.vercel.app/case-studies` (HTTP `404`) confirms **0 of the 20 Tagthose GTM outbound case studies** are currently present in this repository or on the live site.
- `data/proof.json` remains empty (`[]`) so no unverified or fabricated proof is published.
- *(Note: External studio site `tagthose.in` lists UX/product design case studies such as FIFA, CEQUENS, Corasna, and AGB, which are design consultation work—not B2B outbound SQL engagements—and are excluded.)*

| Slot | Client Name | Industry | Problem | Solution | Results | Status |
|---|---|---|---|---|---|---|
| 1–20 | Pending client files | Pending | Pending | Pending | Pending | Missing from repo/live site |

## Missing Operational & Proof Assets
1. **20 Outbound Case Studies** (select top 3–4 matching 100–2,000 employee B2B orgs with SQL outcomes & written approval).
2. **Client Logos** (SVG/PNG + permission) and **2–3 Testimonials**.
3. **Founder Bio Assets** (`founder.photo`, `founder.why`, `founder.note`, `founder.linkedin` in `data/proof.json`).
4. **Live Intake & Scheduling Config** in `site.config.json`:
   - `FORM_ENDPOINT` (currently `""` — leads not stored)
   - `BOOKING_URL` (Cal.com or Calendly URL)
   - `CONTACT_EMAIL` & `LINKEDIN_COMPANY_URL`
   - Optional tracking IDs (`GTM_ID` / `GA4_ID` / `GOOGLE_ADS_ID` / `META_PIXEL_ID` / `LINKEDIN_PARTNER_ID`)
5. **Legal Entity Details** in `build.py` (`LEGAL`).

## Testimonial Acquisition Plan
1. Invite 5–6 top clients (VP Sales / CRO / SDR Leaders at 100–2,000 employee companies) for a 10–15 minute Zoom call to record a **video testimonial** (Zoom recording is ideal); fall back to a **written testimonial** if video isn't possible.
2. Focus questions on: (a) why they avoided adding SDR headcount or risking their primary brand/domain, (b) zero CRM/data friction during onboarding, and (c) SQL quality and AE close experience.
3. Publish **2–3 approved testimonials** in `data/proof.json` only after explicit written sign-off on exact wording and attribution.
