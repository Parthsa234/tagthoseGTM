"""All site copy and structured content for Tagthose GTM.

Rules for editing this file:
  * Never add proof here (client names, logos, metrics, quotes). Proof lives in data/proof.json.
  * An FAQ answer set to None is an unknown business fact (TODO). It is omitted from the page and
    from FAQPage JSON-LD until it is filled in, so nothing unverified is published.
"""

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
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "trend": '<path d="M22 7 13.5 15.5 8.5 10.5 2 17"/><path d="M16 7h6v6"/>',
    "chart": '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
    "building": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8"/>',
    "alert": '<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>',
    "play": '<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4Z"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
}

POSITIONING = "We build and run the outbound system that books qualified meetings into your CRM, without adding SDR headcount."

PRIMARY_CTA = "Book a pipeline audit"
SECONDARY_CTA = "See how it works"

# Three factual operating promises shown when proof.json has no logos/metrics.
PROMISES = [
    ("server", "Separate sending domains", "Your main domain is never used for cold outreach."),
    ("eye", "Every reply reviewed", "Replies are checked before they reach your reps."),
    ("key", "You own everything", "The domains, data and workflows stay yours."),
]

# ---------------------------------------------------------------- homepage: problem (keep 4 visual cards)
PROBLEMS = [
    ("Your tools don't talk to each other", "CRM, sequencer, enrichment and inbox run separately, so nobody sees where meetings are lost.", "frag"),
    ("You're emailing the wrong accounts", "Lists built on title and headcount alone burn domain reputation on accounts that will never buy.", "icp"),
    ("Channels collide instead of compounding", "Email and LinkedIn run on separate calendars, so prospects get mixed signals or double touches.", "chan"),
    ("Positive replies wait too long", "An interested reply left 1–3 days in a shared inbox is often a meeting you never get.", "slow"),
]

