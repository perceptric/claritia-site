# Klaviyo: research for comparison page
Read January 2, 2027. Tags: [page] = I read the page. [search] = seen only in a search extract. NOTE lines are my comparison or inference, not a company claim. Two URLs on a line = both say it, or each supports part of it.

## 1. HOW IT WORKS
- Klaviyo Data Platform and segmentation: every customer has a profile built from store data and events; segments are on every plan. https://www.klaviyo.com/pricing [page]
- Campaigns and flows: one-off sends and automated sequences, both included on every plan, Free too. https://www.klaviyo.com/pricing [page]
- Mobile messaging: SMS in 20+ countries, plus RCS, WhatsApp and mobile push. https://www.klaviyo.com/products/sms-marketing https://www.klaviyo.com/pricing [page]
- Composer, the AI marketing agent: builds campaigns and audits flows from a chat, with $10 of use free each month. https://help.klaviyo.com/hc/en-us/articles/55587298026395 [page]
- Service tools (Customer Hub, Helpdesk, Customer Agent): a customer account area, a ticket inbox and an AI support agent, sold as add-ons beyond small free allowances. https://www.klaviyo.com/pricing https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Reviews (possible sixth part): collects product reviews, 50 orders a month on Free and Email, no order limit on Marketing. https://www.klaviyo.com/pricing [page]

## 2. AI AND AGENTS
- The AI is called K:AI; its two main agents are Composer (marketing) and Customer Agent (support). https://www.klaviyo.com/solutions/ai [page]
- Composer builds the audience, drafts the content and maps the send plan for a campaign, and finds problems in campaigns, segments and flows. https://www.klaviyo.com/solutions/ai [page]
- Composer needs your approval: "nothing goes live without human approval". https://www.klaviyo.com/pricing [page]
- Composer plans: free plan with $10 (1,000 credits) a month on every account; paid at $20 (2x), $100 (10x) and $1,000 (100x). https://help.klaviyo.com/hc/en-us/articles/55587298026395 [page]
- Composer free plan has a weekly limit since November 16, 2026. https://help.klaviyo.com/hc/en-us/articles/55587298026395 [page]
- Composer estimates: creating a campaign $0.10 to $10, analyzing data $0.35 to $0.90, auditing a flow, form or template $0.10 to $4.50; support questions are free. https://help.klaviyo.com/hc/en-us/articles/55587298026395 [page]
- Composer at the limit: stops on the free plan; paid plans stop or buy $10 refills automatically, as you choose. https://help.klaviyo.com/hc/en-us/articles/55587298026395 [page]
- Customer Agent answers customers in web chat, email, SMS and WhatsApp; 10 resolutions a month are free, then from $50 for 75. https://www.klaviyo.com/pricing [page]
- Predicted lifetime value, churn risk and AI text and image tools are part of the platform. https://www.klaviyo.com/solutions/ai https://www.klaviyo.com/pricing [page]
- MCP server at https://mcp.klaviyo.com/mcp, signed in with OAuth; a local version exists too. https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server [page]
- MCP size: "over 300 tools" per the developer docs, updated December 21, 2026. https://developers.klaviyo.com/en/docs/klaviyo_mcp_server_available_tools [page]
- NOTE page conflict: the marketing page says "more than 260 tools". Use the developer docs' number or "hundreds of tools".
- The other number is on the MCP product page. https://www.klaviyo.com/solutions/ai/klaviyo-mcp-server [page]
- MCP works with the listed Claude connector, the Klaviyo app for ChatGPT, Cursor, VS Code and Claude Code. https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server https://www.klaviyo.com/solutions/ai/klaviyo-mcp-server [page]
- MCP can read reports, campaigns, flows, segments and profiles. https://developers.klaviyo.com/en/docs/klaviyo_mcp_server_available_tools [page]
- MCP can create and change campaigns, templates, flows and segments. https://developers.klaviyo.com/en/docs/klaviyo_mcp_server_available_tools [page]
- MCP can send: it has a tool to send a campaign to its audience and one to schedule it, and can cancel a send. https://developers.klaviyo.com/en/docs/klaviyo_mcp_server_available_tools [page]
- NOTE: some MCP tools are beta, preview or switched on per account, and may not all appear in ChatGPT. Say "can send", not "sends from ChatGPT".
- Preview tools "may become billable". https://developers.klaviyo.com/en/docs/klaviyo_mcp_server_available_tools [page]
- MCP has a read-only mode that turns off every tool that changes data. https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server [page]
- MCP access is for Owner, Admin or Manager users, or custom roles with the Integrations permission. https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server [page]
- A custom connector in Claude needs a paid Claude plan (Pro, Max, Team or Enterprise). https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server [page]
- Which Klaviyo plans include MCP, and its cost: NOT FOUND (no page I read names a required plan or a charge).
- NOTE page conflict: the Claude page says you connect with an API key; the developer docs say OAuth. Trust the developer docs.
- The API-key wording is on the Claude integration page. https://www.klaviyo.com/integrate/claude [page]
- Public API: limits are set per account and per endpoint, from 1 a second up to 350 a second. https://developers.klaviyo.com/en/docs/rate_limits_and_error_handling [page]
- Which plans get the API: NOT FOUND (no plan requirement stated).
- CLI: Klaviyo CLI runs every API operation from a terminal, for people or AI agents. https://developers.klaviyo.com/en/docs/klaviyo_cli [page]
- Coding agents: Klaviyo publishes agent skills and setup for Claude Code, Cursor and Codex. https://developers.klaviyo.com/en/agents [page]

