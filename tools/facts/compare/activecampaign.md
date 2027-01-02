# ActiveCampaign (checked Jan 2, 2027)
Tags: [page] = page read. [search] = seen only in a search extract (help.activecampaign.com refuses automated access). [facts file] = figure carried over from tools/facts/activecampaign.md (Dec 22, 2026), because live prices load by script and could not be re-read.

## 1. HOW IT WORKS
- Active Intelligence: AI that drafts campaigns, automations, segments and reports from a plain request; you review before anything goes live; on every plan. https://www.activecampaign.com/platform/active-intelligence [page]
- Marketing Automation: a visual builder with 45 triggers, If/Else splits, goals and 300 pre-built AI blueprints, across email, SMS and WhatsApp. https://www.activecampaign.com/platform/marketing-automation [page]
- The pricing table separately counts 950+ automation recipes. https://www.activecampaign.com/pricing [page]
- Email Marketing: a drag-and-drop designer with 250+ templates. https://www.activecampaign.com/pricing [page]
- CRM: every plan has contact profiles, custom fields, tags and lists; deal pipelines and lead scoring come with the paid Pipelines add-on, from Plus. https://www.activecampaign.com/about/faq [page]
- SMS Marketing and WhatsApp Messaging: both paid add-ons, from Plus. https://www.activecampaign.com/pricing [page]
- SMS broadcasts go to the US, UK and Australia only; MMS to the US and Australia only. https://www.activecampaign.com/pricing [page]
- Also: transactional email is a separate add-on (Postmark), available on all plans. https://www.activecampaign.com/platform/transactional-email [page]

## 2. AI AND AGENTS
- Name: Active Intelligence, on every plan. https://www.activecampaign.com/pricing [page]
- Monthly AI credits: Starter 10, Plus 50, Pro 500, Enterprise 500. https://www.activecampaign.com/pricing [page]
- Campaigns, automations, reports and contact import by AI keep working when credits run out; images, translated sends and industry intelligence pause. https://www.activecampaign.com/pricing [page]
- Included credits expire monthly, do not roll over and are non-refundable. https://www.activecampaign.com/legal/terms-of-service [page]
- Credit cost: image about 3; translated email 0.04 per contact; AI action inside an automation 0.04 per contact; external intelligence about 3. https://help.activecampaign.com/hc/en-us/articles/31101726158492-Active-Intelligence-Credits-FAQs [search]
- Extra credits: packs of 100 from $10 a month; a trial gets 100 credits. https://help.activecampaign.com/hc/en-us/articles/31101726158492-Active-Intelligence-Credits-FAQs [search]
- CONFLICT: an older version of that help article gives 500 credits on every plan; the live pricing page says 10/50/500/500, so use that. https://help.activecampaign.com/hc/en-us/articles/31101726158492-Active-Intelligence-Credits-FAQs [search]
- AI content and image generation start at Plus; predictive sending starts at Pro. https://www.activecampaign.com/pricing [page]
- Migration Agent (Dec 2026) rebuilds an account from Mailchimp, HubSpot, Brevo, Klaviyo or Braze as drafts. https://www.activecampaign.com/release-notes [page]
- MCP: works with Claude, ChatGPT, Cursor and any client that supports remote MCP. https://developers.activecampaign.com/page/mcp [page]
- MCP is on every plan. https://www.activecampaign.com/pricing [page]
- MCP tools: 454 in total, 339 that read and 115 that write (page updated Dec 18, 2026). https://developers.activecampaign.com/page/mcp-available-tools [page]
- Reads and changes campaigns, contacts, segments, automations, deals, forms, SMS and WhatsApp, ecommerce data. https://developers.activecampaign.com/page/mcp-available-tools [page]
- Can it send? Yes. prepare_campaign_send first, then confirm_campaign_send after the person agrees; scheduling works the same way. https://developers.activecampaign.com/page/mcp-available-tools [page]
- SMS broadcasts are created as drafts; a WhatsApp template message can be sent. https://developers.activecampaign.com/page/mcp-available-tools [page]
- A connection can only do what its user can do; an account admin must set it up. https://developers.activecampaign.com/page/connect-claude [page]
- ChatGPT uses 1 credit for each AI action that generates or edits a campaign. https://help.activecampaign.com/hc/en-us/articles/25275642445724-Connect-ActiveCampaign-to-ChatGPT [search]
- Cost of using Claude over MCP: NOT FOUND (only the ChatGPT article states a credit cost).
- It also connects outward to other apps (Canva, Webflow, Stripe, Calendly and others, or any MCP server); connecting costs no credits. https://www.activecampaign.com/platform/ai-mcp [page]
- API and webhooks: every plan. https://www.activecampaign.com/pricing [page]
- API limit: 5 requests a second per account. https://developers.activecampaign.com/reference/rate-limits [page]
- API tokens are per user; there is no read-only token. https://www.activecampaign.com/auth.md [page]
- Coding agents: it publishes an agent skill called "activecampaign-api". https://www.activecampaign.com/.well-known/agent-skills/index.json [page]
- Official command-line tool (CLI): NOT FOUND.