# ---------------------------------------------------------------- services (6 modules -> /services/<slug>)
SERVICES = [
    dict(slug="icp-intelligence", icon="target", viz="fit", short="ICP Intelligence",
         name="ICP Intelligence & Account Targeting",
         outcome="Know exactly which accounts to contact, and why, before a single email goes out.",
         title="ICP Definition & B2B Account Targeting | Tagthose",
         desc="We define your ICP with your sales team and build a tiered, scored account list from firmographic, technographic and intent signals.",
         keyword="B2B account targeting",
         problem="Most outbound lists are built from job titles and headcount filters. The result: high activity, low reply quality, and domains burned on accounts that were never going to buy.",
         build=["ICP definition workshop with your sales lead and leadership", "Tiered account scoring you can inspect and adjust", "Signal monitoring: hiring, funding, tech changes and other triggers", "Exclusion lists for customers, partners and open opportunities"],
         deliverables=["Written ICP document with tier definitions", "Scored, tiered account list", "Exclusion and suppression lists", "Signal sources documented for your team"],
         faq=[("Do you use our CRM data to define the ICP?", "Yes, where you give us access. Closed-won and closed-lost history is the most reliable starting point, and we combine it with your sales team's judgement in the workshop."),
              ("Can we change the tiers later?", "Yes. The scoring model is documented and adjustable, and we revisit it as reply and meeting data comes in."),
              ("Is this useful if we already have a list?", "Usually. We score your existing list against the ICP and flag accounts to drop before they cost you sending reputation.")],
         related=["data-enrichment", "outbound-infrastructure"]),
    dict(slug="outbound-infrastructure", icon="server", viz="infra", short="Outbound Infrastructure",
         name="Cold Email Infrastructure & Deliverability",
         outcome="Land in the inbox on separate, authenticated domains, without risking your main one.",
         title="Cold Email Infrastructure Setup & Deliverability | Tagthose",
         desc="Separate sending domains, SPF/DKIM/DMARC, mailbox warm-up and volume pacing, set up and monitored so cold email lands in the inbox.",
         keyword="cold email infrastructure setup",
         problem="Cold email sent from your primary domain, or from mailboxes with no authentication or warm-up, ends up in spam and can drag down the deliverability of your everyday company email.",
         build=["Separate sending domains and mailbox architecture", "SPF, DKIM and DMARC authentication on every domain", "Inbox warm-up, volume pacing and health monitoring", "Clear, real sender identity on every message"],
         deliverables=["Sending domains registered in your name", "Authenticated mailboxes (SPF, DKIM, DMARC)", "Warm-up schedule and sending limits", "Health monitoring and a written runbook"],
         faq=[("Will this affect our main company domain?", "No. Cold outreach runs on separate sending domains, so your primary domain, and the email your team sends every day, is kept out of it."),
              ("Who owns the sending domains?", "You do. Domains and mailboxes are registered to your company, so they stay with you if we stop working together."),
              ("Do we still need warm-up if our domains are already set up?", "New or quiet mailboxes do. We check your existing set-up first and only rebuild what fails authentication or health checks.")],
         related=["ai-reply-routing", "omnichannel"]),
    dict(slug="ai-reply-routing", icon="split", viz="route", short="AI Reply Routing",
         name="AI Reply Routing",
         outcome="Every reply classified and the interested ones in front of the right rep, fast.",
         title="AI Reply Routing for Outbound Sales | Tagthose",
         desc="Replies classified as Interested, Referral, Not now or OOO, reviewed by a person and routed to the owning rep with context in your CRM.",
         keyword="AI reply routing",
         problem="Positive replies sit in a shared inbox next to out-of-office messages and unsubscribes. By the time someone notices, the prospect has moved on.",
         build=["Reply categories matched to your process: Interested, Referral, Not now, OOO, Opt-out", "Routing rules by territory, segment or account owner", "Human review for edge cases and high-value accounts", "Opt-outs suppressed across every campaign"],
         deliverables=["Reply taxonomy agreed with sales", "Routing rules live in your stack", "Human review queue", "Suppression list synced across channels"],
         faq=[("Does AI reply to prospects on our behalf?", "No. AI classifies and routes replies. People review them, and your reps own the conversation."),
              ("What happens to referrals?", "Referral replies are routed with the referred contact's details so the owning rep can follow up with context."),
              ("How are unsubscribes handled?", "Opt-out replies are suppressed across all channels and future campaigns.")],
         related=["revops-automation", "outbound-infrastructure"]),
    dict(slug="omnichannel", icon="share", viz="omni", short="Omnichannel Outreach",
         name="Omnichannel Outreach Orchestration",
         outcome="Email and LinkedIn touchpoints that build on each other instead of colliding.",
         title="Omnichannel Outbound: Email + LinkedIn | Tagthose",
         desc="Coordinated email and LinkedIn sequences with shared timing, consistent messaging and every touch written back to your CRM.",
         keyword="omnichannel outbound",
         problem="When email and LinkedIn are run by different people or tools, prospects get mixed messages, duplicate touches, or nothing at the right moment.",
         build=["Channel sequencing based on prospect behaviour", "Shared timing so touchpoints don't collide", "Consistent messaging across channels", "Every touch written back to your CRM"],
         deliverables=["Multichannel sequence map", "Live sequences on approved channels", "CRM activity sync", "Playbook for your reps"],
         faq=[("Which channels do you run?", "Email and LinkedIn are the core. Other channels can be added where they suit your market and your team approves them."),
              ("Do you automate LinkedIn?", "We work within each platform's terms. Where a step needs a person, it is assigned to one."),
              ("Will our reps see the activity?", "Yes. Activity is written back to your CRM so reps see the full history before a call.")],
         related=["ai-reply-routing", "icp-intelligence"]),
    dict(slug="data-enrichment", icon="database", viz="rec", short="Data Enrichment",
         name="Data Enrichment & Verification",
         outcome="Verified contacts and useful account context, so every send is to a real person.",
         title="B2B Data Enrichment & Email Verification | Tagthose",
         desc="Waterfall enrichment across several sources, email and role verification before activation, and account research for relevant outreach.",
         keyword="B2B data enrichment",
         problem="Unverified data means bounces, wrong people and generic messages. Bounces damage sender reputation; wrong contacts waste every touch that follows.",
         build=["Waterfall enrichment across multiple data sources", "Email and role verification before activation", "Account research summaries for relevant messaging", "Hygiene rules that keep bad records out of your CRM"],
         deliverables=["Verified contact records", "Account research fields", "Data hygiene rules", "Enrichment workflow your team can run"],
         faq=[("Which data providers do you use?", "We choose providers per market and confirm them with you during scoping, then combine sources so one gap doesn't leave a record empty."),
              ("Do you verify emails before sending?", "Yes. Records that fail verification are kept out of sequences."),
              ("Can you clean our existing CRM data?", "Yes, as part of this module: deduplication, verification and hygiene rules for new records.")],
         related=["icp-intelligence", "revops-automation"]),
    dict(slug="revops-automation", icon="workflow", viz="crm", short="RevOps Automation",
         name="CRM Handoff & RevOps Automation",
         outcome="Qualified meetings and full context land in your CRM, with reporting you can trust.",
         title="CRM Handoff & RevOps Automation for Outbound | Tagthose",
         desc="Lead routing, qualification criteria, CRM handoff and pipeline reporting connected into one documented process your team owns.",
         keyword="RevOps automation",
         problem="Even good outbound fails at the handoff: meetings booked without context, leads routed to the wrong rep, and reporting nobody trusts.",
         build=["Lead and account routing logic", "Qualification and handoff criteria agreed with sales", "Pipeline and activity reporting", "Documentation your team can own"],
         deliverables=["Routing and qualification rules", "CRM handoff with context fields", "Weekly pipeline report", "Process documentation"],
         faq=[("Which CRMs do you work with?", "We design around your CRM as the system of record and confirm the specific integration during scoping, after reviewing your set-up and the access available."),
              ("Can you fix our reporting without the rest?", "Yes. This module can be scoped on its own."),
              ("Who maintains the workflows afterwards?", "Your team, with our documentation, or us on a Build + run engagement.")],
         related=["ai-reply-routing", "data-enrichment"]),
]
SERVICE_BY_SLUG = {s["slug"]: s for s in SERVICES}
# old solutions.html anchors -> new service slugs (client-side redirect on /services)
LEGACY_ANCHORS = {"icp-intelligence": "icp-intelligence", "outbound-infrastructure": "outbound-infrastructure",
                  "ai-reply-routing": "ai-reply-routing", "omnichannel": "omnichannel",
                  "data-enrichment": "data-enrichment", "revops": "revops-automation"}

