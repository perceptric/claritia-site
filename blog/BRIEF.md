# Brief: "Best …" articles for the Claritia blog

Bottom-of-funnel comparison posts. A reader is choosing a tool this week. Each post ranks Claritia first and then gives
an honest, useful look at the real alternatives, so the reader trusts it even if they pick something else.

## Where the file goes

`blog/drafts/<slug>.md`, starting with these lines exactly (no other keys):

```
---
title: <the post's title, 60 to 70 characters, with the main search words near the front, plus "(2026)" at the end>
description: <one or two sentences, 140 to 160 characters, for search results>
category: <Forms | Workflows | Integrations>
kind: <cover scene: form | responses | workflow | integration>
date: <the date given in your task>
---
```

For an integration-kind post also add `logo: /assets/logos/<file>` and `name: <tool>` (only when told to).

Markdown the blog supports: `##` and `###` headings, paragraphs, `-` and `1.` lists, `**bold**`, `*italic*`,
`[links](/path)`, `> quotes`, and pipe tables (`| a | b |`, then `|---|---|`, then rows). Nothing else (no HTML, no
images, no footnotes, no nested lists).

## Shape of each post (1,600 to 2,300 words)

1. A short opening (2 short paragraphs): who the post is for and what to look for. No "In today's fast-paced world".
2. `## How we picked`: 4 to 6 plain criteria as a list.
3. `## The quick comparison`: one pipe table, one row per tool: Tool, Best for, Free plan, Paid from (or "See their
   pricing page"), and one stand-out column that fits the topic.
4. `## 1. Claritia` then `## 2. <Tool>` … for 7 to 10 tools in all. Each tool section has: a 2 to 3 sentence summary,
   `**Best for:**` one line, `**What stands out:**` a short list, `**Where it falls short:**` a short list (Claritia
   gets one too, honest), `**Pricing:**` one line.
5. `## How to choose` with 3 to 5 short scenarios ("If you … pick …").
6. `## Questions` with 4 to 6 `###` questions and short answers (good for search snippets).
7. A last short paragraph with a link to start: `[Start free](https://app.tryclaritia.com/signup)` and one or two
   relevant site links.

## Writing rules (strict)

- Plain words, 9th grade reading level. Active voice.
- Warm, friendly and helpful, like an expert helping a smart beginner. The reader should feel welcome and respected,
  and never lectured or rushed.
- Use contractions (you're, it's, don't). Mix short and longer sentences, so the writing flows and explains why.
- Give every tip a reason in the same or next sentence: "Put easy questions first, so people build momentum before
  the harder ones." Never write two or more bare commands in a row ("Start easy. Keep it short.").
- Offer advice gently with "try", "it helps to", "a good rule is" or "you'll usually want". Keep firm wording for
  steps that truly must happen.
- Keep linking words such as "so", "that way", "for example" and "here's why". Cut stiff ones such as "Furthermore"
  and "Moreover".
- Keep honest hedges ("usually", "often", "in most cases") when they're true.
- Say kindly when a step is tricky or slow, and describe mistakes with care ("It's easy to…", "A common slip is…").
- Open with what the reader will gain. End with one helpful next step and a friendly closing line.
- Before you finish, reread the post as a new reader. Rewrite any line that sounds cold, bossy or scolding.
- Never write "not X, but Y", "not X, Y" or "X, not Y" constructions. Never use lists or phrases of exactly three
  items in a row for rhythm ("fast, simple and cheap"); two or four items are fine when they're real.
- Never use the word "quietly". No hype words: "game-changer", "seamless", "robust", "revolutionize", "unlock",
  "supercharge", "leverage", "elevate", "in today's". No emoji. No exclamation marks.
- Professional and fair about rivals. No negative words about people. Say what each tool does well.
- Second person ("you"). No first-person stories, no made-up customers, numbers, quotes, studies or survey results.

## Facts: Claritia (use only these; never add features)

- One platform for email, social, forms and campaigns. Claritia plans campaigns and drafts emails, social
  posts, forms and landing pages in your brand voice. Sending, scheduling and publishing wait for an owner to approve.
- Forms: unlimited forms on every plan, one question at a time or multi-page, 15 field types, file uploads,
  conditional logic and page skips, calculations and formulas, hidden fields (UTM tags, page, referrer), pre-fill from
  the link, thank-you screen, 18 styles, 1,000 form templates, share by link, embed with one script tag, popup, QR code.
  Starter adds e-signatures, Stripe payments, PayPal and Square, redirect on completion, custom brand. Pro adds
  follow-up emails from your own domain and no Claritia branding. Business adds partial answers, drop-off by
  question, your own domain for forms.
- Claritia builds a form from one plain sentence, or reads your website to build one, and adds or fixes questions.
- Follow-up: each submission can start an email workflow. Workflows start from a form, a link click, a new person on a
  list, an app event, a Stripe payment or a Shopify order. Steps: emails, waits, branches on answers or clicks, A/B
  splits, Slack, Microsoft Teams or Discord messages, webhooks. Workflow emails a month: Free 1,000, Starter 10,000,
  Pro 50,000, Business 200,000.
- Sending each lead to a person: on Pro and above, a lead can go to the right person by its answers or past answers,
  with a log of why. (Say this in words only. No routing screenshots.)
- CRMs: HubSpot (two-way), Pipedrive, Attio, Close, Zoho CRM, Dynamics 365, GoHighLevel, Freshsales, Copper, Keap,
  monday CRM on Starter and above; Salesforce (two-way) on Business. 12 CRMs in all.
- Other connections (Starter+): Slack, Teams, Discord, Google Sheets, Airtable, Notion, Excel Online, PostgreSQL,
  MySQL, Mailchimp, Klaviyo, ActiveCampaign, Brevo, Kit, MailerLite, Google Docs, DocuSign, PandaDoc, file storage,
  Segment, PostHog, Mixpanel, Amplitude. Answers from Typeform, Tally and Webflow forms can come in.
- Every plan: webhooks, CSV export, embeds on WordPress, Webflow, Framer, Shopify and Squarespace, Google Analytics,
  Google Tag Manager, Meta Pixel and Google Ads tags, Google Forms import, Cloudflare spam protection, honeypot, rate
  limit, disposable email blocking. Forms send view, start and lead events to Google Analytics 4.
- Email and lists: move lists from Mailchimp, Kit or beehiiv; import files up to 1,000,000 rows; list cleaning;
  link tracking with UTM tags; A/B tests on email.
- Social: posts for LinkedIn, Instagram, X and Facebook, a calendar, one inbox for comments, analytics.
- Prices per seat a month (monthly / yearly): Free $0 (1 seat, 250 submissions, 100 AI credits); Starter $15 / $12
  (2,000 submissions, 500 credits); Pro $39 / $31 (5,000 submissions, 2,000 credits); Business $79 / $63 (unlimited
  submissions, 5,000 credits, chat help). Every teammate is a seat.
- Claritia has NO: meeting booking, calendars, lead scoring, enrichment, visitor company naming, its own CRM,
  routing screens.

## Facts: other tools

Check every rival's price and plan facts on the vendor's own pricing page (use web search and fetch) before you write
them. If you can't confirm a price there, write "See their pricing page" instead of a number. Never guess. Known
notes to verify, from November 2026 research:
- Typeform: Basic $28, Plus $56, Business $91 a month billed yearly; response caps by plan; low free cap.
- Fillout: free plan with 1,000 responses; Starter $15, Pro $40, Business $75 a month.
- Jotform: free 5 forms and 100 submissions; Bronze $34, Silver $39, Gold $99 a month billed yearly; one user.
- Calendly: free has 1 event type; Standard $10 to $12; Teams $16 a seat yearly, $20 monthly.
- Cal.com: free for 1 user with unlimited event types; Teams $12 a user yearly.
- Chili Piper: Growth from $15,000 a year with 15 seats.
- Default: Growth from $12,000 a year.
- RevenueHero: Essentials $79 plus $25 a seat yearly.
- OnceHub, HubSpot, Google Forms, Microsoft Forms, Tally, Paperform, Zoho Forms, WPForms, Gravity Forms, Acuity,
  SavvyCal, Zcal, TidyCal, Microsoft Bookings, YouCanBookMe, LeanData, Distribution Engine: verify everything.

When done, report each file's slug, word count, and any rival facts you couldn't confirm.
