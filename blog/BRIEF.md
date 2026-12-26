# Brief for Claritia blog articles

Each article helps someone who is choosing a tool this week. It gives them a clear answer, real numbers and a fair look at
the other options, so they trust it even when they pick something else. The plan is 500 articles; most are bottom of funnel.

## What Claritia is (the position, December 2026)

**Claritia runs the whole campaign.** You type one line. It plans the campaign, writes the emails, the posts and the form,
puts them on one calendar and waits for your yes. Price line: from $49 a month for the whole team, and you pay for the
emails you send.

Four messages, each with its proof:
1. One line becomes a full campaign. (Pieces, tasks and dates on one calendar, results per piece.)
2. Email, social and forms work together. (A form answer, a Shopify order or a Stripe payment starts an email workflow.)
3. Nothing goes out without your yes. (Sending, scheduling and publishing wait for an owner.)
4. You pay for what you send. (No contact limit, unlimited teammates, extra packs from $10.)

Say plainly when someone else fits better: Klaviyo or Omnisend for texts and store flows; HubSpot when you need its CRM;
Buffer or Metricool for TikTok, YouTube and Pinterest; Sprout Social or Hootsuite for listening; beehiiv for paid newsletters;
Resend, Postmark or Amazon SES when you only need an API; MailerLite, Brevo or Kit when you need a lasting free plan.

## Facts

- Claritia's facts are in `pricing.md`, `tools/blog-facts.md` and the live pages under `/platform/`. Never add a feature.
- Rivals' prices are in `tools/blog-facts.md`, with the day they were read and the page they came from. Say that day in the
  article, link the page, and read the page again before publishing if the date is more than 30 days old.
- **Never claim:** TikTok, YouTube, Pinterest or Threads posting; meeting booking; a CRM of our own; lead scoring; HIPAA;
  blog writing; visitor tracking; a free plan; anything marked "soon" in pricing.md. Texts and WhatsApp
  only work through the reader's own Twilio. From Claude or ChatGPT you can build forms, read answers, write emails and
  check email results; campaigns and posts stay in Claritia.
- A plan is one flat price for one workspace, and each client brand needs its own workspace. Price agencies at one plan for each
  client, and never put several client brands on one plan.
- Connections to other tools (Shopify, HubSpot, Mailchimp and so on) start on Growth, and Salesforce is on Scale only. The trial has
  CSV upload, webhooks and Google Forms import, so never invite people to connect a tool during the trial.
- Cart reminders work for Shopify stores only: a workflow can start when someone begins a checkout and doesn't finish within
  an hour. There's no trigger for people who only viewed a product, and none for other store builders.
- No made-up customers, quotes, studies, test results or numbers. A Review needs a real trial account and our own
  screenshots, so leave it until someone has one. If a fact can't be checked, leave it out.

## The file

`blog/drafts/<slug>.md` until it's published, then `blog/posts/<slug>.md`. Front matter:

```
title:        30 to 70 characters, main search words first, then plain words and the year (see Headings)
description:  120 to 160 characters
category:     Campaigns | AI | Email | Email API | Social | Forms | Workflows | Integrations
kind:         the cover: email, social, campaign, price, versus, switch, form, workflow, integration, logic
logos:        for price, versus and switch covers: /assets/logos/a.svg, /assets/logos/b.svg
date:         the plan's date
```

Besides text, posts can use: `##` to `####`, lists, tables, `> quotes`, images with an italic caption line under them, the
banner (`> **[Try Claritia free](https://app.tryclaritia.com/signup)** to …`), charts and drawings:

```
:::chart
title: What Klaviyo's Email plan costs each month
series: Klaviyo Email | Claritia        (leave out for one set of bars)
pick: Claritia                          (one set of bars: the row to show in green)
5,000 people: 100 | 59
note: Klaviyo's price read on December 22, 2026.
:::

:::figure plan
One line of caption.
:::
```

Drawings: plug (connect an AI agent), learn (reads your site), plan (a campaign plan), attract, collect, nurture, measure, envelope.
Pictures: `assets/blog/ui/ui-*.webp` are Claritia's own panels (say "sample data" in the caption);
`assets/blog/tools/*.webp` are tools' home pages. Take new ones with `node tools/blog-shots.mjs`. Don't use `ui-meetings-*`,
`ui-routing-*`, `ui-forms-app`, `ui-forms-preview`, `ui-forms-tia` or `ui-forms-submissions` (they show removed features).

