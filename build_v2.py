#!/usr/bin/env python3
"""Draft 2 generator — Vertical-style light theme.

Reuses all copy and section data from build.py and overrides only the markup
that changes with the new look. Run:  python3 build_v2.py  -> writes ./site-v2
"""
import os, re, json, html
import build as b

b.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site-v2")
icon, ARR, ARR_DOWN, book_btn, ticks = b.icon, b.ARR, b.ARR_DOWN, b.book_btn, b.ticks

# ---------------------------------------------------------------- headline: two-tone lines + word blur reveal
def lines(*parts, tone=True):
    out, n = "", 0
    for li, p in enumerate(parts):
        words = re.split(r"(\s+)", p) if "<" not in p else [p]
        inner = ""
        for w in words:
            if not w.strip():
                inner += w
                continue
            inner += f'<span class="w" style="--i:{n}">{w}</span>'
            n += 1
        out += f'<span class="ln{" alt" if (tone and li % 2 == 1) else ""}">{inner}</span>'
    return out
b.lines = lines

# ---------------------------------------------------------------- page shell
def page(fname, title, desc, body, active="", ld=None):
    url = b.SITE_URL + "/" + ("" if fname == "index.html" else fname)
    lds = [b.ORG_LD] + (ld or [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    e = html.escape
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#fafafa">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{b.BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{b.SITE_URL}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@700,800&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@600;700;800&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="assets/css/style.css">
<script>document.documentElement.classList.add("js")</script>
{ld_html}
</head>
<body>
<div class="guides" aria-hidden="true"></div>
{b.header(active)}
<main id="main">
{body}
</main>
{b.footer()}
<script src="assets/js/config.js"></script>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(b.OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)
b.page = page

def header(active):
    cur = lambda h: ' aria-current="page"' if h == active else ""
    items = "".join(f'<li><a href="{h}"{cur(h)}>{t}</a></li>' for h, t in b.NAV)
    mob = "".join(f'<li><a href="{h}"{cur(h)}>{t}{icon("arrow", 18)}</a></li>' for h, t in b.NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="nav">
    {b.wordmark()}
    <nav aria-label="Primary"><ul class="nav-links">{items}</ul></nav>
    <div class="nav-cta">
      <a class="btn btn-primary btn-sm" href="contact.html" data-cta="nav-talk">Talk to Us</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-panel" aria-label="Open menu"><span></span></button>
    </div>
  </div>
  <div class="mobile-panel" id="mobile-panel">
    <ul>{mob}<li><a href="contact.html"{cur("contact.html")}>Contact{icon("arrow", 18)}</a></li></ul>
    {book_btn("mobile-menu")}
  </div>
</header>'''
b.header = header

# ---------------------------------------------------------------- hero product window (light)
def hero_os():
    rows = "".join(
        f'<li class="stage"><span class="node">{icon(i, 16)}</span><span><span class="stage-name">{n}</span>'
        f'<span class="stage-meta">{m}</span></span><span class="chip">Queued</span></li>' for i, n, m in b.HERO_STAGES)
    bars = "".join(f'<span>{n}<i style="--w:{w}%"></i></span>' for n, w in [("tier 1", 92), ("tier 2", 64), ("tier 3", 31)])
    return f'''<div class="hero-visual reveal" style="--d:4" role="img" aria-label="Illustration of the Tagthose GTM pipeline engine: ICP identification, account intelligence, contact enrichment, personalised outreach, AI reply classification, human sales handoff and qualified meetings.">
  <div class="float f1" aria-hidden="true"><span class="ic">{icon("target", 13, 2.2)}</span>Account matched to ICP</div>
  <div class="float f2" aria-hidden="true"><span class="ic">{icon("sparkles", 13, 2.2)}</span>Reply: Interested → AE</div>
  <div class="float f3" aria-hidden="true"><span class="ic">{icon("calendar", 13, 2.2)}</span>Meeting logged to CRM</div>
  <div class="os-win" aria-hidden="true">
    <div class="os-bar"><span class="os-dots"><i></i><i></i><i></i></span><span class="os-title">tagthose / pipeline-engine</span><span class="live">Live</span></div>
    <div class="os-body">
      <div class="os-main"><span class="pipe-flow"></span><ol class="pipe">{rows}</ol></div>
      <div class="os-side">
        <div class="mini"><div class="k"><span>account.fit</span><span>by tier</span></div><div class="bars">{bars}</div></div>
        <div class="mini"><div class="k"><span>replies.classified</span><span>sample</span></div>
          <div class="reply"><div class="r"><span>“Can we talk next week?”</span><b class="y">Interested</b></div>
          <div class="r"><span>“Loop in our RevOps lead”</span><b class="y">Referral</b></div>
          <div class="r"><span>“Not this quarter”</span><b class="n">Not now</b></div></div></div>
        <div class="mini"><div class="k"><span>current.task</span></div><div class="v" id="os-log">Matching accounts against ICP criteria</div></div>
      </div>
    </div>
    <div class="os-foot"><span>Routing: <b>AI + human review</b></span><span>Destination: <b>Your CRM</b></span></div>
  </div>
  <p class="os-note">Illustrative system view</p>
</div>'''

MARQUEE = [("target", "ICP intelligence"), ("server", "Outbound infrastructure"), ("mail", "Deliverability controls"), ("split", "AI reply routing"),
           ("share", "Omnichannel orchestration"), ("database", "Data enrichment"), ("shield", "Verification"), ("workflow", "CRM & RevOps automation"), ("users", "Human sales handoff")]

def marquee():
    items = "".join(f'<span>{icon(i, 16)}{t}</span>' for i, t in MARQUEE)
    return f'''<div class="marquee" aria-label="What the system covers"><p class="marquee-label">One connected system covering</p>
<div class="marquee-track">{items}{items.replace("<span>", '<span aria-hidden="true">')}</div></div>'''

def dark_band():
    return f'''<section class="dark-band section" aria-labelledby="band-h">
  <div class="wrap">
    <span class="badge-metal">{icon("layers", 14, 2)} Enterprise GTM infrastructure</span>
    <h2 class="h2 ln-group" id="band-h">{lines("Pipeline shouldn't depend on headcount.", "It should run on a system.")}</h2>
    <div class="pillars">
      <div class="reveal"><b>Right accounts</b><span>Targeting built on your real ICP and live buying signals</span></div>
      <div class="reveal" style="--d:1"><b>Real conversations</b><span>Coordinated outreach with clear, accountable sender identity</span></div>
      <div class="reveal" style="--d:2"><b>Human handoff</b><span>Qualified replies routed to the right rep, with context</span></div>
    </div>
  </div>
</section>'''

def process_section(sid="how-it-works"):
    icons = ["target", "search", "database", "mail", "sparkles", "users"]
    steps = "".join(
        f'<li class="pstep reveal" style="--d:{k % 3}"><div class="pc"><span class="pn">{n}</span><span class="wk">Stage {n}</span><h3>{t}</h3><p>{d}</p><div class="out">→ {o}</div></div></li>'
        for k, (n, t, d, o) in enumerate(b.PROC))
    return f'''<section class="section" id="{sid}" aria-labelledby="proc-h">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">How the system works</span>
      <h2 class="h2 ln-group" id="proc-h">{lines("From identifying the right accounts", "to creating real conversations.")}</h2>
      <p class="lead reveal">Six stages, one connected flow. Each stage produces a concrete output the next one depends on, so quality compounds instead of leaking between tools and teams.</p>
    </div>
    <div class="process"><div class="proc-line" aria-hidden="true"><i></i><b></b></div><ol class="proc-track" style="list-style:none;margin:0;padding:0">{steps}</ol></div>
  </div>
</section>'''
b.process_section = process_section

def why_section():
    rows = [
        ("Targeting", "Who you reach", "Scored against your ICP and live signals", "Lists built on titles and headcount"),
        ("Infrastructure", "How you send", "Dedicated, authenticated, monitored", "Shared domains, ad-hoc set-up"),
        ("Data", "What you send on", "Enriched and verified before use", "Unverified exports"),
        ("Channels", "How touchpoints connect", "Coordinated email, LinkedIn and CRM", "Each tool run separately"),
        ("Replies", "What happens to intent", "Classified and routed to the owning rep", "Waits in a shared inbox"),
        ("Handoff", "Who closes", "Human-led, with full context", "Rep starts from scratch"),
        ("Improvement", "How it gets better", "Outcomes feed back into ICP and messaging", "More volume when results dip"),
    ]
    body = "".join(
        f'<tr><td>{a}<small>{q}</small></td><td class="hl" data-l="Integrated GTM system"><span class="yes">{icon("check", 18, 2.4)}<span>{y}</span></span></td>'
        f'<td data-l="Disconnected outbound"><span class="no">{icon("x", 16, 2.4)}<span>{n}</span></span></td></tr>' for a, q, y, n in rows)
    return f'''<section class="section" id="why" aria-labelledby="why-h">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Why Tagthose GTM</span>
      <h2 class="h2 ln-group" id="why-h">{lines("Beyond campaigns.", "Into GTM infrastructure.")}</h2>
      <p class="lead reveal">The difference isn't more activity. It's whether outbound runs as disconnected tasks, or as one system that learns.</p>
    </div>
    <div class="cmp-table reveal"><table>
      <thead><tr><th scope="col"><span class="sr-only">Area</span></th><th scope="col" class="hl">Integrated GTM system</th><th scope="col">Disconnected outbound activity</th></tr></thead>
      <tbody>{body}</tbody></table></div>
  </div>
</section>'''
b.why_section = why_section

def faq_section():
    items = "".join(f'<details><summary><span>{q}</span><span class="pm" aria-hidden="true">{icon("plus", 14, 2.2)}</span></summary><div class="ans"><p>{a}</p></div></details>' for q, a in b.FAQ)
    return f'''<section class="section" id="faq" aria-labelledby="faq-h">
  <div class="wrap faq-wrap">
    <div class="sec-head"><span class="eyebrow">FAQ</span><h2 class="h2 ln-group" id="faq-h">{lines("Questions?", "We've got answers.")}</h2></div>
    <div class="faq reveal">{items}</div>
    <div class="faq-cta reveal">{book_btn("faq")}</div>
  </div>
</section>'''
b.faq_section = faq_section

def final_section(fid="home-form"):
    return f'''<section class="final-band" id="contact" aria-labelledby="final-h">
  <div class="wrap">
    <div class="final-head final">
      <span class="eyebrow" style="background:linear-gradient(180deg,#fff,#d9d9d9);color:#1c1c1c">Start the conversation</span>
      <h2 class="h2 ln-group" id="final-h">{lines("Your next stage of growth", "needs a better GTM system.")}</h2>
      <p class="lead reveal">Let's understand your current revenue motion and identify where intelligent GTM infrastructure can create meaningful opportunities.</p>
      <div class="cta-row reveal">{book_btn("final-cta", cls="btn btn-light")}<a class="btn btn-glass" href="systems.html" data-cta="final-systems">See how the system works</a></div>
    </div>
    <div class="qual-card reveal">
      <div class="qual-side">
        <svg class="mk" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#1c1c1c"/><circle cx="10.5" cy="10.5" r="3.2" fill="#c8f53c"/><circle cx="21.5" cy="10.5" r="1.8" fill="#c8f53c"/><path d="M10.5 21.5h5a6 6 0 0 0 6-6v-2.5" stroke="#c8f53c" stroke-width="3" fill="none" stroke-linecap="round"/></svg>
        <h3>Tagthose GTM: strategy call qualification</h3>
        <p>Tell us about your team. Takes about two minutes.</p>
        <ol><li>Share your motion, ICP and tools.</li><li>We review fit and prepare.</li><li>A focused strategy call on where infrastructure helps most.</li></ol>
      </div>
      <div class="qual-form-wrap">{b.form(fid)}</div>
    </div>
  </div>
</section>'''
b.final_section = final_section

def build_home():
    body = f'''<section class="hero" aria-labelledby="hero-h">
  <div class="wrap">
    <div class="hero-copy">
      <span class="eyebrow">Built for high-growth &amp; enterprise teams</span>
      <h1 class="h1 ln-group" id="hero-h">{lines("Your next growth engine isn't another sales hire.", "It's a smarter GTM system.")}</h1>
      <p class="lead reveal" style="--d:2">Tagthose GTM builds intelligent outbound infrastructure for ambitious B2B companies, combining precision targeting, AI-powered orchestration, verified data and scalable engagement systems to create more qualified conversations.</p>
      <div class="cta-row reveal" style="--d:3">{book_btn("hero")}<a class="btn btn-ghost" href="#solutions" data-cta="hero-explore">Explore Our Systems{ARR_DOWN}</a></div>
      <p class="hero-micro reveal" style="--d:4">{icon("building", 15)} Designed for companies with 100+ employees.</p>
    </div>
    {hero_os()}
    {marquee()}
  </div>
</section>
{dark_band()}
{b.problem_section()}
{b.solutions_section()}
{process_section()}
{b.systems_section()}
{b.trust_section()}
{b.audience_section()}
{b.cases_section()}
{why_section()}
{faq_section()}
{final_section()}'''
    page("index.html", "Tagthose GTM | Enterprise GTM Infrastructure & AI Outbound Systems",
         "Tagthose GTM builds enterprise GTM infrastructure — ICP intelligence, outbound infrastructure, AI reply routing and RevOps automation that turn outbound into qualified pipeline.",
         body, "", [b.FAQ_LD])
b.build_home = build_home

if __name__ == "__main__":
    os.makedirs(b.OUT, exist_ok=True)
    b.build_home(); b.build_solutions(); b.build_systems(); b.build_about(); b.build_insights(); b.build_contact(); b.build_legal(); b.build_404(); b.build_meta()
    print("built:", sorted(os.listdir(b.OUT)))
