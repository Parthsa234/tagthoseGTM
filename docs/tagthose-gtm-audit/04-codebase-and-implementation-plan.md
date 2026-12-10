# 04. Codebase & File-Level Implementation Plan

## Stack
- Static HTML/CSS/JS site generated into `site-v2/` by `build.py` (Python 3).
- Sources of truth: `site.config.json`, `content.py`, `visuals.py`, `data/proof.json`, `data/articles.json`.
- Vercel serves `site-v2/` directly (`cleanUrls: true`, `api/meta-capi.js` serverless relay).
- Analytics & Consent Mode v2 (`CONSENT_BOOT`, `main.js`, `api/meta-capi.js`) preserved untouched.

## Implemented File Changes (Feature Branch `feat-repositioning-cro-overhaul`)
1. `site.config.json` — Updated `MIN_COMPANY_SIZE` (`100`), `COMPANY_SIZE_BANDS`, `SDR_TEAM_BANDS`, `HERO_H1_VARIANTS` (A/B/C), `TIMELINE`, `ENGAGEMENTS`, `LP_HEADLINES`. Preserved analytics/integration fields.
2. `content.py` — Rewrote positioning, 3 hero promises, core offer (LinkedIn + Email), additional capabilities, 4-step process, Brand Insulation pillars & disclaimer, audience/ICP (`100–2,000` employees, `5–10` SDRs), comparison table (with 2 mandatory criteria), FAQs (with 3 mandatory questions), audit form options, and sub-page/LP copy.
3. `visuals.py` — Updated `HERO_STAGES` (final stage `Handoff to your AEs`) and `hero_os()`, removed `CRM handoff` / `Meeting in CRM`, fixed `<h5>` in `sol_viz()` to `<div>` for clean heading hierarchy, updated `problem_demo("chan")` capitalization.
4. `build.py` — Reordered homepage sections (Core Offer -> How It Works -> Audience -> Comparison -> Brand Insulation -> Results -> Additional Capabilities -> FAQ -> Final CTA), updated navigation/footer, added optional `sdr_team` qualification field in `lead_form()`, fixed `Ctx.has_form` leakage on `/insights`, fixed heading hierarchy on `/services`, removed self-referential CTA on `/systems`, ensured titles <=60 chars even with HTML entities.
5. `site-v2/assets/css/style.css` — Fixed `.float` overlap on `.os-win`, mobile drawer backdrop & closed height, `.sticky-cta` z-index/hide when menu open, `scroll-padding-top` / `scroll-margin-top`, `.dd-all` arrow wrap, `.cmp4` tablet overflow, `--lime-ink` contrast (`#4a6300`), added styling for Core Offer 2-card layout, Brand Insulation, and Additional Capabilities.
6. `site-v2/assets/js/main.js` — Updated `os-log` stage messages (no CRM logging), improved `.has-dd` click/hover handling, hid `.sticky-cta` while mobile menu is open, and included `sdr_team` in lead payload.
7. `site-v2/**` — Rebuilt via `python build.py` (`0` check errors).
