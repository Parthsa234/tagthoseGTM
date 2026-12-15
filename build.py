#!/usr/bin/env python3
"""Static site generator for the Tagthose GTM website.

    python build.py      -> writes every page, sitemap.xml, robots.txt, vercel.json and
                            assets/js/config.js into ./site-v2 (the Vercel root directory)

Sources of truth
  build.py            SITE_URL + page shells and section markup (this file)
  content.py          all copy
  visuals.py          decorative illustrative diagrams
  site.config.json    business/integration config (env vars of the same name override it)
  data/proof.json     logos, metrics, testimonials, case studies, founder bio (empty => not rendered)
  data/articles.json  Insights articles (empty => Insights hidden + noindex)
"""
import html, json, os, re, sys

import content as C
from visuals import icon, hero_os, problem_demo, sol_viz

# --------------------------------------------------------------------------------------------
# SITE_URL is the ONLY place the domain lives. Moving to a custom domain later = change this
# one line, rebuild, and add a 301 from the vercel.app host in the Vercel dashboard.
SITE_URL = "https://tagthosegtm.vercel.app"
# --------------------------------------------------------------------------------------------
BRAND = "Tagthose GTM"
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site-v2")
e = html.escape


def load_json(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return json.load(f)


def load_config():
    cfg = load_json("site.config.json")
    for k, v in list(cfg.items()):
        env = os.environ.get(k)
        if env is None or k.startswith("$"):
            continue
        if isinstance(v, (dict, list)):
            cfg[k] = json.loads(env)
        elif isinstance(v, bool):
            cfg[k] = env.lower() in ("1", "true", "yes")
        elif isinstance(v, int) and not isinstance(v, bool):
            cfg[k] = int(env)
        else:
            cfg[k] = env or v
    return cfg


CFG = load_config()
PROOF = load_json("data/proof.json")
ARTICLES = [a for a in load_json("data/articles.json").get("articles", []) if a.get("slug")]
FOUNDER = PROOF.get("founder") or {}
MIN = int(CFG["MIN_COMPANY_SIZE"])
HAS_PROOF = bool(PROOF.get("case_studies") or PROOF.get("testimonials") or PROOF.get("metrics"))
SHOW_INSIGHTS = len(ARTICLES) >= 3
FOUNDER_BLOCK = bool(FOUNDER.get("note") or CFG.get("WALKTHROUGH_VIDEO_URL"))
SHOW_RESULTS = HAS_PROOF or FOUNDER_BLOCK


def url(path):
    """Absolute URL on SITE_URL. path is a clean, root-relative path like '/' or '/about'."""
    return SITE_URL + path


ARR = f'<span class="arr">{icon("arrow", 17, 2)}</span>'
ARR_DOWN = f'<span class="arr down">{icon("down", 17, 2)}</span>'
MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#c8f53c"/>'
        '<circle cx="10.5" cy="10.5" r="3.2" fill="#0a0d12"/><circle cx="21.5" cy="10.5" r="1.8" fill="#0a0d12"/>'
        '<path d="M10.5 21.5h5a6 6 0 0 0 6-6v-2.5" stroke="#0a0d12" stroke-width="3" fill="none" stroke-linecap="round"/></svg>')


def lines(*parts):
    """Two-tone headline: alternate lines in the secondary ink."""
    return "".join(f'<span class="ln{" alt" if i % 2 else ""}">{p}</span>' for i, p in enumerate(parts))


def ticks(items):
    return '<ul class="ticks">' + "".join(f'<li>{icon("check", 16, 2.2)}<span>{x}</span></li>' for x in items) + "</ul>"


# ============================================================ CTAs
class Ctx:
    """Per-page context: whether the page has an on-page booking form, and the page's CTA label."""
    has_form = False
    cta_label = C.PRIMARY_CTA


def cta(loc, label=C.PRIMARY_CTA, cls="btn btn-primary", arrow=True):
    href = "#book" if Ctx.has_form else "/contact#book"
    return f'<a class="{cls}" href="{href}" data-cta="{loc}" data-cta-label="{e(label)}">{label}{ARR if arrow else ""}</a>'


def cta_secondary(loc, cls="btn btn-ghost", on_home=False, href=None):
    vid = CFG.get("HOW_IT_WORKS_VIDEO_URL")
    if vid:
        return (f'<a class="{cls}" href="{e(vid)}" target="_blank" rel="noopener" data-cta="{loc}" '
                f'data-cta-label="{C.SECONDARY_CTA}">{icon("play", 17, 2)}{C.SECONDARY_CTA}</a>')
    dest = href or ("#how-it-works" if on_home else "/systems#brand-insulation")
    is_anchor = dest.startswith("#")
    return f'<a class="{cls}" href="{dest}" data-cta="{loc}" data-cta-label="{C.SECONDARY_CTA}">{C.SECONDARY_CTA}{ARR_DOWN if is_anchor else ARR}</a>'


def cta_block(loc, title, text, on_home=False):
    return f'''<aside class="cta-inline" aria-label="{e(C.PRIMARY_CTA)}">
  <div class="wrap"><div class="cta-inline-card reveal">
    <div><p class="cta-inline-t">{title}</p><p class="cta-inline-d">{text}</p></div>
    <div class="cta-row">{cta(loc)}{cta_secondary(loc + "-secondary", on_home=on_home)}</div>
  </div></div>
</aside>'''


# ============================================================ header / footer
def wordmark(link=True):
    inner = f'{MARK}<span>tagthose</span><span class="gtm">GTM</span>'
    if not link:
        return f'<span class="brand">{inner}</span>'
    return f'<a class="brand" href="/" aria-label="tagthose GTM home">{inner}</a>'


def nav_items():
    items = [("/systems", "How it works")]
    if SHOW_RESULTS:
        items.append(("/#results", "Case studies"))
        if PROOF.get("testimonials"):
            items.append(("/#reviews", "Reviews"))
    items.append(("/about", "About"))
    if SHOW_INSIGHTS:
        items.append(("/insights", "Insights"))
    return items


def header(active):
    cur = lambda h: ' aria-current="page"' if h == active else ""
    dd_items = [
        ("/services/omnichannel", "linkedin", "LinkedIn Outbound", "Decision-maker outreach outside your corporate profiles."),
        ("/services/outbound-infrastructure", "mail", "Email Outbound", "Isolated outbound domains—never your primary domain."),
        ("/#brand-insulation", "shield", "Brand Insulation", "Separate operating entity and neutral brand identity."),
        ("/services#additional-capabilities", "layers", "Additional Capabilities", "Reply routing, RevOps, and infrastructure once scoped."),
    ]
    svc = "".join(f'<li><a href="{h}"{cur(h)}>{icon(ic, 16)}<span><b>{t}</b><small>{d}</small></span></a></li>' for h, ic, t, d in dd_items)
    rest = "".join(f'<li><a href="{h}"{cur(h)}>{t}</a></li>' for h, t in nav_items())
    mob_svc = "".join(f'<li><a href="{h}">{t}</a></li>' for h, _ic, t, _d in dd_items)
    mob = "".join(f'<li><a href="{h}"{cur(h)}>{t}{icon("arrow", 18)}</a></li>' for h, t in nav_items())
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="nav">
    {wordmark()}
    <nav aria-label="Primary"><ul class="nav-links">
      <li class="has-dd"><button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-services"{' data-current="true"' if active.startswith("/services") else ""}>Outbound{icon("chev", 14, 2.2)}</button>
        <div class="dd" id="dd-services"><ul>{svc}</ul><a class="dd-all" href="/services">View outbound overview{ARR}</a></div></li>
      {rest}
    </ul></nav>
    <div class="nav-cta">
      {cta("nav", cls="btn btn-primary btn-sm", arrow=False)}
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-panel" aria-label="Open menu"><span></span></button>
    </div>
  </div>
  <div class="mobile-panel" id="mobile-panel">
    <p class="mp-label">Outbound</p><ul class="mp-svc">{mob_svc}</ul>
    <ul>{mob}<li><a href="/contact"{cur("/contact")}>Contact{icon("arrow", 18)}</a></li></ul>
    {cta("mobile-menu")}
  </div>
</header>'''


def lp_header(label):
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header lp-header"><div class="nav">{wordmark(link=False)}<div class="nav-cta"><a class="btn btn-primary btn-sm" href="#book" data-cta="lp-nav" data-cta-label="{e(label)}">{label}</a></div></div></header>'''


def footer():
    outbound = [
        ("/services/omnichannel", "LinkedIn Outbound"),
        ("/services/outbound-infrastructure", "Email Outbound"),
        ("/#brand-insulation", "Brand Insulation"),
        ("/services#additional-capabilities", "Additional Capabilities"),
    ]
    company = [("/systems", "How it works"), ("/about", "About")]
    if SHOW_RESULTS:
        company.insert(1, ("/#results", "Case studies"))
        if PROOF.get("testimonials"):
            company.insert(2, ("/#reviews", "Reviews"))
    if SHOW_INSIGHTS:
        company.append(("/insights", "Insights"))
    company.append(("/contact", "Contact"))
    li = lambda arr: "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in arr)
    social = ""
    if CFG.get("LINKEDIN_COMPANY_URL"):
        social = f'<a class="foot-social" href="{e(CFG["LINKEDIN_COMPANY_URL"])}" target="_blank" rel="noopener">{icon("linkedin", 16)} LinkedIn</a>'
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        {wordmark()}
        <p>{C.POSITIONING}</p>
        {cta("footer", cls="btn btn-ghost btn-sm")}
        {social}
      </div>
      <div><h2 class="foot-h">Outbound</h2><ul>{li(outbound)}</ul></div>
      <div><h2 class="foot-h">Company</h2><ul>{li(company)}</ul></div>
      <div><h2 class="foot-h">Legal</h2><ul>{li([("/privacy", "Privacy Policy"), ("/terms", "Terms of Service"), ("/cookies", "Cookie Policy")])}</ul></div>
    </div>
    <div class="foot-mark" aria-hidden="true">tagthose<span>.</span></div>
    <div class="foot-bottom">
      <span>&copy; <span data-year>2026</span> {BRAND}. All rights reserved.</span>
      <nav aria-label="Legal"><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/cookies">Cookies</a></nav>
    </div>
  </div>
</footer>'''


def chrome_bottom():
    sticky = f'<div class="sticky-cta" aria-label="Quick action">{cta("sticky-mobile", label=Ctx.cta_label)}</div>'
    return sticky + '''