## 3. BILLING FINE PRINT
- What counts: active profiles, meaning every profile you can email, whether or not the person signed up for marketing. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- What doesn't count: suppressed and deleted profiles, and profiles with no email address. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- "Unsubscribed and suppressed contacts do not count." https://www.klaviyo.com/platform/how-klaviyo-pricing-works [page]
- Bounced emails count toward your sends; skipped emails and double opt-in emails don't. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Past the profile limit on a paid plan: you keep sending and move to the higher tier at the next billing cycle. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Past the profile limit on Free: you can't send until you are back under it. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Past the send limit: you choose flexible overages, an automatic upgrade, or stopping. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Automatic downgrade: none after you clean your list, unless you switch on flexible sending's auto-downgrade. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Downgrades start at the next cycle, with no refund for the current one. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Upgrades start right away. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Upgrades of Customer Hub, Personalization and Advanced KDP are prorated; for plans that aren't prorated, an upgrade charges the whole difference for the current cycle. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- NOTE page conflict: the pricing page's FAQ says plan upgrades are prorated, without exceptions. Leave proration out.
- The pricing FAQ uses the word "prorated". https://www.klaviyo.com/pricing [page]
- Contract: self-serve plans are monthly; annual billing comes only with Custom plans through sales. https://www.klaviyo.com/pricing https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Yearly discount: NOT FOUND (no figure; Custom plans mention volume pricing).
- Auto-renewal: plans renew for the same term; notice is 5 days on monthly billing and 30 days on other terms. https://www.klaviyo.com/legal/terms-of-service [page]
- Cancelling: at the end of the cycle, or right away without a refund. https://help.klaviyo.com/hc/en-us/articles/1260805595309 [page]
- Cancelling everything switches off sending, forms and integrations. https://help.klaviyo.com/hc/en-us/articles/1260805595309 [page]
- Refunds: "All Fees for Services are due and payable in US Dollars and are non-refundable." https://www.klaviyo.com/legal/terms-of-service [page]
- A free account unused for 12 months can be closed. https://www.klaviyo.com/legal/terms-of-service [page]
- Extra users: no seat charge appears on any official page I read; official statement NOT FOUND.
- Extra users, community answer only (not official): no charge for seats. https://community.klaviyo.com/accounts-and-settings-2/how-many-admin-users-spots-are-available-per-plan-do-extra-admin-seats-cost-9628 [search]
- Add-on, Personalization: from $100 a month. https://www.klaviyo.com/pricing [page]
- Add-on, Advanced Klaviyo Data Platform: from $500 a month, for 100,000 profiles, and suppressed profiles count here. https://www.klaviyo.com/pricing [page]
- Add-on, Customer Agent: from $50 a month for 75 resolutions. https://www.klaviyo.com/pricing [page]
- Add-on, Social marketing: from $50 a month. https://www.klaviyo.com/pricing [page]
- Add-on, Reviews: from $25 a month. https://www.klaviyo.com/pricing [page]
- NOTE page conflict: Helpdesk is from $40 on the pricing calculator and from $10 for 50 tickets in the help center; Customer Hub is from $4 and $20. Don't publish either price.
- The help center prices in that conflict (Helpdesk $10, Customer Hub $20). https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- The pricing page prices in that conflict (Helpdesk $40, Customer Hub $4). https://www.klaviyo.com/pricing [page]
- US text messages: $0.011 per SMS on a toll-free number, $0.02 per MMS, carrier fees included; unused mobile money doesn't roll over. https://www.klaviyo.com/pricing [page]
- Support packages above Standard cost extra (section 5). https://www.klaviyo.com/pricing [page]

