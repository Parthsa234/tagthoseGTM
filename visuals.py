"""Decorative product/diagram visuals (illustrative, not client data)."""
from content import ICONS


def icon(name, size=20, sw=1.8, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


HERO_STAGES = [
    ("target", "External ICP Mapping", "independent research · zero CRM data"),
    ("shield", "Neutral Brand Setup", "separate entity · isolated domains"),
    ("linkedin", "LinkedIn Outbound", "decision-maker outreach · non-corporate"),
    ("mail", "Email Outbound", "authenticated separate domains"),
    ("eye", "SQL Qualification", "human-vetted intent & ICP fit"),
    ("users", "Handoff to your AEs", "AEs call · book · close"),
]


def problem_demo(kind):
    if kind == "frag":
        tools = [("Recruiting", 8, 18), ("Onboarding", 58, 12), ("Ramp time", 14, 64), ("Management", 62, 60), ("SDR Seats", 38, 38)]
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
        lanes = [("LinkedIn", [(4, 14), (40, 10), (70, 12)]), ("Email", [(20, 12), (28, 9), (78, 14)]), ("CRM Gate", [(55, 22)])]
        out = ""
        for n, bs in lanes:
            out += f'<div class="lane"><span>{n}</span><span class="track">' + "".join(f'<b style="left:{l}%;width:{w}%"></b>' for l, w in bs) + "</span></div>"
        return f'<div class="d-chan">{out}</div>'
    return '''<div class="d-slow">
<div class="msg"><span>“Send me some info for later”</span><span class="age">Not SQL-vetted</span></div>
<div class="msg stale"><span>“Wrong department — try ops”</span><span class="age">Unqualified</span></div>
<div class="msg"><span>“Open to exploring this next week”</span><span class="age">Qualified SQL</span></div></div>'''


def sol_viz(kind):
    if kind == "fit":
        rows = [("enterprise-saas.co", 92), ("fintech-platform.io", 86), ("logistics-group.com", 78), ("retail-chain.com", 34), ("agency-studio.net", 18)]
        r = "".join(f'<div class="row{" low" if s < 50 else ""}" style="--i:{i}"><span>{n}</span><span class="bar"><i style="--w:{s}%;--i:{i}"></i></span><span class="sc">{s}</span></div>' for i, (n, s) in enumerate(rows))
        return f'<span class="viz-tag">external fit · sample</span><div class="v-fit">{r}</div>'
    if kind == "infra":
        cells = "".join(f'<i class="{"w" if k in (5, 17, 26) else ""}" style="--i:{k}"></i>' for k in range(32))
        return f'<span class="viz-tag">isolated domains · sample</span><div class="v-infra">{cells}</div><div class="v-legend"><span><i></i>Healthy</span><span><i class="w"></i>Warming</span></div>'
    if kind == "route":
        lanes = [("Qualified SQL", True, 3), ("Not now", False, 2), ("Referral", True, 1), ("Out of office", False, 2)]
        out = "".join(f'<div class="lane{" hot" if h else ""}"><div class="lane-h">{n}</div>' + "".join(f'<span class="r" style="width:{90 - j * 22}%;animation-delay:{j * .2 + .1}s"></span>' for j in range(c)) + "</div>" for n, h, c in lanes)
        return f'<div class="v-route">{out}</div>'
    if kind == "omni":
        return '''<div class="v-omni"><svg viewBox="0 0 360 200" aria-hidden="true">
<path class="conn" d="M60 60 C 110 60, 110 140, 160 140"/><path class="conn" d="M200 140 C 250 140, 250 60, 300 60"/>
<rect class="step" x="18" y="40" width="86" height="40" rx="10"/><text class="lbl" x="61" y="65" text-anchor="middle">LinkedIn</text>
<rect class="step" x="132" y="120" width="96" height="40" rx="10"/><text class="lbl" x="180" y="145" text-anchor="middle">Email</text>
<rect class="step" x="256" y="40" width="86" height="40" rx="10"/><text class="lbl" x="299" y="65" text-anchor="middle">AE Handoff</text>
<circle class="dot" r="4"><animateMotion dur="3.2s" repeatCount="indefinite" path="M60 60 C 110 60, 110 140, 160 140 L 200 140 C 250 140, 250 60, 300 60"/></circle>
<text class="lbl" x="180" y="30" text-anchor="middle" style="fill:#5b6474">neutral brand · SQL handoff</text></svg></div>'''
    if kind == "rec":
        fields = [("company", 70), ("industry", 54), ("headcount", 38), ("role", 62), ("email", 76)]
        out = "".join(f'<div class="f" style="--i:{i}"><span>{n}</span><span class="val" style="--w:{w}%;--i:{i}"></span>{icon("check", 14, 2.4)}</div>' for i, (n, w) in enumerate(fields))
        return f'<span class="viz-tag">external record · verified</span><div class="v-rec">{out}</div>'
    cols = [("Screened", 3), ("SQL Fit", 2), ("AE Handoff", 2), ("AE Call", 1)]
    out = "".join(f'<div class="col"><div class="col-h">{n}</div>' + "".join(f'<span class="deal{" mv" if (ci == 1 and j == 0) else ""}"></span>' for j in range(c)) + "</div>" for ci, (n, c) in enumerate(cols))
    return f'<span class="viz-tag">ae handoff · sample</span><div class="v-crm">{out}</div>'


def hero_os():
    rows = "".join(
        f'<li class="stage"><span class="node">{icon(i, 16)}</span><span><span class="stage-name">{n}</span>'
        f'<span class="stage-meta">{m}</span></span><span class="chip">Queued</span></li>' for i, n, m in HERO_STAGES)
    bars = "".join(f'<span>{n}<i style="--w:{w}%"></i></span>' for n, w in [("tier 1", 92), ("tier 2", 64), ("tier 3", 31)])
    return f'''<div class="hero-visual" role="img" aria-label="Illustrative workflow of Tagthose GTM: external ICP mapping, neutral brand setup, LinkedIn outbound, email outbound, SQL qualification, and handoff to your AEs.">
  <div class="float f1" aria-hidden="true"><span class="ic">{icon("lock", 13, 2.2)}</span>Zero CRM or data access</div>
  <div class="float f2" aria-hidden="true"><span class="ic">{icon("users", 13, 2.2)}</span>SQL ready → Handoff to your AEs</div>
  <div class="os-win" aria-hidden="true">
    <div class="os-bar"><span class="os-dots"><i></i><i></i><i></i></span><span class="os-title">tagthose / sql-pipeline</span><span class="live">Insulated</span></div>
    <div class="os-body">
      <div class="os-main"><span class="pipe-flow"></span><ol class="pipe">{rows}</ol></div>
      <div class="os-side">
        <div class="mini"><div class="k"><span>external.icp</span><span>no CRM data</span></div><div class="bars">{bars}</div></div>
        <div class="mini"><div class="k"><span>sql.triage</span><span>sample</span></div>
          <div class="reply"><div class="r"><span>“Open to exploring this next week”</span><b class="y">Qualified SQL</b></div>
          <div class="r"><span>“Looping in our VP of Ops”</span><b class="y">Referral</b></div>
          <div class="r"><span>“Revisit next quarter”</span><b class="n">Not now</b></div></div></div>
        <div class="mini"><div class="k"><span>current.stage</span></div><div class="v" id="os-log">Mapping target accounts externally</div></div>
      </div>
    </div>
    <div class="os-foot"><span>Operation: <b>Separate neutral brand</b></span><span>Final stage: <b>Handoff to your AEs</b></span></div>
  </div>
  <p class="os-note">Illustrative workflow view</p>
</div>'''