<div class="consent" role="dialog" aria-live="polite" aria-label="Cookie consent" hidden>
  <p>We use cookies to measure site use and ad performance. Nothing is stored for ads or analytics unless you accept. See our <a href="/cookies">Cookie Policy</a>.</p>
  <div class="cta-row"><button class="btn btn-ghost btn-sm" data-consent="decline" type="button">Decline</button><button class="btn btn-primary btn-sm" data-consent="accept" type="button">Accept</button></div>
</div>'''


# ============================================================ JSON-LD
def org_ld():
    d = {"@context": "https://schema.org", "@type": "Organization", "@id": url("/#organization"), "name": BRAND,
         "url": url("/"), "logo": url("/assets/img/logo.png"), "description": C.POSITIONING}
    same = [x for x in [CFG.get("LINKEDIN_COMPANY_URL")] if x]
    if same:
        d["sameAs"] = same
    if FOUNDER.get("name"):
        d["founder"] = {"@type": "Person", "name": FOUNDER["name"]}
    return d


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(trail)]}


def crumbs_html(trail):
    parts = []
    for i, (n, p) in enumerate(trail):
        if i == len(trail) - 1:
            parts.append(f'<span aria-current="page">{n}</span>')
        else:
            parts.append(f'<a href="{p}">{n}</a><span aria-hidden="true">/</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'


# ============================================================ <head> + page writer
CONSENT_BOOT = """<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
(function(){var c=null;try{c=localStorage.getItem("tt_consent")}catch(e){}
gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied",functionality_storage:"granted",security_storage:"granted",wait_for_update:500});
gtag("set","ads_data_redaction",true);gtag("set","url_passthrough",true);
if(c==="granted"){gtag("consent","update",{ad_storage:"granted",ad_user_data:"granted",ad_personalization:"granted",analytics_storage:"granted"});}
document.documentElement.classList.add("js");})();
</script>"""

PAGES = []  # (path, indexable, rel) for sitemap + checks
OG = {}     # og slug -> headline for tools/make_og.js


def write(path, title, desc, body, *, active="", ld=None, noindex=False, lp=None, og=None, has_form=False):
    """path = clean root-relative URL ('/', '/about', '/services/x'). Writes the matching .html file."""
    assert len(title) <= 60, f"title too long ({len(title)}): {title}"
    assert len(desc) <= 155, f"description too long ({len(desc)}): {desc}"
    Ctx.has_form = has_form
    Ctx.cta_label = lp or C.PRIMARY_CTA
    if has_form:
        body = body.replace('href="/contact#book"', 'href="#book"')
    else:
        body = body.replace('href="#book"', 'href="/contact#book"')
    canonical = url(path)
    og_img = url(f"/og/{og or 'home'}.png")
    lds = [org_ld()] + (ld or [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#fafafa">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/hanken-grotesk-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css">
{CONSENT_BOOT}
<script src="/assets/js/config.js" defer></script>
<script src="/assets/js/main.js" defer></script>
{ld_html}
</head>
<body{' class="is-lp"' if lp else ""}>
<div class="guides" aria-hidden="true"></div>
{lp_header(lp) if lp else header(active)}
<main id="main">
{body}
</main>
{footer_lp() if lp else footer()}
{chrome_bottom()}
</body>
</html>
'''
    rel = "index.html" if path == "/" else path.strip("/") + ".html"
    if path.endswith("/") and path != "/":
        rel = path.strip("/") + "/index.html"
    fp = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(doc)
    PAGES.append((path, not noindex, rel))
    OG.setdefault(og or "home", title.split(" | ")[0])
    # Reset per-page context so state never leaks to subsequent non-form pages.
    Ctx.has_form = False
    Ctx.cta_label = C.PRIMARY_CTA


def footer_lp():
    return f'''<footer class="site-footer lp-footer"><div class="wrap"><div class="foot-bottom">
<span>&copy; <span data-year>2026</span> {BRAND}</span><nav aria-label="Legal"><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/cookies">Cookies</a></nav></div></div></footer>'''


# ============================================================ shared sections
def sec_head(eyebrow, hid, h_lines, lead=""):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''<div class="sec-head reveal"><span class="eyebrow">{eyebrow}</span><h2 class="h2" id="{hid}">{lines(*h_lines)}</h2>{lead_html}</div>'''


def micro_trust(compact=False):
    if compact:
        items = "".join(f'<li>{icon(ic, 16, 2)}<span>{t}</span></li>' for ic, t, _d in C.PROMISES)
        return f'<ul class="micro-trust promises compact" aria-label="Core operating model">{items}</ul>'
    items = "".join(f'<li>{icon(ic, 16, 2)}<span><b>{t}.</b> {d}</span></li>' for ic, t, d in C.PROMISES)
    return f'<ul class="micro-trust promises" aria-label="Core operating model">{items}</ul>'


def proof_bar():
    """Renders nothing unless proof.json has logos/metrics."""
    logos, metrics = PROOF.get("logos") or [], PROOF.get("metrics") or []
    if not (logos or metrics):
        return ""
    parts = ""
    if logos:
        parts += '<div class="pb-logos">' + "".join(f'<img src="{e(l["src"])}" alt="{e(l["name"])}" width="{l.get("width", 120)}" height="{l.get("height", 32)}" loading="lazy">' for l in logos) + "</div>"
    if metrics:
        parts += '<ul class="pb-metrics">' + "".join(f'<li><b>{e(m["value"])}</b><span>{e(m["label"])}</span></li>' for m in metrics[:4]) + "</ul>"
    return f'<section class="proof-bar" aria-label="Portfolio proof metrics"><div class="wrap">{parts}</div></section>'


def core_offer_section():
    cards = "".join(
        f'''<article class="card core-card reveal">
  <div class="core-top"><span class="ico">{icon(c["icon"], 20)}</span><span class="core-tag">Primary offer</span></div>
  <h3 class="h3">{c["name"]}</h3>
  <p class="core-out">{c["outcome"]}</p>
  {ticks(c["points"])}
  <div class="core-foot"><a class="link-arrow" href="{c["href"]}">How this channel runs{ARR}</a></div>
</article>''' for c in C.CORE_OFFER)
    return f'''<section class="section" id="core-offer" aria-labelledby="core-h">
  <div class="wrap">
    {sec_head("Primary offer", "core-h", ["LinkedIn + Email Outbound.", "Focused on Qualified SQLs."], "Our primary offer is exclusively LinkedIn and email outbound under a separate, neutral brand—delivering qualified leads directly to your AEs without CRM access or extra SDR headcount.")}
    <div class="core-grid">{cards}</div>
  </div>
</section>'''


def problem_section():
    cards = "".join(
        f'''<article class="card problem-card reveal"><div class="demo" aria-hidden="true">{problem_demo(k)}</div>
<div class="txt"><h3 class="h3">{t}</h3><p>{d}</p></div></article>''' for t, d, k in C.PROBLEMS)
    return f'''<section class="section alt" id="problem" aria-labelledby="problem-h">
  <div class="wrap">
    {sec_head("Why teams use a parallel lane", "problem-h", ["More pipeline without", "headcount or brand risk."], "Growth-stage and enterprise sales orgs hit the same four walls when trying to scale outbound internally.")}
    <div class="problem-grid">{cards}</div>
  </div>
</section>'''


def what_you_get():
    cols = "".join(
        f'<li class="tl-col reveal"><span class="tl-when">{e(t["when"])}</span><h3 class="h4">{e(t["title"])}</h3>{ticks([e(x) for x in t["items"]])}</li>'
        for t in CFG.get("TIMELINE", []))
    return f'''<section class="section alt" id="what-you-get" aria-labelledby="get-h">
  <div class="wrap">
    {sec_head("What you get", "get-h", ["What you get,", "stage by stage."], "Built and operated outside your internal stack, from ICP alignment to direct AE handoff.")}
    <ol class="timeline">{cols}</ol>
  </div>
</section>'''


def process_section(sid="how-it-works"):
    steps = "".join(
        f'''<li class="pstep{' pstep-wide' if i >= 3 else ''} reveal"><span class="pn">0{i + 1}</span><span class="pico">{icon(ic, 20)}</span><h3 class="h4">{t}</h3><p>{d}</p><p class="out"><b>Output:</b> {o}</p></li>'''
        for i, (ic, t, d, o) in enumerate(C.PROCESS))
    return f'''<section class="section" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap">
    {sec_head("Five-stage pipeline", sid + "-h", ["Five stages,", "one handoff to your AEs."], "ICP Research → Signal-Based Prospecting → LinkedIn + Email Outreach → Qualified SQLs → Handoff to Your AEs.")}
    <ol class="process5">{steps}</ol>
  </div>
</section>'''


def services_grid(heading=True, extras_only=False):
    core = {"omnichannel", "outbound-infrastructure"}
    items = [x for x in C.SERVICES if not (extras_only and x["slug"] in core)]
    if extras_only:
        cards = "".join(
            f'''<li class="svc-card reveal"><span class="ico">{icon(s["icon"], 20)}</span><h3 class="h4"><a href="/services/{s["slug"]}">{s["short"]}</a></h3><p>{s["outcome"]}</p><span class="link-arrow" aria-hidden="true">View details{ARR}</span></li>'''
            for s in items)
        head = sec_head("Supporting capabilities", "cap-h", ["Additional capabilities,", "available once we understand your setup."], "We lead with LinkedIn + email outbound. These come in only if your setup needs them.")
        return f'''<section class="section" id="additional-capabilities" aria-labelledby="cap-h">
  <div class="wrap">{head}<ul class="svc-grid">{cards}</ul></div>
</section>'''
    cards = "".join(
        f'''<li class="svc-card reveal"><span class="ico">{icon(s["icon"], 20)}</span><h3 class="h4"><a href="/services/{s["slug"]}">{s["short"]}</a></h3><p>{s["outcome"]}</p><span class="link-arrow" aria-hidden="true">View details{ARR}</span></li>'''
        for s in C.SERVICES)
    head = sec_head("Outbound & capabilities", "svc-h", ["Core channels first.", "Supporting depth underneath."], "LinkedIn and email outbound drive the SQL pipeline; supporting capabilities stay scoped to your setup.") if heading else '<h2 class="sr-only" id="svc-h">Core outbound channels and additional capabilities</h2>'
    return f'''<section class="section" id="services" aria-labelledby="svc-h">
  <div class="wrap">{head}<ul class="svc-grid">{cards}</ul></div>
