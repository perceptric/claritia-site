# Claritia: what the app does today

Read from the app's code (`perceptric/claritia`, `main` at 82eda97) on January 2, 2027. This page wins over older wording anywhere else.
Use these names: they're what the person sees in the app. When the app changes, read the code again and change this page first.

## Plans
Free $0 · Growth $59 ($47 billed yearly) · Pro $199 ($159) · Scale $499 ($399) a month.

| | Free | Trial (14 days of Pro, no card) | Growth | Pro | Scale |
|---|---|---|---|---|---|
| Campaign and workflow emails a month | 500 | 1,000 in all | 10,000 | 50,000 | 200,000 |
| Transactional emails a month (counted apart) | 100 | 100 | 10,000 | 50,000 | 250,000 |
| AI credits | 100 | 100 in all | 2,000 | 7,500 | 20,000 |
| Form submissions | 100 | 250 in all | 2,500 | 10,000 | Unlimited |
| Social accounts | 1 | 3 | 5 | 15 | 50 |
| People | 1 | Unlimited | Unlimited | Unlimited | Unlimited |

- No contact limit on any plan. 10,000 more emails: $15 on Growth (3 at most), $10 on Pro (5 at most), $7 on Scale. 1,000 more credits: $25, $22, $18.
- From Growth: CRM sync, payments and signatures on forms, no badge. From Pro: custom tracking domain, Deliverability, follow-ups from your own domain. Scale: Salesforce, own domain for forms. The trial has all of Pro. Everything else is on every plan.
- Credits: a chat step 1 on Haiku 5.5 (the default), 2 on Sonnet 5.5, 4 on Opus 5.5. A workflow 2, a segment from plain words 1, a whole form about 10.
- Past the monthly limit: campaign and workflow emails wait for next month. Transactional sends are refused with a 429 error; owners get an email at 80% and 100%. Free's form answers past 100 are saved but hidden until an upgrade or the next month.

## Brand and Tia (the AI agent)
- Settings > Brand > Import from website reads the home page and one more page. It saves the logo, colors, fonts, button and field styles, three photos, a voice summary, and a design and image guide. Everything can be edited, and importing again keeps the edits. It uses no credits. The brand book adds a tagline, tone, words to use or avoid and rules.
- Settings > Business holds Offer, Audience, Problem, Proof, Competitor and Goal. The import suggests them, each with the exact quote from the site, and only the ones a person confirms reach Tia as facts.
- Notes: Goal, Audience, Lesson or Fact, up to 60. People add them, Tia saves some, and every teammate's chat uses them.
- Tia works in Chat and in a panel beside campaigns, emails and forms. She plans campaigns, writes emails, posts and forms, finds and tags people, makes segments and reads results. She can publish, pause or resume a workflow.
- Sending, scheduling and publishing from chat stop at a Confirm card, and only an owner can confirm.
- 15 ready skills, such as Plan a campaign, Launch an event, Write an email, Pre-send check, Improve open rates, Find an audience, Verify claims, Proofread and Review results.
- One workspace holds one brand. Several brands or clients each need their own workspace and plan.
- Limits: in the chat she takes typed or dictated text and one CSV or text file, no images or PDFs (the form studio does take those). She can't search the web, build a workflow's steps from the chat, or make landing pages, videos or pictures for posts.

## Campaigns
- New campaign: Blank, From a template, or Plan with Tia. From one sentence she writes the goal, dates, brief, pieces and tasks, then the email and form drafts, and post drafts when a social account is connected.
- Seven tabs: Overview, Tasks, Pieces, Calendar, Docs, Results, Activity. At the top: status, dates, owner, goal with a target number and a progress meter, audience, channels and link tag.
- Pieces: emails, social posts, forms, workflows and others, each Idea, Draft, Ready, Scheduled, Live, Done or Failed. Overview has Write all, Approve all and Schedule in bulk.
- Calendar: every dated piece; drag to move. Moving a scheduled social post moves the real post. Moving an email or form changes only its planned date.
- Tasks: To do, Doing, In review, Blocked, Done, with an assignee, dates, priority, labels, subtasks, comments and what they're blocked by. A task given to Tia moves to In review with a note on what to check.
- Saved views for the team: table, board, timeline, calendar. Docs with a block editor; Tia writes a messaging guide, launch checklist or Q&A. Save a campaign as a template and reuse it with a new start date: it keeps the plan, docs and tasks, and the pieces come back as ideas to draft again. No ready-made campaign templates.
- One approver per piece: it can't be scheduled until they approve, and changing it asks again. No chains of approvers.
- Results: sign-ups by source and piece, from form submissions that carry the campaign's link tag. No opens, clicks, reach or revenue there; those are in the email and social screens.