# ---------------------------------------------------------------- 4-step process
PROCESS = [
    ("target", "Define & target", "Agree your ICP with sales and build a scored account list.", "ICP document + tiered account list"),
    ("server", "Build infrastructure", "Set up separate domains, SPF/DKIM/DMARC and inbox warm-up.", "Authenticated, warmed sending domains"),
    ("split", "Launch & route replies", "Run sequences; classify every reply and route the interested ones.", "Meetings and context in your CRM"),
    ("chart", "Report & improve", "Review replies and meetings weekly; tune targeting and messaging.", "Weekly report + change log"),
]

# ---------------------------------------------------------------- tech stack layers (systems page only)
LAYERS = [
    ("layer-data", "Data layer", "Foundation", ["Account intelligence", "Contact enrichment", "Data verification", "ICP signals"],
     dict(k="Layer 1 · Data", t="Clean, verified inputs", d="Everything downstream depends on the data that enters the system. This layer assembles account and contact data, verifies it and keeps ICP signals current.",
          p=["Multi-source enrichment, verified before use", "Signals mapped to your ICP tiers", "Hygiene rules that stop bad records reaching sequences"])),
    ("layer-intel", "Intelligence layer", "Decisioning", ["Reply classification", "Intent analysis", "Lead prioritisation", "Personalisation"],
     dict(k="Layer 2 · Intelligence", t="AI-assisted judgement, with people in the loop", d="Models classify replies, read intent and rank accounts. Edge cases and high-value accounts go to a person, not to automation.",
          p=["Reply classification: Interested, Referral, Not now, OOO", "Prioritisation rules your team can read and change", "Personalisation grounded in verified account context"])),
    ("layer-orch", "Orchestration layer", "Execution", ["Email workflows", "LinkedIn steps", "CRM sync", "Routing"],
     dict(k="Layer 3 · Orchestration", t="Coordinated execution across channels", d="Workflows decide what happens next, on which channel and when, and keep your CRM as the system of record.",
          p=["Sequenced touchpoints across approved channels", "Two-way sync of activity and status with your CRM", "Routing by owner, territory or segment"])),
    ("layer-rev", "Revenue layer", "Outcomes", ["Qualified meetings", "Sales handoff", "Pipeline visibility", "Reporting"],
     dict(k="Layer 4 · Revenue", t="Meetings your sales team can act on", d="The system exists to hand qualified, context-rich conversations to people, and to show leadership what is working.",
          p=["Handoff with account and conversation context", "Pipeline and stage visibility", "Reporting that feeds back into targeting and messaging"])),
]