</section>'''


def results_section(home=False):
    if not SHOW_RESULTS:
        return ""
    cases = [c for c in PROOF.get("case_studies") or [] if c.get("approved")]
    if HAS_PROOF and cases:
        featured = [c for c in cases if c.get("featured")]
        snippets = [c for c in cases if not c.get("featured")]
        cats = [
            ("all", f"All ({len(cases)})"),
            ("saas", "SaaS & Tech"),
            ("services", "Services & Agencies"),
            ("industrial", "Logistics, Industrial & E-Com"),
        ]
        filter_bar = '<div class="cs-filters" role="group" aria-label="Filter case studies by sector">' + "".join(
            f'<button class="cs-filter{" is-active" if k == "all" else ""}" type="button" data-cs-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{lbl}</button>'
            for k, lbl in cats
        ) + "</div>"

        def render_card(c, is_feat=False):
            cid = e(c.get("id") or re.sub(r"[^a-z0-9]+", "-", c["client"].lower()).strip("-"))
            cat = e(c.get("category", "all"))
            res = "".join(f'<li><b>{e(r["value"])}</b><span>{e(r["label"])}</span></li>' for r in c.get("results", []))
            built = "".join(f'<li>{e(b)}</li>' for b in c.get("built", []))
            note = f'<p class="cs-note"><b>Written note:</b> {e(c["note"])}</p>' if c.get("note") else ""
            cls = "card cs-card cs-feat reveal" if is_feat else "card cs-card cs-snip reveal"
            return f'''<article class="{cls}" id="cs-{cid}" data-cs-cat="{cat}">
  <p class="case-ind">{e(c.get("industry", ""))}</p>
  <h3 class="h3">{e(c["client"])}</h3>
  <p class="cs-ch">{e(c["challenge"])}</p>
  <ul class="cs-metrics">{res}</ul>
  <ul class="cs-tags">{built}</ul>
  {note}
</article>'''

        feat_html = '<div class="cs-feat-grid">' + "".join(render_card(c, True) for c in featured) + "</div>" if featured else ""
        snip_html = '<div class="cs-snip-grid">' + "".join(render_card(c, False) for c in snippets) + "</div>" if snippets else ""
        head = sec_head("Proof · Case studies", "results-h", [f"{len(cases)} client case studies.", "Verified outcomes & notes."],
                        "Snippets from real outbound campaigns across the US, UK, India, and GCC—focused on qualified opportunities, SQLs, and pipeline impact.")
        inner = f"{filter_bar}{feat_html}{snip_html}"
        if home:
            head = sec_head("Results", "results-h", ["Real pipeline from", "real outbound programmes."],
                            f"{len(cases)} case studies from real outbound campaigns across the US, UK, India and the GCC, focused on qualified opportunities, SQLs and pipeline impact.")
            more = f'<h3 class="sub-h reveal">More client case studies</h3>{filter_bar}{snip_html}' if snippets else ""
            inner = f"{feat_html}{reviews_block()}{more}{reply_notes_block()}"
    else:
        head = sec_head("Results", "results-h", ["See a live workflow", "before you book."])
        photo = (f'<img class="f-photo" src="{e(FOUNDER["photo"])}" alt="{e(FOUNDER.get("photo_alt") or FOUNDER["name"])}" width="120" height="120" loading="lazy">'
                 if FOUNDER.get("photo") else f'<div class="f-photo mono" aria-hidden="true">{e(FOUNDER.get("name", "T")[:1])}</div>')
        note = f'<p>{e(FOUNDER["note"])}</p>' if FOUNDER.get("note") else ""
        li = f'<a class="link-arrow" href="{e(FOUNDER["linkedin"])}" target="_blank" rel="noopener">{icon("linkedin", 16)} LinkedIn{ARR}</a>' if FOUNDER.get("linkedin") else ""
        vid = ""
        if CFG.get("WALKTHROUGH_VIDEO_URL"):
            vid = f'<a class="btn btn-ghost" href="{e(CFG["WALKTHROUGH_VIDEO_URL"])}" target="_blank" rel="noopener" data-cta="results-video" data-cta-label="Watch walkthrough">{icon("play", 17, 2)}Watch a 3-min walkthrough</a>'
        inner = f'''<div class="card founder-proof reveal">{photo}<div><h3 class="h3">{e(FOUNDER.get("name", ""))}</h3><p class="role">{e(FOUNDER.get("role", ""))}</p>{note}<div class="cta-row">{vid}{li}</div></div></div>'''
    return f'''<section class="section alt" id="results" aria-labelledby="results-h">
  <div class="wrap">{head}{inner}</div>
</section>'''


def reply_notes_block():
    replies = PROOF.get("reply_notes") or []
    if not replies:
        return ""
    cards = "".join(
        f'''<article class="card rep-card"><div class="rep-top"><span class="rep-src">{e(r["source"])}</span><span class="rep-badge">{e(r["tag"])}</span></div>
<p class="rep-q">“{e(r["quote"])}”</p><p class="rep-n">{e(r["note"])}</p></article>''' for r in replies)
    return f'<div class="rep-block"><h3 class="h4 rep-h">Verified prospect responses &amp; campaign notes</h3><div class="rep-grid">{cards}</div></div>'


def reviews_block():
    """Client testimonials only, for the merged home Results section."""
    tms = PROOF.get("testimonials") or []
    if not tms:
        return ""
    cards = "".join(
        f'<figure class="card tm rev-card reveal">{(f'<span class="rev-tag">{e(t["result_tag"])}</span>') if t.get("result_tag") else ""}'
        f'<blockquote>“{e(t["quote"])}”</blockquote><figcaption><b>{e(t["name"])}</b><span>{e(t["role"])}, {e(t["company"])}</span></figcaption></figure>'
        for t in tms)
    return f'<div class="rev-home" id="reviews"><h3 class="sub-h reveal">What clients say</h3><div class="rev-grid rev-n{len(tms)}">{cards}</div></div>'


def reviews_section():
    tms = PROOF.get("testimonials") or []
    replies = PROOF.get("reply_notes") or []
    if not (tms or replies):
        return ""
    tm_html = ""
    if tms:
        tm_cards = []
        for t in tms:
            vid_html = ""
            if t.get("video_url"):
                poster = f'<img src="{e(t["video_poster"])}" alt="{e(t["name"])} video testimonial" loading="lazy">' if t.get("video_poster") else ""
                vid_html = f'<a class="tm-video" href="{e(t["video_url"])}" target="_blank" rel="noopener">{poster}<span class="tm-play">{icon("play", 18, 2)}Watch video testimonial</span></a>'
            tag = f'<span class="rev-tag">{e(t["result_tag"])}</span>' if t.get("result_tag") else ""
            tm_cards.append(f'<figure class="card tm rev-card reveal">{vid_html}{tag}<blockquote>“{e(t["quote"])}”</blockquote><figcaption><b>{e(t["name"])}</b><span>{e(t["role"])}, {e(t["company"])}</span></figcaption></figure>')
        tm_html = '<div class="tm-grid rev-grid">' + "".join(tm_cards) + "</div>"
    rep_html = ""
    if replies:
        rcards = "".join(
            f'''<article class="card rep-card reveal">
  <div class="rep-top"><span class="rep-src">{e(r["source"])}</span><span class="rep-badge">{e(r["tag"])}</span></div>
  <p class="rep-q">“{e(r["quote"])}”</p>
  <p class="rep-n">{e(r["note"])}</p>
</article>''' for r in replies)
        rep_html = f'''<div class="rep-block">
  <h3 class="h4 rep-h">Verified prospect responses &amp; campaign notes</h3>
  <div class="rep-grid">{rcards}</div>
</div>'''
    head = sec_head("Reviews", "reviews-h", ["Client reviews &amp;", "verified buyer notes."],
                    "Written client reviews from our outbound delivery portfolio, alongside verified prospect replies from live campaigns.")
    return f'''<section class="section" id="reviews" aria-labelledby="reviews-h">
  <div class="wrap">{head}{tm_html}{rep_html}</div>
</section>'''


def comparison_section():
    rows = C.compare_rows(CFG)
    cols = C.COMPARE_COLS
    head = "".join(f'<th scope="col"{" class=\"hl\"" if i == 0 else ""}>{c}</th>' for i, c in enumerate(cols))
    body = ""
    for label, vals in rows:
        cells = ""
        for i, v in enumerate(vals):
            cls = ' class="hl"' if i == 0 else ""
            mark = f'<span class="yes">{icon("check", 16, 2.4)}</span>' if i == 0 else ""
            cells += f'<td{cls} data-l="{cols[i]}">{mark}<span>{v}</span></td>'
        body += f'<tr><th scope="row">{label}</th>{cells}</tr>'
    return f'''<section class="section" id="compare" aria-labelledby="cmp-h">
  <div class="wrap">
    {sec_head("Compare", "cmp-h", ["How Tagthose GTM compares", "to hiring SDRs or traditional outbound setups."])}
    <div class="cmp-table cmp4 cmp3 reveal"><table>
      <caption class="sr-only">Tagthose GTM compared with hiring more SDRs and a traditional outbound setup</caption>
      <thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table></div>
  </div>
</section>'''


def audience_section():
    cards = ""
    for ic, tag, t, pts in C.audience(MIN):
        cards += f'''<article class="card aud reveal"><span class="ico">{icon(ic, 20)}</span><p class="tagline">{tag}</p><h3 class="h4">{t}</h3>{ticks(pts)}</article>'''
    nf = "".join(f'<li>{icon("x", 16, 2.4)}<span>{x}</span></li>' for x in C.NOT_FIT)
    return f'''<section class="section" id="who" aria-labelledby="who-h">
  <div class="wrap">
    {sec_head("Who it's for", "who-h", ["Companies with an SDR team that want more pipeline", "without more headcount or brand risk."], f"Built for growth-stage and enterprise B2B companies ({MIN}–2,000 employees) with approximately 5–10 existing SDRs and established B2B sales operations.")}
    <div class="aud-grid">{cards}</div>
    <div class="card notfit reveal"><h3 class="h4">Not a fit if…</h3><ul class="nf-list">{nf}</ul></div>
  </div>