## Shape

Every article: a short opening that answers the question, the banner, `## Key takeaways`, then the body, `## FAQs about <keyword>` with 4 to 6 real questions, and `## How do you get started with Claritia?`. Write as long as the subject needs, usually 1,400 to 2,600 words. Add the thing
nobody else has: a price worked out at real list sizes, a chart, a copy-and-paste email, a checklist from our own product.

- **Pricing:** the answer in one line, a table of plans, a chart by list size, what the bill counts, costs people miss, how
  to pay less (including staying), when it's worth it, then Claritia at the same sizes.
- **Comparison (A vs B):** a winner for each kind of reader near the top, one table, then price, email, automation and so on
  with a clear call in each. Claritia comes last as a third option, in one section.
- **Alternatives and best of:** how we picked, one table, then each tool with a picture, what it does well, where it falls
  short and its price. Claritia is first and gets an honest "where it falls short" too.
- **Switching:** what moves and what doesn't, the steps in order, a test before the first big send, when to stay.
- **Hub and industry guides:** teach the job first. Claritia appears where it does a step.

Each article must stand on its own. Never copy a paragraph from another article; the checker looks for repeats.

## Headings (the owner's rule)

Main headings are plain questions about the keyword. The points under them are plain, numbered list headings. **Never write a
punchy heading.** `tools/blog-check.py` stops a draft that breaks this.

**Main headings (`##`)**
- Ask what someone would type into Google, starting with What, Why, How, Which, When, Is, Does or Can: "How much does Later cost?"
  "How to …" is fine too, with no "?".
- Name the keyword or the product, so the heading makes sense alone: never "What it costs".
- Repeat the same patterns: What is X? How does X work? Why use X? When should you use X? How to choose X. How much does X cost?
  Is X worth it? What are the hidden costs of X? Which is cheaper, X or Y? What are common X mistakes? How does Claritia help with X?
- Plain fixed ones: `## Key takeaways`, `## FAQs about <keyword>`, `## 3. MailerLite`, `## Step 3: Test the form`.

**Headings under them (`###`)**
- Several points under one question become a numbered list, in short plain words: under "What are the best practices for lead
  capture?" write "1. Keep the lead capture form short", "2. Track where each lead came from". Same for mistakes, types, tools,
  examples, ways to save and email templates.
- Don't repeat the question for each point. "1. Search engines", not "How does search bring inbound leads?".
- Tool reviews use `### Key features`, `### Pros`, `### Cons` and `### Pricing`. Plans are named plainly: "Typeform Basic plan".
- Only the FAQs use questions for every `###`.
- A short list can stay as bullets. Use list headings when each point has a sentence or more of its own.

**Always**
- Never write about searchers or the article: no "Why people look for…", "How we chose" or "The tools side by side".
- No wordplay, metaphors, teasers, verdicts, colons with a payoff, or made-up names from the article's example.
- The section must answer its heading.
- Titles follow the same rule: "8 Best Typeform Alternatives in 2026: Features and Pricing", "Later Pricing 2027: Plans, Limits and Costs".

## Voice

- Plain words, 9th grade level, "you", contractions, active voice. Explain a term the first time it shows up.
- Warm and helpful. Give each tip its reason. Offer advice with "try", "it helps to" or "a good rule is".
- Mix short and long sentences. Never two or more bare commands in a row.
- Keep honest hedges ("usually", "in most cases"). Say kindly when a step is slow or tricky.
- Fair to every tool. Say what each does well.
- Avoid "not X, but Y", "not X, Y" and "X, not Y". Avoid groups of three for rhythm. No "quietly", "simply", "obviously", no
  hype (unlock, leverage, seamless, robust, supercharge, game-changer, delve), no emoji, no exclamation marks, no em dashes.
- End with a helpful next step and a friendly last line.

## Order of work

1. Read this file, the facts and one finished article of the same type.
2. Write the draft. 3. Cut AI habits (no-ai-slop). 4. Warm it up last (warm-tone).
5. `python3 tools/blog-check.py <slug>` until it's clean, then `python3 tools/blog.py --drafts` and look at the page.
