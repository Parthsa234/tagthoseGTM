"""Private account pages for the four network-company pitches (/for/<slug>).

Rules for this file:
  * Every company fact carries a public source in `sources`. Anything we could not verify is
    written as our estimate ("est.") or as an assumption we may have wrong.
  * Never mention sending volume, emails/day or mailbox counts. Talk in SQLs.
  * Pages are noindex and disallowed in robots.txt. They are shared by link only.
  * The commercial offer is $20K/month for a 3-month sprint. ROI math is computed in build.py
    from the numbers below so the arithmetic on the page always adds up.
"""

FEE_PER_MONTH = 20000
MONTHS = 3
SHOW_RATE = 0.8      # SQL -> held meeting
CLOSE_RATE = 0.15    # held meeting -> closed-won (the brief's example rate)

TEAM = [
    ("Dai", "GTM Strategist", "Owns strategy and every client conversation: ICP, messaging, weekly calibration with your sales lead."),
    ("Mubarak", "GTM Engineer", "Owns execution: signal pipelines, enrichment, the separate outreach infrastructure and LinkedIn + email delivery."),
]

ACCOUNTS = {
    # ------------------------------------------------------------------ LUCIDYA
    "lucidya": dict(
        name="Lucidya",
        title="Gulf pipeline for Lucidya's AEs | Tagthose GTM",
        desc="A Saudi Arabia and Dubai outbound lane built for Lucidya's AEs: CX buying signals, LinkedIn and email, qualified SQLs handed to your team.",
        prepared_for="Prepared for Lucidya's commercial team · William O'Neill (CRO), Khaled Sharaf (Director of Sales)",
        h1="More Gulf CX pipeline for Lucidya's AEs. Without touching your brand, domain or CRM.",
        lead="We studied how Lucidya sells in Saudi Arabia and Dubai. Below is the exact outbound lane we would run beside your team for 90 days, strictly inside the Gulf, and what your AEs would receive from it.",
        studied=[
            ("You raised a record $30M Series B in 2025, led by Impact46 with Wa'ed Ventures (Aramco), Takamol, SparkLabs, Rua Growth Fund and ARG.", 0),
            ("In March 2026 you launched the Enterprise AI Agent platform (deployable in 4–6 weeks) and said you are opening your first GCC sales office outside Saudi Arabia.", 1),
            ("You reported Q4 2025 sales up 3x year on year, with new sales above the previous six years combined.", 1),
            ("In July 2026 you hired William O'Neill (ex-ServiceNow, Qualtrics) as CRO and Steve Adkins (ex-Brandwatch) as VP of Sales, and you now serve enterprises in 13 markets.", 2),
            ("Your moat is Arabic-native AI: 15+ dialects at over 92% accuracy, SOC 2 Type II, ISO 27001 and Saudi PDPL alignment.", 1),
            ("You sell to CX, digital, marketing and contact-centre leaders in banking, telecom, retail, healthcare and hospitality.", 3),
        ],
        today=[
            "Most Gulf pipeline comes from events (LEAP, GITEX), executive introductions, partners and inbound.",
            "Your new revenue leadership is building the global motion, so outbound inside KSA and the UAE competes for the same SDR hours.",
            "SDR outreach works from static lists, not from live signals such as a new CX leader or a competitor contract coming up.",
        ],
        icp=[
            "Saudi Arabia (Riyadh, Jeddah, Eastern Province) and Dubai only. Nothing outside the Gulf.",
            "B2C enterprises and semi-government entities with 200+ employees",
            "Banking and fintech, insurance, telecom, retail and e-commerce, hospitality, healthcare, logistics",
            "Buyers: Head / VP of Customer Experience, Chief Digital Officer, VP Marketing, Customer Care and Contact Centre Directors",
        ],
        signals=[
            ("New CX or digital leader", "A Head of CX, CDO or Contact Centre Director appointed in the last 90 days."),
            ("CX hiring", "Open roles for social listening, CX analytics or contact-centre transformation in KSA or Dubai."),
            ("Western-tool users", "Companies running Sprinklr, Brandwatch, Talkwalker or Freshdesk, where Arabic dialect accuracy and PDPL hosting are the wedge."),
            ("Launches and expansion", "New retail, hospitality, fintech or Vision 2030 projects opening in Riyadh or Dubai that need bilingual CX from day one."),
        ],
        angles=[
            ("LinkedIn", "Dialect + compliance gap", "Western tools translate Arabic before they score it. Lead with native dialect accuracy and Saudi hosting."),
            ("Email", "First 90 days for a new CX leader", "A modular start (Social Listening or OmniServe) with no rip-and-replace, timed to the new leader's first quarter."),
            ("Email", "AI Agent economics", "Your published numbers on cost reduction and first-contact resolution, framed for contact-centre heads."),
        ],
        language_note="Copy is written in English and Gulf Arabic and approved by your marketing team before launch.",
        handoff=[
            "A prospect replies with interest and meets the SQL criteria we agree with you.",
            "We hand it to the KSA or Dubai AE that owns the territory, by email or Slack, with the trigger signal, the tool they use today and the full thread.",
            "Your AE calls, books and closes. We never book in your name.",
        ],
        alongside=[
            "No access to your CRM or internal data. You share an exclusion list of accounts your team already owns.",
            "Outreach runs under a separate, neutral brand on separate domains, never as Lucidya.",
            "Your SDRs, events and partner motion stay exactly as they are.",
        ],
        offer=dict(sqls=30, unit="SQLs", acv=30000, acv_label="Average first-year contract value (our estimate)",
                   value_label="Year-1 new ARR",
                   extra="Pipeline created: 30 SQLs × $30K ACV = $900K of qualified Gulf pipeline for your AEs."),
        proof_ids=["invoicing-api", "filterking"],
        sources=[
            ("Wamda: Lucidya secures $30M Series B (Jul 2025)", "https://www.wamda.com/index.php/en/2025/07/lucidya-secures-30-million-series-b-setting-mena-ai-funding-record"),
            ("Lucidya launches Enterprise AI Agent platform (Mar 2026)", "https://www.newsfilecorp.com/release/289313?lang=fr"),
            ("Lucidya expands global leadership team (Jul 2026)", "https://www.zawya.com/en/press-release/lucidya-expands-global-leadership-team-410314"),
            ("Lucidya: our story and executive team", "https://global.lucidya.com/our-company/our-story"),
        ],
    ),

    # ------------------------------------------------------------------ VCP VENTURES
    "vcp": dict(
        name="VCP Ventures",
        title="Founder sourcing for VCP Ventures | Tagthose GTM",
        desc="An outbound founder-sourcing lane for VCP Ventures: thesis-fit operators and founders found early and introduced to your deal team.",
        prepared_for="Prepared for whoever owns deal flow at VCP Ventures",
        chip3="Founder intros straight to your deal team",
        next_h="We walk your deal team through it.",
        h1="Thesis-fit founders on your deal team's calendar. Before they hit every other fund's inbox.",
        lead="This is not a product pitch. We run outbound as deal sourcing: we find operators and early founders who fit VCP's thesis and introduce them to your team, quietly, under a separate brand.",
        studied=[
            ("VCP is Marc Lore and Alex Rodriguez's firm, built on three pillars: Vision, Capital, People, plus the VCP Playbook and network.", 0),
            ("You invest big and early in tech-enabled B2B and B2C companies, and in sports, media and entertainment.", 0),
            ("From launch, the model was to take early stakes of 40% to 80%, far larger than a typical venture position.", 1),
            ("Lore described the approach as putting up significant seed capital, hiring a world-class executive team and helping the founder craft a vision.", 2),
            ("Public deal records show VCP leading SmarterRx's seed and co-investing in Bandit, Tracer and Nines.", 3),
        ],
        today=[
            "Inbound is heavy because of Marc and Alex's public profiles, and most of it does not fit the thesis.",
            "Your best opportunities come from the partners' own networks and co-investor introductions.",
            "Because you take large stakes and help build the team, you need founders before they have set up a priced round with other funds. Inbound rarely finds them that early.",
        ],
        icp=[
            "Operators leaving breakout consumer, e-commerce, sports, media and fintech companies to start something",
            "Pre-seed and seed founders (2–25 people, under $5M raised) in tech-enabled B2B/B2C, sports tech, creator and media infrastructure, live entertainment",
            "US first: New York, Miami, the Bay Area, Los Angeles, Austin",
            "Founders open to a large early partner who brings capital, a playbook and distribution",
        ],
        signals=[
            ("Stealth operator moves", "VPs, directors and founding engineers leaving category leaders and updating their profile to Stealth or Founder."),
            ("Traction before a round", "Fast headcount growth, web or app traffic spikes, or a sports and media partnership with no institutional round announced."),
            ("Angel-to-seed window", "Companies 9–14 months after an angel round, before an institutional seed lead is set."),
        ],
        angles=[
            ("LinkedIn", "Peer note, never a deck request", "A short note on the founder's background or product and why it maps to VCP's thesis. Touch one never asks for a deck."),
            ("Email", "Get-to-know-you before the raise", "An invitation for 15 minutes with the deal team while they are mapping the category, well before fundraising."),
        ],
        language_note="Every message is approved by your deal team before launch. Nothing goes out in VCP's name or from VCP's domain.",
        handoff=[
            "A founder replies and is vetted against your stage, sector and pedigree criteria.",
            "Your partner or principal gets a one-page founder brief: background, traction signals, prior funding, thesis fit.",
            "Your team takes the meeting. We never speak for VCP.",
        ],
        alongside=[
            "No access to your deal-flow tools or internal data. You share companies already in your pipeline so we skip them.",
            "Outreach runs under a separate, neutral brand, never as VCP, Marc or Alex.",
            "Your partners' networks and co-investor intros stay exactly as they are.",
        ],
        offer=dict(sqls=20, unit="thesis-fit founder introductions", acv=None,
                   value_label=None,
                   extra="VCP takes 40–80% early stakes, so one additional thesis-fit company in the portfolio is the return on a $60K quarter."),
        proof_ids=["invoicing-api"],
        sources=[
            ("VCP Ventures homepage", "https://www.vcpventures.com/"),
            ("Bloomberg: A-Rod, Walmart vet Lore start venture firm (May 2021)", "https://www.bloomberg.com/news/articles/2021-05-12/a-rod-walmart-vet-lore-start-venture-firm-pushing-beyond-spac"),
            ("Bisnow: A-Rod and former Walmart exec venture into digital retail", "https://bisnow.com/national/news/retail/a-rod-and-former-walmart-exec-venture-into-digital-retail-108879"),
            ("Caplight: VCP Ventures investments", "https://www.caplight.com/investor/vcpventures"),
        ],
    ),

    # ------------------------------------------------------------------ FORMIDIUM
    "formidium": dict(
        name="Formidium",
        title="High-LTV pipeline for Formidium's sales team | Tagthose GTM",
        desc="An outbound lane for Formidium built around client lifetime value: newly filed funds, emerging managers and family offices, handed to your AEs.",
        prepared_for="Prepared for Formidium's sales leadership",
        h1="New fund managers for Formidium's AEs, priced on lifetime value, not the monthly ticket.",
        lead="Most agencies look at a ~$450 monthly entry ticket and walk away. Your real economics are years of retention and several funds per client. This is the outbound lane we would build around that.",
        studied=[
            ("In October 2026 you reported more than 700 clients, 2,250 funds and $34B in assets under administration.", 0),
            ("You announced Arya, an AI-native fund administration platform, in September 2026, on top of Seamless and CommonSubDoc.", 0),
            ("You acquired Luxembourg-based Ci Fund Services, giving you a European hub for AI-native fund administration.", 1),
            ("HFM named you Best Administrator for Client Service to Emerging Managers in its 2025 US awards.", 2),
            ("You publish a clear point of view: an administrator should own its technology, not rent it.", 3),
        ],
        today=[
            "Pipeline comes mostly from fund-formation lawyers, auditors, conference circuits and inbound search.",
            "That deal flow is strong but reactive. New funds and SPVs file every week without ever hearing your name first.",
            "Your AEs spend time on demos with managers who are not yet ready to switch or launch.",
        ],
        icp=[
            "Emerging managers: GPs, CFOs and COOs of funds under $100M AUM",
            "Syndicate and SPV leads running repeat deals (a fit for Seamless Alts)",
            "Family offices and HNIs moving off spreadsheets or a legacy administrator",
            "US first, then Cayman, BVI, Singapore, UAE, UK and Luxembourg via your new European hub",
        ],
        signals=[
            ("New fund filings", "Fresh SEC Form D filings for new funds and SPVs, picked up each week."),
            ("Fund I / Fund II launches", "GPs announcing a first close or a new fund on LinkedIn."),
            ("First operations hire", "Funds hiring their first fund controller or operations lead, a sign the spreadsheet stage is ending."),
            ("Crypto and hybrid funds", "Managers running digital-asset strategies who need one ledger for traditional and digital assets."),
        ],
        angles=[
            ("Email", "Right after the filing", "Congratulations on the filing, plus how other emerging managers set up admin, investor onboarding and K-1s from day one."),
            ("LinkedIn", "Own the tech, own the data", "Your own argument: a proprietary platform with AI that flags exceptions for a human, not a rented stack."),
            ("Email", "SPV leads", "Repeat SPV formation, onboarding and distributions on one platform instead of a new spreadsheet per deal."),
        ],
        language_note="Every message is approved by your marketing and compliance team before launch.",
        handoff=[
            "A GP, CFO or family-office lead replies and meets the agreed SQL criteria.",
            "Your AE gets the filing details, estimated number of funds or entities, and the conversation thread.",
            "Your AE runs the demo and closes. We never speak as Formidium.",
        ],
        alongside=[
            "No access to your CRM or client data. You share a list of current clients and active deals to exclude.",
            "Outreach runs under a separate, neutral brand, never as Formidium.",
            "Your referral partners (lawyers, auditors) and inbound stay exactly as they are.",
        ],
        offer=dict(sqls=40, unit="SQLs", acv=17000, acv_label="Annual revenue per client (our estimate)",
                   value_label="Year-1 revenue",
                   ltv_years=4,
                   method="~$450/month per fund entity × about 3 funds per client (2,250 funds ÷ 700+ clients) ≈ $17K a year per client.",
                   extra="At 4-year retention, each new client is worth about $68K."),
        proof_ids=["invoicing-api", "filterking"],
        sources=[
            ("Formidium company profile (Oct 2026 figures, Arya)", "https://yespress.io/formidium"),
            ("Pulse 2.0: Formidium acquires Ci Fund Services", "https://pulse2.com/formidium-acquires-ci-fund-services-to-expand-ai-native-fund-administration-in-europe/"),
            ("CB Insights: HFM US Services Awards 2025", "https://www.cbinsights.com/company/formidium"),
            ("Formidium: fund administrator tech ownership", "https://formidium.com/fund-administrator-tech-ownership.html"),
        ],
    ),

    # ------------------------------------------------------------------ CREWARE
    "creware": dict(
        name="Creware Technologies",
        title="International pipeline for Creware | Tagthose GTM",
        desc="An outbound lane for Creware Technologies: US, Canada and UK buyers with a live Salesforce backlog or a calling floor ready for AI voice agents.",
        prepared_for="Prepared for Creware Technologies' sales leadership",
        h1="International Salesforce and AI voice-agent deals for Creware's BDMs.",
        lead="We studied creware.asia and how a Bangalore and Jaipur delivery team wins overseas clients. Here is the outbound lane we would run beside your BDMs for 90 days.",
        studied=[
            ("You describe Creware as an engineering partner for product engineering, AI automation, Salesforce and enterprise platforms.", 0),
            ("Your team works from Bangalore and Jaipur, with offices in Toronto (Brampton) and Nairobi, serving clients in 10+ countries.", 0),
            ("Your AI voice-agent work cites 665 calls in a single campaign at an 81% connect rate.", 0),
            ("You say 200+ founders have trusted you with their build, with work shown for Armed-One, Wincerrio, Big Island Housing, Fitify and High Stitch.", 0),
            ("Your Salesforce practice covers consulting, Sales and Service Cloud, integration and managed services, alongside Odoo, Zoho and Shopify work.", 0),
        ],
        today=[
            "Most new business comes from referrals, repeat clients and your founders' networks.",
            "When BDMs do outbound, it is a broad 'we build software, Salesforce and AI' message that overseas CTOs delete daily.",
            "The two offers with the clearest overseas budget, Salesforce backlogs and AI voice agents, are not targeted by signal.",
        ],
        icp=[
            "US, Canada and UK companies with 50–500 employees",
            "Companies already on Salesforce with an open backlog",
            "Lending, insurance, real estate and healthcare teams running large calling floors",
            "Buyers: VP RevOps, Head of Sales Ops, CTO, CIO, VP Operations",
        ],
        signals=[
            ("Salesforce + open roles", "Companies on Salesforce hiring a Salesforce admin or developer, which shows a backlog and a budget."),
            ("Scaling a calling floor", "Teams hiring 5+ SDRs, appointment setters or collections agents: the buyer for an AI voice agent."),
            ("New revenue leader or funding", "A new CRO, VP Sales or CIO in the last 90 days, or a fresh Series A or B."),
        ],
        angles=[
            ("Email", "Clear the Salesforce backlog", "You are hiring a Salesforce developer; Creware's team can start on the backlog while you hire, at offshore rates."),
            ("LinkedIn", "Voice agent with proof", "The 665-call, 81%-connect campaign, offered as a pilot on one calling queue."),
        ],
        language_note="Every message is approved by your team before launch.",
        handoff=[
            "A RevOps, IT or operations lead replies and meets the agreed SQL criteria.",
            "Your BDM or sales head gets the Salesforce or hiring signal, the company profile and the full thread.",
            "Your team runs discovery and closes. We never speak as Creware.",
        ],
        alongside=[
            "No access to your CRM or client data. You share existing clients and live deals to exclude.",
            "Outreach runs under a separate, neutral brand, never as Creware.",
            "Your referral and partner channels stay exactly as they are.",
        ],
        offer=dict(sqls=30, unit="SQLs", acv=25000, acv_label="Average first engagement (our estimate)",
                   value_label="First-project revenue",
                   extra="Managed-services retainers and follow-on builds come on top of the first engagement."),
        proof_ids=["invoicing-api", "filterking"],
        sources=[
            ("Creware Technologies website", "https://creware.asia/"),
        ],
    ),
}