</section>'''


def trust_section(full=False):
    items = C.TRUST_ALL if full else C.TRUST_HOME
    cards = "".join(f'<li class="t reveal">{icon(ic, 24, 1.6)}<h3>{t}</h3><p>{d}</p></li>' for ic, t, d in items)
    more = "" if full else f'<p class="center-link"><a class="link-arrow" href="/systems#brand-insulation">See the full Brand Insulation architecture{ARR}</a></p>'
    grid_cls = "trust-grid full" if full else "trust-grid five"
    return f'''<section class="section alt" id="brand-insulation" aria-labelledby="trust-h">
  <div class="wrap">
    {sec_head("Trust & separation", "trust-h", ["Brand Insulation"], "Outreach runs through a separate operating entity and separate outreach domains—with no outreach under your company name, no primary-domain exposure, and no CRM or internal data access.")}
    <ul class="{grid_cls}">{cards}</ul>
    {more}
    <p class="disclaimer">{icon("info", 16)}<span>{C.DISCLAIMER}</span></p>
  </div>
</section>'''


def faq_section(items, heading=("Straight answers", "before you book."), sid="faq"):
    qs = "".join(f'<details><summary><span>{q}</span><span class="pm" aria-hidden="true">{icon("plus", 14, 2.2)}</span></summary><div class="ans"><p>{a}</p></div></details>' for q, a in items)
    return f'''<section class="section alt" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap faq-wrap">
    {sec_head("FAQ", sid + "-h", list(heading))}
    <div class="faq reveal">{qs}</div>
  </div>
</section>'''

# ---------------------------------------------------------------- home-only merged sections (9-section story)
def home_how_section():
    """Stages (one line each) + Brand Insulation block. Replaces enterprise-gtm + trust on home."""
    def sig(st):
        if not st.get("signals"):
            return ""
        return '<div class="gtm-signals" aria-label="Buying signals tracked">' + "".join(f"<span>{x}</span>" for x in st["signals"]) + "</div>"
    steps = "".join(
        f'''<li class="hw-step reveal"><div class="hw-left"><span class="hw-n">Stage {i + 1}</span><span class="ico">{icon(st["icon"], 20)}</span>
<div><h3 class="h4">{st["title"]}</h3><p>{st["summary"]}</p></div></div><div class="hw-right">{ticks(st["points"])}{sig(st)}</div></li>'''
        for i, st in enumerate(C.ENTERPRISE_GTM_STAGES))
    ins = "".join(f'<li>{icon(ic, 20, 1.8)}<div><h4>{t}</h4><p>{d}</p></div></li>' for ic, t, d in C.TRUST_HOME)
    return f'''<section class="section alt" id="how-it-works" aria-labelledby="how-h">
  <div class="wrap">
    {sec_head("How it works", "how-h", ["Five stages.", "Your AEs only see the last one."], "We research, prospect, reach out and qualify. Your AEs get the SQL and run the sales conversation.")}
    <ol class="hw-steps">{steps}</ol>
    <div class="ins-block reveal" id="brand-insulation">
      <div class="ins-head">
        <span class="eyebrow eyebrow-light">Brand insulation</span>
        <h3 class="h3">Your name, domain and data stay out of it.</h3>
        <p>Outreach runs through a separate entity on separate domains. We never need your CRM.</p>
        <div class="cta-row">{cta("how-it-works", cls="btn btn-light")}<a class="link-arrow light" href="/systems#brand-insulation">See the full architecture{ARR}</a></div>
      </div>
      <ul class="ins-list">{ins}</ul>
    </div>
    <p class="disclaimer">{icon("info", 16)}<span>{C.DISCLAIMER}</span></p>
  </div>
</section>'''


def home_get_section():
    """Core offer (LinkedIn + email) and the 4-phase timeline in one section."""
    cards = "".join(
        f'''<article class="card core-card reveal">
  <div class="core-top"><span class="ico">{icon(c["icon"], 20)}</span><h3 class="h3">{c["name"]}</h3></div>
  <p class="core-out">{c["outcome"]}</p>
  {ticks(c["points"])}
  <div class="core-foot"><a class="link-arrow" href="{c["href"]}">How this channel runs{ARR}</a></div>
</article>''' for c in C.CORE_OFFER)
    cols = "".join(
        f'<li class="tl-col reveal"><span class="tl-when">{e(t["when"])}</span><h3 class="h4">{e(t["title"])}</h3>{ticks([e(x) for x in t["items"]])}</li>'
        for t in CFG.get("TIMELINE", []))
    return f'''<section class="section" id="what-you-get" aria-labelledby="get-h">
  <div class="wrap">
    {sec_head("What you get", "get-h", ["LinkedIn + email outbound.", "Measured in SQLs."], "One offer, two channels, run end to end outside your stack.")}
    <div class="core-grid" id="core-offer">{cards}</div>
    <h3 class="sub-h reveal">What happens, phase by phase</h3>
    <ol class="timeline">{cols}</ol>
  </div>
</section>'''


def home_who_section():
    cards = ""
    for ic, tag, t, pts in C.audience(MIN):
        cards += f'''<article class="card aud reveal"><span class="ico">{icon(ic, 20)}</span><p class="tagline">{tag}</p><h3 class="h4">{t}</h3>{ticks(pts)}</article>'''
    nf = "".join(f'<li>{icon("x", 16, 2.4)}<span>{x}</span></li>' for x in C.NOT_FIT)
    rows = C.compare_rows(CFG)
    cols = C.COMPARE_COLS
    head = "".join(f'<th scope="col"{" class=\"hl\"" if i == 0 else ""}>{c}</th>' for i, c in enumerate(cols))
    body = ""
    for label, vals in rows:
        cells = ""
        for i, v in enumerate(vals):
            cls = ' class="hl"' if i == 0 else ""
            mark = f'<span class="yes">{icon("check", 16, 2.4)}</span>' if i == 0 else ""
            cells += f'<td{cls} data-l="{cols[i]}">{mark}<span>{v}</span></td>'
        body += f'<tr><th scope="row">{label}</th>{cells}</tr>'
    return f'''<section class="section alt" id="who" aria-labelledby="who-h">
  <div class="wrap">
    {sec_head("Who it's for", "who-h", ["Companies with an SDR team that want more pipeline", "without more headcount or brand risk."], f"Built for growth-stage and enterprise B2B companies ({MIN}–2,000 employees) with approximately 5–10 existing SDRs and established B2B sales operations.")}
    <div class="aud-grid">{cards}</div>
    <div class="card notfit reveal"><h3 class="h4">Not a fit if…</h3><ul class="nf-list">{nf}</ul></div>
    <h3 class="sub-h reveal" id="compare">How it compares</h3>
    <div class="cmp-table cmp4 cmp3 reveal"><table>
      <caption class="sr-only">Tagthose GTM compared with hiring more SDRs and a traditional outbound setup</caption>
      <thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table></div>
  </div>
</section>'''


# ============================================================ form + booking
def lead_form(fid, step1_only=False, submit_label=None):
    def fld(name, label, typ="text", auto="", ph="", req=True, extra=""):
        r = ' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="dim">(optional)</span>'
        return f'''<div class="field"><label for="{fid}-{name}">{label}{r}</label>
<input id="{fid}-{name}" name="{name}" type="{typ}"{" required" if req else ""} autocomplete="{auto}" placeholder="{ph}" aria-describedby="{fid}-{name}-err"{extra}>
<p class="err" id="{fid}-{name}-err">{icon("alert", 14)}<span class="m"></span></p></div>'''
    sizes = "".join(f'<option value="{e(b["label"])}"{" data-lowfit=\"1\"" if b["max"] < MIN else ""}>{e(b["label"])}</option>' for b in CFG["COMPANY_SIZE_BANDS"])
    sdrs = "".join(f'<option value="{e(s)}">{e(s)}</option>' for s in CFG.get("SDR_TEAM_BANDS", []))
    roles = "".join(f'<option>{e(r)}</option>' for r in C.ROLES)
    goals = "".join(f'<label class="opt"><input type="radio" name="goal" value="{v}"{" required" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate(C.GOALS))
    hidden = "".join(f'<input type="hidden" name="{n}">' for n in
                     ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "gbraid", "wbraid", "fbclid", "landing_page", "referrer", "event_id"])
    privacy = '<p class="privacy-line">We use your details only to prepare for and arrange your audit. See our <a href="/privacy">Privacy Policy</a>.</p>'
    label1 = (submit_label or C.PRIMARY_CTA) if step1_only else "Continue"
    sdr_field = f'''<div class="field"><label for="{fid}-sdr">Current SDR team <span class="dim">(optional)</span></label>
        <select id="{fid}-sdr" name="sdr_team"><option value="">Select SDR team size</option>{sdrs}</select></div>''' if sdrs else ""
    step2 = "" if step1_only else f'''
  <fieldset class="step" data-step="2" hidden>
    <legend class="step-label">Step 2 of 2 · Team &amp; SQL fit</legend>
    <div class="fgrid">
      {fld("name", "Full name", auto="name", ph="Jane Doe")}
      <div class="field"><label for="{fid}-role">Role <span class="req" aria-hidden="true">*</span></label>
        <select id="{fid}-role" name="role" required aria-describedby="{fid}-role-err"><option value="">Select your role</option>{roles}</select>
        <p class="err" id="{fid}-role-err">{icon("alert", 14)}<span class="m"></span></p></div>
      <div class="field"><label for="{fid}-size">Company size <span class="req" aria-hidden="true">*</span></label>
        <select id="{fid}-size" name="size" required aria-describedby="{fid}-size-err"><option value="">Select company size</option>{sizes}</select>
        <p class="err" id="{fid}-size-err">{icon("alert", 14)}<span class="m"></span></p></div>
      {sdr_field}
      <fieldset class="field full"><legend>Primary focus <span class="req" aria-hidden="true">*</span></legend>
        <div class="opts" id="{fid}-goal-opts">{goals}</div>
        <p class="err" id="{fid}-goal-err">{icon("alert", 14)}<span class="m"></span></p></fieldset>
      <div class="field full"><label for="{fid}-context">Anything else? <span class="dim">(optional)</span></label>
        <textarea id="{fid}-context" name="context" rows="3" placeholder="Target ICP, AE capacity, or brand guardrails."></textarea></div>
    </div>
    <div class="form-actions"><button class="btn btn-ghost btn-back" type="button" data-back>Back</button><button class="btn btn-primary" type="submit">Book my 20-min audit{ARR}</button></div>
    {privacy}
  </fieldset>'''
    return f'''<form class="lead-form" id="{fid}" novalidate data-steps="{1 if step1_only else 2}">
  <fieldset class="step" data-step="1">
    <legend class="step-label">{"Takes 20 seconds" if step1_only else "Step 1 of 2 · Where should we send the audit?"}</legend>
    <div class="fgrid one">
      {fld("email", "Work email", "email", auto="email", ph="jane@company.com", extra=' inputmode="email"')}
      {fld("website", "Company website", "text", auto="url", ph="company.com", extra=' inputmode="url"')}
    </div>
    <div class="form-actions"><button class="btn btn-primary" type="{"submit" if step1_only else "button"}" data-next>{label1}{ARR}</button></div>
    {privacy}
  </fieldset>
  <p class="form-warn" id="{fid}-email-warn" hidden>{icon("info", 14)}<span>That looks like a personal address. A work email helps us confirm company fit, but you can continue.</span></p>{step2}
  <div class="hp" aria-hidden="true"><label for="{fid}-hp">Leave this empty</label><input id="{fid}-hp" name="company_url_confirm" tabindex="-1" autocomplete="off"></div>
  {hidden}
  <div class="form-status" role="status" aria-live="polite"></div>