## 4. PLANS
- Free, $0: 250 active profiles, 500 emails a month, $10 of Composer, $5 of mobile messages. https://www.klaviyo.com/pricing [page]
- Free key things: campaigns, flows, segments and reviews for 50 orders a month. https://www.klaviyo.com/pricing [page]
- Free lacks: A/B testing, Personalization, human support after 60 days. https://www.klaviyo.com/pricing [page]
- Free set up through Wix: 3 live automated messages, 1 live form and Klaviyo branding. https://help.klaviyo.com/hc/en-us/articles/58108172085659 [page]
- NOTE: the 3-automation and 1-form limit is documented only for Klaviyo in Wix; don't apply it to all Free accounts.
- Email, from $20 at 500 profiles: 5,000 emails a month (10x profiles). https://www.klaviyo.com/pricing [page]
- Email key things: A/B testing, flows, predictive analytics, $10 of Composer. https://www.klaviyo.com/pricing [page]
- Email lacks: social marketing and Customer Hub past 250 profiles, reviews past 50 orders a month, Personalization. https://www.klaviyo.com/pricing [page]
- Marketing, from $25 at 500 profiles: Email plus social marketing and Customer Hub for the whole list and reviews with no order limit. https://www.klaviyo.com/pricing [page]
- Marketing offer: first month $1, up to 5,000 profiles. https://www.klaviyo.com/pricing [page]
- Marketing lacks: Personalization (add-on), single sign-on, a dedicated success manager. https://www.klaviyo.com/pricing [page]
- Custom, price from sales: over 150,000 profiles, annual billing, single sign-on, dedicated success manager. https://www.klaviyo.com/pricing [page]
- 160+ email templates, free to use once you sign up. https://www.klaviyo.com/features/email-templates [page]
- NOTE differs from facts file: no price differs. Its open question is answered: suppressed profiles don't count.

## 5. SUPPORT
- Free: email for the first 60 days, then only the AI assistant, help center and community; no human chat. https://help.klaviyo.com/hc/en-us/articles/115001002272 [page]
- Paid plans: email 24/7. https://help.klaviyo.com/hc/en-us/articles/115001002272 [page]
- Paid plans: human chat 24/5; weekend hours vary by support package. https://help.klaviyo.com/hc/en-us/articles/115001002272 [page]
- Standard support, included: replies in 4 to 48 hours, live chat on weekdays. https://www.klaviyo.com/pricing [page]
- Professional support, from $500 a month: replies in 2 to 24 hours, chat on weekends too. https://www.klaviyo.com/pricing [page]
- Enterprise support, from $1,800 a month: replies in 1 to 12 hours, 24/7 chat, a dedicated architect. https://www.klaviyo.com/pricing [page]
- Phone support: NOT FOUND.

## 6. INTEGRATIONS AND EXPORT
- Klaviyo states "400+" apps and integrations. https://www.klaviyo.com/integrate https://www.klaviyo.com/pricing [page]
- One integration per type in an account, so two stores on the same platform need two accounts. https://help.klaviyo.com/hc/en-us/articles/115005081007 [page]
- Reviews works only with Shopify and WooCommerce. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Export in the app: profiles, campaign and flow results, and templates. https://help.klaviyo.com/hc/en-us/articles/1260805595309 [page]
- Export by API: metrics, events, profiles, lists and unsubscribes, or a data warehouse sync. https://developers.klaviyo.com/en/docs/export_data_from_klaviyo [page]

## 7. LIMITS AND STRENGTHS
- Limit: list growth moves you to a higher tier, but cleaning the list doesn't bring the price down by itself. https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Limit: no yearly plan on self-serve. https://www.klaviyo.com/pricing https://help.klaviyo.com/hc/en-us/articles/115000976672 [page]
- Limit: no A/B testing and no human support after 60 days on Free. https://www.klaviyo.com/pricing https://help.klaviyo.com/hc/en-us/articles/115001002272 [page]
- Limit: one integration per type in an account. https://help.klaviyo.com/hc/en-us/articles/115005081007 [page]
- Limit: support on weekends and faster replies cost $500 a month or more. https://www.klaviyo.com/pricing [page]
- Good at: using store and event data, with predicted lifetime value and churn risk. https://www.klaviyo.com/solutions/ai [page]
- Good at: AI access; over 300 MCP tools that can create and send campaigns, plus a CLI. https://developers.klaviyo.com/en/docs/klaviyo_mcp_server_available_tools https://developers.klaviyo.com/en/docs/klaviyo_cli [page]
- Good at: flows on every plan, Free included, and unsubscribed or suppressed people aren't billed. https://www.klaviyo.com/pricing https://www.klaviyo.com/platform/how-klaviyo-pricing-works [page]