## 3. BILLING FINE PRINT
- You pay by number of contacts plus plan. https://www.activecampaign.com/pricing [page]
- Accounts created on or after Nov 3, 2025: ALL contacts count, including unsubscribed, unconfirmed and bounced. Older accounts: active contacts only. https://help.activecampaign.com/hc/en-us/articles/115000337324-Do-unsubscribed-unconfirmed-or-bounced-contacts-count-against-my-contact-limit [search]
- Monthly sends: 10x your contact limit on Starter and Plus, 12x on Pro, 15x on Enterprise. https://www.activecampaign.com/pricing [page]
- Over the contact limit: campaigns do not send and "Send an email" automation steps are skipped; forms still add contacts. https://help.activecampaign.com/hc/en-us/articles/115000364264-What-happens-when-I-reach-my-contact-limit [search]
- Over the send limit, CONFLICT, version A (terms): no more messages, including scheduled ones, until the next monthly period. https://www.activecampaign.com/legal/terms-of-service [page]
- Over the send limit, CONFLICT, version B (help center): sending continues at $0.005 per email, and email stops once overage reaches three times your limit. https://help.activecampaign.com/hc/en-us/articles/10918125380764-About-email-send-limits-and-overage-fees [search]
- Because A and B disagree, do not publish either as a flat fact.
- The pricing FAQ says you are never locked out or forced to pay unexpected fees. https://www.activecampaign.com/pricing [page]
- Auto-upgrade is off unless you turn it on; once on, the fee rises immediately, prorated, and renewals follow the higher price. https://www.activecampaign.com/legal/terms-of-service [page]
- The contact limit does not rise by itself unless auto-upgrade is on. https://help.activecampaign.com/hc/en-us/articles/115000337284-Does-ActiveCampaign-automatically-increase-my-contact-limit [search]
- Downgrading: you contact its Customer Experience team. https://help.activecampaign.com/hc/en-us/articles/206427744-How-do-I-change-my-plan- [search]
- Terms: monthly, quarterly or annual; renews until cancelled. https://www.activecampaign.com/legal/terms-of-service [page]
- Cancel in the dashboard or by email; it takes effect at the end of the period, and contact data is not accessible afterwards, so export first. https://www.activecampaign.com/legal/terms-of-service [page]
- Refunds: 30-day money-back guarantee, first subscription only, full subscription fees. https://www.activecampaign.com/legal/money-back-guarantee-terms-and-conditions [page]
- The guarantee needs you to cancel first, then ask by support ticket; it excludes SMS and WhatsApp credits, one-time purchases and paused subscriptions. https://www.activecampaign.com/legal/money-back-guarantee-terms-and-conditions [page]
- Outside that guarantee, the policy is no partial or full refunds. https://help.activecampaign.com/hc/en-us/articles/218253598-Refund-Policy [search]
- Monthly plans can be paused. https://help.activecampaign.com/hc/en-us/articles/13613456314652-Pause-billing-for-your-ActiveCampaign-account [search]
- Yearly vs monthly: Starter for 1,000 contacts is $15 a month billed yearly or $19 billed monthly. https://www.activecampaign.com/blog/email-marketing-software-comparison-guide [page]
- That gap is about 21% on Starter (own arithmetic, not a stated discount); an official yearly discount percentage: NOT FOUND.
- Extra user price: NOT FOUND.
- Add-ons: Pipelines, Sales Engagement, SMS, WhatsApp (from Plus); transactional email (all plans); custom reporting (Plus and Pro, included in Enterprise). https://www.activecampaign.com/pricing [page]
- Add-on prices: NOT FOUND (the page loads them by script).
- WhatsApp tiers: Core 3 users and 2 lines; Advanced 5 users and 5 lines; Premium 8 users and 5 lines. https://www.activecampaign.com/pricing/whatsapp [page]
- Each WhatsApp number gets 1,000 free service messages a month; the rest use prepaid credits. https://help.activecampaign.com/hc/en-us/articles/20677457960860-Purchasing-WhatsApp-Messaging-through-ActiveCampaign [search]
- WhatsApp credits expire monthly. https://www.activecampaign.com/legal/terms-of-service [page]
- Unused SMS credits do not roll over. https://help.activecampaign.com/hc/en-us/articles/115000105844-Purchase-the-SMS-add-on [search]

