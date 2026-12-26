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
- **Never claim:** TikTok, YouTube, Pinterest or Threads posting; meeting booking; a CRM of our own; lead scoring; lead routing or picking an owner (removed from the app); HIPAA;
  blog writing; visitor tracking; a free plan; anything marked "soon" in pricing.md. Texts and WhatsApp
  only work through the reader's own Twilio. From Claude or ChatGPT you can build forms, read answers, write emails and
  check email results; campaigns and posts stay in Claritia.
- A plan is one flat price for one workspace, and each client brand needs its own workspace. Price agencies at one plan for each
  client, and never put several client brands on one plan.
- Connections to other tools (Shopify, HubSpot, Mailchimp and so on) start on Growth, and Salesforce is on Scale only. The trial has
  CSV upload, webhooks and Google Forms import, so never invite people to connect a tool during the trial. That includes the banner: next to "free" or
  "free for 30 days", promise forms, follow-up emails or social posts, and never a CRM, HubSpot or Google Sheets.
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
title:        30 to 70 characters, main search words first, then plain words and the year (see Headings)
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

Use a picture where it teaches something, about three to six in a guide. A list has its homepage screenshots, and one chart or table.
Boxes made of words, which can hold blank lines and lists:

```
:::answer                                    the short answer, after the opening of a guide
:::note What if they already booked?         one side point, with its own title
:::copy The clams email                      a message to copy, with a Copy button
:::checklist Your first month                things to tick off
```

"**Pros:**" and "**Cons:**" on their own line turn the list under them into ticks and dashes.