</form>
<div class="booking" id="{fid}-booking" hidden tabindex="-1">
  <h3 class="h4 booking-h">Pick a time for your audit</h3>
  <p class="booking-sub"></p>
  <div class="booking-embed" id="{fid}-embed"></div>
</div>'''


def audit_panel():
    rt = CFG.get("RESPONSE_TIME")
    resp = f'<p class="resp">{icon("clock", 15)} We reply within {e(rt)}.</p>' if rt else ""
    mins = CFG.get("AUDIT_MINUTES") or 20
    pts = "".join(f"<li>{x}</li>" for x in C.audit_bullets(CFG))
    return f'''<div class="qual-side">
  <svg class="mk" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#1c1c1c"/><circle cx="10.5" cy="10.5" r="3.2" fill="#c8f53c"/><circle cx="21.5" cy="10.5" r="1.8" fill="#c8f53c"/><path d="M10.5 21.5h5a6 6 0 0 0 6-6v-2.5" stroke="#c8f53c" stroke-width="3" fill="none" stroke-linecap="round"/></svg>
  <h3>What happens on the {mins}-min audit call</h3>
  <ol>{pts}</ol>
  {resp}
</div>'''


def booking_section(fid, title=("Add SQL pipeline for your AEs.", "Pricing after a 20-min audit."), lead=None):
    lead = lead or C.POSITIONING
    return f'''<section class="final-band" id="book" aria-labelledby="{fid}-h">
  <div class="wrap">
    <div class="final-head final">
      <span class="eyebrow eyebrow-light">{C.PRIMARY_CTA}</span>
      <h2 class="h2" id="{fid}-h">{lines(*title)}</h2>
      <p class="lead">{lead}</p>
    </div>
    <div class="qual-card">
      {audit_panel()}
      <div class="qual-form-wrap">{lead_form(fid)}</div>
    </div>
  </div>
</section>'''


# ============================================================ pages
def hero_h1():
    v = CFG["HERO_H1_VARIANTS"]
    default = v[CFG["HERO_H1_DEFAULT"]]
    data = e(json.dumps(v), quote=True)
    rnd = "1" if CFG.get("HERO_AB_RANDOM") else "0"
    return (f'<h1 class="h1" id="hero-h" data-variants="{data}" data-default="{CFG["HERO_H1_DEFAULT"]}" data-random="{rnd}">{e(default)}</h1>'
            '<script>(function(h){try{var v=JSON.parse(h.getAttribute("data-variants")),m=location.search.match(/[?&]hv=([a-z0-9_-]+)/i),k=m&&m[1];'
            'if(!(k&&v[k])&&h.getAttribute("data-random")==="1"){try{k=localStorage.getItem("tt_hv")}catch(e){}if(!(k&&v[k])){var ks=Object.keys(v);k=ks[Math.floor(Math.random()*ks.length)];}try{localStorage.setItem("tt_hv",k)}catch(e){}}'
            'if(k&&v[k]){h.textContent=v[k];}else{k=h.getAttribute("data-default");}window.dataLayer.push({event:"hero_variant",hero_variant:k});}catch(e){}})(document.getElementById("hero-h"));</script>')


def additional_capabilities_section():
    mins = CFG.get("AUDIT_MINUTES") or 20
    cards = "".join(
        f'''<li class="svc-card reveal"><span class="ico">{icon(c["icon"], 20)}</span><h3 class="h4"><a href="{c["href"]}">{c["name"]}</a></h3><p>{c["outcome"]}</p><span class="link-arrow" aria-hidden="true">View capability{ARR}</span></li>'''
        for c in C.ADDITIONAL_CAPABILITIES)
    m = CFG["ENGAGEMENTS"][0]
    eng = f'''<article class="card eng featured eng-single reveal">
  <div>
    <span class="eyebrow eyebrow-light">Primary offer</span>
    <h3 class="h3">{e(m["name"])}</h3>
    <p>{e(m["for"])}</p>
    <p class="price"><b>Pricing after a {mins}-min audit.</b></p>
  </div>
  <div>{ticks([e(x) for x in m["includes"]])}<div class="eng-cta">{cta("engagement", cls="btn btn-light")}</div></div>
</article>'''
    return f'''<section class="section" id="additional-capabilities" aria-labelledby="cap-h">
  <div class="wrap">
    {sec_head("Secondary capabilities", "cap-h", ["Additional capabilities,", "available once we understand your setup."], "Our primary offer is exclusively LinkedIn + Email Outbound. Once we understand your setup, we can also support these capabilities if needed.")}
    <ul class="svc-grid cap-grid">{cards}</ul>
    <div class="eng-wrap">{eng}</div>
  </div>
</section>'''



def marquee():
    items = [
        ("target", "ICP research"),
        ("trend", "Signal-based prospecting"),
        ("linkedin", "LinkedIn outbound"),
        ("mail", "Email outbound"),
        ("shield", "Brand Insulation"),
        ("lock", "No CRM access"),
        ("building", "Separate neutral brand"),
        ("server", "Separate outreach domains"),
        ("eye", "Qualified SQLs"),
        ("users", "Handoff to Your AEs"),
    ]
    row = "".join(f'<span>{icon(i, 16)}{t}</span>' for i, t in items)
    hidden = row.replace("<span>", '<span aria-hidden="true">')
    return f'''<div class="marquee" aria-label="How the insulated SQL engine works"><p class="marquee-label">Built for growth-stage &amp; enterprise B2B sales teams</p>
<div class="marquee-track">{row}{hidden}</div></div>'''



def build_home():
    hero = f'''<section class="hero" aria-labelledby="hero-h">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">For growth-stage and enterprise B2B teams that already have a sales team.</span>
      {hero_h1()}
      <p class="lead hero-sub">{C.HERO_SUB}</p>
      <div class="cta-row">{cta("hero")}{cta_secondary("hero-secondary", cls="btn btn-text", on_home=True)}</div>
      {micro_trust()}
    </div>
    {hero_os()}
  </div>
  <div class="wrap">{marquee()}</div>
</section>'''
    faq = C.faq_items(C.home_faq(CFG))
    body = f'''{hero}
{proof_bar()}
{problem_section()}
{home_how_section()}
{cta_block("after-process", "Add qualified pipeline without exposing your brand or adding SDRs.", f"Start with a {CFG.get('AUDIT_MINUTES') or 20}-minute audit of your ICP, SDR coverage, and AE capacity.", on_home=True)}
{home_get_section()}
{home_who_section()}
{results_section(home=True)}
{additional_capabilities_section()}
{faq_section(faq)}
{booking_section("home-form")}'''
    write("/", "Enterprise AE Pipeline Without Brand Risk | Tagthose GTM",
          "Additional LinkedIn and email outbound pipeline under a separate neutral brand—qualified SQLs passed directly to your AEs with zero CRM access.",
          body, ld=[faq_ld(faq)], og="home", has_form=True)


def page_hero(trail, eyebrow, h_lines, lead, ctas=True, hid="page-h", sec_href=None):
    c = f'<div class="cta-row">{cta("page-hero")}{cta_secondary("page-hero-secondary", href=sec_href)}</div>' if ctas else ""
    return f'''<section class="page-hero">
  <div class="wrap">
    {crumbs_html(trail)}
    <span class="eyebrow">{eyebrow}</span>
    <h1 class="h1" id="{hid}">{lines(*h_lines)}</h1>
    <p class="lead">{lead}</p>
    {c}
  </div>
</section>'''


def build_services_index():
    trail = [("Home", "/"), ("Outbound", "/services")]
    redirect = "<script>(function(){var m=" + json.dumps(C.LEGACY_ANCHORS) + ',h=location.hash.slice(1);if(m[h])location.replace("/services/"+m[h]);})();</script>'
    body = redirect + page_hero(trail, "Outbound", ["LinkedIn and email outbound.", "Zero brand exposure."],
                                "Our primary offer delivers vetted SQLs to your AEs via LinkedIn and email under a separate, neutral brand—with supporting capabilities available once we understand your setup.") + f'''
{core_offer_section()}
{services_grid(extras_only=True)}
{process_section()}
{booking_section("services-form")}'''
    write("/services", "LinkedIn & Email Outbound Services | Tagthose GTM",
          "Standalone LinkedIn and email outbound under a separate neutral brand, delivering Sales Qualified Leads straight to your AEs.",
          body, active="/services", ld=[crumbs_ld(trail)], og="services", has_form=True)


def build_service(s):
    trail = [("Home", "/"), ("Outbound", "/services"), (s["short"], "/services/" + s["slug"])]
    rel = "".join(
        f'<li class="svc-card reveal"><span class="ico">{icon(C.SERVICE_BY_SLUG[r]["icon"], 20)}</span><h3 class="h4"><a href="/services/{r}">{C.SERVICE_BY_SLUG[r]["short"]}</a></h3><p>{C.SERVICE_BY_SLUG[r]["outcome"]}</p><span class="link-arrow" aria-hidden="true">View details{ARR}</span></li>'
        for r in s["related"])
    steps = "".join(f'<li><b>{t}</b><span>{d}</span></li>' for _, t, d, _o in C.PROCESS)
    faq = s["faq"]
    body = page_hero(trail, s["short"], [s["name"]], s["outcome"]) + f'''