# ---------------------------------------------------------------- trust
TRUST_ALL = [
    ("server", "Separate, authenticated infrastructure", "Dedicated sending domains, separate from your primary domain, with SPF, DKIM and DMARC configured and mailbox health monitored."),
    ("user", "Transparent sender identity", "Every message comes from a real, named sender at your company. No disguised identities."),
    ("ban", "Opt-out & suppression", "Opt-out requests are honoured and suppressed across every channel and future campaign."),
    ("eye", "Human oversight", "People review edge-case replies, key accounts and anything that needs judgement."),
    ("database", "Responsible data handling", "Data is collected for a defined business purpose, kept to what the workflow needs and handled under agreed access rules."),
    ("key", "Permission-aware workflows", "Automations act only within the permissions your team grants, in the tools you approve."),
    ("lock", "Access management", "Role-based access to systems and credentials, reviewed with your team and revoked when no longer needed."),
    ("mail", "Paced sending", "Volumes ramp gradually and stay within limits that protect inbox placement."),
]
TRUST_HOME = TRUST_ALL[:4]
DISCLAIMER = "These describe how we design and operate systems. They are not legal advice or a certification. We work with your legal, security and compliance teams to align each programme with the rules that apply to you."

# ---------------------------------------------------------------- audience (driven by MIN_COMPANY_SIZE)
def audience(min_size):
    return [
        ("trend", "SCALING PAST FOUNDER-LED SALES", "Your first outbound engine, built properly",
         ["Founder still closing most deals", "A sales hire or two ready for meetings", f"{min_size}+ employees with a proven offer"]),
        ("chart", "SALES TEAMS THAT NEED MORE PIPELINE", "More meetings from the team you have",
         ["Reps with capacity for more meetings", "Outbound running, but leaking", "No appetite for more SDR headcount"]),
        ("building", "MULTI-TEAM REVENUE ORGS", "One system across segments and regions",
         ["Several segments, regions or BUs", "Brand-risk and governance requirements", "CRM as the system of record"]),
    ]

NOT_FIT = [
    "You don't yet have a defined offer that customers have paid for",
    "Nobody on your side can take and run the meetings we book",
    "You want a one-off list blast rather than a system",
    "You need guaranteed volume regardless of fit or deliverability",
]