## Email
- Editor: a canvas with emails side by side, Desktop, Phone and dark views, and previews as Gmail, Apple Mail, Outlook for Windows, Outlook.com and Yahoo. Ask Tia for a change, or click and edit. Comments pinned to a part, version history with Restore.
- 16 blocks, plus columns, countdown, social post, conditional content and snippets; 29 ready sections. 112 email templates. Blocks can show by name, company, tags, plan, custom field or event detail.
- Import an email: paste its HTML, MJML or .eml file in the classic editor (the email's menu) and it becomes blocks, so a custom layout can shift. Nothing imports a whole template library.
- One-time sends: Send now, Scheduled, Intelligent Send (each person's hour, from 180 days of their opens and clicks, otherwise 10:00 in their time zone) or Gradual Send over 2 to 72 hours.
- A/B tests on one-time sends: up to 4 versions of the subject, preview text or whole email; 10% to 50% of the list (20% by default); wait 1 to 48 hours (4 by default); winner by clicks or opens, at least 25 people a version. The winner goes to everyone else by itself. No significance check. Not together with Intelligent Send.
- Frequency cap (3 marketing emails per person in 7 days by default) and quiet hours (21:00 to 8:00 by default), both editable.
- Performance: 7, 30 or 90 days or 12 months, CSV export. Sent, delivered, opened, clicked, unsubscribed, forms filled within 7 days of a click, clicks per link. Apple privacy opens and bots are left out. No revenue, heatmap, device or location reports.
- Domains: a wizard finds your DNS host and lists the DKIM, SPF and DMARC records. Automatic warm-up for campaigns (500 a day in week 1, doubling each week until week 8). Sending pauses by itself at 4% hard bounces or 0.2% complaints. One-click unsubscribe. Deliverability (Pro): bounces and complaints by mailbox provider; no inbox placement test.
- Not built: dedicated IPs, a shared inbox for replies, RSS emails, paid newsletters.

## Workflows
- Triggers: Form submitted, Added to list, Link clicked, API event, Lead routed, and app events: new Shopify customer, Shopify order, abandoned checkout (an hour without an order), new Stripe customer, Stripe payment, new signup (Clerk, Auth0, Supabase Auth), website form submitted. "Only if" takes up to 10 conditions. People enter once, or again after 1 to 365 days.
- Steps: Send email, Delay (up to 365 days, or chosen weekdays at a set time, or days before an event date), Wait for event (an email click or a form submission, up to 90 days), If/else branch (up to 10 conditions), A/B split, Slack message, Teams or Discord, Text message and WhatsApp (your own Twilio), Webhook, Analytics event.
- Up to 50 steps and 100 workflows. Test shows the path for a real contact without sending. Publishing checks for missing subjects, unsafe links, missing fallbacks and leftover brackets. Run history with Try again. People already inside stay on the version they started.
- Describe a workflow (New workflow): one or two sentences become a draft with its trigger (form, list, link click or event) and up to 8 steps of emails and delays, written by Tia, for 2 credits. She doesn't add branches or messages; a person adds those on the canvas. This is its own screen: the chat can't do it.
- 28 ready workflows with 100 emails, such as Trial to paid (4 emails, 11 days, stops on a Stripe payment), Webinar sign-up to meeting (5, 12 days), Failed payment recovery (3, 7 days) and Overdue invoice (4, 21 days). Some need your app to send the event.
- Limits: no step that adds to a list, changes a field or writes to a CRM; no goals; no start on page visits; the A/B split doesn't pick a winner.

## Transactional email
- `POST /api/v1/emails/send`, or `/send-batch` for up to 100. Send a template's ID with data, or your own HTML. 5 attachments (10 MB in all), 5 cc and 5 bcc, scheduling up to 7 days ahead, idempotency keys. Data that's missing is refused before it sends.
- Templates are designed in the same editor as campaigns. Connect your app drafts the emails for a software product (7), store (6) or booking business (5) and gives the code, or a prompt for an AI coding tool.
- Logs: All, Delivered, Problems, Scheduled. Each entry has a timeline, the email as it looked, its data and Resend. The data and Resend last 30 days.
- Opens and clicks are NOT tracked on transactional emails. Webhooks: sent, delivered, bounced, complained, suppressed, failed, replied. Replies only reach you by webhook.
- Speed: 1 email a second on Free and the trial, 2 on Growth, 10 on Pro, 30 on Scale. New workspaces start at 1,000 a day, doubling weekly, with no daily limit after six weeks. Don't mention SMTP.

## Audiences
- Lists, segments, tags, custom fields, topics, folders. Ready views: Opened in 30 days, Never opened, Submitted a form, Possible duplicates, Not engaged in 12 months. Engagement is rated automatically from Not active to Very active.
- Segment with Tia: describe people in a sentence, then edit the rule. Conditions: tag, field, topic status, engagement, joined date, source, one campaign, any campaign in 1 to 365 days, country, list. Groups with all, any and exclude; the count and sample people show as you build. New matches join by themselves. None for page visits, purchases, revenue or lead score.
- Person panel: details, lists, tags and an activity timeline, with Stop follow-ups and Erase.
- Import: CSV up to 1,000,000 rows or 250 MB, or pasted contacts. Cleans addresses, drops repeats and disposable ones. Apps > Migrate brings contacts, status and tags from Mailchimp, Kit and beehiiv, and keeps unsubscribed people blocked. Templates and automations don't come over.
- An Unsubscribed or Bounced file, or a consent column saying so, blocks those addresses from email on import.
- Consent basis on every contact, double opt-in, and a check for invalid addresses (by DNS, not by mailbox).

## Forms
- New form: Create with Tia, a template, import a Google Forms, Typeform or Tally link (or pasted questions), your own AI, or blank. Tia can rebuild a form from a screenshot or PDF. Typeform and Tally logic, scores and payments don't come over.
- Tabs: Build, Logic, Share, Submissions, Settings. 77 field types in the Add menu (contact, choices, ratings, matrix, ranking, NPS, files, signature, map pin, quiz, repeating group and more). Over 1,000 templates, 108 styles. All at once or one question at a time. Custom CSS.
- Logic: show a question by an earlier answer; skip to a page or end early by a choice. Menus take one condition each; Tia can write and/or. Skips only go forward. Test logic shows the path.
- Calculations with if, min, max, round and more. Hidden fields from the URL, page, referrer or a fixed value. UTM tags and ad click IDs are kept for the first and latest visit. Prefill from the link. Save and continue later (multi-page forms, link works 30 days). File uploads up to 20 MB.
- Payments through your own Stripe, PayPal or Square: one-time only, fixed or worked out, five currencies. Signatures are drawn and saved with the answer; there's no signing certificate.
- Thank-you page: a message with a button or a calendar (Calendly, Cal.com, HubSpot Meetings, SavvyCal, Google Calendar, Microsoft Bookings and more), or a redirect.
- Settings: opening and closing dates, submission limit, Cloudflare bot check, blocked disposable and free email addresses, consent box, double opt-in, translations by Tia, how long answers are kept.
- After a submission: the contact is saved, and every new form gets its own workflow with a confirmation email and an email to the team. Add steps from there.
- Share: link, embed (Webflow, WordPress, Framer, Wix, Squarespace, Shopify, any site; pasted code, no WordPress plugin), popup, QR code, or the first question inside an email. Popup styles: Popup, Slider, Floating button, Side tab, Sticky bar. They open on a click, after 10 or 30 seconds, or on exit intent. No scroll trigger and no targeting by page or visitor.
- Results: viewed, each page, submitted, so drop-off shows by page, not by question. A table with search, CSV and PDF; each answer shows its campaign and source. No chart per question, no A/B test of forms.
- Landing pages: from a form's Share tab. Tia writes the page from a description: hero, text, image, three points, quote, form, button, footer. Hosted by Claritia, on your domain (Scale), or on WordPress or Shopify. No layout editor, page templates or A/B tests. Keep it small: it isn't a main product.

## Social
- LinkedIn, Instagram, X and Facebook.
- New post: one text for several accounts, then a version for each; a counter for the strictest limit; pictures from the library or uploaded (5 MB); threads; Next available slot, a set time, or Best times. It says what's wrong before you schedule, such as a missing picture on Instagram.
- Write with Tia and Fill with Tia (drafts for next week's free slots). Inside a campaign, posts come from the same brief as the emails.
- Calendar: Month, Week, List; drag to move, with Undo. Filters by account, status, campaign and author. Approve posts shows drafts one by one; any member can approve. A named approver works on posts in a campaign.
- Posts: Drafts, Scheduled, Posted, Failed, with the reason and Try again. Bulk approve and delete.
- Inbox: Needs reply and Done. Reply as the account, like, ask Tia for a suggested reply, or add a form link. Nothing is sent by itself. Call it an inbox for comments.
- Analytics: 7, 30 or 90 days against the period before. Sign-ups from social, reach, engagements, engagement rate, posts, top posts by engagements, a table of accounts. Sign-ups for each post are in a campaign's Results, not here.
- Limits: no video upload in the post editor, first comment, tagging, Reel or Story choice, alt text, hashtag tools, bulk CSV, post recycling, follower growth, report export, listening or assigning in the inbox. Tia doesn't make pictures. No phone app.

## Blog
- Paste notes and Tia writes the post in the brand's voice, then suggests edits one by one. Publishes to WordPress, Webflow, Shopify, HubSpot or Ghost, now, on a date (not on Webflow) or as a draft. No pictures, keyword research or SEO score, and it isn't part of campaigns yet. Mention it only where blog writing matters, with these limits.

## Apps and API
- A form answer can go to HubSpot, Pipedrive, Attio, Close, Zoho CRM, Dynamics 365, GoHighLevel, Freshsales, Copper, Keap, monday CRM (Growth), Slack, Teams, Discord, Google Sheets, Excel, Airtable, Notion, PostgreSQL, MySQL, Linear, Trello, ClickUp, Zendesk, Intercom, Google Docs, DocuSign, PandaDoc, Drive, Dropbox and more. One way: later changes there don't come back.
- **Only Salesforce syncs both ways** (Scale, not in the trial): leads and contacts, a rule for each field, opt-outs, email and form activity as tasks, changes read every 5 minutes. No opportunities. Never say HubSpot is two-way.
- A live Typeform, Tally or Webflow form can be connected: each person who answers is saved as a contact, with the answers that match a contact field. That doesn't start a workflow, and nothing goes on to a CRM or a sheet. For follow-up, import the form (Typeform, Tally) or embed a Claritia one.
- HubSpot: a form answer makes or updates a contact, matched by email, with mapped properties, an optional HubSpot list and owner. Nothing comes back: HubSpot contacts, changes and unsubscribes don't come into Claritia, and email or form activity isn't written to HubSpot's timeline.
- Nobody can connect their own HubSpot, Webflow, Marketo, Framer or HTML form through Claritia's script today: old forms of that kind still work, but the app has no way to make one. Never offer it.
- Mailchimp, Klaviyo, ActiveCampaign, Brevo, Kit and MailerLite: form sign-ups can join a chosen list there. One way.
- Salesforce details: Accounts come in as companies, owner and lead status follow Salesforce, a form can add people to a Salesforce campaign, email and form activity is written as completed tasks.
- Shopify: existing customers come in once, then new ones. The Product block is filled in by hand and can't pull products from the store. No order history or revenue. Stripe: new customers and payments start workflows; existing customers, renewals and cancellations don't come in.
- Claude, ChatGPT, Cursor, Claude Code and Codex: make and publish forms, read answers, write, test and schedule emails, read results. Not campaigns, posts or segments. A send to over 500 people is confirmed in the app.
- REST API and signed webhooks. No Zapier or Make app yet.

## Never say
Identity or website visitor tracking, ads, SEO, lead scoring, lead routing, meeting booking of our own, HIPAA, SOC 2, SSO, custom roles (there are two: owner and member), SMTP, Zapier, Make, customers, ratings or test results. No line about nothing going out until someone approves.

What each CRM gets from a form: HubSpot, Salesforce and Omniscient can take any answer (link a question to a field there).
The other ten get name, email, phone and job title only, never the company or other answers.
