"""Decorative product/diagram visuals (illustrative, not client data). Extracted from the original generator."""
from content import ICONS

def icon(name, size=20, sw=1.8, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')

HERO_STAGES = [
    ("target", "ICP Targeting", "firmographic · technographic · intent"),
    ("database", "Contact Verification", "verified roles · validated emails"),
    ("mail", "Deliverability-safe Sending", "separate domains · SPF/DKIM/DMARC"),
    ("sparkles", "Reply Classification", "Interested · Referral · Not now · OOO"),
    ("users", "Rep Handoff", "routed to the owning rep with context"),
    ("calendar", "Meeting in CRM", "booked · logged · reported"),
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

def hero_os():
    rows = "".join(
        f'<li class="stage"><span class="node">{icon(i, 16)}</span><span><span class="stage-name">{n}</span>'
        f'<span class="stage-meta">{m}</span></span><span class="chip">Queued</span></li>' for i, n, m in HERO_STAGES)
    bars = "".join(f'<span>{n}<i style="--w:{w}%"></i></span>' for n, w in [("tier 1", 92), ("tier 2", 64), ("tier 3", 31)])
    return f'''<div class="hero-visual" role="img" aria-label="Illustrative view of a Tagthose outbound system: ICP targeting, contact verification, deliverability-safe sending, reply classification, rep handoff and a meeting logged in the CRM.">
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
