"""Buyer-facing additions for the canonical pages shown in Search Console."""
PRIORITY_PAGES = {
    "": (
        "Choose the right starting point",
        [
            ("A website that can earn enquiries", "If customers struggle to find service details or request a quote, start with the website. Bring your current URL, priority service and the action a visitor should take on a phone."),
            ("Content worth publishing regularly", "If the offer is clear and your channels need better material, choose a production or planning brief. Decide whether you need a shoot, an editing partner or a repeatable schedule first."),
            ("A clear scope before you commit", "Use the service directory to compare the work involved. An initial brief is easier to price when it identifies who owns approvals, what material already exists and which business result matters."),
        ],
        ["services", "website-design-seo-patna", "content-calendar-creation-patna", "about"],
    ),
    "about": (
        "How Zyrostyle approaches a project",
        [
            ("Understand the offer", "Share your priority customers, service area and the enquiries your team can fulfil. An agency brief should make these constraints visible before anyone proposes channels or creative."),
            ("Agree who owns the work", "Confirm who supplies source material, who approves it and who publishes the finished work. For recurring engagements, agree on revision turnaround and where the latest assets and reports live."),
            ("Make the handover useful", "Ask for the decisions behind the work, the approved deliverables and an owner for open items. A future team should be able to find the files and understand what to review next."),
        ],
        ["services", "full-service-digital-marketing-firm-patna", "contact"],
    ),
    "instagram-reels-production-patna": (
        "Scope your first Reels shoot",
        [
            ("Choose formats for the brief", "A product demo, founder answer and venue walkthrough need different shots. Select the formats that support your offer and ask who writes the hooks, appears on camera and approves claims."),
            ("Plan the recording session", "Record alternate openings and useful close-ups while the crew is on location. Confirm access, sound, talent permissions and how the team will handle a missed shot before setting the shoot date."),
            ("Review the first cut on a phone", "Check that captions and product details stay visible, the start delivers a clear idea and the final call to action matches the linked offer. Agree which vertical exports and editable files are included."),
        ],
        ["reels-shot-list-and-retake-checklist", "social-media-content-creators-patna", "video-production-patna"],
    ),
    "social-media-content-creators-patna": (
        "Define the creator brief and usage rights",
        [
            ("Select the right contributor", "Ask for relevant examples and decide whether the project needs a presenter, a product demonstrator or a creator who publishes to their own audience. Each role affects the brief and reporting."),
            ("Set approval and reuse terms", "Specify the formats, revisions, publishing dates and who can reuse the footage. Separate organic posting rights from paid campaign use and confirm disclosure and participant permissions before filming."),
            ("Make the handover usable", "Ask for approved captions, source file availability and the final asset list. If different teams publish the work, give each a clear version and expiry date."),
        ],
        ["instagram-reels-production-patna", "ugc-content-creation-agency-india", "content-calendar-creation-patna"],
    ),
    "content-calendar-creation-patna": (
        "What goes into a usable content calendar",
        [
            ("Start with buyer questions and real dates", "List upcoming launches, local events and recurring sales questions. Add an objective and call to action for each topic so the calendar can support real customer decisions."),
            ("Budget time for approvals", "Record the format, asset owner, review date and publication date on each row. Leave time for shoots, edits and late changes to prices or availability."),
            ("Close the month with a review", "Compare each series on the action it was designed to support. Keep useful topics, rework formats that stalled approvals and confirm next month's production capacity."),
        ],
        ["content-plan-small-business-patna", "campaign-calendar-dependencies", "content-strategy-patna"],
    ),
    "content-plan-small-business-patna": (
        "A practical first month for a small business",
        [
            ("Start with an offer you can fulfil", "Choose one priority service and gather the questions customers ask before calling or visiting. Use those questions to identify the first few pieces of content and the proof they can include."),
            ("Pick a schedule your team can maintain", "For example, turn one recorded owner Q&A into a short video, a useful post and an update to the service page. Assign one person to check information and respond to enquiries."),
            ("Review enquiries before increasing output", "Check which topics led to calls, appointments or useful conversations. Keep the formats the team can publish reliably and use repeated customer questions to set the next month's agenda."),
        ],
        ["content-calendar-creation-patna", "content-creation-services-patna", "content-strategy-patna"],
    ),
    "video-production-patna": (
        "What to agree before booking a video shoot",
        [
            ("Brief the finished video first", "Identify the audience, where the video will run, the key message and what viewers should do next. A website explainer, interview and event recap need different footage and export formats."),
            ("Confirm the shoot requirements", "List locations, speakers, access windows and shots that cannot be repeated. Plan for sound, lighting and permissions, and agree who can approve changes on the day."),
            ("Confirm editing and delivery scope", "Ask what the quote covers for revision rounds, captions, cutdowns, music licences and source files. Review the final video in the actual placements where it will be published."),
        ],
        ["commercial-video-shoot-planning-in-patna", "instagram-reels-production-patna", "video-scripting-and-hook-writing"],
    ),
    "website-design-seo-patna": (
        "What to check before and after launch",
        [
            ("Inventory the URLs that matter", "Export current pages that earn traffic or enquiries. Map retired routes to relevant replacements and preserve priority service pages where the URL can stay the same."),
            ("Test the new pages before publishing", "Check mobile layouts, form confirmations and contact links. Verify on representative pages that headings, canonical URLs and navigation all point to the intended live destinations."),
            ("Check the deployed site", "Confirm the released URLs return the expected status, the sitemap lists live canonical pages and tracking records successful enquiries. Review important URLs in Search Console after release."),
        ],
        ["website-seo-launch-checklist-in-patna", "website-migration-seo-patna", "seo-services-patna"],
    ),
    "services": (
        "Find the right service for your next decision",
        [
            ("Launch or improve a website", "Choose website design and SEO when customers need clearer service information, a better mobile journey or a more reliable enquiry route. Bring the current site and your highest-priority customer action."),
            ("Plan content your team can publish", "Choose content strategy for audience and messaging decisions, or calendar planning when you need dates, owners and review deadlines. Share your available time, channels and material."),
            ("Produce campaign assets", "Choose Reels for short social videos, creators for a talent-led brief, or video production for a larger shoot. Share where the work will run, your delivery window and who will approve it."),
        ],
        ["website-design-seo-patna", "content-calendar-creation-patna", "content-plan-small-business-patna",
         "instagram-reels-production-patna", "social-media-content-creators-patna", "video-production-patna", "about"],
    ),
}
