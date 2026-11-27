#!/usr/bin/env python3
"""Static page generator for the Tagthose GTM website.

Run:  python3 build.py   -> writes HTML pages, sitemap.xml and robots.txt into ./site
Shared header/footer live here so every page stays consistent. Edit copy here, then rebuild.
"""
import json, os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
# Replace with the production domain before launch (used for canonical, OG, sitemap).
SITE_URL = "https://www.example.com"
BRAND = "Tagthose GTM"

# ---------------------------------------------------------------- icons (Lucide paths, ISC licence)
ICONS = {
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "sparkles": '<path d="M9.94 15.5A2 2 0 0 0 8.5 14.06l-6.14-1.58a.5.5 0 0 1 0-.96L8.5 9.94A2 2 0 0 0 9.94 8.5l1.58-6.14a.5.5 0 0 1 .96 0l1.58 6.14a2 2 0 0 0 1.44 1.44l6.14 1.58a.5.5 0 0 1 0 .96l-6.14 1.58a2 2 0 0 0-1.44 1.44l-1.58 6.14a.5.5 0 0 1-.96 0z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/><path d="m9 16 2 2 4-4"/>',
    "server": '<rect x="2" y="2" width="20" height="8" rx="2"/><rect x="2" y="14" width="20" height="8" rx="2"/><path d="M6 6h.01M6 18h.01"/>',
    "split": '<path d="M16 3h5v5"/><path d="M8 3H3v5"/><path d="M12 22v-8.3a4 4 0 0 0-1.17-2.87L3 3"/><path d="m15 9 6-6"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51 6.83 3.98M15.41 6.51l-6.82 3.98"/>',
    "layers": '<path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    "workflow": '<rect x="3" y="3" width="8" height="8" rx="2"/><path d="M7 11v4a2 2 0 0 0 2 2h4"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "key": '<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/>',
    "user": '<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/>',
    "ban": '<circle cx="12" cy="12" r="10"/><path d="m4.9 4.9 14.2 14.2"/>',
    "eye": '<path d="M2.06 12.35a1 1 0 0 1 0-.7 10.75 10.75 0 0 1 19.88 0 1 1 0 0 1 0 .7 10.75 10.75 0 0 1-19.88 0"/><circle cx="12" cy="12" r="3"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "plus": '<path d="M5 12h14M12 5v14"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "down": '<path d="M12 5v14"/><path d="m19 12-7 7-7-7"/>',
    "trend": '<path d="M22 7 13.5 15.5 8.5 10.5 2 17"/><path d="M16 7h6v6"/>',
    "chart": '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
    "building": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
    "refresh": '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8"/>',
    "alert": '<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>',
}

def icon(name, size=20, sw=1.8, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')

ARR = f'<span class="arr">{icon("arrow", 17, 2)}</span>'
ARR_DOWN = f'<span class="arr down">{icon("down", 17, 2)}</span>'

MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#c8f53c"/>'
        '<circle cx="10.5" cy="10.5" r="3.2" fill="#0a0d12"/><circle cx="21.5" cy="10.5" r="1.8" fill="#0a0d12"/>'
        '<path d="M10.5 21.5h5a6 6 0 0 0 6-6v-2.5" stroke="#0a0d12" stroke-width="3" fill="none" stroke-linecap="round"/></svg>')

def wordmark():
    return f'<a class="brand" href="index.html" aria-label="{BRAND} home">{MARK}<span>tagthose</span><span class="gtm">GTM</span></a>'

NAV = [("solutions.html", "Solutions"), ("systems.html", "Systems"), ("systems.html#how-it-works", "How It Works"),
       ("about.html", "About"), ("insights.html", "Insights")]

def book_btn(loc, label="Book a Strategy Call", cls="btn btn-primary", arrow=True):
    return f'<a class="{cls}" href="contact.html#book" data-book="{loc}">{label}{ARR if arrow else ""}</a>'

def header(active):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    mob = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}{icon("arrow", 20)}</a></li>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap nav">
    {wordmark()}
    <nav aria-label="Primary"><ul class="nav-links">{items}</ul></nav>
    <div class="nav-cta">
      <a class="btn btn-primary btn-sm" href="contact.html" data-cta="nav-talk">Talk to Us{ARR}</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-panel" aria-label="Open menu"><span></span></button>
    </div>
  </div>
  <div class="mobile-panel" id="mobile-panel">
    <ul>{mob}<li><a href="contact.html">Contact{icon("arrow", 20)}</a></li></ul>
    {book_btn("mobile-menu")}
  </div>
</header>'''

def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        {wordmark()}
        <p>Intelligent GTM infrastructure for companies building their next stage of growth.</p>
        {book_btn("footer", cls="btn btn-ghost btn-sm")}
      </div>
      <div><h4>Company</h4><ul>
        <li><a href="solutions.html">Solutions</a></li><li><a href="systems.html">Systems</a></li>
        <li><a href="about.html">About</a></li><li><a href="insights.html">Insights</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div><h4>Systems</h4><ul>
        <li><a href="solutions.html#icp-intelligence">ICP Intelligence</a></li><li><a href="solutions.html#outbound-infrastructure">Outbound Infrastructure</a></li>
        <li><a href="solutions.html#ai-reply-routing">AI Reply Routing</a></li><li><a href="solutions.html#omnichannel">Omnichannel Orchestration</a></li>
        <li><a href="solutions.html#revops">GTM Automation &amp; RevOps</a></li></ul></div>
      <div><h4>Legal</h4><ul>
        <li><a href="privacy.html">Privacy Policy</a></li><li><a href="terms.html">Terms of Service</a></li><li><a href="cookies.html">Cookie Policy</a></li></ul></div>
    </div>
    <div class="foot-mark" aria-hidden="true">tagthose<span>.</span></div>
    <div class="foot-bottom">
      <span>&copy; <span data-year>2026</span> {BRAND}. All rights reserved.</span>
      <nav aria-label="Legal"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="cookies.html">Cookies</a></nav>
    </div>
  </div>
</footer>
<div class="sticky-cta" aria-label="Quick actions">
  {book_btn("sticky-mobile")}
</div>
<div class="consent" role="dialog" aria-live="polite" aria-label="Cookie consent">
  <p>We use analytics cookies to understand how this site is used. They only load if you accept. See our <a href="cookies.html">Cookie Policy</a>.</p>
  <div class="cta-row"><button class="btn btn-ghost btn-sm" data-consent="decline" type="button">Decline</button><button class="btn btn-primary btn-sm" data-consent="accept" type="button">Accept</button></div>
</div>'''

ORG_LD = {
    "@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE_URL + "/",
    "logo": SITE_URL + "/favicon.svg",
    "description": "Tagthose GTM builds enterprise GTM infrastructure: ICP intelligence, outbound infrastructure, AI reply routing, omnichannel orchestration, data enrichment and RevOps automation.",
    "founder": {"@type": "Person", "name": "Puneesh"},
}