<section class="section" aria-labelledby="sp-h">
  <div class="wrap svc-detail">
    <div class="reveal">
      <h2 class="h3" id="sp-h">The bottleneck</h2>
      <p class="lead">{s["problem"]}</p>
      <h2 class="h3">How we run it</h2>
      {ticks(s["build"])}
    </div>
    <div class="card sd-viz reveal" aria-hidden="true">{sol_viz(s["viz"])}</div>
  </div>
</section>
<section class="section alt" aria-labelledby="dl-h">
  <div class="wrap two-col">
    <div class="reveal"><h2 class="h3" id="dl-h">What you receive</h2>{ticks(s["deliverables"])}</div>
    <div class="reveal"><h2 class="h3">Process</h2><ol class="mini-steps">{steps}</ol><p><a class="link-arrow" href="/systems#how-it-works">How the insulated engine works{ARR}</a></p></div>
  </div>
</section>
{faq_section(faq, heading=(f"{s['short']}:", "your questions."))}
<section class="section tight" aria-labelledby="rel-h"><div class="wrap">
  <h2 class="h3 center" id="rel-h">Related capabilities</h2>
  <ul class="svc-grid two">{rel}</ul>
</div></section>
{booking_section("svc-form", lead=f"Start with a 20-min audit. We'll review how {s['short']} fits alongside our core LinkedIn and email SQL pipeline.")}'''
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["keyword"],
                  "description": s["desc"], "url": url("/services/" + s["slug"]),
                  "provider": {"@id": url("/#organization")}, "areaServed": "Worldwide"}
    write("/services/" + s["slug"], s["title"], s["desc"], body, active="/services/" + s["slug"],
          ld=[service_ld, faq_ld(faq), crumbs_ld(trail)], og=s["slug"], has_form=True)


def systems_layers():
    rows = "".join(
        f'''<button class="layer" type="button" role="tab" id="{lid}" aria-selected="false" aria-controls="arch-panel" data-detail='{e(json.dumps(det), quote=True)}'>
<span class="ln-name"><small>{sub}</small>{name.upper()}</span><span class="chips">{"".join(f"<span>{c}</span>" for c in chips)}</span></button>'''
        for lid, name, sub, chips, det in C.LAYERS)
    first = C.LAYERS[0][4]
    return f'''<section class="section" id="stack" aria-labelledby="sys-h">
  <div class="wrap">
    {sec_head("Operating architecture", "sys-h", ["Four layers,", "zero internal footprint."], "Select a layer to see how external sourcing, brand insulation, channel execution, and AE SQL handoff fit together.")}
    <div class="arch">
      <div class="stack" role="tablist" aria-label="System layers" aria-orientation="vertical">{rows}</div>
      <div class="card arch-panel" id="arch-panel" role="tabpanel" aria-live="polite">
        <span class="eyebrow k">{first["k"]}</span>
        <h3 class="h3">{first["t"]}</h3>
        <p class="d muted">{first["d"]}</p>
        {ticks(first["p"])}
        <p class="arch-note">Everything operates outside your CRM and primary domain unless you explicitly scope optional downstream handoff workflows later.</p>
      </div>
    </div>
  </div>
</section>'''


def build_systems():
    trail = [("Home", "/"), ("How it works", "/systems")]
    faq = C.faq_items(C.home_faq(CFG))[:5]
    body = page_hero(trail, "How it works", ["Insulated outbound,", "straight to your AEs."],
                     "From external ICP mapping and neutral brand setup to LinkedIn and email execution, human SQL vetting, and direct handoff to your Account Executives.",
                     sec_href="#brand-insulation") + f'''
{what_you_get()}
{process_section()}
{systems_layers()}
{trust_section(full=True)}
{faq_section(faq)}
{booking_section("systems-form")}'''
    write("/systems", "How Our Insulated Outbound Works | Tagthose GTM",
          "External ICP mapping, separate neutral brand and domains, LinkedIn and email outbound, human SQL qualification, and direct handoff to your AEs.",
          body, active="/systems", ld=[faq_ld(faq), crumbs_ld(trail)], og="systems", has_form=True)


def build_about():
    trail = [("Home", "/"), ("About", "/about")]
    principles = [
        ("shield", "Brand-insulated by design", "We operate through a separate entity and isolated outbound domains so your company name and primary domain stay protected."),
        ("lock", "Zero internal data access", "We never request CRM credentials or internal prospect lists—removing months of IT and security onboarding."),
        ("eye", "SQLs vetted by people", "Every positive response is reviewed against your criteria before reaching an Account Executive."),
        ("users", "Built to feed your AEs", "We complement your 5–10 person SDR team and hand qualified leads straight to your AEs to call, book, and close."),
    ]
    pcards = "".join(f'<div class="card reveal"><span class="ico">{icon(ic, 20)}</span><h3 class="h4">{t}</h3><p>{d}</p></div>' for ic, t, d in principles)
    f = FOUNDER
    photo = (f'<img class="f-photo" src="{e(f["photo"])}" alt="{e(f.get("photo_alt") or f["name"])}" width="120" height="120">' if f.get("photo")
             else f'<div class="mono-av" aria-hidden="true">{e(f.get("name", "T")[:1])}</div>')
    why = f'<p class="why">{e(f["why"])}</p>' if f.get("why") else ""
    li = f'<p><a class="link-arrow" href="{e(f["linkedin"])}" target="_blank" rel="noopener">{icon("linkedin", 16)} Connect on LinkedIn{ARR}</a></p>' if f.get("linkedin") else ""
    body = page_hero(trail, "About Tagthose GTM", ["Incremental SQL pipeline", "without brand risk."],
                     C.POSITIONING) + f'''
<section class="section" id="company" aria-labelledby="co-h">
  <div class="wrap about-grid">
    <div class="card founder reveal">
      {photo}
      <h2 class="h3" id="founder-h">{e(f.get("name", ""))}</h2>
      <p class="role">{e(f.get("role", ""))}</p>
      {why}{li}
    </div>
    <div class="reveal">
      <h2 class="h2" id="co-h">{lines("What we do,", "in plain terms.")}</h2>
      <p class="lead">Growth-stage and enterprise sales orgs with 5–10 SDRs often want more AE pipeline without hiring more SDRs or exposing their corporate brand and primary domain to cold outbound.</p>
      <p class="lead">Tagthose GTM runs standalone LinkedIn and email outbound under a separate, neutral brand—with zero CRM or internal data access—and hands vetted Sales Qualified Leads directly to your Account Executives to call, book, and close.</p>
      <div class="cta-row">{cta("about")}{cta_secondary("about-secondary")}</div>
    </div>
  </div>
</section>
<section class="section alt" aria-labelledby="pr-h">
  <div class="wrap">
    {sec_head("Operating principles", "pr-h", ["Four principles behind", "every insulated lane."])}
    <div class="principles">{pcards}</div>
  </div>
</section>
{audience_section()}
{booking_section("about-form")}'''
    write("/about", "About Tagthose GTM | Brand-Insulated B2B Outbound",
          "Tagthose GTM runs LinkedIn and email outbound under a separate neutral brand—delivering SQLs to enterprise AEs with zero CRM access.",
          body, active="/about", ld=[crumbs_ld(trail)], og="about", has_form=True)


def reading_time(h):
    words = len(re.sub(r"<[^>]+>", " ", h).split())
    return max(1, round(words / 220))


def build_insights():
    trail = [("Home", "/"), ("Insights", "/insights")]
    if ARTICLES:
        cards = "".join(
            f'''<article class="card ins reveal"><p class="cat">{e(a.get("category", ""))}<span>{reading_time(a["body_html"])} min read</span></p>
<h2 class="h3"><a href="/insights/{a["slug"]}">{e(a["title"])}</a></h2><p>{e(a["description"])}</p><p class="dim">{e(a["date"])} · {e(a.get("author", ""))}</p></article>'''
            for a in sorted(ARTICLES, key=lambda a: a["date"], reverse=True))
        listing = f'<section class="section" aria-label="Articles"><div class="wrap"><div class="ins-grid">{cards}</div></div></section>'
    else:
        listing = ""
    body = page_hero(trail, "Insights", ["Notes on brand-insulated", "outbound pipeline."],
                     "Practical writing on LinkedIn and email outbound, brand insulation, and AE SQL handoff.", ctas=not ARTICLES) + listing
    write("/insights", "Outbound & Brand Insulation Insights | Tagthose GTM",
          "Practical writing from Tagthose GTM on brand-insulated outbound, LinkedIn and email SQL generation, and AE handoff.",
          body, active="/insights", ld=[crumbs_ld(trail)], noindex=not SHOW_INSIGHTS, og="home", has_form=False)
    for a in ARTICLES:
        build_article(a)


def build_article(a):
    """Article template: author, date, reading time, Article JSON-LD, inline CTA."""
    trail = [("Home", "/"), ("Insights", "/insights"), (a["title"], "/insights/" + a["slug"])]
    mins = reading_time(a["body_html"])
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"],
              "datePublished": a["date"], "dateModified": a.get("updated", a["date"]),
              "author": {"@type": "Person", "name": a.get("author", BRAND)}, "publisher": {"@id": url("/#organization")},
              "mainEntityOfPage": url("/insights/" + a["slug"]), "image": url("/og/home.png")}
    body = f'''<article class="article">
  <header class="page-hero"><div class="wrap">{crumbs_html(trail)}<span class="eyebrow">{e(a.get("category", "Insights"))}</span>
  <h1 class="h1">{e(a["title"])}</h1><p class="article-meta">By {e(a.get("author", BRAND))} · <time datetime="{e(a["date"])}">{e(a["date"])}</time> · {mins} min read</p></div></header>
  <div class="wrap prose">{a["body_html"]}
    <aside class="cta-inline-card article-cta"><div><p class="cta-inline-t">Want incremental SQLs for your AEs?</p><p class="cta-inline-d">Book a {CFG.get("AUDIT_MINUTES") or 20}-minute audit. Pricing after a 20-min audit.</p></div>{cta("article-inline")}</aside>
  </div>