## 4. PLANS
Prices are for 1,000 contacts, a month, billed yearly.
- No free plan is listed; 14-day trial, no card. https://www.activecampaign.com/pricing [page]
### Starter
- Price: $15. https://www.activecampaign.com/blog/email-marketing-software-comparison-guide [page]
- Limits: 10,000 sends, 1 user, 10 AI credits. https://www.activecampaign.com/pricing [page]
- Matters most: AI-drafted campaigns and automations; 5 actions per automation; up to 5 lists; API, webhooks and MCP. https://www.activecampaign.com/pricing [page]
- Lacks: landing pages, AI text and image generation, SMS/WhatsApp/CRM add-ons, event tracking, conditional content. https://www.activecampaign.com/pricing [page]
### Plus
- Price: $49. https://www.activecampaign.com/pricing [facts file]
- Limits: 10,000 sends, 1 user, 50 AI credits. https://www.activecampaign.com/pricing [page]
- Matters most: unlimited automation actions; landing pages and site messages; AI content and images; the right to buy SMS, WhatsApp and CRM add-ons. https://www.activecampaign.com/pricing [page]
- Lacks: conditional content, predictive sending, A/B tests inside automations, attribution. https://www.activecampaign.com/pricing [page]
### Pro
- Price: $79. https://www.activecampaign.com/pricing [facts file]
- Limits: 12,000 sends, 3 users, 500 AI credits. https://www.activecampaign.com/pricing [page]
- Matters most: conditional content; predictive sending; attribution and conversions; A/B tests in automations (also priority support). https://www.activecampaign.com/pricing [page]
- Lacks: single sign-on, Salesforce integration, custom objects. https://www.activecampaign.com/pricing [page]
### Enterprise
- Price: $145. https://www.activecampaign.com/pricing [facts file]
- Limits: 15,000 sends, 5 users, 500 AI credits. https://www.activecampaign.com/pricing [page]
- Matters most: single sign-on and HIPAA; custom objects; Salesforce and Dynamics; dedicated account team with an uptime SLA. https://www.activecampaign.com/pricing [page]
- Lacks: Pipelines, Sales Engagement, SMS and WhatsApp are still paid add-ons. https://www.activecampaign.com/pricing [page]
### Against the facts file
- Limits and features match. Plus, Pro and Enterprise prices could not be re-read; Starter $15 is confirmed by its blog and CRM page. https://www.activecampaign.com/platform/sales-crm [page]
- New: $19 monthly Starter price, and how unsubscribed contacts count (the facts file left that open).

## 5. SUPPORT
- Email and chat on every plan: basic on Starter and Plus, priority on Pro and Enterprise. https://www.activecampaign.com/pricing [page]
- Enterprise adds a dedicated account team and an SLA. https://www.activecampaign.com/pricing [page]
- Chat hours: Mon-Fri 3am-11pm CT, Sunday 6pm-11pm CT, English only; outside hours a chat becomes a ticket. https://help.activecampaign.com/hc/en-us/articles/115001161170-Get-help-with-your-ActiveCampaign-account [search]
- Its own pages may also claim 24/7 support; I could not find a page to cite for that, so treat the chat hours as unconfirmed.
- Phone: an automated line only, as shown on its contact page. https://www.activecampaign.com/contact [page]
- Free migration of up to 10 objects, on qualifying plans. https://www.activecampaign.com/services/onboarding [page]

## 6. INTEGRATIONS AND EXPORT
- "1,000+" integrations. https://www.activecampaign.com/pricing [page]
- Export contacts: Contacts > ellipsis menu > Export, as CSV, on all four plans; the download link lasts 7 days. https://help.activecampaign.com/hc/en-us/articles/221393808-How-do-I-export-all-contacts [search]
- Contact notes are not in that export; the article points to the API or Zapier for them. https://help.activecampaign.com/hc/en-us/articles/221393808-How-do-I-export-all-contacts [search]
- Automation export: NOT FOUND (not researched in depth).

## 7. LIMITS AND STRENGTHS
Shortcomings
- On newer accounts, unsubscribed and bounced contacts count toward what you pay for. https://help.activecampaign.com/hc/en-us/articles/115000337324-Do-unsubscribed-unconfirmed-or-bounced-contacts-count-against-my-contact-limit [search]
- Starter stops at 5 actions per automation and has no landing pages. https://www.activecampaign.com/pricing [page]
- Conditional content and predictive sending start at Pro. https://www.activecampaign.com/pricing [page]
- Deal pipelines, SMS and WhatsApp cost extra on every plan that can have them, and Plus has 1 user. https://www.activecampaign.com/pricing [page]
Does well
- Deep automation: 45 triggers, with unlimited actions from Plus. https://www.activecampaign.com/platform/marketing-automation [page]
- A very wide AI connector: 454 tools on every plan, including sending after you confirm. https://developers.activecampaign.com/page/mcp-available-tools [page]
- 1,000+ integrations, with API and webhooks on every plan. https://www.activecampaign.com/pricing [page]
