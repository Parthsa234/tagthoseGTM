"""All site copy and structured content for Tagthose GTM.

Rules for editing this file:
  * Never add proof here (client names, logos, metrics, quotes). Proof lives in data/proof.json.
  * An FAQ answer set to None is an unknown business fact (TODO). It is omitted from the page and
    from FAQPage JSON-LD until it is filled in, so nothing unverified is published.
  * Never mention sending volume, emails/day, mailbox counts, or daily outreach limits.
  * Never mention shadow profiles, legal immunity, or absolute anonymity guarantees.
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

POSITIONING = (
    "Tagthose GTM builds additional outbound pipeline for established B2B sales teams through LinkedIn and email outreach—operating independently from your primary brand, domain, CRM, and internal data, with qualified leads passed directly to your AEs."
)

PRIMARY_CTA = "Book a 20-min pipeline audit"
BOOKING_LEAD = "Twenty minutes. We look at your ICP, SDR coverage and AE capacity, then tell you honestly whether this fits."
SECONDARY_CTA = "See how it works"

# Hero sub-headline: one idea per clause, ~25 words (was 52).
HERO_SUB = "We run LinkedIn and email outbound under a separate, neutral brand. Qualified SQLs go straight to your AEs. No CRM access, no extra SDR headcount."

# Mandatory three hero value propositions.
PROMISES = [
    ("lock", "No access to your CRM or internal data needed", "Outreach operates independently without connecting to your CRM or internal data."),
    ("shield", "Outreach runs under a separate, neutral brand, never in your company's name", "Never from your primary corporate domain or your leadership profiles."),
    ("users", "Qualified leads go straight to your AEs to call, book and close", "Your Account Executives own the conversation from the first call."),
]

# ---------------------------------------------------------------- homepage: core offer (ONLY LinkedIn + Email)
CORE_OFFER = [
    dict(
        icon="linkedin",
        name="LinkedIn Outbound",
        outcome="Executive and buying-committee outreach run outside your corporate profiles, delivering vetted SQLs straight to your AEs.",
        points=[
            "Independent operating profiles aligned to your ICP",
            "Coordinated outreach without touching your leadership accounts",
            "Human-screened replies handed to AEs with conversation context",
        ],
        href="/services/omnichannel",
    ),
    dict(
        icon="mail",
        name="Email Outbound",
        outcome="Targeted cold email run on separate, authenticated outbound domains—never from your company name or primary domain.",
        points=[
            "Isolated outbound domains under a neutral brand identity",
            "Independent external contact verification (zero internal data)",
            "Sales-qualified leads passed directly to your AEs to book and close",
        ],
        href="/services/outbound-infrastructure",
    ),
]

# Secondary capabilities placed lower on homepage so they never compete with the core offer.
ADDITIONAL_CAPABILITIES = [
    dict(
        icon="split",
        name="Reply triage & routing",
        outcome="Structured qualification workflows and fast escalation rules tailored to how your AE territories are structured.",
        href="/services/ai-reply-routing",
    ),
    dict(
        icon="workflow",
        name="RevOps & handoff workflows",
        outcome="Optional downstream routing, attribution, and reporting workflows—only if and when you want deeper integration.",
        href="/services/revops-automation",
    ),
    dict(
        icon="server",
        name="Additional outbound infrastructure",
        outcome="Dedicated market research, ICP tiering, and compliance suppression setups scoped around complex multi-region teams.",
        href="/services/icp-intelligence",
    ),
]

# ---------------------------------------------------------------- homepage: problem (kept focused on SQL/brand-risk bottlenecks)
PROBLEMS = [
    ("Hiring more SDRs is slow and expensive", "Adding headcount means months of recruiting, onboarding, and management overhead before AEs see incremental pipeline.", "frag"),
    ("Primary-brand outbound creates risk", "Running high-frequency outreach from your corporate name and domain exposes brand equity and everyday company email.", "icp"),
    ("Vendor tools demand CRM and data access", "Traditional agencies and platforms require security reviews, CRM credentials, and internal lists just to start.", "chan"),
    ("Unqualified leads waste AE selling time", "Without human SQL screening, Account Executives spend hours chasing polite replies that never convert.", "slow"),
]

# ---------------------------------------------------------------- services (/services and /services/<slug> preserved without contradictions)
SERVICES = [
    dict(slug="omnichannel", icon="linkedin", viz="omni", short="LinkedIn Outbound",
         name="LinkedIn & Multi-Channel Outbound",
         outcome="Reach B2B buying committees on LinkedIn and email under a separate, neutral brand.",
         title="LinkedIn & Email Outbound for B2B | Tagthose GTM",
         desc="Coordinated LinkedIn and email outbound under a separate, neutral brand delivering Sales Qualified Leads directly to your AEs.",
         keyword="B2B LinkedIn outbound",
         problem="Running cold LinkedIn outreach from corporate or executive profiles exposes your brand and competes with your internal SDR team.",
         build=["Independent outreach run under a neutral operating brand", "Coordinated LinkedIn and email sequences aligned to your ICP", "Human screening for SQL fit before any handoff", "Direct handoff to your Account Executives to call, book, and close"],
         deliverables=["Agreed ICP and territory exclusion rules", "Managed LinkedIn and email outbound execution", "Human-qualified SQLs routed with context", "Weekly SQL performance reporting"],
         faq=[("Do you use our executives' LinkedIn profiles?", "No. Outreach operates through separate, neutral profiles and infrastructure—never in your company name or from your leadership accounts."),
              ("Do you book the meetings or do our AEs?", "We qualify the lead and hand the SQL directly to your AEs with full context so your AEs call, book, and run the sales conversation."),
              ("Will this clash with our SDR team?", "No. We align on segment and account exclusions upfront so your 5–10 SDRs keep their accounts while we add an incremental SQL stream.")],
         related=["outbound-infrastructure", "icp-intelligence"]),
    dict(slug="outbound-infrastructure", icon="server", viz="infra", short="Email Outbound",
         name="Isolated Cold Email Outbound",
         outcome="Email outbound operated on separate, neutral domains—never touching your primary domain.",
         title="Isolated Cold Email Outbound | Tagthose GTM",
         desc="Cold email outbound operated under a separate neutral brand and isolated domains so your primary corporate domain stays untouched.",
         keyword="cold email outbound infrastructure",
         problem="Cold email sent from your company name or primary domain risks corporate deliverability and exposes your brand to cold prospects.",
         build=["Separate operating entity and isolated outbound domains", "SPF, DKIM, and DMARC authentication across all sending domains", "Continuous domain health monitoring and gradual warm-up", "Neutral-brand messaging approved with your team before launch"],
         deliverables=["Dedicated isolated outbound infrastructure", "Authenticated sending domains under neutral brand", "Human-screened positive replies", "Direct SQL handoff to your AEs"],
         faq=[("Will this affect our main company domain?", "No. Your primary corporate domain and everyday company email are never used for cold outbound."),
              ("Do you register domains in our company name?", "No. Domains and infrastructure operate under a separate, neutral brand structure so your company name is not exposed during initial outreach."),
              ("Do you need access to our internal email servers?", "No. The entire outbound setup runs independently of your internal IT and email stack.")],
         related=["omnichannel", "ai-reply-routing"]),
    dict(slug="icp-intelligence", icon="target", viz="fit", short="ICP & Market Mapping",
         name="External ICP & Market Mapping",
         outcome="Identify high-fit target accounts externally—with zero CRM or internal data access.",
         title="External ICP & B2B Account Mapping | Tagthose GTM",
         desc="We define your ICP with your sales leadership and map target accounts externally without touching your CRM or internal data.",
         keyword="B2B account targeting",
         problem="Most vendors ask for full CRM exports before they can build a target list, stalling launches in security and RevOps queues.",
         build=["ICP calibration session with your sales leadership", "External account scoring from public firmographic and intent signals", "Clean exclusion rules so active opportunities and customers are skipped", "Territory alignment alongside your existing SDR team"],
         deliverables=["Written ICP and SQL qualification rubric", "Externally sourced, tiered account map", "Suppression and exclusion rules", "Segment coverage plan"],
         faq=[("Do you need access to our CRM data to define the ICP?", "No. We calibrate on your ideal buyer criteria and exclusion rules during onboarding—no CRM credentials or customer lists required."),
              ("How do you avoid prospects our SDRs are already working?", "You can share a simple domain exclusion list or territory rules so we never overlap with your internal SDRs."),
              ("Can we adjust target segments over time?", "Yes. We refine targeting weekly based on SQL conversion feedback from your AEs.")],
         related=["data-enrichment", "omnichannel"]),
    dict(slug="ai-reply-routing", icon="split", viz="route", short="Reply Triage & Routing",
         name="Reply Triage & AE Routing",
         outcome="Additional capability: every response screened and qualified SQLs routed to the right AE fast.",
         title="Reply Triage & AE Routing | Tagthose GTM",
         desc="Additional capability: responses screened by a person and Sales Qualified Leads routed directly to the right Account Executive.",
         keyword="outbound reply routing",
         problem="Unscreened replies flood sales reps with out-of-office noise, referrals, and unqualified questions that burn AE time.",
         build=["Response classification: SQL Interested, Referral, Not now, OOO, Opt-out", "Human verification against agreed SQL criteria before AE handoff", "Territory or segment routing straight to your Account Executives", "Immediate opt-out suppression across every campaign"],
         deliverables=["SQL qualification criteria agreed with sales", "Human-vetted SQL handoff summaries", "AE routing rules by territory or segment", "Global opt-out suppression"],
         faq=[("Does automation reply to prospects without review?", "No. People screen responses for SQL fit before handing qualified leads to your AEs."),
              ("What happens to referrals?", "Referral replies are flagged with the referred contact's details so the assigned AE can follow up cleanly."),
              ("How are opt-outs handled?", "Opt-out requests are suppressed immediately across all active and future outbound campaigns.")],
         related=["outbound-infrastructure", "revops-automation"]),
    dict(slug="data-enrichment", icon="database", viz="rec", short="External Contact Verification",
         name="External Contact Sourcing & Verification",
         outcome="Additional capability: verified external decision-maker contacts without touching internal databases.",
         title="External B2B Contact Verification | Tagthose GTM",
         desc="Additional capability: multi-source external enrichment and verification so outbound reaches real decision-makers without using internal data.",
         keyword="B2B contact verification",
         problem="Stale contact lists cause bounces and reach wrong-fit titles, wasting cycles and hurting domain health.",
         build=["Multi-source external contact sourcing aligned to your ICP", "Email and role verification prior to campaign launch", "Buying-committee mapping across LinkedIn and email", "Exclusion filtering against your suppression rules"],
         deliverables=["Verified external decision-maker records", "Role and seniority validation", "Suppression filtering applied", "Weekly segment coverage visibility"],
         faq=[("Do you use our internal prospect or customer database?", "No. We source and verify target contacts independently using external B2B data sources."),
              ("Do you verify emails before outreach?", "Yes. Contacts that fail verification are excluded prior to outreach."),
              ("Can you support niche enterprise buying committees?", "Yes. We map multiple relevant stakeholders across target accounts during ICP alignment.")],
         related=["icp-intelligence", "omnichannel"]),
    dict(slug="revops-automation", icon="workflow", viz="crm", short="RevOps & Handoff Workflows",
         name="Optional RevOps & Handoff Workflows",
         outcome="Additional capability: optional downstream handoff workflows once we understand your setup.",
         title="RevOps & AE Handoff Workflows | Tagthose GTM",
         desc="Optional additional capability: lightweight SQL handoff workflows and attribution reporting tailored to your revenue team after initial audit.",
         keyword="AE handoff workflows",
         problem="Once an external SQL stream scales, teams sometimes want structured routing notifications or reporting aligned to internal territories.",
         build=["Lightweight SQL handoff formatting (email, Slack, or webhook)", "Territory and AE assignment mapping", "Weekly SQL-to-opportunity tracking templates", "Optional CRM integration only if explicitly requested later"],
         deliverables=["Agreed AE handoff format", "Territory routing rules", "Weekly SQL pipeline summary", "Process documentation"],
         faq=[("Is CRM access required to work with Tagthose GTM?", "No. Our core service requires zero CRM access. RevOps workflow integration is strictly an optional additional capability if you ask for it later."),
              ("How do AEs receive SQLs without CRM access?", "Qualified leads are delivered directly to the assigned AE via your preferred handoff channel (email, Slack, or webhook) with full conversation context."),
              ("When do you scope additional capabilities?", "Only after we understand your setup and your core LinkedIn and email SQL engine is scoped or running.")],
         related=["ai-reply-routing", "omnichannel"]),
]
SERVICE_BY_SLUG = {s["slug"]: s for s in SERVICES}
LEGACY_ANCHORS = {
    "icp-intelligence": "icp-intelligence",
    "outbound-infrastructure": "outbound-infrastructure",
    "ai-reply-routing": "ai-reply-routing",
    "omnichannel": "omnichannel",
    "data-enrichment": "data-enrichment",
    "revops": "revops-automation",
}

# ---------------------------------------------------------------- 5-stage Enterprise GTM Strategy & Process
ENTERPRISE_GTM_STAGES = [
    dict(
        stage="Stage 1",
        icon="target",
        title="ICP & Account Research",
        summary="Build qualified target account lists aligned to your revenue model—with zero CRM access.",
        points=[
            "Identify target industries",
            "Research company size and characteristics",
            "Identify relevant decision-makers",
            "Build qualified target account lists",
        ],
        signals=[],
    ),
    dict(
        stage="Stage 2",
        icon="trend",
        title="Signal-Based Prospecting",
        summary="Prioritize accounts showing timely buying signals relevant strictly to your ICP.",
        points=[
            "Track relevant business developments in real time",
            "Use only signals relevant to your ICP",
        ],
        signals=[
            "Company expansion",
            "New market entry",
            "Leadership changes",
            "Hiring activity",
            "New product launches",
            "Relevant business developments",
        ],
    ),
    dict(
        stage="Stage 3",
        icon="mail",
        title="LinkedIn + Email Outbound",
        summary="Execute coordinated outreach independently from your corporate brand and systems.",
        points=[
            "Run targeted LinkedIn and email outreach",
            "Use separate neutral branding and separate outreach domains",
            "Never use your primary domain or company name for outbound",
            "No CRM or internal data access required",
        ],
        signals=[],
    ),
    dict(
        stage="Stage 4",
        icon="eye",
        title="Lead Qualification",
        summary="Evaluate responses carefully so your sales team only spends time on real opportunities.",
        points=[
            "Evaluate prospects against agreed ICP criteria",
            "Identify genuine sales opportunities",
            "Focus on Sales Qualified Leads (SQLs)",
            "Avoid vanity metrics and unsupported volume claims",
        ],
        signals=[],
    ),
    dict(
        stage="Stage 5",
        icon="users",
        title="Direct Handoff to AEs",
        summary="Tagthose GTM generates and qualifies additional pipeline while your sales team closes.",
        points=[
            "Pass qualified leads directly to your Account Executives",
            "Your AEs handle initial conversations, booking, sales discussions, and closing",
        ],
        signals=[],
    ),
]

PROCESS = [
    ("target", "ICP Research", "Identify target industries, company size, decision-makers, and qualified target account lists.", "Qualified target account list"),
    ("trend", "Signal-Based Prospecting", "Track company expansion, new market entry, leadership changes, hiring, and launches relevant to your ICP.", "ICP-matched signal triggers"),
    ("mail", "LinkedIn + Email Outreach", "Run targeted outreach under a separate neutral brand and domains—never your company name or CRM.", "Brand-insulated outbound"),
    ("eye", "Qualified SQLs", "Evaluate prospects against agreed ICP criteria to identify genuine sales opportunities.", "Human-vetted SQLs"),
    ("users", "Handoff to Your AEs", "Pass qualified leads directly to your Account Executives to call, book, and close.", "Direct AE handoff"),
]

# ---------------------------------------------------------------- tech stack layers (systems page only)
LAYERS = [
    ("layer-data", "External Data", "Foundation", ["ICP calibration", "External sourcing", "Contact verification", "Exclusion rules"],
     dict(k="Layer 1 · External Data", t="Independent sourcing with zero internal data", d="We never touch your CRM or internal databases. Target accounts and buying committees are researched and verified independently against your ICP and exclusion list.",
          p=["Zero CRM credentials or internal list uploads required", "Multi-source external verification before outreach", "Clean suppression of existing customers and active SDR accounts"])),
    ("layer-intel", "Brand Insulation", "Separation", ["Separate entity", "Neutral brand", "Isolated domains", "Authentication"],
     dict(k="Layer 2 · Brand Insulation", t="Your company name and main domain stay out of outbound", d="All outbound operates under a separate operating structure and isolated domains, protecting your corporate reputation and primary email deliverability.",
          p=["Separate neutral brand identity—never your corporate name", "Dedicated outbound domains with SPF, DKIM, and DMARC", "Zero impact on everyday corporate email"])),
    ("layer-orch", "Channel Execution", "Outreach", ["LinkedIn outbound", "Email outbound", "Coordinated timing", "Compliance opt-outs"],
     dict(k="Layer 3 · Channel Execution", t="Focused on LinkedIn and email outbound", d="Instead of sprawling tool stacks, we focus on the two B2B channels that reliably initiate executive conversations, paced and coordinated cleanly.",
          p=["Targeted LinkedIn outreach outside your corporate profiles", "Dedicated email outbound under neutral infrastructure", "Immediate opt-out suppression across campaigns"])),
    ("layer-rev", "SQL Handoff", "Outcomes", ["Human SQL screening", "Context summaries", "AE routing", "Weekly reporting"],
     dict(k="Layer 4 · SQL Handoff", t="Qualified leads handed straight to your AEs", d="Every positive reply is screened by a person against your SQL criteria before reaching your Account Executives—so AEs focus strictly on calling, booking, and closing.",
          p=["Human-vetted SQL qualification before handoff", "Full conversation context passed to the owning AE", "Weekly SQL reporting fed back into targeting"])),
]

# ---------------------------------------------------------------- trust / Brand Insulation
TRUST_ALL = [
    ("building", "Separate operating entity", "Outbound runs through a separate operating entity, keeping your corporate entity distinct from cold outreach operations."),
    ("server", "Separate outreach domains", "Email outreach runs on dedicated, separate outreach domains—never on your primary corporate domain."),
    ("shield", "No outreach under your company name", "Outreach operates under a separate, neutral brand—never in your company's name or from leadership profiles."),
    ("eye", "No primary-domain exposure", "Your primary corporate domain and everyday company email are never exposed through our outbound operations."),
    ("lock", "No CRM or internal data access", "We do not require access to your CRM, customer lists, or internal databases to research or run outreach."),
    ("check", "Human SQL qualification", "Every positive response is evaluated against agreed ICP criteria before an SQL is handed to your Account Executives."),
    ("ban", "Opt-out & suppression", "Opt-out requests are honoured promptly and suppressed across active and future campaigns."),
    ("users", "SDR team coexistence", "Territory and account exclusions keep our parallel lane clear of accounts your 5–10 SDRs are actively working."),
]
TRUST_HOME = TRUST_ALL[:5]
DISCLAIMER = (
    "Brand Insulation describes the operational and technical separation of operating entity, neutral branding, outreach domains, and data systems used in our outbound programmes. "
    "It is not legal advice, and we align with your commercial and compliance requirements during scoping."
)

# ---------------------------------------------------------------- audience (driven by MIN_COMPANY_SIZE = 100)
def audience(min_size):
    return [
        ("users", "ESTABLISHED B2B SALES OPERATIONS", "More pipeline alongside your existing SDRs",
         [f"{min_size}–2,000 employees with established B2B sales operations", "Approximately 5–10 existing SDRs focused on core accounts", "Need for additional qualified pipeline without adding SDR headcount"]),
        ("shield", "BRAND-CONSCIOUS REVENUE LEADERS", "Zero primary-brand or domain risk",
         ["No outreach sent in your company's brand name", "No exposure of your primary corporate domain", "Separate, neutral outbound lane alongside your internal team"]),
        ("lock", "SECURITY-FIRST & LEAN REVOPS TEAMS", "No CRM or internal data bottlenecks",
         ["No CRM credentials, internal lists, or database access required", "Incremental Sales Qualified Leads without IT onboarding delays", "Direct handoff to your AEs to call, book, and close"]),
    ]

NOT_FIT = [
    "You don't yet have Account Executives ready to call, book, and close qualified leads",
    "You haven't validated your B2B offer with paying customers yet",
    "You want outreach sent directly from your own company domain or executive profiles",
    "You're looking to buy raw sending metrics instead of Sales Qualified Leads",
]

# ---------------------------------------------------------------- comparison
COMPARE_COLS = ["Tagthose GTM", "Hiring more SDRs", "Traditional outbound setup"]
def compare_rows(cfg):
    return [
        ("Needs access to your CRM or internal data", ["No, never needed", "Yes", "Depends on the operating model."]),
        ("Outreach sent in your company's brand name", ["No, never", "Yes", "Often yes."]),
        ("Primary domain exposure", ["Isolated on separate outreach domains", "Uses your corporate domain", "Depends on domain configuration"]),
        ("SDR headcount & management overhead", ["None — SQLs handed directly to your AEs", "Recruiting, payroll, tooling, and coaching", "Varies by internal management overhead"]),
        ("Who handles booking & closing", ["Your AEs call, book, and close vetted SQLs", "Internal SDRs book for AEs", "Depends on team or agency workflow"]),
        ("Commercial model", ["Pricing after a 20-min audit.", "Fixed payroll, benefits, and stack", "Retainer or scoped engagement"]),
    ]

# ---------------------------------------------------------------- FAQ (homepage). None = TODO, omitted until filled.
def home_faq(cfg):
    mins = cfg.get("AUDIT_MINUTES") or 20
    return [
        ("Do you need access to our CRM or internal data?",
         "No. Tagthose GTM operates independently and does not require access to your CRM, internal databases, or customer lists. We research target accounts, track relevant buying signals, and verify decision-maker contacts externally using the ICP criteria and exclusion rules you share during onboarding."),
        ("Will prospects know the outreach is from us?",
         "Outreach operates through a separate, neutral brand and separate outreach domains rather than your primary company brand or domain. Once a prospect meets agreed ICP criteria and is passed as a qualified SQL to your Account Executives, your AEs engage them directly as your company to handle conversations, booking, and closing."),
        ("Will this clash with our existing SDR team?",
         "No. Tagthose GTM operates alongside your existing sales team—typically 5–10 SDRs—to generate additional qualified pipeline. SQLs go directly to your Account Executives, and the service is not intended to replace your existing SDRs. During onboarding we align on segment and account exclusions so both lanes stay cleanly separated."),
        ("What does your team actually deliver to our AEs?",
         "We run LinkedIn and email outbound end to end—from ICP research and signal-based prospecting to lead qualification. When a prospect matches agreed ICP criteria and shows genuine buying interest, we pass that Sales Qualified Lead directly to your Account Executives to handle conversations, booking, and closing."),
        ("Will this affect our primary corporate domain?",
         "No. All email outreach runs on separate, dedicated outreach domains under our neutral infrastructure. Your primary corporate domain is never used in our outbound operations."),
        ("How much does it cost?",
         f"Pricing after a {mins}-min audit. Scope depends on your target ICP, market coverage, and AE handoff requirements, and we provide a clear proposal after reviewing your setup on the audit call."),
        ("What happens on the 20-minute audit call?",
         f"In {mins} minutes we review your current SDR coverage, AE capacity, target ICP, and brand guardrails to confirm fit and map how an insulated LinkedIn and email lane would generate additional SQLs for your AEs."),
    ]

def faq_items(items):
    """Drop TODO (None) answers."""
    return [(q, a) for q, a in items if a]

# ---------------------------------------------------------------- audit call bullets
def audit_bullets(cfg):
    return [
        "We review your ICP, existing SDR coverage, and AE capacity.",
        "We map how neutral-brand LinkedIn and email outbound can run without CRM or domain access.",
        "You get clear scope and pricing after the 20-min audit—no obligation.",
    ]

ROLES = [
    "VP / Head of Sales",
    "CRO / Chief Revenue Officer",
    "Director of Sales Development",
    "Head of Growth / Demand Gen",
    "RevOps / Sales Ops",
    "Founder / CEO",
    "Other",
]

GOALS = [
    ("sqls", "More SQLs for AEs via LinkedIn & Email"),
    ("headcount", "Scale pipeline without adding SDR headcount"),
    ("insulation", "Protect primary brand & domain"),
    ("capabilities", "Explore additional capabilities"),
]

# ---------------------------------------------------------------- landing pages
LPS = {
    "pipeline-audit": dict(
        title="20-Min Pipeline Audit | Tagthose GTM",
        desc="See how LinkedIn and email outbound under a separate neutral brand delivers SQLs straight to your AEs without CRM access.",
        eyebrow="20-min pipeline audit",
        sub="We review your ICP, SDR coverage, and AE capacity—and map how neutral-brand LinkedIn and email outbound can add SQLs without CRM access or primary-domain exposure.",
        pains=["AEs need more SQLs without adding SDR headcount", "Strict brand or domain risk blocks aggressive outbound", "Infosec or RevOps queues stall external vendor CRM integrations"],
        inside_h="What the 20-min audit covers",
        inside=[("target", "ICP & SDR alignment", "Where incremental SQLs complement your existing 5–10 person SDR team."),
                ("shield", "Brand insulation check", "How outreach stays separate from your company name and primary domain."),
                ("lock", "Zero-CRM workflow", "How external sourcing and AE handoff run with zero internal data access."),
                ("users", "AE handoff plan", "Clear scope and pricing after the 20-min audit.")],
        faq=["Do you need access to our CRM or internal data?", "Will prospects know the outreach is from us?", "Will this clash with our existing SDR team?", "How much does it cost?"],
        step1_only=True,
        form_title="Request your 20-min audit",
        cta="Book a 20-min pipeline audit"),
    "cold-email-deliverability": dict(
        title="Brand-Insulated Email Outbound | Tagthose GTM",
        desc="Email outbound operated under a separate, neutral brand and isolated domains—delivering SQLs to your AEs without touching your primary domain.",
        eyebrow="Brand-insulated email outbound",
        sub="Separate operating entity, isolated outbound domains, and human SQL screening—so your primary corporate domain stays clean and qualified leads go straight to your AEs.",
        pains=["Primary-brand cold email risks corporate domain reputation", "Vendors demand access to your CRM and internal lists", "Unqualified replies waste Account Executive selling time"],
        inside_h="How our email lane works",
        inside=[("shield", "Separate neutral brand", "Never sent in your company name or from your corporate domain."),
                ("server", "Isolated outbound domains", "SPF, DKIM, and DMARC configured on separate infrastructure."),
                ("lock", "Zero CRM or data access", "Prospects sourced and verified externally against your ICP."),
                ("users", "Handoff to Your AEs", "Qualified SQLs routed straight to your AEs to call, book, and close.")],
        faq=["Will this affect our primary corporate domain?", "Will prospects know the outreach is from us?", "Do you need access to our CRM or internal data?", "How much does it cost?"],
        step1_only=False,
        form_title="Book a 20-min pipeline audit",
        cta=PRIMARY_CTA,
        service="outbound-infrastructure"),
    "ai-sdr-alternative": dict(
        title="Incremental AE Pipeline Without SDR Headcount | Tagthose GTM",
        desc="Add Sales Qualified Leads for your AEs alongside your existing SDR team—without hiring more SDRs or exposing your primary brand.",
        eyebrow="Incremental AE pipeline",
        sub="Instead of adding more SDR headcount or exposing your primary brand, we run standalone LinkedIn and email outbound under a neutral brand and hand vetted SQLs straight to your AEs.",
        pains=["Hiring and ramping additional SDRs takes months", "AI SDR tools still tie outreach to your brand and require internal data", "Your 5–10 SDRs are already at capacity on core accounts"],
        inside_h="What your sales org gets",
        inside=[("linkedin", "LinkedIn + Email outbound", "Focused execution on the two highest-signal B2B channels."),
                ("shield", "Brand Insulation", "Separate operating entity and isolated outbound domains."),
                ("lock", "Zero internal footprint", "No CRM logins, no customer data uploads, no IT bottlenecks."),
                ("users", "Handoff to Your AEs", "AEs call, book, and close vetted Sales Qualified Leads.")],
        faq=["Will this clash with our existing SDR team?", "Do you need access to our CRM or internal data?", "Will prospects know the outreach is from us?", "How much does it cost?"],
        step1_only=False,
        form_title="Book a 20-min pipeline audit",
        cta=PRIMARY_CTA),
}