An article should be fun to scroll through. Readers meet a picture, a drawing, an animation or a banner in nearly every main
section, and the check asks for about one in every 280 words, five different kinds, and never more than about 420 words in a row
without one. (Tables count toward that last one. The FAQs don't need any.)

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
check: You read every piece | Nothing goes out until you say yes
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
- **Make each one earn its place.** It shows the point the text just made, using the article's running example. The words in it are
  new, in the same warm voice.
- **Mix the kinds.** Don't put two visuals back to back, don't use a drawing or a window twice in one article, and don't use the same
  set in the same order as another article. At most three app windows, and only where the text is about that job.
- **Banners:** three or four in an article. The "Try Claritia free" line turns into a drawing, then a photo, then a prompt that types,
  so space them out: after the opening, in the middle, at the end.
- **No captions, on anything.** Nobody reads them, and the build stops if one is there. When a picture needs a detail ("billed
  yearly", why a tool is missing from a chart), put it in the title or in the paragraph above. A screenshot from someone's help page
  links to that page: `[![what it shows](/assets/…)](https://their-page)`.
- **Honest pictures.** The text around made-up people and companies makes it clear they're an example. `:::stats` and `:::chart` only take numbers that
  are already in the article with their source, or a sum worked out in the text.
- Tool lists keep a picture of each tool's home page. A pricing article has a `:::chart`, and a how-to has `:::steps`.

## Shape

Every article: a short opening that answers the question, the banner, `## Key takeaways`, then the body, `## FAQs about <keyword>` with 4 to 6 real questions, and `## Get started with Claritia`. Write as long as the subject needs, usually 1,400 to 2,600 words. Add the thing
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

Plain and useful, like Clio's guide to SEO for lawyers (clio.com/resources/digital-marketing-lawyers/lawyer-seo). **Use a question
only where a reader would naturally ask one. Everything else is a plain label or an action. Never write a punchy heading.**

**Questions: about 1 to 4 in an article, mostly near the top.** What is X? Why is X important? How does X work? Does X work for
lawyers? Is X worth it? How much does X cost? Which should you choose, X or Y? FAQs are always questions.

**Labels for the rest.** Say what the section is:

| Write | Not |
|---|---|
| Lead capture best practices | What are the best practices for lead capture? |
| Common lead capture mistakes | What are common lead capture mistakes? |
| Types of lead capture | What are the types of lead capture? |
| The 8 best Typeform alternatives in 2026 | What are the 8 best Typeform alternatives in 2026? |
| Hidden costs of Typeform | What are the hidden costs of Typeform? |
| What to look for in a Buffer alternative | What should you look for in a Buffer alternative? |
| When to stay with Mailchimp | When should you stay with Mailchimp? |
| Email design, Automation, Free plan (in an X vs Y article) | Which has better email design, X or Y? |
| How Claritia helps with lead capture | How does Claritia help with lead capture? |

- "How to …" is fine for something the reader does: "How to export contacts from Brevo".
- Points under a section are short numbered headings: "1. Keep the lead capture form short", "2. Track where each lead came from".
  A short list can stay as bullets. Steps are "Step 3: Test the form".
- Tool reviews use `### Key features`, `### Pros`, `### Cons` and `### Pricing`. Plans are named plainly: "Typeform Basic plan".
- Fixed ones: `## Key takeaways`, `## FAQs about <keyword>`, `## Get started with Claritia`.
- Use the keyword in a few main headings, where it reads naturally. Don't force it into every one.
- Never write about searchers or the article: no "Why people look for…", "How we chose" or "The tools side by side".
- No wordplay, metaphors, teasers, verdicts, colons with a payoff, or made-up names from the article's example.
- The section must match its heading, and no two main headings are the same.
- Titles follow the same rule: "8 Best Typeform Alternatives in 2026: Features and Pricing", "Later Pricing 2027: Plans, Limits and Costs".

**Three sizes of heading, three jobs** (this is how the Clio guide does it):
- `##` names the topic: "What is lead capture?", "Lead capture best practices", "Typeform vs Jotform pricing".
- `###` says the advice or the point in full, so someone who reads only the headings still learns something: "1. Ask only for what
  you need for the next step", "2. Reply while the lead is still thinking about it". Avoid bare ones like "Length" or "Speed".
- `####` is a short label for a detail: "Budget", "Do keyword research".

## How to build a section (the owner's rule)

Also from the Clio guide. We use its methods and never its sentences.

**The opening**
1. One sentence with what the reader wants and what it takes: "If you want X, you need Y."
2. One or two short paragraphs with the short answer to the search, what's at stake and who the guide is for.
3. `**By the end of this guide, you'll know:**` (or "comparison", "list") and three short bullets. It replaces any "Below, we cover…" line.
4. The banner, then Key takeaways.

**Each main section**
1. **Answer straight away,** in one or two sentences. "Yes, up to a point." is a fine first paragraph.
2. **Say why, or what the catch is,** in the next short paragraph.
3. **Show it with the running example.** Pick one realistic reader near the top, say it's made up, and come back to them: "Going back
   to the remodeling company…". Two to five times in an article is enough. In comparisons and lists, use the job the reader has.
4. **Lead into a list with a sentence that ends in a colon:** "A visitor on your form is probably wondering:". Bullets are one line each,
   or a bold label and one sentence. Questions in the customer's own words work well.
5. **Close with what it means,** a tip, or one plain sentence that leads to the next section: "So what should the form ask?"

**Text and bullets together** (the owner's words: "don't write too short, have some text, but use bullet lists more generously")
- Give almost every main section a list, and longer ones two. Around it goes real text: one or two short paragraphs before that answer
  and explain, and usually a sentence or two after that says what it means or what to do with it.
- Good things to put in bullets: what to check, what to include, who it suits, reasons, options, signs, examples, questions a customer
  asks, what happens at each step, and any sentence that lists three or more things.
- A bullet can be a few words, or a **bold label** and one or two sentences that explain it. Mix the two kinds in an article.
- Three to seven bullets in a list, all worded the same way. Always introduce them with a sentence.
- Never leave a section as bullets alone or as one thin line, and never put two lists back to back without text between them.
- Keep the reasoning, the story and the running example in paragraphs. Lists are for things people scan.

**Paragraphs**
- One to three sentences, and never more than about 55 words. One-sentence paragraphs are welcome, especially first in a section.
- One idea in each. When a paragraph turns ("But…", "That's because…", "So…"), start a new one.
- Three or more things in a row become bullets. Bullets that need three sentences each become paragraphs with `###` headings.
- Never go more than about three paragraphs without a list, table, picture, example or tip.
- No section under a `###` is a single flat line. Give the reason and an example, or make the whole group a bullet list.

**Tool reviews**
- The first sentence of every review says what the tool is, in plain words, starting with its name: "[Tidio](https://www.tidio.com/) is
  a customer service platform with live chat, for online stores and growing businesses."
- The second says who it suits: "It's a good match if you want to answer shoppers quickly." A joke or a question can come after that,
  never before it.
- "What is Typeform?" sections and "Claritia as an alternative to…" sections open the same way. Claritia is "an agentic marketing
  platform", for email, social posts, forms and campaigns, and the next line or two says it's ours.
- Word it a little differently in each article, and match it to what that article is about.

**Tips:** `***Pro tip:** One useful detail, and why it helps.*` on its own line, where the reader needs it. Two to four in an article, never
right under a picture (it would look like a caption). `**Remember:** …` works once for the point people forget.

**A question inside the text** ("But how do you know which campaign it came from?") carries people along. Use one or two in an article, and answer each at once.

**Links:** the link text says where it goes ("our lead scoring guide"), never "here", "this list" or "these tips".

**Model to copy:** `blog/posts/what-is-lead-capture.md`.

## Voice

**Read `tools/writing-samples.md` first and write like the MagpieReply articles in it. Where this part, "Shape" or "How to build a
section" says something else, the samples win.**

The owner's words: "warmer, more conversational, address the readers as you more frequently, do not use action sentences too many times."

- **Talk with the reader, one person to another.** Picture a friend across the table who asked you about this over coffee. You'd say "you'll probably want" and "here's the part people often miss", and you'd notice when something sounds like a lot of work.
- **Say "you" often,** in nearly every paragraph and about five times in every 100 words. When a sentence is about "visitors", "teams" or "businesses", see if it's really about the reader: "Teams often lose leads here" becomes "This is where you might be losing leads".
- **Go easy on action sentences.** An action sentence opens with an order: "Add a field", "Check your plan", "Keep it short". A page of them feels like being bossed around. Most advice sounds kinder as something you're telling the reader: "You'll want a field for the budget", "Your form can stay short". Keep orders to about one sentence in 15, and never two in a row, bullets included. Numbered steps in an app ("Click **Forms**") and headings are fine, because there the reader wants the order.
- **Notice how the reader feels.** "If your form's been up for two years and you've never looked at it since, you're in good company." One line like that per section is plenty.
- **Let small asides in.** "(Yes, even the boring one.)" or "I know, it's one more thing to set up." A few per article make it sound like a person wrote it.

| Sounds like orders | Sounds like a person talking with you |
|---|---|
| Add hidden fields for UTM tags. Track the source of every lead. | You'll want to know which ad brought each person in. A few hidden fields can note that for you, and your visitors never see them. |
| Ask only for what you need. Remove extra fields. | You might love to know someone's job title. But if you wouldn't use it this week, your form can live without it. |
| Decide who replies before the form goes live. | It helps to know who'll answer before your first lead arrives, so nobody's left waiting while you work it out. |
| Teams should follow up quickly. | You've probably waited days for a quote yourself, so you know how fast that interest fades. |

- Plain words, 9th grade level, contractions, active voice. Explain a term the first time it shows up.
- Give each tip its reason, in the same sentence or the next. "It helps to", "you'll probably want" and "a good rule is" all work, so switch between them.
- In bullets, turn orders into things the reader gets, has or can check: "**A budget range,** so you know which jobs fit you" in place of "Ask for a budget range". After "you can:" or "it helps you to:", short verb bullets are fine.
- Mix short and long sentences.
- Keep honest hedges ("usually", "in most cases"). Say kindly when a step is slow or tricky.
- Fair to every tool. Say what each does well.
- Avoid "not X, but Y", "not X, Y" and "X, not Y". Avoid groups of three for rhythm. No "quietly", "simply", "obviously", no
  hype (unlock, leverage, seamless, robust, supercharge, game-changer, delve), no emoji, no exclamation marks, no em dashes.
- End with a helpful next step and a friendly last line.

## Order of work

1. Read this file, the facts, two or three of the owner's samples (`tools/writing-samples.md`) and one finished article of the same type.
2. Write the draft. 3. Cut AI habits (no-ai-slop). 4. Warm it up last (warm-tone).
5. `python3 tools/blog-check.py <slug>` until it's clean, then `python3 tools/blog.py --drafts` and look at the page.