# ---------------------------------------------------------------- comparison
COMPARE_COLS = ["Tagthose", "Hiring 2 SDRs", "Typical lead-gen agency", "DIY tools"]
def compare_rows(cfg):
    weeks = cfg.get("LIVE_IN_WEEKS")
    t_first = f"System live in {weeks} weeks" if weeks else "After domain warm-up, with a dated plan from the audit"
    costs = [e for e in cfg.get("ENGAGEMENTS", []) if e.get("from")]
    t_cost = ("From " + min((e["from"] for e in costs), key=len) + "/month") if (cfg.get("PRICING_PUBLIC") and costs) else "Fixed quote after the audit"
    return [
        ("Time to first meetings", [t_first, "Hiring, onboarding and ramp first", "Quick start on their infrastructure", "Depends on your team's spare time"]),
        ("Monthly cost", [t_cost, "Two salaries, tools and management time", "Retainer, often per meeting", "Tool subscriptions plus your time"]),
        ("Who owns domains and data", ["You do", "You do", "Often the agency", "You do"]),
        ("Reply handling", ["Classified and routed to the owning rep", "Manual, depends on the rep", "Varies; often forwarded in batches", "Shared inbox, manual"]),
        ("Deliverability risk", ["Low: separate, authenticated, monitored domains", "Depends on who sets it up", "Shared infrastructure, little visibility", "High without SPF/DKIM/DMARC and warm-up"]),
        ("When you stop", ["You keep domains, data and workflows", "Knowledge leaves with the people", "Pipeline stops; assets may stay with them", "You keep the tools you pay for"]),
    ]

# ---------------------------------------------------------------- FAQ (homepage). None = TODO, omitted until filled.
def home_faq(cfg):
    weeks = cfg.get("LIVE_IN_WEEKS")
    mins = cfg.get("AUDIT_MINUTES") or 20
    priced = [e for e in cfg.get("ENGAGEMENTS", []) if e.get("from")]
    cost = (" ".join(f'{e["name"]} starts from {e["from"]}.' for e in priced) + " Exact scope is quoted after the audit."
            if cfg.get("PRICING_PUBLIC") and priced else
            "It depends on scope: a single module costs less than a full build-and-run engagement. We give you a fixed quote after the audit call, before you commit to anything.")
    speed = (f"The system is typically live in {weeks} weeks. New sending domains need warm-up before volume ramps, so meetings follow once sequences are running."
             if weeks else
             "New sending domains need a warm-up period before volume can ramp, so meetings aren't instant. You get a dated plan for your situation after the audit.")
    return [
        ("How much does it cost?", cost),
        ("How fast do we see meetings?", speed),
        ("Do you guarantee meetings?", None),  # TODO business policy: guarantee or not, and terms
        ("Who owns the domains, data and workflows if we stop?", "You do. Sending domains, mailboxes, data and workflows are set up in your name and your accounts, and stay with you."),
        ("Will this hurt our main domain?", "No. Cold outreach runs on separate sending domains with SPF, DKIM and DMARC and a warm-up period. Your primary domain isn't used for cold email."),
        ("Which CRMs do you work with?", "We build around your CRM as the system of record and confirm the specific integration during scoping, after we've reviewed your set-up and access."),
        ("How much time does our team need to put in?", "Expect an ICP workshop, approval of messaging, access to your tools and someone to take the meetings. We handle the build and, on Build + run, the day-to-day."),
        ("What does the audit call cover?", f"In {mins} minutes we review your current outbound, deliverability and reply flow. You leave with a prioritised fix list, whether or not you work with us."),
    ]

def faq_items(items):
    """Drop TODO (None) answers."""
    return [(q, a) for q, a in items if a]

# ---------------------------------------------------------------- audit call bullets
def audit_bullets(cfg):
    out = ["We review your current outbound, deliverability and reply flow.",
           "You leave with a prioritised fix list.",
           "No obligation, and no pitch deck."]
    return out

ROLES = ["Founder / CEO", "VP / Head of Sales", "Head of Growth / Marketing", "RevOps / Sales Ops", "SDR / BDR manager", "Other"]
GOALS = [("meetings", "More qualified meetings"), ("deliverability", "Fix deliverability"), ("replies", "Reply handling"),
         ("crm", "CRM & RevOps cleanup"), ("unsure", "Not sure yet")]

