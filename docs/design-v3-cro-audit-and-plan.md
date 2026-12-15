# Tagthose GTM: CRO audit and design-v3 plan

Base: `brief-fixes-account-pages` (7355d78). Working branch: `design-v3` (local, not pushed yet).
Scope, per your last line: **keep the current theme** (paper #fafafa, slate ink, lime #C8F53C, dark bands, Hanken Grotesk + Inter). Improve the existing page. No new visual direction.

Measured on a local build of the base branch today:

| | Desktop 1440 | Mobile 375 |
|---|---|---|
| Home page height | 15,540 px | 29,685 px |
| Sections on home | 13 + proof bar | same |
| Case-studies section alone | 2,979 px | 7,948 px (27% of the page) |
| Console errors | 0 | 0 |
| Horizontal overflow | none | none |
| style.css | 92.9 KB (target ≤ 60 KB) | |

---

## 1. CRO audit: what is wrong, ranked by impact

### P0: losing leads right now
1. **The form drops every lead.** `FORM_ENDPOINT`, `BOOKING_URL` and `CONTACT_EMAIL` are all empty. On submit, `main.js` hides the form, fires `generate_lead` with `lead_stored:false`, and shows a booking panel. The visitor thinks they booked; nothing is stored anywhere. Any paid traffic sent to this page today is wasted.
   *Fix:* when `FORM_ENDPOINT` is empty, submit opens a prefilled `mailto:` to `CONTACT_EMAIL` and shows an honest state ("Your email app should open. If it didn't, email us at …"). **I need the address (see Decisions).**
2. **The proof contradicts the brief.** The brief says "never mention volume, talk in SQLs only". The case-study cards render reply rates and reply counts ("267 replies across 4 lanes", "238 total replies", "6.7% reply rate", "300+ sign-ups", "+2,929%"). That is the volume talk we are told to avoid, and "+2,929%" reads as made up to a cold enterprise buyer even if it is true.
   *Fix (render-level only, proof.json untouched):* show only pipeline-type metrics (SQLs, opportunities, meetings, revenue) on cards; hide reply-rate/reply-count metrics. Needs your OK.

### P1: page is too long and repeats itself
3. **The same 5-step story is told three times**: "Enterprise GTM strategy" (5 stage cards), "What you get" (4 phases), plus the hero visual. A sales head reading cold sees the same content again at scroll depth 30% and 45%.
4. **13 sections; FAQ and form at 90% scroll depth.** Most visitors never reach the form. Mobile is ~30k px.
5. **15 case-study cards dumped inline** with a filter bar. It buries the reviews and FAQ. Three featured cards + "See all 15" (expand) is enough on home.
6. **"Additional capabilities" sits above FAQ**, against the brief ("lower on the page… don't lead with them"). It also repeats the primary-offer card a third time ("Primary offer" badge appears 4 times on home).

### P2: clarity and credibility
7. **Hero sub-headline is 52 words.** It restates the H1 and the three promises. Cut to ~25 words.
8. **Comparison table shows "✓ NO"** in the Tagthose column. A tick next to "No" is confusing. Should read "No" with the highlight doing the work, or "Not needed" / "Never".
9. **Heading case is mixed**: "How We Build Pipeline for Enterprise Sales Teams", "Additional Capabilities — Available Once…" (Title Case) next to sentence-case headings. Looks templated. Move to sentence case.
10. **Duplicate H2 text**: home "Enterprise GTM" section and `/systems` process section share the exact same H2.
11. **Proof bar is weak**: "15 case studies" + "4 markets" with no logos. Fine to keep, but it should sit right under the hero CTA, not after the marquee.
12. **Reviews grid**: 2 cards in a 3-column grid leave a hole on the right; looks unfinished. Quotes say "[the team]", which reads as edited.
13. **"Not a fit if…" card**: heading floats left with a large empty column.
14. **Hero visual** has a stray "Illustrative" label and a floating chip that overlaps on some widths.
15. **Marquee** repeats the promises again in pill form. Low value; costs a scroll on mobile.

### P3: technical
16. CSS 92.9 KB (target ≤ 60 KB). Some selectors are from removed sections; I'll prune dead rules and report the final size honestly. I'm not promising 60 KB until I've measured what's dead.
17. Only Hanken 800 + Inter 400 are preloaded; the brief says preload the two **display** weights (Hanken 700 + 800).
18. Motion: `.reveal` exists. Will cap at ≤ 250 ms and confirm it is off under `prefers-reduced-motion`.

---

## 2. Proposed home order (9 sections, from 13)

| # | Section | Built from (today) | Change |
|---|---|---|---|
| 1 | Hero | hero + promises | Shorter sub, proof row under CTAs, marquee removed |
| 2 | Proof bar | proof-bar | Moved up; unchanged data |
| 3 | Problem | problem | Unchanged content, tighter heading |
| 4 | How it works | enterprise-gtm **+** brand-insulation | One 5-step track, then the insulation block (separate entity, separate domains, no brand/domain exposure) beside it. Removes the duplicate story |
| 5 | What you get | what-you-get + core-offer | LinkedIn + email cards with the 4-phase timeline; one "Primary offer" mention |
| 6 | Who it's for / not for | who + compare | Audience cards, "Not a fit" fixed, comparison table directly under it |
| 7 | Results & reviews | results + reviews | 3 featured cases + "See all 15" expander, 2 reviews side by side, pipeline metrics only |
| 8 | FAQ | faq | Unchanged questions |
| 9 | Booking | book | Honest form fallback |

"Additional capabilities" moves to `/services` (new section there, with the "available once we understand your setup" framing). Nothing is deleted.

## 3. Tokens (kept, only tightened)

Colours stay as they are; I'll only check AA contrast on muted text and fix any failures.

| Token | Value |
|---|---|
| Display H1 | `clamp(44px, 5.6vw, 76px)`, line-height 1.08 |
| H2 | `clamp(32px, 3.6vw, 48px)`, line-height 1.1 |
| Body | 16–18px, line-height 1.6 |
| Spacing | 4/8 grid: 4, 8, 12, 16, 24, 32, 48, 64, 96 |
| Section rhythm | `clamp(72px, 10vw, 128px)` |
| Radius | one card radius (16px), one control radius (pill) |
| Shadow | 2 steps: `--sh-1` resting, `--sh-2` hover/raised |
| Icon size | 20px in cards, 16px inline |
| Motion | fade + 12px translate, 220 ms, off under reduced motion |

## 4. Components (one set, reused on every page)

Card · section head · tick list · comparison table · step track · FAQ accordion · form (with success / error / mailto states) · CTA band · footer. Applied to `/`, `/systems`, `/services`, `/services/*`, `/about`, `/contact`, `/lp/*`, `/for/*`.

## 5. Not touched
Three PROMISES (word for word) · H1 variants and `?hv=` mechanism · proof.json · ROI maths in accounts.py · `/for/*` noindex, out of nav and sitemap · robots, sitemap, JSON-LD, OG, vercel.json · no new dependencies, fonts or CDNs · `main` and production.

---

## 6. Done in pass 1 (theme unchanged)

| | Before | After |
|---|---|---|
| Home sections | 13 + proof bar + marquee + CTA band | 9 |
| Home height, desktop | 15,540 px | 9,657 px (−38%) |
| Home height, mobile | 29,685 px | 17,765 px (−40%) |
| Hero sub-headline | 52 words | 26 words |
| style.css | 92.9 KB | 81.6 KB (16.9 KB gzipped); 60 KB not reached |
| Console errors / horizontal overflow / broken internal links | 0 / 0 / – | 0 / 0 / 0 |

### UX rules applied, and where they come from
- **Cut what people skip.** Eye-tracking shows people scan in an F shape or a "layer cake" (headings first). So every section now leads with a short, specific heading, and lead text is one sentence. ([NN/g F-pattern](https://www.nngroup.com/articles/F-shaped-pattern-reading-web-content/), [NN/g layer-cake](https://www.nngroup.com/articles/layer-cake-pattern-scanning/))
- **Line length.** Body and lead text are capped at about 62 characters per line. The recommended range is 50–75 ([Baymard](https://baymard.com/blog/line-length-readability)), and WCAG 1.4.8 sets a ceiling of 80.
- **Less eye strain.** The background stays off-white (#fafafa), with dark ink text and grey only for secondary text. The research blames screen glare more than black text ([APCA discussion](https://www.github.com/Myndex/SAPC-APCA/discussions/111), [PubMed: polarity study](https://pubmed.ncbi.nlm.nih.gov/28166901/)). I did not switch text to light grey.
- **No moving things next to the headline.** The hero pipeline used to loop forever, with a blinking dot, two floating chips and a flowing line. It now plays through once (about 5 seconds) and stops on "Complete". Motion is 220 ms and switches off when the visitor's system asks for reduced motion.
- **One main action per view.** The hero has one filled button. The second link is now plain text, so the two don't compete. The guidance here is mostly practitioner opinion, so this is a reasonable default to A/B test, not a proven rule.
- **Show the full proof only when asked.** Results shows 3 featured case studies. The other 12 and the prospect replies sit behind "See all 15 case studies".
- **Tap targets ≥ 44 px** on links, filters, FAQ rows and footer links (WCAG 2.5.5).
- **The form never fakes success.** With no `FORM_ENDPOINT`: if `CONTACT_EMAIL` is set, the form opens a prefilled email; if not, it says plainly that nothing was sent.

### Still open (need Nish)
1. `CONTACT_EMAIL` is still empty, so the form currently shows "not sent". This is honest, but it still loses the lead.
2. The featured case studies still show reply and opportunity counts (proof.json is locked).
3. Account pages say **$20K/month × 3 = $60K**. The call brief said **$10K for the 3 months**. One of them is wrong.
4. Hero H1 variants are in Title Case ("Pipeline for Your AEs."). Sentence case reads calmer, but these are locked config values.
