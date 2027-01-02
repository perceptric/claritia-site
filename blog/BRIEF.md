# Facts and format for Claritia blog articles

How to write: read the samples in `tools/writing-samples.md` and emulate them. This file only has what's true about Claritia, how publishing
works, and what the page builder understands.

## What Claritia is (the position, December 2026)

**Claritia runs the whole campaign.** You type one line. It plans the campaign, writes the emails, the posts and the form,
puts them on one calendar and waits for your yes. Price line: start on the Free plan, then from $59 a month for the whole
team, and you pay for the emails you send.

Four messages, each with its proof:
1. One line becomes a full campaign. (Pieces, tasks and dates on one calendar, results per piece.)
2. Email, social and forms work together. (A form answer, a Shopify order or a Stripe payment starts an email workflow.)
3. Nothing goes out without your yes. (Sending, scheduling and publishing wait for an owner.)
4. You pay for what you send. (No contact limit, unlimited teammates on every paid plan, 10,000 more emails for $7 to $15.)

Say plainly when someone else fits better: Klaviyo or Omnisend for texts and store flows; HubSpot when you need its CRM;
Buffer or Metricool for TikTok, YouTube and Pinterest; Sprout Social or Hootsuite for listening; beehiiv for paid newsletters;
Resend, Postmark or Amazon SES when you only need an API; MailerLite, Brevo or Kit when you need a free plan that sends more than 500 emails a month.

## Facts

- Claritia's facts are in `tools/facts/claritia.md`, read from the app's code. It wins over `pricing.md`, `tools/blog-facts.md` and the pages under `/platform/`. Never add a feature.
- Rivals' prices are in `tools/blog-facts.md`, with the day they were read and the page they came from. Say that day in the
  article, link the page, and read the page again before publishing if the date is more than 30 days old.
- **Never claim:** TikTok, YouTube, Pinterest or Threads posting; meeting booking; a CRM of our own; lead scoring; lead routing or picking an owner (removed from the app); HIPAA;
  visitor tracking; two-way sync with any CRM but Salesforce; opens or clicks on transactional emails; blog writing, except with the limits in `tools/facts/claritia.md`; anything marked "soon" in pricing.md. Texts and WhatsApp
  only work through the reader's own Twilio. From Claude or ChatGPT you can build forms, read answers, write emails and
  check email results; campaigns and posts stay in Claritia.
- A plan is one flat price for one workspace, and each client brand needs its own workspace. Price agencies at one plan for each
  client, and never put several client brands on one plan.
- Connections to other tools (Shopify, HubSpot, Mailchimp, Slack, Google Sheets and so on) are on every plan and in the free trial, except CRMs, which
  start on Growth. When the trial ends the workspace moves to Free. Salesforce is on Scale only, so never promise it in the trial. Payments and e-signatures in
  forms start on Growth and are in the trial.
- Cart reminders work for Shopify stores only: a workflow can start when someone begins a checkout and doesn't finish within
  an hour. There's no trigger for people who only viewed a product, and none for other store builders.
- No made-up customers, quotes, studies, test results or numbers. A Review needs a real trial account and our own
  screenshots, so leave it until someone has one. If a fact can't be checked, leave it out.


## Publishing on the planned dates

`tools/blog-schedule.txt` lists the articles the owner said yes to, each with its day and the day its prices were last read. Nothing else in
`blog/drafts/` may go out. `python3 tools/blog-publish.py` shows what's due and what's waiting, and `--go` moves the ready articles to
`blog/posts/` and builds the blog. Then commit and push. An article waits when its prices were read more than 30 days ago: read them again on
the company's own page, fix the article, its "read on" date and `tools/facts/`, then change the last date on its line in the list.

## The file

`blog/drafts/<slug>.md` until it's published, then `blog/posts/<slug>.md`. Front matter:

```
title:        30 to 70 characters
seo_title:    optional, 49 characters at most: the page title in search results, when the title is longer and shortens badly
description:  120 to 160 characters
category:     Campaigns | AI | Email | Email API | Social | Forms | Workflows | Integrations
kind:         the cover: email, social, campaign, price, versus, switch, form, workflow, integration, logic
logos:        for price, versus and switch covers: /assets/logos/a.svg, /assets/logos/b.svg
date:         the plan's date
updated:      only for a live article that was rewritten or had its prices read again: the day that happened
```

Besides text, posts can use: `##` to `####`, lists, tables, `> quotes`, images (never with a caption), the
banner (`> **[Try Claritia free](https://app.tryclaritia.com/signup)** to …`), charts, and the pictures under "Visuals" below:

```
:::chart
title: What Klaviyo's Email plan costs each month
series: Klaviyo Email | Claritia        (leave out for one set of bars)
pick: Claritia                          (one set of bars: the row to show in green)
5,000 people: 100 | 59
:::
```

Pictures: `assets/blog/ui/ui-*.webp` are Claritia's own panels;
`assets/blog/tools/*.webp` are tools' home pages. Take new ones with `node tools/blog-shots.mjs`. Don't use `ui-meetings-*`,
`ui-routing-*`, `ui-forms-app`, `ui-forms-preview`, `ui-forms-tia` or `ui-forms-submissions` (they show removed features).

## Visuals

Boxes made of words, which can hold blank lines and lists:

```
:::answer                                    the short answer, after the opening of a guide
:::note What if they already booked?         one side point, with its own title
:::copy The clams email                      a message to copy, with a Copy button
:::checklist Your first month                things to tick off
```