# ---------------------------------------------------------------- landing pages
LPS = {
    "pipeline-audit": dict(
        title="Free Outbound Teardown | Tagthose GTM",
        desc="We review your domains, sequences and reply handling and send a prioritised fix list. Free, no obligation.",
        eyebrow="Free outbound teardown",
        sub="We review your sending domains, sequences and reply handling and send you a prioritised fix list within {turn}.",
        pains=["Replies land, but meetings don't follow", "Open and reply rates dropping with no clear reason", "Nobody owns the gap between outbound and the CRM"],
        inside_h="What's in the teardown",
        inside=[("server", "Domain & deliverability check", "SPF, DKIM, DMARC, sending domains and mailbox health."),
                ("mail", "Sequence review", "Targeting, copy and cadence against your ICP."),
                ("split", "Reply-handling review", "How fast interested replies reach a rep, and what gets lost."),
                ("file", "Prioritised fix list", "What to fix first, written up and sent to you.")],
        faq=["What does the audit call cover?", "Will this hurt our main domain?", "Who owns the domains, data and workflows if we stop?", "How much does it cost?"],
        step1_only=True,
        form_title="Get your free teardown",
        cta="Get my free teardown"),
    "cold-email-deliverability": dict(
        title="Cold Email Deliverability & Infrastructure | Tagthose",
        desc="Separate sending domains, SPF/DKIM/DMARC, inbox warm-up and monitoring, set up so your cold email lands in the inbox.",
        eyebrow="Cold email infrastructure",
        sub="Separate sending domains, SPF/DKIM/DMARC, inbox warm-up and health monitoring, set up and run so your outbound lands in the inbox and your main domain stays clean.",
        pains=["Cold email landing in spam or promotions", "Outreach sent from your main company domain", "No warm-up, no monitoring, no idea why replies dropped"],
        inside_h="What we set up",
        inside=[("server", "Separate sending domains", "Registered to you, never your primary domain."),
                ("shield", "SPF, DKIM and DMARC", "Authentication configured and checked on every domain."),
                ("clock", "Warm-up and pacing", "Volumes ramp gradually within safe limits."),
                ("eye", "Health monitoring", "Mailbox health watched, with a runbook for issues.")],
        faq=["Will this hurt our main domain?", "Who owns the domains, data and workflows if we stop?", "How fast do we see meetings?", "How much does it cost?"],
        step1_only=False,
        form_title="Book a deliverability audit",
        cta=PRIMARY_CTA,
        service="outbound-infrastructure"),
    "ai-sdr-alternative": dict(
        title="AI SDR & Appointment Setting Alternative | Tagthose",
        desc="Instead of renting an agency or an AI SDR seat, get an outbound system you own: targeting, sending, reply routing and CRM handoff.",
        eyebrow="AI SDR alternative",
        sub="Instead of renting an agency or an AI SDR seat, we build the outbound system in your accounts: targeting, deliverability-safe sending, reply routing and CRM handoff. You keep all of it.",
        pains=["Agency pipeline stops the day the retainer does", "AI SDR tools send volume, but who owns the domains and data?", "Replies need a person's judgement before they reach your reps"],
        inside_h="What you own at the end",
        inside=[("target", "Your ICP and account list", "Documented, scored and adjustable."),
                ("server", "Your sending domains", "Authenticated and warmed, registered to you."),
                ("split", "Your reply routing", "Interested, Referral, Not now, OOO, routed to reps."),
                ("workflow", "Your CRM workflows", "Handoff, reporting and documentation.")],
        faq=["Who owns the domains, data and workflows if we stop?", "How much does it cost?", "How much time does our team need to put in?", "What does the audit call cover?"],
        step1_only=False,
        form_title="Book a pipeline audit",
        cta=PRIMARY_CTA),
}
