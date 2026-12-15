"""Hand-written enrichment for high-value pages that are otherwise generated from short JSON entries.

Each entry: slug -> (h2, [paragraphs], [(question, answer), ...]).
Text is plain (escaped at render time). No invented statistics, prices, rankings or client claims.
"""

ENRICH = {
    # ───────────── Ads and web ─────────────
    "google-ads-management-services-in-india": (
        "How we run Google Ads for Indian businesses",
        ["Account structure comes first. We split campaigns by offer, city or language and budget, so one weak segment cannot drain spend meant for a stronger one. Search terms are reviewed regularly and irrelevant queries are added as negatives.",
         "Reporting follows enquiries, calls and sales, not only clicks. You keep ownership of the ad account, and we document conversion tracking, budgets and changes so any partner can pick the work up later."],
        [("Do I own the Google Ads account?", "Yes. The account should be created under your business and billing details, with the agency added as a manager. That keeps your history and data with you if you change partners."),
         ("How much should I budget for Google Ads?", "Start from what a qualified enquiry is worth to you and how many you need. Media spend is paid to Google separately from management fees, and a test budget lets you learn before scaling."),
         ("How soon do Google Ads show results?", "Traffic starts quickly, but useful learning takes several weeks of clean tracking. Judge the campaign on cost per qualified enquiry, not on the first few days of clicks.")]),
    "website-design-and-seo-agency-in-india": (
        "Designing a website that search engines and buyers both use",
        ["We begin by listing the pages buyers actually need and the question each page must answer. Navigation, headings, internal links and page speed are planned together, so the structure supports search from the first day.",
         "Before launch we check indexing rules, redirects from old URLs, structured data and mobile layouts. After launch we watch Search Console for crawl and coverage issues, and fix them while they are still small."],
        [("Should SEO be planned before the website is designed?", "Yes. Page structure, URLs and content depth are far easier to set during design than to repair later. A redesign without a redirect plan is a common cause of lost rankings."),
         ("Will a new design lose my current rankings?", "It can if URLs change without redirects or content is removed. A page inventory and one-to-one 301 redirects before launch protect existing visibility."),
         ("Do you build on a specific platform?", "We choose the platform around your editing needs, speed and budget. What matters is clean markup, fast loading and the ability to publish and update pages without a developer.")]),
    "b2b-lead-generation-in-india": (
        "Building a B2B enquiry pipeline that sales can use",
        ["B2B buyers research for a long time and involve several people. We map who searches, who approves and what proof each needs, then create pages, case material and ads aimed at those roles instead of one generic message.",
         "Lead quality is agreed up front. We define what counts as a qualified enquiry, route it to a named owner quickly, and review rejected leads with your sales team so targeting improves each month."],
        [("What counts as a qualified B2B lead?", "Agree it with your sales team in writing: company type, role, need and timeline. Without that definition, lead volume looks good while the pipeline stays thin."),
         ("Which channels work best for B2B?", "It depends on the buyer. Search, LinkedIn and email nurture each fit different cycles. We test a small number of channels before widening the plan."),
         ("How do you measure B2B lead generation?", "We track enquiries to qualified leads and then to opportunities where your CRM allows it. Cost per click alone says little about revenue impact.")]),
    "landing-page-design-services-in-india": (
        "What makes a landing page convert",
        ["A landing page has one job. The headline repeats the promise made in the ad or search result, the offer is clear above the fold, and the form asks only for what you need to follow up.",
         "We test the page on phones first, keep load time low and place proof such as reviews, process and policies close to the call to action. Changes are made one at a time so you can tell what moved the result."],
        [("How many fields should a landing page form have?", "As few as your follow-up needs. Every extra field adds friction, but too few can bring unqualified enquiries. Test the balance against lead quality."),
         ("Should every campaign have its own landing page?", "Where the offer or audience differs, yes. A matching page usually performs better than sending different ads to a general homepage."),
         ("Can you improve an existing landing page?", "Yes. We review message match, speed, form flow and tracking first, then recommend targeted changes before proposing a rebuild.")]),
    "ecommerce-website-design-and-marketing": (
        "Online store design and marketing, joined up",
        ["Store design and marketing are planned together. Category structure, product page content, filters and checkout are built to help shoppers decide, and they also give search engines clear pages to rank.",
         "Marketing then sends traffic to pages that are ready for it: search, shopping feeds, social and email, all measured against orders and returns, not visits alone."],
        [("What should an ecommerce product page include?", "Clear images, accurate specifications, price and delivery details, returns information and honest reviews. Missing detail is a leading reason shoppers leave."),
         ("How do you market a new online store?", "Start with search and shopping feeds for products people already look for, add email capture, and use paid social once product pages convert reliably."),
         ("Can you help with an existing store?", "Yes. We audit catalogue data, page speed, tracking and checkout, and prioritise fixes by their likely effect on orders.")]),
    "online-reputation-management-in-india": (
        "Managing reviews and search results responsibly",
        ["Reputation work starts with listening. We collect reviews and mentions across Google, marketplaces and social platforms, then agree who responds, how fast and in what tone.",
         "We do not buy or fabricate reviews. The approach is to fix the underlying issue, reply helpfully in public, request feedback from genuine customers and publish accurate content so your own pages answer branded searches."],
        [("Can you remove negative reviews?", "Only reviews that break a platform's policy can be reported for removal, and the platform decides. The dependable route is a professional reply and a better customer experience."),
         ("Do you write fake reviews?", "No. Fake reviews breach platform rules and consumer protection standards and can harm the business. We help you ask real customers for honest feedback."),
         ("How long does reputation improvement take?", "Response habits improve quickly, but review profiles and search results change gradually as new feedback and content build up over months.")]),

    # ───────────── Creative marketing ─────────────
    "best-digital-marketing-company-in-bihar": (
        "How to choose a digital marketing company in Bihar",
        ["Give each shortlisted provider the same brief and compare the answers. Look for a clear plan, named people, reporting you can read and honest limits on what can be promised.",
         "Ask about bilingual Hindi and English work, local search experience and who owns your accounts. Be cautious of guaranteed rankings, unexplained pricing and any provider unwilling to share how work is measured."],
        [("What should I ask a digital marketing company before hiring?", "Ask for scope in writing, who does the work, how success is measured, how often you will see reports and who owns the accounts and content."),
         ("Is a local agency better than one in a metro city?", "Not always. Local knowledge of language, seasons and buyer habits helps, but fit, process and transparency matter more than location."),
         ("Can any agency guarantee first-page rankings?", "No. Search engines control rankings. A trustworthy agency commits to work and reporting, not to a guaranteed position.")]),
    "digital-marketing-agency-in-india": (
        "A marketing partner for multi-city and national growth",
        ["Markets across India differ in language, delivery coverage and buying habits. We group priority regions, plan content and ads around each, and keep one reporting view so you can compare performance.",
         "Work is organised as a clear scope: strategy, production, media and reporting. You see what is included, what is billed separately and how changes are handled."],
        [("Can one agency manage marketing across several Indian states?", "Yes, if the plan accounts for language, fulfilment and sales coverage in each region. Start with a few priority markets and expand from evidence."),
         ("Do you handle both content and paid ads?", "Yes. Search, social, content and paid media are planned together so the message stays consistent and spend goes to what works."),
         ("How are services priced?", "Pricing depends on channels, volume and reporting needs. We provide a written scope so media spend, production and management fees are separate and clear.")]),
    "performance-marketing-agency-india": (
        "Performance marketing built on qualified results",
        ["Before buying media we set an acceptable cost per qualified opportunity and agree how it will be counted. Campaigns then test audiences, offers and creative against that target.",
         "Budgets move toward what produces qualified results and away from vanity metrics. You get regular reviews showing spend, outcomes and the next test."],
        [("What is performance marketing?", "It is paid marketing judged on measurable outcomes such as enquiries, bookings or sales, not on impressions alone."),
         ("What do I need before starting?", "Working tracking, a clear offer, a page that converts and a sales process that follows up fast. Without these, extra spend only adds waste."),
         ("Who owns the ad accounts?", "You should. We work inside your accounts so history, audiences and data stay with your business.")]),
    "digital-branding-agency-in-patna": (
        "Branding that stays consistent from signage to search",
        ["We start by checking how the brand appears today: signage, Google profile, website, social accounts and printed material. Mismatched names, logos or addresses weaken trust and local search.",
         "Next we set clear messaging, a visual system and templates, so every channel looks and sounds like the same business and your team can maintain it."],
        [("Why does brand consistency matter for local search?", "Consistent name, address and phone details across profiles help search engines and customers confirm that your business is real and reliable."),
         ("Do you design logos?", "We can refine or build a brand identity, including logo, colours, typography and usage rules, based on your audience and goals."),
         ("Can you rebrand without losing recognition?", "Yes. A phased approach keeps familiar elements while updating the weaker ones, and old profiles are updated rather than abandoned.")]),
    "seo-and-content-marketing-agency-patna": (
        "SEO and content working together for Patna businesses",
        ["We review search queries alongside the questions your sales team hears every week. The result is a content plan focused on real buyer questions, not generic blog topics.",
         "Pages are written for people first, then structured with clear headings, internal links and schema. Each piece has a goal, an owner and a review date."],
        [("How often should a business publish content?", "Consistency beats volume. A realistic schedule your team or agency can sustain produces better results than occasional bursts."),
         ("Does content marketing help local businesses?", "Yes, when it answers local questions, supports service pages and builds trust through real examples and clear information."),
         ("How do you measure content performance?", "We track impressions, qualified visits and enquiries from each page, and update or merge pages that do not perform.")]),
    "online-reputation-management-patna": (
        "Reputation management for local reviews and replies",
        ["Reviews influence local decisions. We set ownership for reviews, escalation steps and private resolution, so each reply is timely and helpful.",
         "We encourage genuine customers to share feedback after a good experience, and we keep your Google profile and other listings accurate so branded searches show correct details."],
        [("How should a business reply to a negative review?", "Respond quickly and politely, acknowledge the issue, offer to resolve it offline and avoid arguments. Future customers read the reply as well as the review."),
         ("Can I pay for reviews?", "No. Buying reviews breaks platform rules and can lead to removal or penalties. Ask real customers instead."),
         ("How often should reviews be monitored?", "Weekly at a minimum, and daily for high-volume businesses, so problems are caught early.")]),
    "b2b-digital-marketing-agency-india": (
        "Marketing for longer B2B buying cycles",
        ["We map buyers, champions and approvers to the proof each needs. Industry pages, case material and comparison content are paired with search and LinkedIn activity.",
         "Because deals take time, we track engagement and qualified enquiries across the cycle and review them with your sales team to improve targeting."],
        [("How is B2B marketing different from B2C?", "B2B involves several decision makers, longer evaluation and a stronger need for proof, so content and follow-up matter more than impulse offers."),
         ("Which content works for B2B buyers?", "Clear service pages, process explanations, case studies, FAQs and comparison guides that help a team justify a decision."),
         ("Do you run LinkedIn campaigns?", "Yes, where your buyers are reachable there, with tight targeting and a clear offer, measured by qualified conversations.")]),
    "conversion-rate-optimization-agency-india": (
        "Finding and fixing friction in the enquiry path",
        ["We use analytics and permitted user research to locate friction: confusing pages, slow loads, long forms and unclear offers. Each issue is ranked by its likely effect and effort.",
         "Changes are tested one at a time so results are trustworthy. We document what worked and apply the lesson across similar pages."],
        [("How much traffic do I need for CRO?", "Enough traffic and conversions for a test to show a real difference. With low volume, fixing obvious issues is better than formal testing."),
         ("What do you usually change first?", "Message match, page speed, form length, mobile layout and trust signals, as these often affect results most."),
         ("Is CRO a one-time project?", "It works best as a continuing process. Customer behaviour and traffic sources change, so pages need regular review.")]),
    "digital-marketing-audit-services-india": (
        "A marketing audit that ends in a prioritised plan",
        ["We review account access, measurement quality and the full path from ad or search result to enquiry. The aim is to find what is broken, what is wasted and what is missing.",
         "You receive a ranked list of fixes with effort and expected impact, so you can act in-house or with any partner."],
        [("What does a digital marketing audit cover?", "Tracking, search visibility, paid accounts, website performance, content and reporting, depending on scope."),
         ("Do I need to give you account access?", "Read-only access is usually enough for an audit. We recommend you keep ownership of all accounts."),
         ("How long does an audit take?", "It depends on the size of the accounts and website. We agree timing and deliverables before starting.")]),
    "outsourced-marketing-department-india": (
        "A marketing team on demand, with clear responsibilities",
        ["We agree on who owns strategy, production, budgets and final approvals. You get a working structure: planning, calendar, creative, media and reporting.",
         "Roles, meeting rhythm and escalation paths are documented, so the arrangement works like an extension of your team instead of a black box."],
        [("When does outsourcing marketing make sense?", "When you need broad skills without hiring a full team, or want to test channels before building in-house capacity."),
         ("Will my team still approve the work?", "Yes. Approvals, brand rules and budget limits stay with you, and the process is agreed in writing."),
         ("Can I bring work back in-house later?", "Yes. Documentation, shared accounts and templates make the handover straightforward.")]),

    # ───────────── Patna campaigns ─────────────
    "digital-marketing-services-across-bihar": (
        "Reaching customers across Bihar, district by district",
        ["We begin with the districts your team can serve consistently and group nearby cities. Content, ads and listings are written in the language and tone customers use locally.",
         "As results come in, we expand to new districts only where fulfilment and follow-up are ready, so demand never outgrows service."],
        [("Can you market to several Bihar cities at once?", "Yes, when each location has accurate information and a way to respond. Start with a few and add more."),
         ("Do you create Hindi content?", "Yes. Hindi, English or mixed-language copy is chosen based on how your customers search and speak."),
         ("How do you keep local listings accurate?", "We maintain a single record of business details and update profiles together to avoid mismatches.")]),
    "performance-marketing-services-in-patna": (
        "Paid campaigns focused on Patna enquiries",
        ["We set budgets by offer and confirm which locations you can serve. Campaigns target Patna neighbourhoods and nearby areas, with ads that match what customers need.",
         "Enquiry details are passed to your team quickly, and we review lead quality weekly so spend follows the best sources."],
        [("What budget do I need to start?", "Enough to gather meaningful data for your offer and area. We suggest a test budget and adjust from the results."),
         ("Which platforms work for Patna businesses?", "Google Search, Meta platforms and YouTube cover most needs. The mix depends on your customers and offer."),
         ("How do you handle calls and WhatsApp enquiries?", "We track calls and messages as conversions where possible, so these enquiries are counted in reports.")]),
    "creative-advertising-agency-in-patna": (
        "Ad creative built on buyer language",
        ["We start with how buyers describe their problem, the placement requirements of each platform and the evidence you can show. Concepts are tested against clear hypotheses.",
         "Production covers static, video and short-form formats, with versions for different placements and approval steps that keep claims accurate."],
        [("How do you test ad creative?", "We change one element at a time, such as headline or opening scene, and compare results after enough data has accumulated."),
         ("Can you make ads in Hindi?", "Yes. Copy and voice-over can be produced in Hindi, English or both, reviewed by native speakers."),
         ("Who owns the finished creative?", "Usage rights are agreed in writing before production, so you know where and how long assets can be used.")]),
    "youtube-video-advertising-in-patna": (
        "YouTube ads that explain the offer early",
        ["Viewers decide quickly, so the offer and context appear early. We prepare versions suited to different placements and test openings against view and enquiry results.",
         "Targeting uses search intent, interests and location, with exclusions to avoid wasted views. Landing pages are checked so viewers who click find what the ad promised."],
        [("How long should a YouTube ad be?", "As long as needed to be clear. Many strong ads state the offer in the first seconds and keep the rest focused."),
         ("Do I need a professional video?", "Quality matters, but clarity matters more. A simple, honest video often beats a polished but vague one."),
         ("How do you measure YouTube ad results?", "We track views, engagement, site visits and enquiries, and compare costs against your targets.")]),
    "email-and-crm-automation-in-patna": (
        "Follow-up that happens on time, every time",
        ["We map signup, enquiry and follow-up events with your sales team, then build simple automations: confirmations, reminders and nurture messages.",
         "Consent and preferences are tested, and messages are kept relevant. Reports show which messages lead to replies and bookings."],
        [("Do I need a CRM to start?", "Not always. A simple, well-maintained tool can start the process, and you can upgrade when volume grows."),
         ("How many emails should I send?", "Only as many as are useful. Frequency should match what subscribers expect and respond to."),
         ("Is WhatsApp follow-up included?", "We can plan messaging flows that respect consent rules and platform policies, depending on your setup.")]),
    "ugc-content-production-in-patna": (
        "Authentic creator content with clear permissions",
        ["We specify the use case, locations and approved claims before filming. Creators receive a brief, and you receive content that looks natural on social platforms and ads.",
         "Rights, usage period and payments are confirmed in writing, so you know where content can appear and for how long."],
        [("What is UGC content?", "Content created by customers or creators in a natural style, used to build trust on social media and in ads."),
         ("Can UGC be used in paid ads?", "Yes, if usage rights are agreed. We confirm this before production."),
         ("How do you ensure claims are accurate?", "Claims are checked against what your business can support before content is approved.")]),
    "employer-brand-campaigns-in-patna": (
        "Showing candidates what working with you is really like",
        ["We use employee-approved examples, current role expectations and a clear application path. The goal is to attract suitable applicants and reduce mismatched expectations.",
         "Content runs across career pages, social platforms and job listings, with consistent details about roles, location and process."],
        [("Why invest in employer branding?", "A clear picture of the workplace helps attract suitable candidates and reduces drop-off during hiring."),
         ("Do you need employees to appear in content?", "Only with their consent. Real voices are more credible, but participation must be voluntary."),
         ("How do you measure results?", "We track applications, application quality and time to hire where your records allow.")]),

    # ───────────── Bihar SEO ─────────────
    "seo-services-in-bihar": (
        "A statewide SEO approach that starts local",
        ["Use district-level enquiry data to choose which locations deserve dedicated pages. A page should exist because customers are searching and you can serve them, not just to add a city name.",
         "We combine location pages, Google Business Profile work and content that reflects how people in each area search, then track results by district."],
        [("Do I need a separate page for every city?", "No. Create pages only where you have genuine service and unique information to share."),
         ("How long does SEO take in Bihar?", "Gains usually build over months and depend on competition and site quality. Early wins often come from fixing technical and local profile issues."),
         ("Can SEO help businesses outside Patna?", "Yes. Many cities have less competition, and clear local pages can perform well.")]),
    "seo-packages-in-patna": (
        "How to compare SEO packages properly",
        ["Ask for a line-item scope covering audit, implementation, content, reporting and meetings. Compare what is done each month, not just the price.",
         "Check contract length, ownership of work and what happens when you leave. Be cautious of packages that promise rankings or hide the activities."],
        [("What should an SEO package include?", "Technical fixes, on-page work, content, local SEO where relevant, link earning and regular reporting, with clear volumes."),
         ("Is a cheaper package worse?", "Not automatically, but low prices often mean limited work. Compare deliverables and reporting."),
         ("Should I sign a long contract?", "Prefer terms that let you review progress and exit with notice if work is not delivered.")]),
    "enterprise-seo-services-patna": (
        "SEO at scale for large and multi-template sites",
        ["Sample URLs by template and measure index coverage by page type. Agree what to fix first across hundreds or thousands of pages.",
         "We coordinate with developers on crawl budget, canonical rules, structured data and internal linking, and document changes so releases do not undo them."],
        [("How is enterprise SEO different?", "It deals with scale: many templates, teams and releases, so process, governance and monitoring matter as much as individual pages."),
         ("Do you work with in-house developers?", "Yes. We provide clear tickets with examples and acceptance checks."),
         ("How do you monitor large sites?", "We use crawl data, Search Console and server logs where available to spot issues early.")]),
    "search-engine-marketing-patna": (
        "Using paid search and SEO together",
        ["Use paid query reports to test messaging and organic landing pages for the same searches. What converts in ads informs titles, headings and content.",
         "Where organic results are strong, paid spend can be reduced; where competition is high, ads cover the gap."],
        [("What is search engine marketing?", "It covers paid search ads and organic SEO, both aimed at appearing for customer searches."),
         ("Should I run ads while building SEO?", "Often yes, since ads bring immediate traffic and keyword data while SEO gains strength."),
         ("How do you split budget between the two?", "We start from goals and results, and shift spend as organic visibility improves.")]),
    "white-label-seo-services-patna": (
        "SEO delivery for agencies and consultants",
        ["Define who owns client communication, reporting and publishing access. Work is delivered under your brand with clear scope and turnaround.",
         "We provide audits, content and technical tasks with documentation, so your team can explain the work to your clients."],
        [("Do you contact my clients directly?", "No. Communication stays with you unless you agree otherwise."),
         ("How do you handle quality control?", "Each deliverable follows an agreed checklist and is reviewed before it reaches you."),
         ("Can I scale volume up or down?", "Yes, within an agreed notice period and capacity.")]),
    "bilingual-hindi-english-seo-bihar": (
        "Ranking for Hindi, English and mixed searches",
        ["Research native-script and Romanised queries separately. Write distinct pages where search intent differs, instead of translating line by line.",
         "Technical details such as hreflang, page language and snippets are set carefully so each version reaches the right audience."],
        [("Should I create separate Hindi and English pages?", "When people search differently in each language, yes. Otherwise a single page may be enough."),
         ("Do Romanised Hindi searches matter?", "Yes. Many users type Hindi words in English letters, and these queries can be valuable."),
         ("Is machine translation acceptable?", "It is risky. Human review keeps tone, accuracy and search intent correct.")]),
    "seo-audit-services-patna": (
        "An SEO audit that leads to action",
        ["Start with indexation, key templates and converting landing pages. Then review content, internal links, speed and structured data.",
         "You receive a prioritised list with evidence, effort and expected impact, so work can begin right away."],
        [("What does an SEO audit include?", "Technical health, content quality, local profiles, links and tracking, depending on the scope."),
         ("How long does an audit take?", "It depends on site size. We agree on a timeline when scoping."),
         ("Do I need to implement everything?", "No. We rank fixes so you start with the highest impact items.")]),
    "google-penalty-recovery-patna": (
        "Diagnosing a ranking drop before acting",
        ["Check Search Console manual actions, compare affected templates and separate algorithm changes from technical errors. Many drops are not penalties.",
         "If a manual action exists, we document the issue, correct it and prepare a clear reconsideration request."],
        [("How do I know if I have a penalty?", "A manual action appears in Search Console. Other drops may be from updates, technical errors or competition."),
         ("How long does recovery take?", "It varies with the cause and how thoroughly the issue is fixed."),
         ("Should I disavow links?", "Only when there is clear evidence of harmful links and a manual action. Overuse can cause harm.")]),
    "website-migration-seo-patna": (
        "Moving a website without losing visibility",
        ["Export landing pages and backlink destinations before launch. Map each old URL to its new equivalent with 301 redirects.",
         "Validate redirects, canonicals, sitemaps and indexing rules in staging, then monitor Search Console closely after launch."],
        [("What is the biggest migration risk?", "Missing or incorrect redirects, and blocking search engines by mistake."),
         ("When should SEO be involved?", "At the planning stage, before design and development decisions are final."),
         ("How long should I monitor after launch?", "Closely for several weeks, then regularly, as search engines reprocess the site.")]),
    "seo-performance-milestones-patna": (
        "Setting realistic SEO milestones",
        ["Baseline non-brand impressions, qualified leads and priority-page indexing before work begins. Milestones then track progress against those starting points.",
         "We separate leading indicators, such as indexed pages and impressions, from outcomes such as enquiries, so early progress is visible."],
        [("What milestones should I track?", "Indexing, impressions, rankings for priority queries, qualified traffic and enquiries."),
         ("How soon should I expect results?", "Early signals can appear within weeks, while enquiry growth usually takes longer."),
         ("Why use non-brand metrics?", "They show new visibility, whereas brand searches reflect existing awareness.")]),

    # ───────────── E-commerce catalog ─────────────
    "e-commerce-product-listing-services": (
        "Listings prepared to marketplace standards",
        ["Start with a sample of your source sheet, categories and priority channels. We clean the data, map attributes and prepare listings that match each marketplace's rules.",
         "Titles, images and descriptions are written from verified specifications, and we check every upload for errors."],
        [("Which marketplaces do you support?", "Major Indian and global marketplaces and your own store. Scope depends on your channels."),
         ("What do you need from me?", "A product sheet, images or sources and brand or category approvals where required."),
         ("How do you avoid listing rejections?", "We validate required fields, identifiers and images against current marketplace guidelines before submission.")]),
    "product-listing-optimization": (
        "Improving existing listings with evidence",
        ["Review the title, lead image and main specifications against genuine buyer questions. Fix gaps in attributes and clarify differences between similar products.",
         "Changes are tracked so you can compare views, conversion and returns before and after."],
        [("What affects listing performance?", "Relevance, images, price, availability, reviews and complete product data."),
         ("Can you change many listings at once?", "Yes, using bulk files, with checks to avoid errors."),
         ("How do you measure improvement?", "We compare traffic, conversion and suppression issues over comparable periods.")]),
    "catalog-management-agency": (
        "Keeping a catalogue accurate as it grows",
        ["Define ownership for new products, price edits, status changes and data quality. A single source of truth reduces conflicting records.",
         "We run regular audits for missing attributes, duplicate items and outdated content, and report what was fixed."],
        [("What is catalogue management?", "Maintaining product data across channels so information is complete, consistent and current."),
         ("How often should a catalogue be audited?", "Regularly, with extra checks after large uploads or seasonal changes."),
         ("Can you work inside my systems?", "Yes, with access you control, or through shared files.")]),
    "bulk-csv-product-upload": (
        "Bulk uploads without rejected rows",
        ["Download the current target template, match required headers and preserve identifiers exactly. Test with a small batch before the full file.",
         "We review error reports, correct patterns and keep a record of the mapping so future uploads are faster."],
        [("Why do bulk uploads fail?", "Common causes are wrong headers, invalid values, missing required fields and altered identifiers."),
         ("Should I test a small batch first?", "Yes. It reveals mapping problems before they affect the whole file."),
         ("Can you fix a rejected file?", "Yes. We read the error report and correct the source data.")]),
    "per-sku-listing-pricing-india": (
        "How per-SKU pricing is usually structured",
        ["Ask for rates for simple, variation-heavy and regulated products. Compare what each rate includes: data entry, images, copy, review rounds and corrections.",
         "A written scope with volumes and turnaround helps avoid surprises, and a pilot batch shows quality before a large commitment."],
        [("What affects the price per SKU?", "Data quality, number of attributes, variations, images and compliance requirements."),
         ("Are corrections included?", "Confirm this in writing, including how many revision rounds are covered."),
         ("Is a pilot batch worth it?", "Yes. It shows quality and effort before you commit to the full catalogue.")]),
    "marketplace-account-management": (
        "Day-to-day marketplace operations support",
        ["List the catalogue, reporting and account tasks that need support. Keep clear boundaries about who handles pricing, stock and customer messages.",
         "We monitor listing health, respond to notices and prepare regular summaries so issues are fixed early."],
        [("What does account management cover?", "Listings, catalogue updates, reports, notices and routine tasks you assign."),
         ("Do I keep control of my account?", "Yes. You own the account and decide what access to grant."),
         ("How are issues escalated?", "We agree contacts and response times in advance for urgent problems.")]),
    "diagnose-suppressed-product-listings": (
        "Finding out why listings are suppressed",
        ["Export affected SKUs and check whether missing attributes, inventory or policy issues are the cause. Group items by reason to fix them in batches.",
         "After corrections, we recheck status and keep notes on the cause to prevent repeats."],
        [("Why do listings get suppressed?", "Typical causes are missing information, image problems, pricing or stock errors and policy conflicts."),
         ("How long until a fixed listing returns?", "It depends on the marketplace's review process."),
         ("Can suppression be prevented?", "Validation checks before upload and regular audits reduce the risk.")]),
}


from enrichment_2 import ENRICH_2  # noqa: E402
from enrichment_3 import ENRICH_3  # noqa: E402
from enrichment_4 import ENRICH_4  # noqa: E402
from enrichment_5 import ENRICH_5  # noqa: E402
from enrichment_6 import ENRICH_6  # noqa: E402
from enrichment_7 import ENRICH_7  # noqa: E402
from enrichment_8 import ENRICH_8  # noqa: E402
from enrichment_9 import ENRICH_9  # noqa: E402

_batches = [ENRICH, ENRICH_2, ENRICH_3, ENRICH_4, ENRICH_5, ENRICH_6, ENRICH_7, ENRICH_8, ENRICH_9]
assert sum(len(b) for b in _batches) == len(set().union(*_batches)), "duplicate enrichment slugs"
ENRICH = {k: v for b in _batches for k, v in b.items()}
