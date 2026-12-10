# 01. Executive Summary & Complete CRO / UX / Technical Audit

## Executive Summary
- **Previous Positioning:** General B2B outbound systems & RevOps consultancy for `50+ employees` (`SCALING PAST FOUNDER-LED SALES`), promising `Qualified meetings in your CRM` and `real, named sender at your company` with domains registered in the client's name.
- **New Positioning:** LinkedIn and email outbound for growth-stage and enterprise B2B companies (`100–2,000 employees`, existing `5–10` SDR team), operated under a **separate, neutral brand and infrastructure**—without using the client's company name, primary domain, CRM access, or internal customer/prospect data—delivering **Sales Qualified Leads (SQLs)** directly to the client's Account Executives to call, book, and close.

## Key Problems Found on the Existing Website
1. **Direct Positioning Contradictions:** Hero, pipeline visual (`Meeting in CRM`), FAQ (`Which CRMs do you work with?`), and Trust (`real, named sender at your company`, `registered to your company`) directly contradicted the no-CRM, separate-brand operating model.
2. **Offer Dilution:** Six equal service modules (`ICP Intelligence`, `Outbound Infrastructure`, `AI Reply Routing`, `Omnichannel Outreach`, `Data Enrichment`, `RevOps Automation`) plus 3 engagement tiers competed with the core LinkedIn + Email SQL offer.
3. **Zero Live Social Proof:** `data/proof.json` is empty (`[]`); `/case-studies` returned HTTP `404`.
4. **Unconfigured Lead Capture & Booking:** `FORM_ENDPOINT` and `BOOKING_URL` in `site.config.json` were empty `""`, causing form submissions to drop (`lead_stored: false`) without booking embed.
5. **UX/UI & Technical Defects:**
   - Hero floating cards (`.float.f1`, `.float.f2`) overlapped text inside `.os-win` on desktop.
   - Mobile menu drawer (`.mobile-panel`) bled underlying content through and caused closed `<header>` height to measure `550.7px`.
   - Floating pill header overlapped scrolled `#book` / `#engagement` targets (`scroll-padding-top` too small).
   - `.sticky-cta` overlapped mobile footer content and drawer area.
   - `.cmp4 table` (`min-width: 860px`) overflowed horizontally between `761px` and `930px`.
   - Services dropdown `"All services"` arrow wrapped to a new line and hover+click toggled awkwardly.
   - `/insights` had a broken `#book` anchor CTA due to `Ctx.has_form` leakage in `build.py`.
   - `services.html` skipped `<h2>` (`<h1> -> <h3>`); `visuals.py` `sol_viz()` used `<h5>` inside decorative panels; `/systems` hero had a self-referential `"See how it works"` link.
   - `.d-chan .lane` CSS `text-transform: capitalize` rendered `Linkedin` and `Crm`.
   - Minor contrast miss (`4.42:1`) on `--lime-ink` (`#5d7a00`) over soft lime pill on `#f3f3f2`.

## Prioritized Conversion Recommendations

| # | Existing Problem | Why It Hurts Conversion | Recommended Solution | Affected Component | Priority | Expected Benefit | Complexity |
|---|---|---|---|---|---|---|---|
| 1 | `FORM_ENDPOINT` & `BOOKING_URL` empty | Audit leads are discarded and no scheduler appears after submit. | Configure webhook + Cal.com/Calendly URL in `site.config.json` (business input required). | `site.config.json` | Critical | Eliminates dropped leads and captures audit bookings immediately. | Low |
| 2 | Contradictory CRM/sender/50+ claims | Enterprise buyers reject the offer on infosec/brand-risk grounds in 5 seconds. | Apply new positioning, 3 hero value props, `"Handoff to your AEs"`, and **Brand Insulation**. | Hero, `visuals.py`, `content.py` | Critical | Aligns first-5-second clarity with enterprise buyer requirements. | Medium |
| 3 | Empty `data/proof.json` | Enterprise buyers require verified peer proof before booking. | Populate `data/proof.json` once approved case studies and testimonials are supplied. | `data/proof.json`, `results_section()` | Critical | Builds credibility and de-risks audit calls. | Medium |
| 4 | 6 competing service modules | Dilutes the core LinkedIn + Email SQL offer. | Lead with LinkedIn + Email outbound; move RevOps/routing/extra infra to `"Additional capabilities"`. | `build.py`, `content.py` | High | Simplifies the buying decision around SQL delivery. | Medium |
| 5 | Form asks for CRM cleanup & `50+` bands | Attracts under-100 startups and technical plumbing requests. | Set `MIN_COMPANY_SIZE: 100`, revise bands, add optional SDR team size, refocus goals on SQLs. | `site.config.json`, `build.py` | High | Improves lead fit and sales call preparation. | Low |
| 6 | `/insights` broken `#book` anchor | Primary CTA on `/insights` is a dead link. | Reset `Ctx.has_form` properly in `build.py`. | `build.py` | High | Restores working conversion path. | Low |
| 7 | Hero `.float` badge overlap | Obscures `.os-win` mockup text on desktop. | Reposition/integrate `.float` badges cleanly outside text blocks. | `style.css` | Medium | Improves above-the-fold legibility. | Low |
| 8 | Mobile drawer bleed-through & sticky overlap | Hurts mobile navigation legibility and footer interaction. | Collapse `.mobile-panel` with `display: none` when closed, add backdrop, hide `.sticky-cta` when menu open. | `style.css`, `main.js` | Medium | Cleaner mobile UX for paid and organic traffic. | Low |
| 9 | Tablet table overflow, dropdown wrap, contrast | Visual polish and accessibility friction. | Fix `.cmp4` tablet width, `.dd-all` `white-space: nowrap`, `--lime-ink` `#4a6300`, `scroll-padding-top`. | `style.css` | Medium | Better cross-viewport polish and WCAG AA compliance. | Low |
| 10 | Heading skips & `/systems` self-CTA | Semantic outline gaps and redundant button. | Fix `<h2>`/`<div>` levels and omit self-link CTA on `/systems`. | `build.py`, `visuals.py` | Low | Cleaner accessibility tree and SEO semantics. | Low |
