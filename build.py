#!/usr/bin/env python3
"""Static site generator for the Tagthose GTM website.

    python3 build.py      -> writes every page, sitemap.xml, robots.txt, vercel.json and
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


def cta_secondary(loc, cls="btn btn-ghost", on_home=False):
    vid = CFG.get("HOW_IT_WORKS_VIDEO_URL")
    if vid:
        return (f'<a class="{cls}" href="{e(vid)}" target="_blank" rel="noopener" data-cta="{loc}" '
                f'data-cta-label="{C.SECONDARY_CTA}">{icon("play", 17, 2)}{C.SECONDARY_CTA}</a>')
    href = "#how-it-works" if on_home else "/systems#how-it-works"
    return f'<a class="{cls}" href="{href}" data-cta="{loc}" data-cta-label="{C.SECONDARY_CTA}">{C.SECONDARY_CTA}{ARR_DOWN if on_home else ARR}</a>'


def cta_block(loc, title, text, on_home=False):
    return f'''<aside class="cta-inline" aria-label="Book a pipeline audit">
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
        items.append(("/#results", "Results"))
    items.append(("/about", "About"))
    if SHOW_INSIGHTS:
        items.append(("/insights", "Insights"))
    return items


def header(active):
    cur = lambda h: ' aria-current="page"' if h == active else ""
    svc = "".join(f'<li><a href="/services/{s["slug"]}"{cur("/services/" + s["slug"])}>{icon(s["icon"], 16)}<span><b>{s["short"]}</b><small>{s["outcome"]}</small></span></a></li>' for s in C.SERVICES)
    rest = "".join(f'<li><a href="{h}"{cur(h)}>{t}</a></li>' for h, t in nav_items())
    mob_svc = "".join(f'<li><a href="/services/{s["slug"]}">{s["short"]}</a></li>' for s in C.SERVICES)
    mob = "".join(f'<li><a href="{h}"{cur(h)}>{t}{icon("arrow", 18)}</a></li>' for h, t in nav_items())
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="nav">
    {wordmark()}
    <nav aria-label="Primary"><ul class="nav-links">
      <li class="has-dd"><button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-services"{' data-current="true"' if active.startswith("/services") else ""}>Services{icon("chev", 14, 2.2)}</button>
        <div class="dd" id="dd-services"><ul>{svc}</ul><a class="dd-all" href="/services">All services{ARR}</a></div></li>
      {rest}
    </ul></nav>
    <div class="nav-cta">
      {cta("nav", cls="btn btn-primary btn-sm", arrow=False)}
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-panel" aria-label="Open menu"><span></span></button>
    </div>
  </div>
  <div class="mobile-panel" id="mobile-panel">
    <p class="mp-label">Services</p><ul class="mp-svc">{mob_svc}</ul>
    <ul>{mob}<li><a href="/contact"{cur("/contact")}>Contact{icon("arrow", 18)}</a></li></ul>
    {cta("mobile-menu")}
  </div>
</header>'''


def lp_header(label):
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header lp-header"><div class="nav">{wordmark(link=False)}<div class="nav-cta"><a class="btn btn-primary btn-sm" href="#book" data-cta="lp-nav" data-cta-label="{e(label)}">{label}</a></div></div></header>'''


def footer():
    company = [("/systems", "How it works"), ("/about", "About")]
    if SHOW_RESULTS:
        company.insert(1, ("/#results", "Results"))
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
      <div><h2 class="foot-h">Services</h2><ul>{li([("/services/" + s["slug"], s["short"]) for s in C.SERVICES])}</ul></div>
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

PAGES = []  # (path, indexable) for sitemap + checks
OG = {}     # og slug -> (eyebrow, headline) for tools/make_og.js


def write(path, title, desc, body, *, active="", ld=None, noindex=False, lp=None, og=None, has_form=False):
    """path = clean root-relative URL ('/', '/about', '/services/x'). Writes the matching .html file."""
    assert len(title) <= 60, f"title too long ({len(title)}): {title}"
    assert len(desc) <= 155, f"description too long ({len(desc)}): {desc}"
    Ctx.has_form = has_form
    Ctx.cta_label = lp or C.PRIMARY_CTA
    if has_form:  # sections are rendered before write(); point their CTAs at the on-page form
        body = body.replace('href="/contact#book"', 'href="#book"')
    canonical = url(path)
    og_img = url(f"/og/{og or 'home'}.png")
    lds = [org_ld()] + (ld or [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    head_extra = ""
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
{head_extra}{ld_html}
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


def footer_lp():
    return f'''<footer class="site-footer lp-footer"><div class="wrap"><div class="foot-bottom">
<span>&copy; <span data-year>2026</span> {BRAND}</span><nav aria-label="Legal"><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/cookies">Cookies</a></nav></div></div></footer>'''


# ============================================================ shared sections
def sec_head(eyebrow, hid, h_lines, lead=""):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''<div class="sec-head reveal"><span class="eyebrow">{eyebrow}</span><h2 class="h2" id="{hid}">{lines(*h_lines)}</h2>{lead_html}</div>'''


def micro_trust():
    logos = PROOF.get("logos") or []
    metrics = PROOF.get("metrics") or []
    if logos:
        imgs = "".join(f'<img src="{e(l["src"])}" alt="{e(l["name"])}" width="{l.get("width", 120)}" height="{l.get("height", 32)}" loading="lazy">' for l in logos[:6])
        return f'<div class="micro-trust logos" aria-label="Teams we work with">{imgs}</div>'
    if metrics:
        ms = "".join(f'<li><b>{e(m["value"])}</b><span>{e(m["label"])}</span></li>' for m in metrics[:3])
        return f'<ul class="micro-trust metrics">{ms}</ul>'
    items = "".join(f'<li>{icon(ic, 16, 2)}<span><b>{t}:</b> {d}</span></li>' for ic, t, d in C.PROMISES)
    return f'<ul class="micro-trust promises" aria-label="Operating promises">{items}</ul>'


def proof_bar():
    """Section 2. Renders nothing unless proof.json has logos/metrics/testimonials."""
    logos, metrics, tms = PROOF.get("logos") or [], PROOF.get("metrics") or [], PROOF.get("testimonials") or []
    if not (logos or metrics or tms):
        return ""
    parts = ""
    if logos:
        parts += '<div class="pb-logos">' + "".join(f'<img src="{e(l["src"])}" alt="{e(l["name"])}" width="{l.get("width", 120)}" height="{l.get("height", 32)}" loading="lazy">' for l in logos) + "</div>"
    if metrics:
        parts += '<ul class="pb-metrics">' + "".join(f'<li><b>{e(m["value"])}</b><span>{e(m["label"])}</span></li>' for m in metrics[:4]) + "</ul>"
    if tms:
        t = tms[0]
        parts += f'<figure class="pb-quote"><blockquote>“{e(t["quote"])}”</blockquote><figcaption>{e(t["name"])}, {e(t["role"])}, {e(t["company"])}</figcaption></figure>'
    return f'<section class="proof-bar" aria-label="Proof"><div class="wrap">{parts}</div></section>'


def problem_section():
    cards = "".join(
        f'''<article class="card problem-card reveal"><div class="demo" aria-hidden="true">{problem_demo(k)}</div>
<div class="txt"><h3 class="h3">{t}</h3><p>{d}</p></div></article>''' for t, d, k in C.PROBLEMS)
    return f'''<section class="section" id="problem" aria-labelledby="problem-h">
  <div class="wrap">
    {sec_head("The problem", "problem-h", ["Four leaks that cost", "you meetings."], "Most B2B teams don't have a volume problem. They have a system problem.")}
    <div class="problem-grid">{cards}</div>
  </div>
</section>'''


def what_you_get():
    cols = "".join(
        f'<li class="tl-col reveal"><span class="tl-when">{e(t["when"])}</span><h3 class="h4">{e(t["title"])}</h3>{ticks([e(x) for x in t["items"]])}</li>'
        for t in CFG.get("TIMELINE", []))
    return f'''<section class="section alt" id="what-you-get" aria-labelledby="get-h">
  <div class="wrap">
    {sec_head("What you get", "get-h", ["What you get,", "week by week."], "Concrete deliverables at each stage, all built in your accounts.")}
    <ol class="timeline">{cols}</ol>
  </div>
</section>'''


def process_section(sid="how-it-works", detailed=False):
    steps = "".join(
        f'''<li class="pstep reveal"><span class="pn">0{i + 1}</span><span class="pico">{icon(ic, 20)}</span><h3 class="h4">{t}</h3><p>{d}</p><p class="out"><b>Output:</b> {o}</p></li>'''
        for i, (ic, t, d, o) in enumerate(C.PROCESS))
    return f'''<section class="section" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap">
    {sec_head("How it works", sid + "-h", ["Four steps from target list", "to meetings in your CRM."], "Each step produces something concrete that the next step depends on.")}
    <ol class="process4">{steps}</ol>
  </div>
</section>'''


def services_grid(heading=True):
    cards = "".join(
        f'''<li class="svc-card reveal"><span class="ico">{icon(s["icon"], 20)}</span><h3 class="h4"><a href="/services/{s["slug"]}">{s["short"]}</a></h3><p>{s["outcome"]}</p><span class="link-arrow" aria-hidden="true">View service{ARR}</span></li>'''
        for s in C.SERVICES)
    head = sec_head("Services", "svc-h", ["Six modules. Start with", "the one that leaks most."], "Run the full system, or fix one part of your outbound first.") if heading else ""
    return f'''<section class="section" id="services" aria-labelledby="svc-h">
  <div class="wrap">{head}<ul class="svc-grid">{cards}</ul></div>
</section>'''


def results_section():
    if not SHOW_RESULTS:
        return ""
    inner = ""
    metrics, tms, cases = PROOF.get("metrics") or [], PROOF.get("testimonials") or [], [c for c in PROOF.get("case_studies") or [] if c.get("approved")]
    if HAS_PROOF:
        if metrics:
            inner += '<ul class="pb-metrics big">' + "".join(f'<li><b>{e(m["value"])}</b><span>{e(m["label"])}</span></li>' for m in metrics[:4]) + "</ul>"
        for c in cases:
            res = "".join(f'<li><b>{e(r["value"])}</b><span>{e(r["label"])}</span></li>' for r in c.get("results", []))
            q = f'<blockquote>“{e(c["quote"])}”</blockquote>' if c.get("quote") else ""
            inner += f'''<article class="card case reveal"><p class="case-ind">{e(c.get("industry", ""))}</p><h3 class="h3">{e(c["client"])}</h3>
<p>{e(c["challenge"])}</p>{ticks([e(x) for x in c.get("built", [])])}<ul class="pb-metrics">{res}</ul>{q}</article>'''
        if tms:
            inner += '<div class="tm-grid">' + "".join(
                f'<figure class="card tm reveal"><blockquote>“{e(t["quote"])}”</blockquote><figcaption><b>{e(t["name"])}</b>{e(t["role"])}, {e(t["company"])}</figcaption></figure>' for t in tms) + "</div>"
        head = sec_head("Results", "results-h", ["Results from", "live systems."])
    else:
        head = sec_head("Results", "results-h", ["See a live system", "before you book."])
        photo = ""
        if FOUNDER.get("photo"):
            photo = f'<img class="f-photo" src="{e(FOUNDER["photo"])}" alt="{e(FOUNDER.get("photo_alt") or FOUNDER["name"])}" width="120" height="120" loading="lazy">'
        else:
            photo = f'<div class="f-photo mono" aria-hidden="true">{e(FOUNDER.get("name", "T")[:1])}</div>'
        note = f'<p>{e(FOUNDER["note"])}</p>' if FOUNDER.get("note") else ""
        li = f'<a class="link-arrow" href="{e(FOUNDER["linkedin"])}" target="_blank" rel="noopener">{icon("linkedin", 16)} LinkedIn{ARR}</a>' if FOUNDER.get("linkedin") else ""
        vid = ""
        if CFG.get("WALKTHROUGH_VIDEO_URL"):
            vid = f'<a class="btn btn-ghost" href="{e(CFG["WALKTHROUGH_VIDEO_URL"])}" target="_blank" rel="noopener" data-cta="results-video" data-cta-label="Watch walkthrough">{icon("play", 17, 2)}Watch a 3-min walkthrough of a live system</a>'
        inner = f'''<div class="card founder-proof reveal">{photo}<div><h3 class="h3">{e(FOUNDER.get("name", ""))}</h3><p class="role">{e(FOUNDER.get("role", ""))}</p>{note}<div class="cta-row">{vid}{li}</div></div></div>'''
    return f'''<section class="section alt" id="results" aria-labelledby="results-h">
  <div class="wrap">{head}{inner}</div>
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
    {sec_head("Compare", "cmp-h", ["What you get vs. hiring SDRs,", "an agency or DIY tools."])}
    <div class="cmp-table cmp4 reveal"><table>
      <caption class="sr-only">Tagthose compared with hiring two SDRs, a typical lead-gen agency and DIY tools</caption>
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
    {sec_head("Who it's for", "who-h", ["Who this is for,", "and who it isn't."], f"B2B companies with {MIN}+ employees, a proven offer and someone to take the meetings.")}
    <div class="aud-grid">{cards}</div>
    <div class="card notfit reveal"><h3 class="h4">Not a fit if…</h3><ul class="nf-list">{nf}</ul></div>
  </div>
</section>'''


def trust_section(full=False):
    items = C.TRUST_ALL if full else C.TRUST_HOME
    cards = "".join(f'<li class="t reveal">{icon(ic, 24, 1.6)}<h3>{t}</h3><p>{d}</p></li>' for ic, t, d in items)
    more = "" if full else f'<p class="center-link"><a class="link-arrow" href="/systems#trust">All trust &amp; deliverability practices{ARR}</a></p>'
    return f'''<section class="section alt" id="trust" aria-labelledby="trust-h">
  <div class="wrap">
    {sec_head("Trust & deliverability", "trust-h", ["Your domain and brand", "stay protected."], "Outbound touches your data, your domain and your reputation. These are the rules our systems run on.")}
    <ul class="trust-grid{" full" if full else ""}">{cards}</ul>
    {more}
    <p class="disclaimer">{icon("info", 16)}<span>{C.DISCLAIMER}</span></p>
  </div>
</section>'''


def engagement_section():
    mins = CFG.get("AUDIT_MINUTES") or 20
    cards = ""
    for m in CFG.get("ENGAGEMENTS", []):
        price = (f'<p class="price"><small>Starting from</small><b>{e(m["from"])}</b></p>' if (CFG.get("PRICING_PUBLIC") and m.get("from"))
                 else f'<p class="price"><b>Pricing after a {mins}-min audit</b></p>')
        cards += f'''<article class="card eng reveal{" featured" if m.get("featured") else ""}"><h3 class="h3">{e(m["name"])}</h3><p>{e(m["for"])}</p>{price}{ticks([e(x) for x in m["includes"]])}</article>'''
    return f'''<section class="section" id="engagement" aria-labelledby="eng-h">
  <div class="wrap">
    {sec_head("Ways to work with us", "eng-h", ["Three ways to", "work with us."], "Every engagement starts with an audit, so the scope and price are fixed before you commit.")}
    <div class="eng-grid">{cards}</div>
    <div class="center-cta">{cta("engagement")}</div>
  </div>
</section>'''


def faq_section(items, heading=("Straight answers", "before you book."), sid="faq"):
    qs = "".join(f'<details><summary><span>{q}</span><span class="pm" aria-hidden="true">{icon("plus", 14, 2.2)}</span></summary><div class="ans"><p>{a}</p></div></details>' for q, a in items)
    return f'''<section class="section" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap faq-wrap">
    {sec_head("FAQ", sid + "-h", list(heading))}
    <div class="faq reveal">{qs}</div>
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
    roles = "".join(f'<option>{e(r)}</option>' for r in C.ROLES)
    goals = "".join(f'<label class="opt"><input type="radio" name="goal" value="{v}"{" required" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate(C.GOALS))
    hidden = "".join(f'<input type="hidden" name="{n}">' for n in
                     ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "gbraid", "wbraid", "fbclid", "landing_page", "referrer", "event_id"])
    privacy = '<p class="privacy-line">We use your details only to prepare for and arrange your audit. See our <a href="/privacy">Privacy Policy</a>.</p>'
    label1 = (submit_label or "Get my free teardown") if step1_only else "Continue"
    step2 = "" if step1_only else f'''
  <fieldset class="step" data-step="2" hidden>
    <legend class="step-label">Step 2 of 2 · About you</legend>
    <div class="fgrid">
      {fld("name", "Full name", auto="name", ph="Jane Doe")}
      <div class="field"><label for="{fid}-role">Role <span class="req" aria-hidden="true">*</span></label>
        <select id="{fid}-role" name="role" required aria-describedby="{fid}-role-err"><option value="">Select your role</option>{roles}</select>
        <p class="err" id="{fid}-role-err">{icon("alert", 14)}<span class="m"></span></p></div>
      <div class="field full"><label for="{fid}-size">Company size <span class="req" aria-hidden="true">*</span></label>
        <select id="{fid}-size" name="size" required aria-describedby="{fid}-size-err"><option value="">Select company size</option>{sizes}</select>
        <p class="err" id="{fid}-size-err">{icon("alert", 14)}<span class="m"></span></p></div>
      <fieldset class="field full"><legend>Main goal <span class="req" aria-hidden="true">*</span></legend>
        <div class="opts" id="{fid}-goal-opts">{goals}</div>
        <p class="err" id="{fid}-goal-err">{icon("alert", 14)}<span class="m"></span></p></fieldset>
      <div class="field full"><label for="{fid}-context">Anything else? <span class="dim">(optional)</span></label>
        <textarea id="{fid}-context" name="context" rows="3" placeholder="Current tools, targets, timelines."></textarea></div>
    </div>
    <div class="form-actions"><button class="btn btn-ghost btn-back" type="button" data-back>Back</button><button class="btn btn-primary" type="submit">Book my audit{ARR}</button></div>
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
  <p class="form-warn" id="{fid}-email-warn" hidden>{icon("info", 14)}<span>That looks like a personal address. A work email helps us review the right domain, but you can continue.</span></p>{step2}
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


def booking_section(fid, title=("Book a pipeline audit.", "Leave with a fix list."), lead=None, dark=True):
    lead = lead or C.POSITIONING
    return f'''<section class="final-band" id="book" aria-labelledby="{fid}-h">
  <div class="wrap">
    <div class="final-head final">
      <span class="eyebrow eyebrow-light">Book a pipeline audit</span>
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


def marquee():
    items = [("target", "ICP targeting"), ("server", "Separate sending domains"), ("shield", "SPF, DKIM, DMARC"), ("mail", "Inbox warm-up"),
             ("split", "Reply classification"), ("share", "Email + LinkedIn"), ("database", "Verified contacts"), ("workflow", "CRM handoff"), ("chart", "Weekly reporting")]
    row = "".join(f'<span>{icon(i, 16)}{t}</span>' for i, t in items)
    hidden = row.replace("<span>", '<span aria-hidden="true">')
    return f'''<div class="marquee" aria-label="What the system covers"><p class="marquee-label">One system covering</p>
<div class="marquee-track">{row}{hidden}</div></div>'''


def build_home():
    weeks = CFG.get("LIVE_IN_WEEKS")
    live = f" Live in {weeks} weeks." if weeks else ""
    hero = f'''<section class="hero" aria-labelledby="hero-h">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">For B2B teams with a proven offer and a sales team to hand meetings to</span>
      {hero_h1()}
      <p class="lead hero-sub">We build your outbound engine end to end: ICP targeting, deliverability-safe sending, AI reply routing and CRM handoff.{live}</p>
      <div class="cta-row">{cta("hero")}{cta_secondary("hero-secondary", on_home=True)}</div>
      {micro_trust()}
    </div>
    {hero_os()}
  </div>
  <div class="wrap">{marquee()}</div>
</section>'''
    faq = C.faq_items(C.home_faq(CFG))
    after7 = cta_block("after-results" if SHOW_RESULTS else "after-services", "Want this running for your team?",
                       f"Start with a {CFG.get('AUDIT_MINUTES') or 20}-minute audit of your outbound, deliverability and reply flow.", on_home=True)
    body = f'''{hero}
{proof_bar()}
{problem_section()}
{what_you_get()}
{process_section()}
{cta_block("after-process", "See where your outbound is leaking.", "We review your domains, sequences and reply handling, and you leave with a prioritised fix list.", on_home=True)}
{services_grid()}
{results_section()}
{after7}
{comparison_section()}
{audience_section()}
{trust_section()}
{engagement_section()}
{faq_section(faq)}
{booking_section("home-form")}'''
    write("/", "Outbound GTM Systems for B2B Teams | Tagthose GTM",
          "We build and run the outbound system that books qualified meetings into your CRM: targeting, deliverability, AI reply routing and CRM handoff.",
          body, ld=[faq_ld(faq)], og="home", has_form=True)


def page_hero(trail, eyebrow, h_lines, lead, ctas=True, hid="page-h"):
    c = f'<div class="cta-row">{cta("page-hero")}{cta_secondary("page-hero-secondary")}</div>' if ctas else ""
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
    trail = [("Home", "/"), ("Services", "/services")]
    redirect = "<script>(function(){var m=" + json.dumps(C.LEGACY_ANCHORS) + ',h=location.hash.slice(1);if(m[h])location.replace("/services/"+m[h]);})();</script>'
    body = redirect + page_hero(trail, "Services", ["Six modules.", "One outbound system."],
                                "Each module fixes one part of outbound. Together they take you from target list to qualified meetings in your CRM.") + f'''
{services_grid(heading=False)}
{process_section()}
{booking_section("services-form")}'''
    write("/services", "Outbound Services: Targeting to CRM Handoff | Tagthose",
          "Six outbound modules: ICP targeting, cold email infrastructure, AI reply routing, omnichannel outreach, data enrichment and RevOps automation.",
          body, active="/services", ld=[crumbs_ld(trail)], og="services", has_form=True)


def build_service(s):
    trail = [("Home", "/"), ("Services", "/services"), (s["short"], "/services/" + s["slug"])]
    rel = "".join(
        f'<li class="svc-card reveal"><span class="ico">{icon(C.SERVICE_BY_SLUG[r]["icon"], 20)}</span><h3 class="h4"><a href="/services/{r}">{C.SERVICE_BY_SLUG[r]["short"]}</a></h3><p>{C.SERVICE_BY_SLUG[r]["outcome"]}</p><span class="link-arrow" aria-hidden="true">View service{ARR}</span></li>'
        for r in s["related"])
    steps = "".join(f'<li><b>{t}</b><span>{d}</span></li>' for _, t, d, _o in C.PROCESS)
    faq = s["faq"]
    body = page_hero(trail, s["short"], [s["name"]], s["outcome"]) + f'''
<section class="section" aria-labelledby="sp-h">
  <div class="wrap svc-detail">
    <div class="reveal">
      <h2 class="h3" id="sp-h">The problem</h2>
      <p class="lead">{s["problem"]}</p>
      <h2 class="h3">What we build</h2>
      {ticks(s["build"])}
    </div>
    <div class="card sd-viz reveal" aria-hidden="true">{sol_viz(s["viz"])}</div>
  </div>
</section>
<section class="section alt" aria-labelledby="dl-h">
  <div class="wrap two-col">
    <div class="reveal"><h2 class="h3" id="dl-h">Deliverables</h2>{ticks(s["deliverables"])}</div>
    <div class="reveal"><h2 class="h3">Process</h2><ol class="mini-steps">{steps}</ol><p><a class="link-arrow" href="/systems#how-it-works">How the full system works{ARR}</a></p></div>
  </div>
</section>
{faq_section(faq, heading=(f"{s['short']}:", "your questions."))}
<section class="section tight" aria-labelledby="rel-h"><div class="wrap">
  <h2 class="h3 center" id="rel-h">Related services</h2>
  <ul class="svc-grid two">{rel}</ul>
</div></section>
{booking_section("svc-form", lead=f"Start with an audit. We'll look at your {s['short'].lower()} set-up alongside the rest of your outbound.")}'''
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
    {sec_head("Technology stack", "sys-h", ["Four layers,", "each with a clear job."], "Select a layer to see what it does and what it hands to the next.")}
    <div class="arch">
      <div class="stack" role="tablist" aria-label="System layers" aria-orientation="vertical">{rows}</div>
      <div class="card arch-panel" id="arch-panel" role="tabpanel" aria-live="polite">
        <span class="eyebrow k">{first["k"]}</span>
        <h3 class="h3">{first["t"]}</h3>
        <p class="d muted">{first["d"]}</p>
        {ticks(first["p"])}
        <p class="arch-note">We build on tools that fit your environment and confirm every integration during scoping. We don't list platform partnerships we haven't verified.</p>
      </div>
    </div>
  </div>
</section>'''


def build_systems():
    trail = [("Home", "/"), ("How it works", "/systems")]
    faq = C.faq_items(C.home_faq(CFG))[:5]
    body = page_hero(trail, "How it works", ["How the system", "books meetings."],
                     "From ICP and account list to authenticated sending, reply routing and CRM handoff: what happens, in what order, and what you get at each step.") + f'''
{what_you_get()}
{process_section()}
{systems_layers()}
{trust_section(full=True)}
{faq_section(faq)}
{booking_section("systems-form")}'''
    write("/systems", "How Our Outbound System Works | Tagthose GTM",
          "ICP targeting, separate sending domains with SPF/DKIM/DMARC, reply classification and CRM handoff: the process, the stack and our trust practices.",
          body, active="/systems", ld=[faq_ld(faq), crumbs_ld(trail)], og="systems", has_form=True)


def build_about():
    trail = [("Home", "/"), ("About", "/about")]
    principles = [("layers", "Systems over campaigns", "We build infrastructure that keeps working and improving, not one-off pushes."),
                  ("target", "Precision over volume", "Better targeting and data beat more sends, for results and for your domain."),
                  ("users", "People own the conversation", "AI helps classify and research. Your reps handle the relationship."),
                  ("shield", "Accountable by design", "Real sender identity, opt-out handling and human review from day one.")]
    pcards = "".join(f'<div class="card reveal"><span class="ico">{icon(ic, 20)}</span><h3 class="h4">{t}</h3><p>{d}</p></div>' for ic, t, d in principles)
    f = FOUNDER
    photo = (f'<img class="f-photo" src="{e(f["photo"])}" alt="{e(f.get("photo_alt") or f["name"])}" width="120" height="120">' if f.get("photo")
             else f'<div class="mono-av" aria-hidden="true">{e(f.get("name", "T")[:1])}</div>')
    why = f'<p class="why">{e(f["why"])}</p>' if f.get("why") else ""
    li = f'<p><a class="link-arrow" href="{e(f["linkedin"])}" target="_blank" rel="noopener">{icon("linkedin", 16)} Connect on LinkedIn{ARR}</a></p>' if f.get("linkedin") else ""
    body = page_hero(trail, "About Tagthose GTM", ["We build the system", "behind your pipeline."],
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
      <p class="lead">We set up and run the parts of outbound that usually break: ICP targeting, verified data, separate sending domains with SPF/DKIM/DMARC and warm-up, reply classification, and the handoff into your CRM.</p>
      <p class="lead">Everything is built in your accounts, so the domains, data and workflows stay yours.</p>
      <div class="cta-row">{cta("about")}{cta_secondary("about-secondary")}</div>
    </div>
  </div>
</section>
<section class="section alt" aria-labelledby="pr-h">
  <div class="wrap">
    {sec_head("How we work", "pr-h", ["Four principles behind", "every system we build."])}
    <div class="principles">{pcards}</div>
  </div>
</section>
{audience_section()}
{booking_section("about-form")}'''
    write("/about", "About Tagthose GTM | Outbound Systems for B2B",
          "Tagthose GTM builds and runs outbound systems for B2B teams: targeting, deliverability, reply routing and CRM handoff, all in your accounts.",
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
    body = page_hero(trail, "Insights", ["Notes on building", "outbound systems."],
                     "Practical writing on deliverability, reply handling, targeting and RevOps.", ctas=not ARTICLES) + listing
    write("/insights", "Outbound & Deliverability Insights | Tagthose GTM",
          "Practical writing from Tagthose GTM on cold email deliverability, reply routing, ICP targeting and RevOps.",
          body, active="/insights", ld=[crumbs_ld(trail)], noindex=not SHOW_INSIGHTS, og="home")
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
    <aside class="cta-inline-card article-cta"><div><p class="cta-inline-t">Want this applied to your outbound?</p><p class="cta-inline-d">Book a {CFG.get("AUDIT_MINUTES") or 20}-minute audit and leave with a prioritised fix list.</p></div>{cta("article-inline")}</aside>
  </div>
</article>'''
    write("/insights/" + a["slug"], a["title"][:60], a["description"][:155], body, active="/insights",
          ld=[art_ld, crumbs_ld(trail)], noindex=not SHOW_INSIGHTS, og="home")


def build_contact():
    trail = [("Home", "/"), ("Contact", "/contact")]
    email = ""
    if CFG.get("CONTACT_EMAIL"):
        email = f'<p class="contact-mail">Prefer email? <a href="mailto:{e(CFG["CONTACT_EMAIL"])}">{e(CFG["CONTACT_EMAIL"])}</a></p>'
    body = page_hero(trail, "Contact", ["Book a pipeline audit."],
                     "Two quick steps, then pick a time. You leave the call with a prioritised fix list for your outbound.", ctas=False) + f'''
<section class="section book-section" id="book" aria-labelledby="ct-h">
  <div class="wrap">
    <h2 class="sr-only" id="ct-h">Audit request form</h2>
    <div class="qual-card light">
      {audit_panel()}
      <div class="qual-form-wrap">{lead_form("contact-form")}{email}</div>
    </div>
  </div>
</section>'''
    write("/contact", "Book a Pipeline Audit | Tagthose GTM",
          "Book a free pipeline audit. We review your outbound, deliverability and reply flow and you leave with a prioritised fix list.",
          body, active="/contact", ld=[crumbs_ld(trail)], og="contact", has_form=True)


LEGAL = {
    "privacy": ("Privacy Policy", [
        ("Who we are", "This policy explains how Tagthose GTM collects and uses personal information through this website. To make a request about your data, use the contact form on this site and mention “privacy request”."),
        ("Information we collect", "When you request an audit we collect what you enter: work email, company website, name, role, company size, main goal and any notes. We also record how you reached the site (UTM parameters, ad click IDs such as gclid or fbclid, the landing page and referrer) so we can understand which channels work."),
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
<div class="cta-row"><a class="btn btn-primary" href="/">Back to home{ARR}</a><a class="btn btn-ghost" href="/services">Services</a></div></div></section>'''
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
        svc_link = f'<section class="section tight"><div class="wrap two-col"><div class="reveal"><h2 class="h3">What we build</h2>{ticks(s["build"])}</div><div class="reveal"><h2 class="h3">Deliverables</h2>{ticks(s["deliverables"])}</div></div></section>'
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


# ============================================================ meta files
def build_meta():
    urls = "".join(f"  <url><loc>{url(p)}</loc></url>\n" for p, idx, _ in PAGES if idx)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /lp/\n\nSitemap: {url('/sitemap.xml')}\n")
    with open(os.path.join(OUT, "favicon.svg"), "w") as f:
        f.write(MARK.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))
    redirects = [
        {"source": "/solutions", "destination": "/services", "statusCode": 301},
        {"source": "/solutions.html", "destination": "/services", "statusCode": 301},
    ]
    vercel = {"$schema": "https://openapi.vercel.sh/vercel.json", "cleanUrls": True, "trailingSlash": False,
              "redirects": redirects,
              "headers": [{"source": "/assets/fonts/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
                          {"source": "/lp/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex"}]}]}
    with open(os.path.join(OUT, "vercel.json"), "w") as f:
        json.dump(vercel, f, indent=2)
        f.write("\n")
    # runtime config (browser). Only non-secret values.
    keys = ["MIN_COMPANY_SIZE", "BOOKING_URL", "FORM_ENDPOINT", "CAPI_ENDPOINT", "CONTACT_EMAIL", "GTM_ID", "GA4_ID",
            "GOOGLE_ADS_ID", "GOOGLE_ADS_LEAD_LABEL", "GOOGLE_ADS_BOOKING_LABEL", "META_PIXEL_ID", "LINKEDIN_PARTNER_ID",
            "LOW_FIT_RESOURCE_URL", "LOW_FIT_RESOURCE_LABEL", "RESPONSE_TIME", "AUDIT_MINUTES"]
    rt = {k: CFG.get(k) for k in keys}
    with open(os.path.join(OUT, "assets/js/config.js"), "w") as f:
        f.write("/* GENERATED by build.py from site.config.json (+ env overrides). Do not edit by hand. */\n")
        f.write("window.TAGTHOSE_CONFIG = " + json.dumps(rt, indent=2, ensure_ascii=False) + ";\n")


# ============================================================ checks
BANNED = ["example" + ".com", "Draft placeholder", "to be added once approved", "Coming soon", "In preparation", "TODO", "Lorem", "Talk to Us"]


def check():
    problems = []
    for path, idx, rel in PAGES:
        s = open(os.path.join(OUT, rel), encoding="utf-8").read()
        visible = re.sub(r"<script.*?</script>", "", s, flags=re.S)
        for b in BANNED:
            if b in visible:
                problems.append(f"{rel}: contains '{b}'")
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
    build_home(); build_services_index()
    for s in C.SERVICES:
        build_service(s)
    build_systems(); build_about(); build_insights(); build_contact(); build_legal(); build_404()
    for slug, lp in C.LPS.items():
        build_lp(slug, lp)
    build_meta()
    os.makedirs(os.path.join(ROOT, "tools"), exist_ok=True)
    with open(os.path.join(ROOT, "tools/og-manifest.json"), "w") as f:
        json.dump(OG, f, indent=2, ensure_ascii=False)
    ok = check()
    print(f"built {len(PAGES)} pages into {OUT}" + ("" if ok else "  (with check warnings)"))
    sys.exit(0 if ok else 1)