</article>'''
    write("/insights/" + a["slug"], a["title"][:60], a["description"][:155], body, active="/insights",
          ld=[art_ld, crumbs_ld(trail)], noindex=not SHOW_INSIGHTS, og="home", has_form=False)


def build_contact():
    trail = [("Home", "/"), ("Contact", "/contact")]
    email = ""
    if CFG.get("CONTACT_EMAIL"):
        email = f'<p class="contact-mail">Prefer email? <a href="mailto:{e(CFG["CONTACT_EMAIL"])}">{e(CFG["CONTACT_EMAIL"])}</a></p>'
    body = page_hero(trail, "Contact", ["Book a 20-min pipeline audit."],
                     "Two quick steps, then pick a time. We review your ICP, SDR coverage, and AE capacity—pricing after a 20-min audit.", ctas=False) + f'''
<section class="section book-section" id="book" aria-labelledby="ct-h">
  <div class="wrap">
    <h2 class="sr-only" id="ct-h">Audit request form</h2>
    <div class="qual-card light">
      {audit_panel()}
      <div class="qual-form-wrap">{lead_form("contact-form")}{email}</div>
    </div>
  </div>
</section>'''
    write("/contact", "Book a 20-Min Pipeline Audit | Tagthose GTM",
          "Book a 20-minute pipeline audit. See how separate-brand LinkedIn and email outbound delivers SQLs to your AEs with zero CRM access.",
          body, active="/contact", ld=[crumbs_ld(trail)], og="contact", has_form=True)


LEGAL = {
    "privacy": ("Privacy Policy", [
        ("Who we are", "This policy explains how Tagthose GTM collects and uses personal information through this website. To make a request about your data, use the contact form on this site and mention “privacy request”."),
        ("Information we collect", "When you request an audit we collect what you enter: work email, company website, name, role, company size, SDR team size, primary focus and any notes. We also record how you reached the site (UTM parameters, ad click IDs such as gclid or fbclid, the landing page and referrer) so we can understand which channels work."),
        ("Analytics and advertising", "If you accept cookies, we use Google Tag Manager, Google Analytics 4, Google Ads conversion tracking and the Meta Pixel to measure site use and ad performance. If you decline, Google tags run in a cookieless, consent-denied mode and the Meta Pixel does not set cookies or send identifiers. When you submit the form and have accepted cookies, we may send a hashed (SHA-256) copy of your email to Meta's Conversions API to measure ad performance."),
        ("How we use it", "To respond to your request, prepare for and arrange your audit, and measure which marketing brings relevant enquiries. We don't sell your information."),
        ("Your rights", "Depending on where you are, you may have rights to access, correct or delete your information, or to object to its use. Use the contact form to make a request."),
    ]),
    "terms": ("Terms of Service", [
        ("Use of this website", "This website provides information about Tagthose GTM's services. Content is general information and may change without notice."),
        ("No offer or guarantee", "Nothing on this site is a binding offer or a guarantee of results. Services are provided under separate written agreements."),
        ("Intellectual property", "The site's content, design and wordmark belong to Tagthose GTM unless stated otherwise."),
        ("Contact", "Questions about these terms can be sent through the contact form on this site."),
    ]),
    "cookies": ("Cookie Policy", [
        ("What we use", "We store your cookie choice in your browser. If you accept, we load Google Tag Manager, Google Analytics 4, Google Ads conversion tracking, the Meta Pixel and, where configured, the LinkedIn Insight Tag, which may set cookies to measure visits and ad performance."),
        ("Consent Mode", "We use Google Consent Mode v2. Until you accept, Google tags are told that ad and analytics storage is denied and do not set cookies; they may send cookieless pings used for aggregated, modelled measurement. The Meta Pixel stays in a revoked-consent state until you accept."),
        ("Session data", "We keep campaign parameters (UTM tags and ad click IDs) in session storage for the length of your visit so they can be attached to your form submission. Session storage is cleared when you close the tab."),
        ("Your choice", "Use Accept or Decline in the banner. To change your choice later, clear this site's storage in your browser and reload the page."),
    ]),
}


def build_legal():
    for slug, (title, secs) in LEGAL.items():
        trail = [("Home", "/"), (title, "/" + slug)]
        inner = "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in secs)
        # TODO(legal): have these pages reviewed by a qualified professional and add registered company details.
        body = f'''<section class="page-hero short"><div class="wrap">{crumbs_html(trail)}<h1 class="h1">{title}</h1></div></section>
<section class="section tight"><div class="wrap legal">{inner}</div></section>'''
        write("/" + slug, f"{title} | Tagthose GTM", f"{title} for the Tagthose GTM website.", body, active="/" + slug, og="home")


def build_404():
    body = f'''<section class="page-hero tall"><div class="wrap">
<span class="eyebrow">404</span><h1 class="h1">This page doesn't exist.</h1><p class="lead">It may have moved. These are the most useful places to go next.</p>
<div class="cta-row"><a class="btn btn-primary" href="/">Back to home{ARR}</a><a class="btn btn-ghost" href="/services">Outbound overview</a></div></div></section>'''
    write("/404", "Page not found | Tagthose GTM", "The page you were looking for could not be found.", body, noindex=True, og="home")


# ============================================================ landing pages (/lp/<slug>)
def build_lp(slug, lp):
    cfg_h = CFG["LP_HEADLINES"][slug]
    turn = CFG.get("TEARDOWN_TURNAROUND") or ""
    sub = lp["sub"].format(turn=turn) if turn else lp["sub"].replace(" within {turn}", "")
    data = e(json.dumps(cfg_h["variants"]), quote=True)
    h1 = (f'<h1 class="h1 lp-h1" id="lp-h" data-variants="{data}">{e(cfg_h["default"])}</h1>'
          '<script>(function(h){try{var v=JSON.parse(h.getAttribute("data-variants")),m=location.search.match(/[?&]h=([a-z0-9_-]+)/i);'
          'if(m&&Object.prototype.hasOwnProperty.call(v,m[1])){h.textContent=v[m[1]];window.dataLayer.push({event:"lp_headline",lp_headline:m[1]});}}catch(e){}})(document.getElementById("lp-h"));</script>')
    pains = "".join(f'<li>{icon("x", 16, 2.4)}<span>{p}</span></li>' for p in lp["pains"])
    inside = "".join(f'<li class="card reveal"><span class="ico">{icon(ic, 20)}</span><h3 class="h4">{t}</h3><p>{d}</p></li>' for ic, t, d in lp["inside"])
    all_faq = dict(C.faq_items(C.home_faq(CFG)))
    faq = [(q, all_faq[q]) for q in lp["faq"] if q in all_faq]
    fid = "lp-form"
    form_html = lead_form(fid, step1_only=lp["step1_only"], submit_label=lp["cta"])
    founder = results_section() if SHOW_RESULTS else ""
    svc_link = ""
    if lp.get("service"):
        s = C.SERVICE_BY_SLUG[lp["service"]]
        svc_link = f'<section class="section tight"><div class="wrap two-col"><div class="reveal"><h2 class="h3">How we run it</h2>{ticks(s["build"])}</div><div class="reveal"><h2 class="h3">What you receive</h2>{ticks(s["deliverables"])}</div></div></section>'
    body = f'''<section class="lp-hero" aria-labelledby="lp-h">
  <div class="wrap lp-grid">
    <div class="lp-copy">
      <span class="eyebrow">{lp["eyebrow"]}</span>
      {h1}
      <p class="lead">{sub}</p>
      <ul class="lp-pains" aria-label="Sound familiar?">{pains}</ul>
      {micro_trust()}
    </div>
    <div class="lp-form-card" id="book">
      <h2 class="h4">{lp["form_title"]}</h2>
      {form_html}
    </div>
  </div>
</section>
<section class="section" aria-labelledby="inside-h">
  <div class="wrap">
    {sec_head(lp["eyebrow"], "inside-h", [lp["inside_h"] + "."])}
    <ul class="lp-inside">{inside}</ul>
  </div>
