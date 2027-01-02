# Mailchimp: research for comparison page
Read January 2, 2027. Tags: [page] = I read the page. [search] = seen only in a search extract. NOTE lines are my comparison or inference, not a company claim. Two URLs on a line = both say it, or each supports part of it.

## 1. HOW IT WORKS
- Email campaigns: you build and send bulk emails; Standard sends up to 12x your contact limit a month, Essentials 10x, Premium 15x. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Marketing automation flows: triggered sequences with up to 4 steps on Essentials and up to 200 steps, with up to 3 starting triggers, on Standard and Premium. https://mailchimp.com/help/about-customer-journeys/ [page]
- Audiences and segmentation: contacts live in audiences, 1 on Free, 3 on Essentials, 5 on Standard, unlimited on Premium; predictive segments start at Standard. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Forms, landing pages and surveys: all three are available on every plan, Free included. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Reporting and analytics: custom reports start at Standard. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- SMS marketing (possible sixth part): a paid add-on for paid plans, needs an application, bought as monthly credits. https://mailchimp.com/help/about-sms-marketing-credits/ [page]

## 2. AI AND AGENTS
- The AI is called Intuit Assist on the pricing page; the AI tools page uses the name Intuit Intelligence. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/solutions/ai-tools/ [page]
- It writes email text (Write with AI), offers prebuilt flows with AI-written emails, and answers questions about results (Analytics AI). https://mailchimp.com/solutions/ai-tools/ [page]
- Generative AI is on Standard and Premium, not on Free or Essentials. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Credit cost: none; generative AI features are included "at no additional cost" at this time and some are in beta. https://mailchimp.com/pricing/marketing/ [page]
- The AI features are offered in English only and in select countries. https://mailchimp.com/pricing/marketing/ [page]
- AI that builds whole campaigns and segments by itself is listed as "Coming soon". https://mailchimp.com/solutions/ai-tools/ [page]
- MCP server: launched December 9, 2026. https://mailchimp.com/en/whats-new/ [page]
- MCP address is https://mcp.mailchimp.com/mcp, signed in with OAuth. https://mailchimp.com/developer/mcp/guides/getting-started [page]
- MCP plans and cost: "A Mailchimp account on any plan. The MCP server is free to use." https://mailchimp.com/developer/mcp/guides/getting-started [page]
- MCP price is stated as "free on every plan at launch, though some AI tools require their own paid plan". https://mailchimp.com/newsroom/mailchimp-launches-mcp-server-marketing-email/ [page]
- MCP works with Claude Code, Cursor, VS Code 1.102 or later and other remote MCP clients. https://mailchimp.com/developer/mcp/guides/getting-started [page]
- The ready-made connectors for Claude and ChatGPT (also Gemini and Perplexity) are limited to the Standard and Premium plans. https://mailchimp.com/solutions/ai-tools/ [page]
- NOTE: so "MCP free on every plan" and "Claude/ChatGPT connector on Standard and Premium" are both true; they are two separate routes.
- MCP permissions: Read is on by default; Write and Send are off until you switch them on. https://mailchimp.com/developer/mcp/guides/permissions [page]
- MCP Write covers segments, campaign drafts, content and audience settings, with a preview and a confirmation. https://mailchimp.com/developer/mcp/guides/permissions [page]
- MCP Send covers test emails, scheduling or unscheduling a campaign, and pausing or resuming RSS campaigns. https://mailchimp.com/developer/mcp/guides/permissions [page]
- MCP can't send right away: "An AI tool can't send a campaign immediately." It can schedule one. https://mailchimp.com/developer/mcp/guides/permissions [page]
- MCP can't reach billing or user management. https://mailchimp.com/developer/mcp/guides/permissions [page]
- The MCP tool catalog covers audiences, campaigns, signup forms, templates, landing page drafts, surveys (read), Facebook ads (read) and e-commerce data; I saw no tool for automation flows. https://mailchimp.com/developer/mcp/available-tools/full-catalog.md [page]
- Claude connector: plans campaigns from your account history and benchmarks; you then move into Mailchimp "to finalize and send". https://mailchimp.com/resources/connect-mailchimp-to-claude/ [page]
- ChatGPT connector: same role, planning in chat and finishing in Mailchimp. https://mailchimp.com/resources/connect-mailchimp-to-chatgpt/ [page]
- Connector countries are US, Canada, UK and Australia. https://mailchimp.com/resources/connect-mailchimp-to-claude/ [search]
- A separate MCP server exists for Transactional email. https://mailchimp.com/developer/transactional/guides/how-to-use-mailchimps-transactional-messaging-mcp [page]
- Public API: Marketing API keys can be made by users with Manager access or higher. https://mailchimp.com/help/about-api-keys/ [page]
- API keys created from June 22, 2026 expire after 1 year. https://mailchimp.com/help/about-api-keys/ [page]
- API limit: 10 requests at the same time per user; more return a 429 error. https://mailchimp.com/developer/marketing/api-concepts/errors [page]
- Which plans get the API: NOT FOUND (no page states a plan requirement; don't claim either way).
- CLI or coding-agent plugin: NOT FOUND (coding agents connect through the MCP server).

## 3. BILLING FINE PRINT
- What counts: subscribed, unsubscribed and non-subscribed contacts all count toward the contact limit. https://mailchimp.com/help/about-mailchimp-pricing-plans/ https://mailchimp.com/legal/terms/ [page]
- What doesn't count: archived, cleaned, deleted, reconfirmed and pending contacts. https://mailchimp.com/help/about-mailchimp-pricing-plans/ https://mailchimp.com/legal/terms/ [page]
- An archived contact comes back and counts again if its profile changes. https://mailchimp.com/legal/terms/ [page]
- Test emails and transactional emails count toward the monthly send limit. https://mailchimp.com/help/about-mailchimp-pricing-plans/ [page]
- Past the limit on a monthly paid plan: service isn't interrupted; you are charged for add-on contact blocks, based on your highest contact total in the month. https://mailchimp.com/help/about-additional-charges/ [page]
- Price of the extra contact or send blocks: NOT FOUND.
- Automatic upgrades: "Mailchimp will never automatically upgrade or downgrade your Paid Marketing Plan", but overage charges are automatic. https://mailchimp.com/legal/terms/ [page]
- Past the limit on an annual plan: sending is put on hold until you upgrade, clean up or the limit refreshes. https://mailchimp.com/legal/terms/ [page]
- Past the limit on Free: sending is paused. https://mailchimp.com/help/about-mailchimp-pricing-plans/ [page]
- Upgrades take effect right away and are prorated; downgrades start at the next billing cycle. https://mailchimp.com/help/change-or-pause-your-pricing-plan/ [page]
- You get one downgrade to Free; exceeding the Free limits more than once after that can disqualify the account from Free. https://mailchimp.com/legal/terms/ https://mailchimp.com/help/change-or-pause-your-pricing-plan/ [page]
- Contract: plans are monthly by default, with no refunds on monthly plans. https://mailchimp.com/legal/terms/ [page]
- Pausing: a paid plan can be paused for 3 or 6 months, at most 2 pauses in 12 months. https://mailchimp.com/help/change-or-pause-your-pricing-plan/ [page]
- Cancelling: pause, move to Free, or delete the account; deleting is permanent. https://mailchimp.com/help/close-an-account/ [page]
- Annual plans exist only for Premium, and for Standard at 10,000+ contacts, through sales. https://mailchimp.com/pricing/marketing/ [page]
- Annual price or yearly discount percentage: NOT FOUND (quoted by sales).
- Annual plans carry a 60-day money-back guarantee. https://mailchimp.com/legal/terms/ [page]
- Annual plans can't be combined with the introductory or nonprofit discount. https://mailchimp.com/legal/terms/ [page]
- Introductory offer: 15% off for 12 months at 10,000+ contacts, then list price; it also applies to add-on blocks. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/legal/terms/ [page]
- Trial: 14 days on Essentials and Standard, payment details required, one per account. https://mailchimp.com/pricing/marketing/ [page]
- Premium trial: 1 month through sales for qualified new customers. https://mailchimp.com/pricing/marketing/ [page]
- Extra users: seats are fixed by plan (1, 3, 5, unlimited). https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Buying extra seats without a higher plan: NOT FOUND.
- Pay As You Go: Essentials features, 1 credit per email, smallest block 5,000 credits, credits expire after 12 months, no refunds. https://mailchimp.com/help/about-the-pay-as-you-go-plan/ [page]
- Pay As You Go price: NOT FOUND (shown only inside an account).
- Transactional email add-on: from $20 per block of 25,000 emails for 1 to 20 blocks a month, falling to $10 a block at 161+. https://mailchimp.com/pricing/transactional-email/ [page]
- Transactional email needs Standard or Premium; unused blocks don't roll over. https://mailchimp.com/pricing/transactional-email/ [page]
- Dedicated IP for transactional email: $29.95 a month. https://mailchimp.com/pricing/transactional-email/ [page]
- SMS credits: renew monthly, don't roll over, no refunds; in the US 1 credit per SMS and 3 per MMS, in the UK 5 per SMS. https://mailchimp.com/help/about-sms-marketing-credits/ [page]
- SMS credit price: NOT FOUND.

## 4. PLANS
- Free, $0: 250 contacts, 500 emails a month, 250 a day, 1 user, 1 audience. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Free includes forms, landing pages, surveys and social posting. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Free lacks: working automation flows (preview only), A/B tests, scheduling, removing Mailchimp branding, SMS. https://mailchimp.com/pricing/marketing/compare-plans/ https://mailchimp.com/help/about-mailchimp-pricing-plans/ [page]
- Free lacks: sending custom-coded templates (you can make them but not send them). https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Essentials, from $13 at 500 contacts: 10x sends, 3 users, 3 audiences, at most 50,000 contacts. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Essentials key things: A/B tests, scheduling, branding removed, flows of up to 4 steps. https://mailchimp.com/pricing/marketing/compare-plans/ https://mailchimp.com/help/about-customer-journeys/ [page]
- Essentials lacks: generative AI, custom reports, dynamic content, multivariate tests, send time optimization, flow branching, custom-coded template sending, scheduled social posts. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Standard, from $20 at 500 contacts: 12x sends, 5 users, 5 audiences, at most 100,000 contacts. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Standard key things: generative AI, flows of up to 200 steps, predictive segments, multivariate tests (up to 8 variations); also custom reports and 1 onboarding session. https://mailchimp.com/pricing/marketing/compare-plans/ https://mailchimp.com/help/about-customer-journeys/ [page]
- Standard lacks: phone and priority support, single sign-on, SCIM, more than 5 users. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Premium, from $350 with 10,000 contacts: 15x sends (150,000), unlimited users and audiences. https://mailchimp.com/pricing/marketing/ https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Premium key things: phone and priority support, unlimited users, single sign-on and SCIM, 4 onboarding sessions with a specialist. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Premium goes up to 200,000 contacts at set prices; above that it is a custom quote. https://mailchimp.com/pricing/marketing/ [page]
- A/B tests: one variable, up to 3 variations. https://mailchimp.com/help/about-ab-tests/ [page]
- NOTE differs from facts file: none of the prices or plan limits I checked differ.
- NOTE page conflict: the pricing page says Standard has "Up to 200 flows"; the help center says up to 200 steps per flow. Safe wording: "flows of up to 200 steps".
- Pricing page wording for that conflict: "Up to 200 flows". https://mailchimp.com/pricing/marketing/ https://mailchimp.com/pricing/marketing/compare-plans/ [page]

## 5. SUPPORT
- Free: email support for the first 30 days only. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Essentials and Standard: 24/7 email and chat. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Premium: adds phone and priority support. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Phone support is in English only. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Customer success help is listed for accounts with 30,000+ contacts. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Phone support hours: NOT FOUND.

## 6. INTEGRATIONS AND EXPORT
- Mailchimp states "300+" integrations. https://mailchimp.com/pricing/marketing/ [page]
- Export: an account export gives a ZIP with emails, audiences as CSV, reports, templates, files, SMS, events and e-commerce data. https://mailchimp.com/help/export-back-up-data/ [page]
- Account export is limited to 1 every 24 hours. https://mailchimp.com/help/export-back-up-data/ [page]
- Deleted audiences and some other deleted items can't be exported. https://mailchimp.com/help/export-back-up-data/ [page]
- Manager-level users can't export audiences. https://mailchimp.com/help/manage-user-levels-in-your-account/ [page]

## 7. LIMITS AND STRENGTHS
- Limit: you pay for unsubscribed and non-subscribed contacts until you archive them. https://mailchimp.com/help/about-mailchimp-pricing-plans/ https://mailchimp.com/legal/terms/ [page]
- Limit: automation doesn't run on Free, and stops at 4 steps on Essentials. https://mailchimp.com/pricing/marketing/compare-plans/ https://mailchimp.com/help/about-customer-journeys/ [page]
- Limit: going over your contacts on a monthly plan adds charges by itself, billed on the month's peak. https://mailchimp.com/help/about-additional-charges/ [page]
- Limit: no generative AI below Standard, and English only. https://mailchimp.com/pricing/marketing/ [page]
- Limit: Free stops at 500 emails a month and loses email support after 30 days. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Good at: forms, landing pages and surveys on every plan, Free included. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Good at: an MCP server on any plan, free, with preview and confirmation and sending off by default. https://mailchimp.com/developer/mcp/guides/getting-started https://mailchimp.com/developer/mcp/guides/permissions [page]
- Good at: 24/7 email and chat support from the $13 plan. https://mailchimp.com/pricing/marketing/compare-plans/ [page]
- Good at: Pay As You Go credits for people who send rarely. https://mailchimp.com/help/about-the-pay-as-you-go-plan/ [page]