"**Pros:**" and "**Cons:**" on their own line turn the list under them into ticks and dashes.

Every block below is a few lines of text that `tools/blog_visuals.py` draws and `assets/blog.js` plays when it comes on screen.

```
:::form                                     a form that fills itself in
title: Get a quote for your kitchen
text: It takes about a minute.              (optional)
Name | Dana Reyes
Project | *Full kitchen* / Only cabinets    (choices, with stars around the picked one)
button: Get my quote
:::

:::email                                    an email that arrives line by line
from: Your kitchen company
subject: Your kitchen quote, and when you'll have it
Hi Dana, thanks for telling us about your kitchen.
button: Pick a time to talk
:::

:::post linkedin                            a social post: linkedin, instagram, facebook, x (see NETWORKS in the tool)
from: Your bakery
when: Friday at 9:00                        (optional)
photo: fresh-rolls                          (optional; an email takes "photo:" too)
We started with one oven and a borrowed mixer.
:::

:::week                                     a week's plan: day | network or icon | what | time or detail
title: One launch, spread over a week
Mon | mail | A first look for regulars | 10:00
Tue | instagram | The oven at 5 am | 12:00
Fri | linkedin | Why we opened a second shop | 9:00
:::

:::chat                                     messages between a customer and the reader ("You")
Dana: Do you do small kitchens?
You: We do. Would you like a rough price first?
:::

:::steps                                    a path with a light that runs along it: icon | step | detail
title: What happens after someone hits send
form | Dana sends the form | In the evening
mail | Dana gets a reply | A minute later
:::

:::workflow                                 how an AI agent runs a campaign, with its two loops: icon or network | step | detail
title: Your spring launch as an agentic marketing workflow
goal: Launch our spring menu to past customers
agent: Works out the steps by itself | You can get back to the kitchen
read: globe | Your website | Menu, colors, tone      (three "read" and four "make" lines look best; two or three "out")
plan: One week | Four pieces, in order
make: mail | Launch email | Thursday
check: You read every piece | Then it goes on the calendar
back: Ask for a change
yes: Approve
out: mail | Get your email
learn: You see which piece filled the most seats | That's where your next goal starts
:::

:::compare                                  the way that loses people | the way that works
left: The form people close
right: The form people finish
Twelve questions | Four questions you'll use today
:::

:::score                                    points that add up (whole numbers; the total is worked out)
title: Dana's quote request
Budget over $25k | +25
Free email address | -5
verdict: Call today
:::

:::board                                    a filled-in screen that shows the idea just explained
title: Four contacts to check
columns: Contact | Tag | Permission
group: This week                            (optional: starts a new part)
Sam Reed | #Classics | +Subscribed          (+ good, - needs a look, ~ waiting, # a tag; "60%" or "14 of 30" is a bar;
Leo Grant | #Documentaries | -Unsubscribed   "instagram: Jo" adds the logo)
pop: shield | One person to leave alone | Leo opted out    (optional, and it works in form, email, post and week too)
:::

:::stats                                    two to four big numbers that count up: number | what it is
title: What 1,000 contacts cost you
$59 | a month on Growth
:::

:::figure score                             a moving line drawing on its own
:::

:::figure attract                           the same drawing beside a few words
title: A visit turns into a lead
One or two short sentences.
:::

:::window form                              a Claritia app window that plays
:::

:::photo woman-laptop-smile                 a photo with a small card: icon | bold | small
note: mail | Dana wants a quote | Sent 4 minutes ago
:::

:::banner picture                           a banner of your own: drawing, photo, prompt or picture
title: Would you like to start from a finished form?
text: Pick one and change the questions to fit.
button: Open the demo request form
link: /templates/saas-demo-request
show: /assets/blog/ui/tpl-saas-demo-request-cover.webp    (a drawing's name, a photo's name or a picture)
asks: A quote form | A sign-up form                       (prompt only: what it types)
:::
```

- **Drawings:** plug (connect an AI agent), learn (reads your site), plan (a plan with ticks), attract (a magnet), collect (answers
  stack up), nurture (emails split two ways), measure (bars and a flag), envelope, build (a form comes together), logic (a question
  shows up), pages (multi-step), score (a dial), sign (a signature), book (a calendar), consent (a globe and a choice), contact (a
  person's card), guard (spam stops at a gate), golive (a switch), connect (tools snap in), share (one form, many places).
- **Windows:** form, landing, tools (integrations), sync (CRM), agentic (writing an email), ab, audience, welcome (an automation), tx,
  calendar, tasks, results, month, post, inbox, stats, notes, confirm (asks before it sends), claude, gpt, cursor.
- **Icons:** mail form check cal users flow spark chart pen search send bolt flag lock page link globe star heart bell chat gear grid
  home layers list shield save social down up x plus like.
- **Photos:** any name in `assets/photos` or `assets/recook/photos`. Look at the photo before you use it. The people in them aren't
  customers, so the text never says they are or names them.
- **No captions:** the build stops if one is there. A screenshot from someone's help page
  links to that page: `[![what it shows](/assets/…)](https://their-page)`.
- **Honest pictures.** The text around made-up people and companies makes it clear they're an example. `:::stats` and `:::chart` only take numbers that
  are already in the article with their source, or a sum worked out in the text.
- Tool lists keep a picture of each tool's home page. A pricing article has a `:::chart`, and a how-to has `:::steps`.