def page(fname, title, desc, body, active="", ld=None):
    url = SITE_URL + "/" + ("" if fname == "index.html" else fname)
    lds = [ORG_LD] + (ld or [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0a0d12">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap">
<link rel="stylesheet" href="assets/css/style.css">
<script>document.documentElement.classList.add("js")</script>
{ld_html}
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/config.js"></script>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)

def lines(*parts):
    return "".join(f'<span class="ln" style="--i:{i}"><span>{p}</span></span>' for i, p in enumerate(parts))

def ticks(items):
    return '<ul class="ticks">' + "".join(f'<li>{icon("check", 16, 2.2)}<span>{x}</span></li>' for x in items) + "</ul>"

# ================================================================ shared blocks
HERO_STAGES = [
    ("target", "ICP Identification", "firmographic · technographic · intent"),
    ("search", "Account Intelligence", "signals · triggers · account context"),
    ("database", "Contact Enrichment", "verified roles · validated emails"),
    ("mail", "Personalized Outreach", "email · LinkedIn · approved channels"),
    ("sparkles", "AI Reply Classification", "intent · objection · referral · OOO"),
    ("users", "Human Sales Handoff", "routed to the owning rep with context"),
    ("calendar", "Qualified Meetings", "booked · logged to CRM · reported"),
]

def hero_os():
    rows = "".join(
        f'<li class="stage"><span class="node">{icon(i, 17)}</span><span><span class="stage-name">{n}</span>'
        f'<span class="stage-meta">{m}</span></span><span class="chip">Queued</span></li>' for i, n, m in HERO_STAGES)
    return f'''<div class="os reveal" style="--d:3" role="img" aria-label="Illustration of the Tagthose GTM pipeline engine: ICP identification, account intelligence, contact enrichment, personalised outreach, AI reply classification, human sales handoff and qualified meetings, running in sequence.">
  <div class="float f1" aria-hidden="true"><div class="k">{icon("target", 12)} account.match</div><div class="v">Fit criteria met <span class="tag-lime">ICP tier 1</span></div></div>
  <div class="os-win">
    <div class="os-bar" aria-hidden="true"><span class="os-dots"><i></i><i></i><i></i></span><span class="os-title">tagthose / pipeline-engine</span><span class="live">Live</span></div>
    <div class="os-body" aria-hidden="true"><span class="pipe-flow"></span><ol class="pipe">{rows}</ol></div>
    <div class="os-foot" aria-hidden="true"><div>Current task<b id="os-log">Matching accounts against ICP criteria</b></div><div>Routing<b>AI + human review</b></div><div>Destination<b>Your CRM</b></div></div>
  </div>
  <div class="float f2" aria-hidden="true"><div class="k">{icon("sparkles", 12)} reply.classified</div><div class="v">Intent: Interested → routed to AE</div></div>
  <p class="os-note">Illustrative system view</p>
</div>'''

PROBLEMS = [
    ("01", "Fragmented GTM Infrastructure", "Different systems, disconnected tools and inefficient workflows create operational friction — and nobody owns the full picture.", "frag"),
    ("02", "Poor ICP Precision", "Teams spend time reaching accounts that don't match their actual buying profile, so activity rises while pipeline quality falls.", "icp"),
    ("03", "Disconnected Engagement Channels", "Email, CRM, LinkedIn and other engagement channels operate without a coordinated strategy or shared timing.", "chan"),
    ("04", "Slow Lead Response", "Positive responses and inbound opportunities get lost because of manual routing and fragmented follow-up.", "slow"),
]

def problem_demo(kind):
    if kind == "frag":
        tools = [("CRM", 8, 18), ("Sequencer", 58, 12), ("Spreadsheet", 14, 64), ("Enrichment", 62, 60), ("Inbox", 38, 38)]
        chips = "".join(f'<span class="tool" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y in tools)
        return f'''<div class="d-frag">{chips}<svg viewBox="0 0 400 190" preserveAspectRatio="none" aria-hidden="true">
<path d="M70 45 C 140 50, 160 80, 165 85"/><path d="M270 40 C 250 60, 230 70, 215 82"/><path d="M90 130 C 130 120, 150 105, 160 100"/><path d="M285 125 C 260 115, 240 108, 222 100"/></svg>
<span class="d-x" style="left:37%;top:34%">×</span><span class="d-x" style="left:56%;top:30%">×</span><span class="d-x" style="left:34%;top:56%">×</span></div>'''
    if kind == "icp":
        import random
        random.seed(7)
        dots = []
        for k in range(26):
            inside = k < 5
            if inside:
                x, y = 50 + random.uniform(-9, 9), 50 + random.uniform(-14, 14)
            else:
                x, y = random.uniform(6, 94), random.uniform(10, 90)
                if abs(x - 50) < 16 and abs(y - 50) < 26:
                    x += 28 if x > 50 else -28
            dots.append(f'<i class="{"in" if inside else ""}" style="left:{x:.1f}%;top:{y:.1f}%"></i>')
        return f'<div class="d-icp"><span class="ring"></span>{"".join(dots)}</div>'
    if kind == "chan":
        lanes = [("email", [(4, 14), (40, 10), (70, 12)]), ("linkedin", [(20, 12), (28, 9), (78, 14)]), ("crm", [(55, 22)])]
        out = ""
        for n, bs in lanes:
            out += f'<div class="lane"><span>{n}</span><span class="track">' + "".join(f'<b style="left:{l}%;width:{w}%"></b>' for l, w in bs) + "</span></div>"
        return f'<div class="d-chan">{out}</div>'
    return '''<div class="d-slow">
<div class="msg"><span>“Interested — can we talk next week?”</span><span class="age" data-age="1482">1d 0h 42m unrouted</span></div>
<div class="msg stale"><span>“Looping in our Head of RevOps”</span><span class="age" data-age="4411">3d 1h 31m unrouted</span></div>
<div class="msg"><span>“What does onboarding look like?”</span><span class="age" data-age="377">6h 17m unrouted</span></div></div>'''

def problem_section():
    cards = "".join(
        f'''<article class="card hover problem-card reveal" style="--d:{i}"><div class="demo" aria-hidden="true">{problem_demo(k)}</div>
<div class="txt"><span class="num">{n}</span><h3 class="h3">{t}</h3><p>{d}</p></div></article>'''
        for i, (n, t, d, k) in enumerate(PROBLEMS))
    return f'''<section class="section" id="problem" aria-labelledby="problem-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">The problem</span><h2 class="h2 ln-group" id="problem-h">{lines("More outreach doesn't", "mean more pipeline.")}</h2></div>
      <p class="lead reveal">Most enterprise sales teams don't have a volume problem. They have a systems problem: tools that don't talk, targeting that drifts, channels that run in isolation and replies that wait too long for a human.</p>
    </div>
    <div class="problem-grid">{cards}</div>
  </div>
</section>'''

SOLUTIONS = [
    dict(id="icp-intelligence", n="01", icon="target", cls="s-1", t="ICP Intelligence & Account Matching",
         d="Identify high-fit companies using firmographic, technographic, behavioural and intent-based signals.",
         more=["ICP definition workshops with sales and leadership", "Tiered account scoring you can inspect and adjust", "Signal monitoring for hiring, funding, tech changes and other triggers", "Exclusion lists for customers, partners and open opportunities"],
         viz="fit"),
    dict(id="outbound-infrastructure", n="02", icon="server", cls="s-2", t="Enterprise Outbound Infrastructure",
         d="Reliable, scalable, professionally managed outbound systems with appropriate domain, mailbox and deliverability controls.",
         more=["Sending domain and mailbox architecture", "SPF, DKIM and DMARC authentication set-up", "Warm-up, volume pacing and health monitoring", "Clear sender identity on every message"],
         viz="infra"),
    dict(id="ai-reply-routing", n="03", icon="split", cls="s-3", t="AI Reply Routing",
         d="Classify incoming responses, identify intent, prioritise positive conversations and route them to the right sales representative.",
         more=["Intent categories tailored to your sales process", "Routing rules by territory, segment or account owner", "Human review for edge cases and high-value accounts", "Opt-out requests handled and suppressed"],
         viz="route"),
    dict(id="omnichannel", n="04", icon="share", cls="s-4", t="AI Omnichannel Orchestration",
         d="Coordinate engagement across email, LinkedIn and other approved channels through connected workflows.",
         more=["Channel sequencing based on prospect behaviour", "Shared timing so touchpoints don't collide", "Consistent messaging across channels", "Activity written back to your CRM"],
         viz="omni"),
    dict(id="data-enrichment", n="05", icon="database", cls="s-5", t="Data Enrichment & Intelligence",
         d="Improve account and contact intelligence through structured enrichment, verification and contextual insights.",
         more=["Waterfall enrichment across multiple sources", "Email and role verification before activation", "Account research summaries for personalisation", "Data hygiene rules for your CRM"],
         viz="rec"),
    dict(id="revops", n="06", icon="workflow", cls="s-6", t="GTM Automation & RevOps",
         d="Connect workflows, CRM systems, lead qualification, reporting and sales operations into one coherent process.",
         more=["Lead and account routing logic", "Qualification and handoff criteria agreed with sales", "Pipeline and activity reporting", "Documentation your team can own"],
         viz="crm"),
]

def sol_viz(kind):
    if kind == "fit":
        rows = [("enterprise-saas.co", 92), ("fintech-platform.io", 86), ("logistics-group.com", 78), ("retail-chain.com", 34), ("agency-studio.net", 18)]
        r = "".join(f'<div class="row{" low" if s < 50 else ""}" style="--i:{i}"><span>{n}</span><span class="bar"><i style="--w:{s}%;--i:{i}"></i></span><span class="sc">{s}</span></div>' for i, (n, s) in enumerate(rows))
        return f'<span class="viz-tag">fit score · sample</span><div class="v-fit">{r}</div>'
    if kind == "infra":
        cells = "".join(f'<i class="{"w" if k in (5, 17, 26) else ""}" style="--i:{k}"></i>' for k in range(32))
        return f'<span class="viz-tag">mailbox health · sample</span><div class="v-infra">{cells}</div><div class="v-legend"><span><i></i>Healthy</span><span><i class="w"></i>Warming</span></div>'
    if kind == "route":
        lanes = [("Interested", True, 3), ("Not now", False, 2), ("Referral", True, 1), ("Out of office", False, 2)]
        out = "".join(f'<div class="lane{" hot" if h else ""}"><h5>{n}</h5>' + "".join(f'<span class="r" style="width:{90 - j * 22}%;animation-delay:{j * .2 + .1}s"></span>' for j in range(c)) + "</div>" for n, h, c in lanes)
        return f'<div class="v-route">{out}</div>'
    if kind == "omni":
        return '''<div class="v-omni"><svg viewBox="0 0 360 200" aria-hidden="true">
<path class="conn" d="M60 60 C 110 60, 110 140, 160 140"/><path class="conn" d="M200 140 C 250 140, 250 60, 300 60"/>
<rect class="step" x="18" y="40" width="86" height="40" rx="10"/><text class="lbl" x="61" y="65" text-anchor="middle">Email</text>
<rect class="step" x="132" y="120" width="96" height="40" rx="10"/><text class="lbl" x="180" y="145" text-anchor="middle">LinkedIn</text>
<rect class="step" x="256" y="40" width="86" height="40" rx="10"/><text class="lbl" x="299" y="65" text-anchor="middle">Follow-up</text>
<circle class="dot" r="4"><animateMotion dur="3.2s" repeatCount="indefinite" path="M60 60 C 110 60, 110 140, 160 140 L 200 140 C 250 140, 250 60, 300 60"/></circle>
<text class="lbl" x="180" y="30" text-anchor="middle" style="fill:#6b7581">day 1 → day 4 → day 8</text></svg></div>'''
    if kind == "rec":
        fields = [("company", 70), ("industry", 54), ("headcount", 38), ("role", 62), ("email", 76)]
        out = "".join(f'<div class="f" style="--i:{i}"><span>{n}</span><span class="val" style="--w:{w}%;--i:{i}"></span>{icon("check", 14, 2.4)}</div>' for i, (n, w) in enumerate(fields))
        return f'<span class="viz-tag">record · verified</span><div class="v-rec">{out}</div>'
    cols = [("Routed", 3), ("Qualified", 2), ("Meeting", 2), ("Opportunity", 1)]
    out = "".join(f'<div class="col"><h5>{n}</h5>' + "".join(f'<span class="deal{" mv" if (ci == 1 and j == 0) else ""}"></span>' for j in range(c)) + "</div>" for ci, (n, c) in enumerate(cols))
    return f'<span class="viz-tag">crm pipeline · sample</span><div class="v-crm">{out}</div>'

def solutions_section(link_to_page=True):
    cards = ""
    for i, s in enumerate(SOLUTIONS):
        did = f'det-{s["id"]}'
        cards += f'''<article class="card hover sol {s["cls"]} reveal" style="--d:{i % 3}">
<div class="viz" aria-hidden="true">{sol_viz(s["viz"])}</div>
<div class="body"><div class="top"><span class="ico">{icon(s["icon"], 21)}</span><span class="num">{s["n"]}</span></div>
<h3 class="h3">{s["t"]}</h3><p>{s["d"]}</p>
<div class="details" id="{did}" aria-hidden="true"><div>{ticks(s["more"])}<a class="link-arrow" href="solutions.html#{s["id"]}">Full module details{ARR}</a></div></div>
<div class="more"><button class="toggle" type="button" aria-expanded="false" aria-controls="{did}"><span class="pm">{icon("plus", 13, 2.2)}</span><span class="lbl">Learn more</span></button></div>
</div></article>'''
    return f'''<section class="section" id="solutions" aria-labelledby="sol-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Our solutions</span><h2 class="h2 ln-group" id="sol-h">{lines("An intelligent GTM engine.", "Built around your business.")}</h2></div>
      <div class="reveal"><p class="lead">Six connected modules. Deploy the full engine, or start with the part of your revenue motion that's leaking the most.</p>
      <p style="margin:18px 0 0"><a class="link-arrow" href="solutions.html" data-cta="solutions-all">Explore all solutions{ARR}</a></p></div>
    </div>
    <div class="bento">{cards}</div>
  </div>
</section>'''

PROC = [
    ("01", "Define", "Establish ICP, target industries, company size and buying signals.", "ICP document · scoring model"),
    ("02", "Discover", "Identify relevant accounts and decision-makers that match the profile.", "Tiered account list"),
    ("03", "Enrich", "Collect and validate relevant business and contact intelligence.", "Verified contact records"),
    ("04", "Activate", "Launch personalised, compliant outbound campaigns across approved channels.", "Live sequences"),
    ("05", "Orchestrate", "Use AI-assisted reply classification and routing to prioritise conversations.", "Classified, routed replies"),
    ("06", "Convert", "Route qualified opportunities to the right sales team for human-led follow-up.", "Qualified meetings in CRM"),
]

def process_section(sid="how-it-works"):
    steps = "".join(f'<li class="pstep"><span class="pn">{n}</span><div class="pc"><h3>{t}</h3><p>{d}</p><div class="out">→ {o}</div></div></li>' for n, t, d, o in PROC)
    return f'''<section class="section" id="{sid}" aria-labelledby="proc-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">How the system works</span><h2 class="h2 ln-group" id="proc-h">{lines("From identifying the right accounts", "to creating real conversations.")}</h2></div>
      <p class="lead reveal">Six stages, one connected flow. Each stage produces a concrete output the next stage depends on — so quality compounds instead of leaking between tools and teams.</p>
    </div>
    <div class="process"><div class="proc-line" aria-hidden="true"><i></i><b></b></div><ol class="proc-track" style="list-style:none;margin:0;padding-inline-start:0">{steps}</ol></div>
  </div>
</section>'''

LAYERS = [
    ("layer-data", "Data layer", "Foundation", ["Account intelligence", "Contact enrichment", "Data verification", "ICP signals"],
     dict(k="Layer 1 · Data", t="Clean, verified inputs", d="Everything downstream depends on the quality of the data that enters the system. This layer assembles account and contact intelligence, verifies it and keeps your ICP signals current.",
          p=["Multi-source enrichment with verification before use", "Signals mapped to your ICP tiers", "Hygiene rules that stop bad records reaching sequences"])),
    ("layer-intel", "Intelligence layer", "Decisioning", ["AI classification", "Intent analysis", "Lead prioritisation", "Personalisation"],
     dict(k="Layer 2 · Intelligence", t="AI-assisted judgement, with humans in the loop", d="Models help classify replies, read intent, rank accounts and draft relevant context. Thresholds and edge cases go to people, not to automation.",
          p=["Reply intent classification tuned to your process", "Prioritisation rules your team can read and change", "Personalisation grounded in verified account context"])),
    ("layer-orch", "Orchestration layer", "Execution", ["Email workflows", "LinkedIn engagement", "CRM synchronisation", "Automated routing"],
     dict(k="Layer 3 · Orchestration", t="Coordinated execution across channels", d="Workflows decide what happens next, on which channel and when — and keep your CRM as the system of record.",
          p=["Sequenced touchpoints across approved channels", "Two-way sync of activity and status with your CRM", "Routing by owner, territory or segment"])),
    ("layer-rev", "Revenue layer", "Outcomes", ["Qualified conversations", "Sales handoff", "Pipeline visibility", "Performance analytics"],
     dict(k="Layer 4 · Revenue", t="Conversations your sales team can act on", d="The system exists to hand qualified, context-rich conversations to humans, and to show leadership exactly what is working.",
          p=["Handoff packages with account and conversation context", "Pipeline and stage visibility", "Reporting that feeds back into ICP and messaging"])),
]

def systems_section():
    rows = "".join(
        f'''<button class="layer" role="tab" id="{lid}" aria-selected="false" aria-controls="arch-panel" data-detail='{html.escape(json.dumps(det), quote=True)}'>
<span class="ln-name"><small>{sub}</small>{name.upper()}</span><span class="chips">{"".join(f"<span>{c}</span>" for c in chips)}</span></button>'''
        for lid, name, sub, chips, det in LAYERS)
    return f'''<section class="section" id="systems" aria-labelledby="sys-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Our technology &amp; systems</span><h2 class="h2 ln-group" id="sys-h">{lines("An interconnected GTM stack.", "Not another disconnected toolset.")}</h2></div>
      <p class="lead reveal">Four layers, each with a clear job. Select a layer to see what it does and what it hands to the next.</p>
    </div>
    <div class="arch">
      <div class="stack reveal" role="tablist" aria-label="GTM architecture layers" aria-orientation="vertical"><span class="pulse" aria-hidden="true"></span>{rows}</div>
      <div class="card arch-panel reveal" id="arch-panel" role="tabpanel" aria-live="polite" style="--d:2">
        <span class="eyebrow k" style="margin:0">Layer 1 · Data</span>
        <h3 class="h3">Clean, verified inputs</h3>
        <p class="d muted"></p>
        <ul class="ticks"></ul>
        <p class="arch-note">We build on tools that fit your environment and confirm every integration with your team during scoping. We don't list platform partnerships we haven't verified.</p>
      </div>
    </div>
  </div>
</section>'''

TRUST = [
    ("database", "Responsible data handling", "Data is collected for a defined business purpose, kept to what the workflow needs and handled under agreed access rules."),
    ("key", "Permission-aware workflows", "Automations act only within the permissions your team grants, across the tools you approve."),
    ("lock", "Secure access management", "Role-based access to systems and credentials, reviewed with your team and revoked when no longer needed."),
    ("server", "Appropriate campaign infrastructure", "Dedicated sending infrastructure that is separated from your primary domain and sized to your volume."),
    ("mail", "Email authentication & deliverability", "SPF, DKIM and DMARC configured, with sending volume paced and mailbox health monitored."),
    ("user", "Transparent sender identification", "Every message identifies a real sender and your company. No disguised or misleading identities."),
    ("ban", "Opt-out & suppression management", "Opt-out requests are honoured and suppressed across channels and future campaigns."),
    ("eye", "Human oversight", "People review important sales decisions, edge-case replies and anything touching key accounts."),
]

def trust_section():
    items = "".join(f'<div class="t reveal" style="--d:{i % 4}">{icon(ic, 24, 1.6)}<h3>{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(TRUST))
    return f'''<section class="section light" id="trust" aria-labelledby="trust-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Privacy, compliance &amp; trust</span><h2 class="h2 ln-group" id="trust-h">{lines("Built for scale.", "Designed with accountability.")}</h2></div>
      <p class="lead reveal">Outbound at enterprise scale touches your data, your domain and your brand. These are the operating practices our systems are built around.</p>
    </div>
    <div class="trust-grid">{items}</div>
    <p class="disclaimer">{icon("info", 16)}<span>These describe how we design and operate systems. They are not legal advice or a certification. We work with your legal, security and compliance teams to align each programme with the regulations that apply to you.</span></p>
  </div>
</section>'''

AUD = [
    ("trend", "HIGH-GROWTH STARTUPS", "Repeatable acquisition, before you scale the team", "Companies ready to establish repeatable and scalable acquisition infrastructure.", ["Founder-led sales moving to a team", "First outbound engine done properly", "ICP clarity before headcount"], 3),
    ("chart", "MID-MARKET COMPANIES", "More pipeline from the motion you already run", "Businesses looking to improve pipeline generation and streamline revenue operations.", ["Multiple tools, little connection", "SDR teams that need better inputs", "RevOps capacity is stretched"], 5),
    ("building", "ENTERPRISE ORGANIZATIONS", "Structured infrastructure across teams and regions", "Established organisations requiring structured GTM infrastructure, data intelligence and coordinated outbound operations.", ["Multiple segments, regions or BUs", "Governance and brand-risk requirements", "CRM as the system of record"], 7),
]

def audience_section():
    cards = ""
    for i, (ic, tag, t, d, pts, on) in enumerate(AUD):
        bars = "".join(f'<i class="{"on" if k < on else ""}" style="height:{14 + k * 7}px"></i>' for k in range(7))
        cards += f'''<article class="card hover aud reveal" style="--d:{i}"><div class="scale" aria-hidden="true">{bars}</div>
<p class="tagline">{tag}</p><h3 class="h3">{t}</h3><p>{d}</p>{ticks(pts)}</article>'''
    return f'''<section class="section" id="who" aria-labelledby="who-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Who we work with</span><h2 class="h2 ln-group" id="who-h">{lines("Built for teams", "operating at scale.")}</h2></div>
      <p class="lead reveal">Our work fits companies with an established offer, a sales team to hand conversations to, and the ambition to make pipeline generation predictable.</p>
    </div>
    <div class="aud-grid">{cards}</div>
    <div class="qual-note reveal"><span>{icon("info", 16)} <b>Our systems are designed primarily for organisations with 100+ employees.</b></span>{book_btn("who-section", label="Check fit on a strategy call", cls="link-arrow")}</div>
  </div>
</section>'''

CASES = [("B2B SaaS", "Enterprise outbound infrastructure"), ("Fintech / Financial services", "ICP intelligence & AI reply routing")]

def cases_section():
    out = ""
    for i, (ind, theme) in enumerate(CASES):
        flds = "".join(f'<div class="fld"><h4>{h}</h4><span class="ph"></span><span class="ph s"></span></div>' for h in ["Business challenge", "Initial situation", "GTM strategy", "System implementation", "Execution methodology", "Client industry"])
        out += f'''<article class="card case reveal" style="--d:{i}">
<div class="cs-side"><span class="badge">{icon("file", 13, 2)} Draft placeholder</span><h3 class="h3">{theme}</h3><p class="muted" style="margin:0">Industry: {ind}</p>
<p class="muted" style="font-size:14px;margin:auto 0 0">Replace with an approved client case study. No names, logos or numbers are published until they are real and approved.</p></div>
<div class="cs-main">{flds}<div class="metric"><div><b>—</b>Measured outcome</div><div><b>—</b>Measured outcome</div><div><b>—</b>Measured outcome</div></div></div>
</article>'''
    return f'''<section class="section light" id="case-studies" aria-labelledby="case-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Case studies</span><h2 class="h2 ln-group" id="case-h">{lines("Systems should speak", "through outcomes.")}</h2></div>
      <p class="lead reveal">Every case study here will follow the same structure — challenge, starting point, strategy, implementation, execution and measured results — so you can judge the work on evidence.</p>
    </div>
    <div class="cases">{out}</div>
  </div>
</section>'''

def why_section():
    old = [("Campaign by campaign", "Each push starts from scratch with a new list."), ("Broad targeting", "Lists built on job titles and headcount alone."), ("Tools in silos", "Data, sequencing and CRM updated by hand."), ("Replies in a shared inbox", "Positive intent waits for someone to notice."), ("Volume as the lever", "When results dip, the answer is more sends.")]
    new = [("Systems-first approach", "Infrastructure that compounds with every cycle."), ("Precision-led targeting", "Accounts scored against your real ICP and signals."), ("AI-assisted intelligence", "Classification, prioritisation and research at scale."), ("Connected workflows, human-led handoff", "Qualified conversations reach the right rep with context."), ("Continuous optimisation", "Outcomes feed back into ICP, data and messaging.")]
    li = lambda arr, ic: "".join(f'<li>{icon(ic, 18, 2)}<span><b>{t}</b>{d}</span></li>' for t, d in arr)
    old_svg = '<svg viewBox="0 0 400 130" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><g fill="#17202a" stroke="rgba(236,240,245,.16)"><rect x="30" y="28" width="70" height="30" rx="8"/><rect x="160" y="74" width="70" height="30" rx="8"/><rect x="290" y="22" width="70" height="30" rx="8"/><rect x="250" y="86" width="60" height="26" rx="8"/></g><g stroke="rgba(255,107,94,.5)" stroke-dasharray="4 6" fill="none"><path d="M100 43 L 140 60"/><path d="M290 37 L 260 55"/></g></svg>'
    new_svg = '<svg viewBox="0 0 400 130" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><path d="M50 65 H 350" stroke="rgba(200,245,60,.5)" stroke-width="1.5" fill="none" stroke-dasharray="3 5" style="animation:dash 1.4s linear infinite"/><g fill="#17202a" stroke="rgba(200,245,60,.45)"><rect x="22" y="48" width="64" height="34" rx="9"/><rect x="118" y="48" width="64" height="34" rx="9"/><rect x="214" y="48" width="64" height="34" rx="9"/></g><rect x="310" y="48" width="68" height="34" rx="9" fill="#c8f53c"/><g font-family="ui-monospace,monospace" font-size="10.5" text-anchor="middle" fill="#c4cad1"><text x="54" y="69">data</text><text x="150" y="69">intel</text><text x="246" y="69">orch</text><text x="344" y="69" fill="#0a0d12" font-weight="600">pipeline</text></g><circle r="4" fill="#c8f53c"><animateMotion dur="2.8s" repeatCount="indefinite" path="M50 65 H 310"/></circle></svg>'
    return f'''<section class="section" id="why" aria-labelledby="why-h">
  <div class="wrap">
    <div class="sec-head">
      <div><span class="eyebrow">Why Tagthose GTM</span><h2 class="h2 ln-group" id="why-h">{lines("Beyond campaigns.", "Into GTM infrastructure.")}</h2></div>
      <p class="lead reveal">The difference isn't more activity. It's whether your outbound runs as a set of disconnected tasks or as one system that learns.</p>
    </div>
    <div class="compare">
      <div class="card cmp old reveal"><div class="cmp-h"><h3 class="h4">Disconnected outbound activity</h3><span>typical pattern</span></div><div class="cmp-viz">{old_svg}</div><ul class="cmp-list">{li(old, "x")}</ul></div>
      <div class="card cmp new reveal" style="--d:1"><div class="cmp-h"><h3 class="h4">Integrated GTM system</h3><span>tagthose approach</span></div><div class="cmp-viz">{new_svg}</div><ul class="cmp-list">{li(new, "check")}</ul></div>
    </div>
  </div>
</section>'''

FAQ = [
    ("What type of companies does Tagthose GTM work with?", "We work with high-growth startups, mid-market companies and enterprise organisations selling B2B — most often SaaS and technology-led businesses. Our systems are designed primarily for organisations with 100+ employees that have an established offer and a sales team ready to take qualified conversations."),
    ("What does your GTM infrastructure implementation include?", "Scope depends on where you are today. A full implementation can cover ICP definition and account scoring, data enrichment and verification, outbound sending infrastructure and deliverability, multichannel sequencing, AI-assisted reply classification and routing, CRM workflows and reporting. We agree the modules and deliverables with you during scoping."),
    ("How does AI reply routing work?", "Incoming replies are classified by intent — for example interested, not now, referral, objection, out of office or opt-out. Positive and high-priority conversations are routed to the right sales representative with account and conversation context. Opt-outs are suppressed, and uncertain or high-value cases go to a person for review rather than being handled automatically."),
    ("Which channels can your systems orchestrate?", "Email and LinkedIn are the core channels, coordinated with your CRM. Other channels can be added where they are appropriate for your market and approved by your team. Every channel runs within the platform's own terms and with clear sender identification."),
    ("Can you integrate with our existing CRM?", "We design around your CRM as the system of record. Specific integrations are confirmed during scoping, once we have reviewed your CRM, its configuration and the access your team can provide. We won't promise an integration before it has been verified."),
    ("How do you approach data quality and deliverability?", "Data is enriched from multiple sources and verified before it is used, and records that fail verification are kept out of sequences. On the sending side we configure domain authentication (SPF, DKIM, DMARC), pace volumes, monitor mailbox health and manage opt-outs and suppression across campaigns."),
    ("How long does implementation take?", "It depends on scope, the state of your existing data and tools, and how quickly access and approvals can be arranged. We give you a timeline for your specific programme after the scoping conversation, rather than a generic estimate."),
    ("How can our sales team get started?", "Book a strategy call. We'll review your current revenue motion, your ICP and your tools, and identify where GTM infrastructure would make the most difference. If there's a fit, we'll propose a scoped plan."),
]

def faq_section():
    items = "".join(f'<details><summary><span>{q}</span><span class="pm" aria-hidden="true">{icon("plus", 15, 2)}</span></summary><div class="ans"><p>{a}</p></div></details>' for q, a in FAQ)
    return f'''<section class="section" id="faq" aria-labelledby="faq-h">
  <div class="wrap faq-wrap">
    <div class="faq-side"><span class="eyebrow">FAQ</span><h2 class="h2 ln-group" id="faq-h">{lines("Questions enterprise", "buyers ask us.")}</h2>
      <p class="lead reveal">Straight answers about scope, systems and how we work. Anything else, ask us directly.</p>
      <div class="reveal">{book_btn("faq")}</div></div>
    <div class="faq reveal">{items}</div>
  </div>
</section>'''

FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

IMPROVE = ["ICP & account targeting", "Outbound infrastructure & deliverability", "AI reply routing", "Omnichannel orchestration", "Data enrichment & quality", "CRM & RevOps automation", "Not sure yet"]
SIZES = ["100–250", "251–500", "501–1,000", "1,001–5,000", "5,000+"]

def form(fid):
    def fld(name, label, typ="text", req=True, auto="", ph="", full=False):
        r = ' <span class="req" aria-hidden="true">*</span>' if req else ' <span class="dim">(optional)</span>'
        return f'''<div class="field{" full" if full else ""}"><label for="{fid}-{name}">{label}{r}</label>
<input id="{fid}-{name}" name="{name}" type="{typ}"{" required aria-required=\"true\"" if req else ""} autocomplete="{auto}" placeholder="{ph}" aria-describedby="{fid}-{name}-err">
<p class="err" id="{fid}-{name}-err" role="alert">{icon("alert", 14)}<span class="m"></span></p></div>'''
    sizes = "".join(f'<option value="{s}">{s} employees</option>' for s in SIZES)
    opts = "".join(f'<label class="opt"><input type="checkbox" name="improve" value="{o}"><span>{o}</span></label>' for o in IMPROVE)
    return f'''<form class="qual-form" id="{fid}" novalidate>
<div class="fgrid">
{fld("name", "Full name", auto="name", ph="Jane Doe")}
{fld("email", "Work email", "email", auto="email", ph="jane@company.com")}
{fld("company", "Company name", auto="organization", ph="Company Inc.")}
{fld("website", "Website", "text", req=False, auto="url", ph="company.com")}
{fld("title", "Job title", auto="organization-title", ph="VP Sales")}
<div class="field"><label for="{fid}-size">Company size <span class="req" aria-hidden="true">*</span></label>
<select id="{fid}-size" name="size" required aria-required="true" aria-describedby="{fid}-size-err"><option value="">Select company size</option>{sizes}</select>
<p class="err" id="{fid}-size-err" role="alert">{icon("alert", 14)}<span class="m"></span></p></div>
<fieldset class="field full"><legend>What are you looking to improve? <span class="req" aria-hidden="true">*</span></legend>
<div class="opts" aria-describedby="{fid}-improve-err">{opts}</div>
<p class="err" id="{fid}-improve-err" role="alert">{icon("alert", 14)}<span class="m"></span></p></fieldset>
<div class="field full"><label for="{fid}-context">Additional context <span class="dim">(optional)</span></label>
<textarea id="{fid}-context" name="context" placeholder="Current tools, team size, targets, timelines — anything that helps us prepare."></textarea></div>
<div class="hp" aria-hidden="true"><label for="{fid}-hp">Leave this empty</label><input id="{fid}-hp" name="company_url_confirm" tabindex="-1" autocomplete="off"></div>
</div>
<div class="form-actions"><button class="btn btn-primary" type="submit">Talk to Our Team{ARR}</button><small>We use these details only to respond to your enquiry. See our <a href="privacy.html" style="text-decoration:underline">Privacy Policy</a>.</small></div>
<div class="form-status" role="status" aria-live="polite"></div>
</form>'''

def final_section(fid="home-form"):
    return f'''<section class="section lime-band" id="contact" aria-labelledby="final-h">
  <span class="grid-lines" aria-hidden="true"></span>
  <div class="wrap final">
    <div>
      <span class="eyebrow">Start the conversation</span>
      <h2 class="h1 ln-group" id="final-h">{lines("Your next stage", "of growth needs a", "better GTM system.")}</h2>
      <p class="lead reveal">Let's understand your current revenue motion and identify where intelligent GTM infrastructure can create meaningful opportunities.</p>
      <div class="cta-row reveal">{book_btn("final-cta", cls="btn btn-dark")}<a class="btn btn-ghost" style="border-color:rgba(10,13,18,.25);color:#0a0d12" href="systems.html" data-cta="final-systems">See how the system works</a></div>
      <div class="steps reveal"><div><b>01</b><span>Share your current motion, ICP and tools.</span></div><div><b>02</b><span>We review fit and prepare for the call.</span></div><div><b>03</b><span>Strategy call: where infrastructure would help most.</span></div></div>
    </div>
    <div class="form-card reveal" style="--d:2"><h3>Tell us about your team</h3><p>Takes about two minutes. Fields marked * are required.</p>{form(fid)}</div>
  </div>
</section>'''

def page_hero(crumb, eyebrow, h_lines, lead, ctas=True):
    c = f'<div class="cta-row">{book_btn("page-hero-" + crumb.lower())}<a class="btn btn-ghost" href="contact.html" data-cta="page-hero-talk">Talk to Us</a></div>' if ctas else ""
    return f'''<section class="page-hero">
  <div class="hero-bg" aria-hidden="true"><div class="grid-lines"></div><div class="glow g1"></div></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
    <span class="eyebrow">{eyebrow}</span>
    <h1 class="h1 ln-group">{lines(*h_lines)}</h1>
    <p class="lead reveal">{lead}</p>
    <div class="reveal">{c}</div>
  </div>
</section>'''

# ================================================================ pages
def build_home():
    body = f'''<section class="hero" aria-labelledby="hero-h">
  <div class="hero-bg" aria-hidden="true"><div class="grid-lines"></div><div class="glow g1"></div><div class="glow g2"></div></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">Built for high-growth &amp; enterprise teams</span>
      <h1 class="h1 ln-group" id="hero-h">{lines("Your next growth engine", "isn't another sales hire.", "It's a <em>smarter GTM system.</em>")}</h1>
      <p class="lead reveal" style="--d:2">Tagthose GTM builds intelligent outbound infrastructure for ambitious B2B companies — combining precision targeting, AI-powered orchestration, verified data and scalable engagement systems to create more qualified conversations.</p>
      <div class="cta-row reveal" style="--d:3">{book_btn("hero")}<a class="btn btn-ghost" href="#solutions" data-cta="hero-explore">Explore Our Systems{ARR_DOWN}</a></div>
      <p class="hero-micro reveal" style="--d:4">{icon("building", 16)} Designed for companies with 100+ employees.</p>
    </div>
    {hero_os()}
  </div>
</section>
<div class="qual-strip" aria-label="What we deliver">
  <div class="wrap">
    <div class="q">{icon("target", 20)}<span><b>Precision targeting</b>Accounts matched to your real ICP</span></div>
    <div class="q">{icon("database", 20)}<span><b>Verified data</b>Enriched and validated before use</span></div>
    <div class="q">{icon("sparkles", 20)}<span><b>AI orchestration</b>Replies classified and routed</span></div>
    <div class="q">{icon("users", 20)}<span><b>Human handoff</b>Sales-ready conversations, in your CRM</span></div>
  </div>
</div>
{problem_section()}
{solutions_section()}
{process_section()}
{systems_section()}
{trust_section()}
{audience_section()}
{cases_section()}
{why_section()}
{faq_section()}
{final_section()}'''
    page("index.html", "Tagthose GTM | Enterprise GTM Infrastructure & AI Outbound Systems",
         "Tagthose GTM builds enterprise GTM infrastructure — ICP intelligence, outbound infrastructure, AI reply routing and RevOps automation that turn outbound into qualified pipeline.",
         body, "", [FAQ_LD])

def build_solutions():
    rows = ""
    outcomes = {
        "icp-intelligence": ("What we build", ["ICP definition and tiering", "Account scoring model", "Signal and trigger monitoring"], "What it supports", ["Fewer wasted touches", "Sharper sales focus", "Better list quality over time"]),
        "outbound-infrastructure": ("What we build", ["Domain and mailbox architecture", "Authentication (SPF, DKIM, DMARC)", "Volume pacing and monitoring"], "What it supports", ["Protecting your primary domain", "Consistent inbox placement", "Scale without brand risk"]),
        "ai-reply-routing": ("What we build", ["Intent taxonomy for your process", "Routing rules by owner or segment", "Human review queue"], "What it supports", ["Faster response to positive intent", "No lost referrals", "Clean opt-out handling"]),
        "omnichannel": ("What we build", ["Cross-channel sequences", "Behaviour-based branching", "CRM activity sync"], "What it supports", ["Coordinated buyer experience", "No colliding touchpoints", "Full activity history"]),
        "data-enrichment": ("What we build", ["Waterfall enrichment", "Verification checks", "Account research summaries"], "What it supports", ["Higher data confidence", "Relevant personalisation", "Cleaner CRM"]),
        "revops": ("What we build", ["Routing and qualification logic", "Handoff criteria", "Reporting and documentation"], "What it supports", ["One coherent process", "Pipeline visibility", "A system your team owns"]),
    }
    for s in SOLUTIONS:
        a, al, b, bl = outcomes[s["id"]]
        rows += f'''<article class="sd" id="{s["id"]}">
<div class="reveal"><span class="num">{s["n"]} / 06</span><h2 class="h2">{s["t"]}</h2><p class="lead">{s["d"]}</p>
{ticks(s["more"])}
<div class="sd-cols" style="margin-top:28px"><div><h4>{a}</h4>{ticks(al)}</div><div><h4>{b}</h4>{ticks(bl)}</div></div>
<p style="margin-top:26px">{book_btn("solutions-" + s["id"], label="Discuss this module", cls="link-arrow")}</p></div>
<div class="card sd-viz reveal" style="--d:1" aria-hidden="true">{sol_viz(s["viz"])}</div>
</article>'''
    toc = "".join(f'<a href="#{s["id"]}">{s["t"]}</a>' for s in SOLUTIONS)
    body = page_hero("Solutions", "Solutions", ["Six modules.", "One GTM engine."],
                     "Each module solves a specific part of the revenue motion. Together they form connected infrastructure — from the accounts you target to the conversations your sales team closes.") + f'''
<section class="section tight" aria-label="Module index"><div class="wrap"><div class="toc">{toc}</div></div></section>
<section class="section" style="padding-top:0;border-top:0" aria-label="Solution modules"><div class="wrap">{rows}</div></section>
{why_section()}
{final_section("solutions-form")}'''
    page("solutions.html", "GTM Solutions: ICP Intelligence, AI Reply Routing & RevOps | Tagthose GTM",
         "Explore Tagthose GTM's six solution modules: ICP intelligence, enterprise outbound infrastructure, AI reply routing, omnichannel orchestration, data enrichment and GTM automation.",
         body, "solutions.html")

def build_systems():
    body = page_hero("Systems", "Systems", ["How the engine", "actually works."],
                     "A connected process, a layered architecture and the operating practices that keep it accountable. Here's what happens between “we should target these accounts” and “a qualified meeting is in the calendar”.") + f'''
{process_section()}
{systems_section()}
{trust_section()}
{faq_section()}
{final_section("systems-form")}'''
    page("systems.html", "How Our GTM System Works: Process & Architecture | Tagthose GTM",
         "See how Tagthose GTM's outbound system works: define, discover, enrich, activate, orchestrate and convert — across data, intelligence, orchestration and revenue layers.",
         body, "systems.html", [FAQ_LD])

def build_about():
    principles = [("layers", "Systems over campaigns", "We build infrastructure that keeps working and improving, not one-off pushes."),
                  ("target", "Precision over volume", "Better targeting and data beat more sends — for results and for your brand."),
                  ("users", "Humans own the conversation", "AI assists with classification and research. People handle the relationship."),
                  ("shield", "Accountable by design", "Clear sender identity, opt-out handling and oversight are built in from day one.")]
    pcards = "".join(f'<div class="card hover reveal" style="--d:{i}"><span class="ico">{icon(ic, 20)}</span><h3 class="h4" style="margin-bottom:8px">{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(principles))
    body = page_hero("About", "About Tagthose GTM", ["GTM infrastructure,", "engineered properly."],
                     "Tagthose GTM designs and operates the systems behind enterprise outbound: targeting, data, sending infrastructure, orchestration and the handoff to sales.") + f'''
<section class="section" id="company" aria-labelledby="co-h">
  <div class="wrap about-grid">
    <div class="card founder reveal">
      <div class="mono-av" aria-hidden="true">P</div>
      <h2 class="h3" id="founder-h">Puneesh</h2>
      <p class="role">Founder, Tagthose GTM</p>
      <p>Puneesh founded Tagthose GTM and leads the company.</p>
      <p class="note">Founder biography and photograph to be added once approved. We don't publish career history or credentials until they've been supplied and confirmed.</p>
    </div>
    <div>
      <span class="eyebrow">The company</span>
      <h2 class="h2 ln-group" id="co-h">{lines("We build the system", "behind your pipeline.")}</h2>
      <div class="reveal" style="margin-top:26px">
        <p class="lead">Tagthose GTM builds intelligent, scalable and data-driven outbound systems that help businesses identify the right accounts, reach relevant decision-makers, orchestrate conversations and create qualified pipeline opportunities.</p>
        <p class="lead">We work with established B2B companies — high-growth startups, mid-market businesses and enterprise organisations — that want pipeline generation to be predictable, measurable and safe for their brand.</p>
      </div>
      <div class="cta-row reveal" style="margin-top:30px">{book_btn("about")}<a class="btn btn-ghost" href="solutions.html">Explore Our Systems</a></div>
    </div>
  </div>
</section>
<section class="section" aria-labelledby="pr-h">
  <div class="wrap">
    <div class="sec-head"><div><span class="eyebrow">How we work</span><h2 class="h2 ln-group" id="pr-h">{lines("Four principles behind", "every system we build.")}</h2></div></div>
    <div class="principles">{pcards}</div>
  </div>
</section>
{audience_section()}
{final_section("about-form")}'''
    page("about.html", "About Tagthose GTM | Enterprise GTM Infrastructure Company",
         "Tagthose GTM, founded by Puneesh, builds intelligent outbound systems and GTM infrastructure for high-growth, mid-market and enterprise B2B companies.",
         body, "about.html")

def build_insights():
    posts = [
        ("GTM Engineering", "What enterprise GTM infrastructure actually includes", "A plain-language map of the data, intelligence, orchestration and revenue layers — and where most stacks break."),
        ("AI Reply Routing", "Designing an intent taxonomy for outbound replies", "How to define reply categories, routing rules and human review thresholds that match your sales process."),
        ("Deliverability", "Protecting your primary domain at outbound scale", "Separation, authentication and pacing practices that keep sending infrastructure healthy."),
        ("ICP Matching", "From job titles to buying signals", "Why firmographics alone produce noisy lists, and how to layer technographic and intent signals."),
        ("RevOps", "The handoff is the product", "What a sales-ready handoff package should contain so reps can act immediately."),
        ("Omnichannel", "Coordinating email and LinkedIn without colliding", "Sequencing principles for multichannel outreach that respects the buyer."),
    ]
    art = '<div class="ins-art" aria-hidden="true">' + sol_viz("route") + '</div>'
    feat = posts[0]
    cards = f'''<article class="card hover ins feature reveal"><div><p class="cat">{feat[0]}<span>Coming soon</span></p><h2 class="h3">{feat[1]}</h2><p>{feat[2]}</p>
<p class="muted" style="font-size:14px;margin-top:18px">This article is in preparation.</p></div>{art}</article>'''
    cards += "".join(f'<article class="card hover ins reveal" style="--d:{i % 3}"><p class="cat">{c}<span>Coming soon</span></p><h2 class="h3">{t}</h2><p>{d}</p><span class="link-arrow dim" aria-disabled="true">In preparation</span></article>' for i, (c, t, d) in enumerate(posts[1:]))
    body = page_hero("Insights", "Insights", ["Notes on building", "GTM infrastructure."],
                     "Practical writing on GTM engineering, AI-assisted outbound, deliverability and revenue operations — for teams who want to understand how the system works, not just buy activity.", ctas=False) + f'''
<section class="section" aria-label="Articles"><div class="wrap"><div class="ins-grid">{cards}</div>
<p class="note" style="margin-top:28px">Draft topics. Each card becomes a full article page once the content is written and approved.</p></div></section>
{final_section("insights-form")}'''
    page("insights.html", "GTM Engineering Insights: AI Outbound, Deliverability & RevOps | Tagthose GTM",
         "Insights from Tagthose GTM on GTM engineering, AI reply routing, ICP matching, deliverability, omnichannel orchestration and revenue operations.",
         body, "insights.html")

def build_contact():
    body = page_hero("Contact", "Contact", ["Let's look at your", "revenue motion."],
                     "Tell us about your team and what you want to improve. We'll come to the strategy call prepared.", ctas=False) + f'''
<section class="section" id="book" aria-labelledby="ct-h">
  <div class="wrap contact-grid">
    <div class="form-card reveal"><h2 class="h3" id="ct-h" style="font-size:26px;margin-bottom:6px">Qualification form</h2><p>Takes about two minutes. Fields marked * are required.</p>{form("contact-form")}</div>
    <aside class="card book-card reveal" style="--d:1" aria-labelledby="bk-h">
      <span class="ico">{icon("calendar", 21)}</span>
      <h2 class="h3" id="bk-h">Book a Strategy Call</h2>
      <p>Prefer to go straight to the calendar? Pick a time that works for your team.</p>
      {book_btn("contact-book")}
      <div class="config-hint" id="book-status" hidden>Online booking is being set up. Use the form and we'll come back to you with times.</div>
      <p hidden style="margin-top:16px;font-size:14.5px">Or email <a data-contact-email href="#" style="text-decoration:underline"></a></p>
      <ol class="next-steps"><li>We review your details and check fit.</li><li>We prepare questions specific to your motion.</li><li>A focused strategy call on where infrastructure helps most.</li><li>If there's a fit, a scoped proposal follows.</li></ol>
    </aside>
  </div>
</section>'''
    page("contact.html", "Book a Strategy Call | Tagthose GTM",
         "Talk to Tagthose GTM about enterprise outbound systems and GTM infrastructure. Share your context and book a strategy call.",
         body, "contact.html")

LEGAL = {
    "privacy.html": ("Privacy Policy", [
        ("Who we are", "This Privacy Policy explains how Tagthose GTM collects and uses personal information through this website. Registered company details and a contact address for privacy requests will be added here."),
        ("Information we collect", "When you submit the qualification form we collect the details you provide: name, work email, company, website, job title, company size, areas of interest and any additional context. If you accept analytics cookies, we collect usage data such as pages visited."),
        ("How we use it", "We use form details to respond to your enquiry and prepare for a strategy call. Analytics data helps us understand how the site is used."),
        ("Your rights", "Depending on where you are, you may have rights to access, correct or delete your information, or object to its use. Contact details for requests will be listed here."),
    ]),
    "terms.html": ("Terms of Service", [
        ("Use of this website", "This website provides information about Tagthose GTM's services. Content is provided for general information and may change without notice."),
        ("No offer or guarantee", "Nothing on this site is a binding offer or a guarantee of results. Services are provided under separate written agreements."),
        ("Intellectual property", "The site's content, design and wordmark belong to Tagthose GTM unless stated otherwise."),
        ("Contact", "Company and contact details will be added here."),
    ]),
    "cookies.html": ("Cookie Policy", [
        ("What we use", "This site uses a small amount of browser storage to remember your cookie choice. Analytics tools — such as Google Analytics, Google Tag Manager and the LinkedIn Insight Tag — load only if they are configured and you select Accept."),
        ("Your choice", "You can accept or decline analytics cookies in the banner. To change your choice, clear this site's storage in your browser and reload the page."),
        ("Third parties", "If enabled, analytics providers process data under their own policies. A full list of active cookies will be added once tracking is configured."),
    ]),
}

def build_legal():
    for fname, (title, secs) in LEGAL.items():
        inner = "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in secs)
        body = f'''<section class="page-hero" style="padding-bottom:48px"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{title}</span></nav><h1 class="h1" style="font-size:clamp(40px,5vw,64px)">{title}</h1></div></section>
<section class="section tight"><div class="wrap legal"><p class="note">Draft template — requires review by a qualified legal professional before publication.</p>{inner}</div></section>'''
        page(fname, f"{title} | Tagthose GTM", f"{title} for the Tagthose GTM website.", body, fname)

def build_404():
    body = f'''<section class="page-hero" style="min-height:70vh"><div class="hero-bg" aria-hidden="true"><div class="grid-lines"></div><div class="glow g1"></div></div><div class="wrap">
<span class="eyebrow">404</span><h1 class="h1">This route doesn't exist.</h1><p class="lead" style="margin:20px 0 30px">The page may have moved. Let's get you back into the system.</p>
<div class="cta-row"><a class="btn btn-primary" href="index.html">Back to home{ARR}</a><a class="btn btn-ghost" href="contact.html">Talk to Us</a></div></div></section>'''
    page("404.html", "Page not found | Tagthose GTM", "The page you were looking for could not be found.", body)

def build_meta():
    pages = ["", "solutions.html", "systems.html", "about.html", "insights.html", "contact.html", "privacy.html", "terms.html", "cookies.html"]
    urls = "".join(f"  <url><loc>{SITE_URL}/{p}</loc></url>\n" for p in pages)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT, "favicon.svg"), "w") as f:
        f.write(MARK.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_home(); build_solutions(); build_systems(); build_about(); build_insights(); build_contact(); build_legal(); build_404(); build_meta()
    print("built:", sorted(os.listdir(OUT)))