</section>
{svc_link}
{founder}
{faq_section(faq, heading=("Quick answers.",)) if faq else ""}
<section class="section tight lp-final"><div class="wrap center-cta"><a class="btn btn-primary" href="#book" data-cta="lp-final" data-cta-label="{e(lp["cta"])}">{lp["cta"]}{ARR}</a></div></section>'''
    write("/lp/" + slug, lp["title"], lp["desc"], body, noindex=True, lp=lp["cta"], og="lp-" + slug, ld=[faq_ld(faq)] if faq else None, has_form=True)



# ============================================================ private account pages (/for/<slug>)
import accounts as A


def _money(n):
    return f"${n:,.0f}"


def account_roi(o):
    """Return (rows, summary) for the offer table. All arithmetic lives here."""
    fee = A.FEE_PER_MONTH * A.MONTHS
    sq = o["sqls"]
    held = round(sq * A.SHOW_RATE)
    rows = [("Fee", f"{_money(A.FEE_PER_MONTH)}/month × {A.MONTHS} months = {_money(fee)}"),
            (f"Minimum commitment", f"{sq} {o['unit']} in 90 days"),
            (f"Held meetings (~{int(A.SHOW_RATE*100)}% show rate)", f"~{held}")]
    summary = ""
    if o.get("acv"):
        exp = sq * A.SHOW_RATE * A.CLOSE_RATE
        lo, hi = int(exp), int(exp) + (0 if exp == int(exp) else 1)
        rows.append((f"Closed-won (~{int(A.CLOSE_RATE*100)}% of held meetings)", f"{lo}–{hi} new clients"))
        rows.append((o["acv_label"], _money(o["acv"])))
        v_lo, v_hi = lo * o["acv"], hi * o["acv"]
        rows.append((o["value_label"], f"{_money(v_lo)}–{_money(v_hi)}  ({v_lo/fee:.1f}x–{v_hi/fee:.1f}x the fee)"))
        if o.get("ltv_years"):
            y = o["ltv_years"]
            l_lo, l_hi = v_lo * y, v_hi * y
            rows.append((f"{y}-year client value", f"{_money(l_lo)}–{_money(l_hi)}  ({l_lo/fee:.1f}x–{l_hi/fee:.1f}x the fee)"))
    return rows, fee


def build_account(slug, a):
    o = a["offer"]
    rows, fee = account_roi(o)
    src = a["sources"]

    def cite(i):
        n, (label, href) = i + 1, src[i]
        return f'<a class="acct-cite" href="{e(href)}" target="_blank" rel="noopener" title="{e(label)}">[{n}]</a>'

    studied = "".join(f'<li class="reveal">{e(t)} {cite(i)}</li>' for t, i in a["studied"])
    today = "".join(f"<li>{e(t)}</li>" for t in a["today"])
    signals = "".join(f'<li class="card reveal"><h3 class="h4">{e(n)}</h3><p>{e(d)}</p></li>' for n, d in a["signals"])
    angles = "".join(f'<tr><th scope="row"><span class="acct-ch">{e(ch)}</span>{e(n)}</th><td>{e(d)}</td></tr>' for ch, n, d in a["angles"])
    handoff = "".join(f'<li class="reveal"><span class="acct-step">{i+1}</span><p>{e(t)}</p></li>' for i, t in enumerate(a["handoff"]))
    roi = "".join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in rows)
    method = f'<p class="acct-small">How we estimated it: {e(o["method"])}</p>' if o.get("method") else ""
    extra = f'<p class="acct-extra">{e(o["extra"])}</p>' if o.get("extra") else ""
    team = "".join(f'<li class="card reveal"><span class="acct-avatar" aria-hidden="true">{e(n[0])}</span><div><h3 class="h4">{e(n)}</h3><p class="acct-role">{e(r)}</p><p>{e(d)}</p></div></li>' for n, r, d in A.TEAM)
    cases = {c["id"]: c for c in PROOF.get("case_studies") or []}
    proof = ""
    for cid in a["proof_ids"]:
        c = cases.get(cid)
        if not c:
            continue
        res = "".join(f'<li><b>{e(r["value"])}</b><span>{e(r["label"])}</span></li>' for r in c["results"])
        proof += f'<article class="card cs-card reveal"><p class="case-ind">{e(c["industry"])}</p><h3 class="h3">{e(c["client"])}</h3><p class="cs-ch">{e(c["challenge"])}</p><ul class="cs-metrics">{res}</ul></article>'
    sources = "".join(f'<li><a href="{e(h)}" target="_blank" rel="noopener">{e(l)}</a></li>' for l, h in src)
    fid = "acct-form"
    proof_sec = (f'<section class="section alt" aria-labelledby="pf-h"><div class="wrap">' + sec_head("07 · Proof", "pf-h", ["Outbound we have run before."]) + f'<div class="acct-proof">{proof}</div></div></section>') if proof else ""
    summary = f'{_money(A.FEE_PER_MONTH)}/month · {A.MONTHS}-month sprint · minimum {o["sqls"]} {o["unit"]}'
    body = f'''<section class="acct-hero" aria-labelledby="acct-h">
  <div class="wrap">
    <span class="acct-for">{icon("file", 15)}{e(a["prepared_for"])}</span>
    <h1 class="h1 acct-h1" id="acct-h">{e(a["h1"])}</h1>
    <p class="lead">{e(a["lead"])}</p>
    <div class="cta-row"><a class="btn btn-primary" href="#book" data-cta="acct-hero" data-cta-label="Book a 20-min call">Book a 20-min call{ARR}</a><a class="btn btn-ghost" href="#plan">See the plan</a></div>
    <ul class="acct-chips"><li>{icon("lock", 15)}No CRM or data access</li><li>{icon("shield", 15)}Separate, neutral brand</li><li>{icon("users", 15)}{e(a.get("chip3", "SQLs straight to your AEs"))}</li><li>{icon("calendar", 15)}{e(summary)}</li></ul>
  </div>
</section>
<section class="section" aria-labelledby="st-h"><div class="wrap acct-two">
  <div>{sec_head("01 · What we studied", "st-h", [f"What we studied about {a['name']}."])}<ol class="acct-facts">{studied}</ol></div>
  <div class="card acct-today reveal"><span class="eyebrow">02 · What you're probably doing today</span><h2 class="h3">We may be wrong, so correct us on the call.</h2><ul class="ticks-plain">{today}</ul></div>
</div></section>
<section class="section alt" id="plan" aria-labelledby="plan-h"><div class="wrap">
  {sec_head("03 · Exactly what we'd run", "plan-h", ["The 90-day plan.", "LinkedIn + email, nothing else."])}
  <div class="acct-two"><div class="reveal"><h3 class="h3">Who we go after</h3>{ticks(a["icp"])}</div>
  <div class="reveal"><h3 class="h3">How it sits beside your team</h3>{ticks(a["alongside"])}</div></div>
  <h3 class="h3 acct-sub">Buying signals we track</h3><ul class="acct-grid">{signals}</ul>
  <h3 class="h3 acct-sub">Message angles</h3><div class="acct-table reveal"><table><tbody>{angles}</tbody></table></div>
  <p class="acct-small">{e(a["language_note"])}</p>
</div></section>
<section class="section" aria-labelledby="ho-h"><div class="wrap">
  {sec_head("04 · What your team gets", "ho-h", ["How each lead reaches you."])}
  <ol class="acct-steps">{handoff}</ol>
</div></section>
<section class="section alt" aria-labelledby="of-h"><div class="wrap acct-two">
  <div>{sec_head("05 · The offer", "of-h", ["3 months.", "Priced against what it returns."])}<p class="lead">Conservative math, using a {int(A.CLOSE_RATE*100)}% close rate on held meetings. Plug in your real numbers on the call and we will redo it with you.</p></div>
  <div class="card acct-roi reveal"><table><tbody>{roi}</tbody></table>{extra}{method}</div>
</div></section>
<section class="section" aria-labelledby="tm-h"><div class="wrap">
  {sec_head("06 · Who runs it", "tm-h", ["Two people, accountable to you."])}
  <ul class="acct-team">{team}</ul>
</div></section>
{proof_sec}
<section class="section tight" aria-labelledby="src-h"><div class="wrap"><h2 class="h4" id="src-h">Sources we read</h2><ol class="acct-sources">{sources}</ol></div></section>
<section class="section alt" id="book" aria-labelledby="bk-h"><div class="wrap acct-two">
  <div>{sec_head("Next step", "bk-h", ["15–20 minutes.", a.get("next_h", "We walk your sales lead through it.")])}<p class="lead">Tell us who should be on the call. We will bring this plan and redo the math with your real numbers.</p></div>
  <div class="lp-form-card">{lead_form(fid, step1_only=True, submit_label="Book a 20-min call")}</div>
</div></section>'''
    write("/for/" + slug, a["title"], a["desc"], body, noindex=True, lp="Book a 20-min call", og="home", has_form=True)


# ============================================================ meta files
def build_meta():
    urls = "".join(f"  <url><loc>{url(p)}</loc></url>\n" for p, idx, _ in PAGES if idx)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /lp/\nDisallow: /for/\n\nSitemap: {url('/sitemap.xml')}\n")
    with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(MARK.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))
    redirects = [
        {"source": "/solutions", "destination": "/services", "statusCode": 301},
        {"source": "/solutions.html", "destination": "/services", "statusCode": 301},
    ]
    vercel = {"$schema": "https://openapi.vercel.sh/vercel.json", "cleanUrls": True, "trailingSlash": False,
              "redirects": redirects,
              "headers": [{"source": "/assets/fonts/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
                          {"source": "/lp/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex"}]},
                          {"source": "/for/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex"}]}]}
    with open(os.path.join(OUT, "vercel.json"), "w", encoding="utf-8") as f:
        json.dump(vercel, f, indent=2)
        f.write("\n")
    keys = ["MIN_COMPANY_SIZE", "BOOKING_URL", "FORM_ENDPOINT", "CAPI_ENDPOINT", "CONTACT_EMAIL", "GTM_ID", "GA4_ID",
            "GOOGLE_ADS_ID", "GOOGLE_ADS_LEAD_LABEL", "GOOGLE_ADS_BOOKING_LABEL", "META_PIXEL_ID", "LINKEDIN_PARTNER_ID",
            "LOW_FIT_RESOURCE_URL", "LOW_FIT_RESOURCE_LABEL", "RESPONSE_TIME", "AUDIT_MINUTES"]
    rt = {k: CFG.get(k) for k in keys}
    with open(os.path.join(OUT, "assets/js/config.js"), "w", encoding="utf-8") as f:
        f.write("/* GENERATED by build.py from site.config.json (+ env overrides). Do not edit by hand. */\n")
        f.write("window.TAGTHOSE_CONFIG = " + json.dumps(rt, indent=2, ensure_ascii=False) + ";\n")


# ============================================================ checks
BANNED = [
    "example" + ".com", "Draft placeholder", "to be added once approved", "Coming soon", "In preparation",
    "TODO", "Lorem", "Talk to Us", "shadow profile", "cannot be sued", "immunity from legal",
    "legal protection", "legal safety", "absolute anonymity", "emails per day", "daily outreach limit",
    "mailbox", "sending volume", "outbound email volume", "Founder-led sales", "50+ employees",
    "meeting in crm", "crm handoff", "book qualified meetings",
]


def check():
    problems = []
    for path, idx, rel in PAGES:
        s = open(os.path.join(OUT, rel), encoding="utf-8").read()
        visible = re.sub(r"<script.*?</script>", "", s, flags=re.S)
        low_vis = visible.lower()
        for b in BANNED:
            if b.lower() in low_vis:
                problems.append(f"{rel}: contains forbidden term '{b}'")
        n = len(re.findall(r"<h1[\s>]", s))
        if n != 1:
            problems.append(f"{rel}: {n} h1 elements")
        types = [json.loads(x).get("@type") for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, flags=re.S)]
        if len(types) != len(set(types)):
            problems.append(f"{rel}: duplicate JSON-LD types {types}")
        ids = re.findall(r'\sid="([^"]+)"', s)
        dup = {i for i in ids if ids.count(i) > 1}
        if dup:
            problems.append(f"{rel}: duplicate ids {sorted(dup)}")
    for p in problems:
        print("CHECK:", p, file=sys.stderr)
    return not problems


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for old in ["solutions.html"]:
        fp = os.path.join(OUT, old)
        if os.path.exists(fp):
            os.remove(fp)
    build_home()
    build_services_index()
    for s in C.SERVICES:
        build_service(s)
    build_systems()
    build_about()
    build_insights()
    build_contact()
    build_legal()
    build_404()
    for slug, lp in C.LPS.items():
        build_lp(slug, lp)
    for slug, a in A.ACCOUNTS.items():
        build_account(slug, a)
    build_meta()
    os.makedirs(os.path.join(ROOT, "tools"), exist_ok=True)
    with open(os.path.join(ROOT, "tools/og-manifest.json"), "w", encoding="utf-8") as f:
        json.dump(OG, f, indent=2, ensure_ascii=False)
    ok = check()
    print(f"built {len(PAGES)} pages into {OUT}" + ("" if ok else "  (with check warnings)"))
    sys.exit(0 if ok else 1)
