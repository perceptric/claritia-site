---
title: "HubSpot Lead Scoring: How It Works and How to Set It Up (2027)"
seo_title: HubSpot Lead Scoring: How to Set It Up (2027)
description: HubSpot lead scoring, step by step. See which HubSpot plans include it, how fit, engagement and predictive scores work, and the mistakes to avoid.
category: Integrations
kind: integration
date: 2026-11-19
updated: 2027-01-02
---

HubSpot lead scoring gives your contacts, companies and deals points for who they are and what they do, so your team knows who to call first. It comes with the Professional and Enterprise plans of Marketing Hub and Sales Hub.

Without a score, reps tend to open the newest record, so a lead who asked for a demo two days ago waits behind someone who only wanted the newsletter. This guide explains what each HubSpot plan can score, builds one contact score in eight steps, and covers the mistakes that push the wrong leads to the top.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks the questions your score needs and sends each lead a follow-up email.

## Key takeaways

- Lead scoring requires Marketing Hub or Sales Hub, on Professional or Enterprise. Free and Starter don't include it.
- Contact scores need Marketing Hub, and deal scores need Sales Hub. Company scores work with either.
- A score can use fit, engagement or both, with negative points, limits and decay to keep it accurate.
- AI-built contact scores need Marketing Hub Enterprise. Likelihood to close, HubSpot's predictive score, needs Enterprise on either hub.
- A fit rule can't score an empty field. A form tool such as [Claritia](/) can ask the question and send the answer to HubSpot, from $59 a month. Claritia doesn't score leads itself.

## How does HubSpot lead scoring work?

You write rules that add or subtract points, and HubSpot saves the total in a score property on each record. You can then use that property in views, segments, workflows and reports. If scoring is new to you, read our guide to [what lead scoring is](/blog/what-is-lead-scoring) first.

There are three types of score:

- **Fit scores** look at property values, such as job title, company size, industry or region.
- **Engagement scores** look at actions, such as form submissions, email clicks, page visits and meetings.
- **Combined scores** use both, and save three values: the total, the fit part and the engagement part.

Rules sit in groups, and each group can have its own limit. That lets you cap small actions such as page views while a booked meeting still counts for much more.

[![HubSpot lead score editor showing an event scoring group with a group limit box, a Decay scores switch and an event rule worth points](/assets/blog/vendor/hubspot-lead-scoring-01.webp)](https://knowledge.hubspot.com/scoring/build-lead-scores)

### Score decay and thresholds in HubSpot

Score decay makes old activity count for less. In engagement and combined scores, it cuts the points from an action by a set share every 1, 3, 6 or 12 months. The cut is always taken from the original points, so a 25-point demo request with 50% decay every 3 months is worth 12.5 after three months and nothing after six.

[![HubSpot Decay scores switch turned on, set to reduce by a share every month, above a form submission rule](/assets/blog/vendor/hubspot-lead-scoring-02.webp)](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool)

Decay doesn't work on rules you filter by frequency or time frame, or on rules based on segment membership.

Thresholds turn the number into a label. The labels depend on the type of score:

- **Fit and engagement scores** use High, Medium and Low.
- **Combined scores** use A1 to C3. The letter is fit and the number is engagement, so C1 means a poor fit who is very engaged.

We'll build a combined score for one example company, and its details are illustrative. It has 12 people and sells a help desk app to software companies. With the rules from steps 3 to 6 below, four of its contacts would look like this:

:::board
title: Four contacts with a combined score
columns: Contact | Fit | Engagement | Label
Luis, founder, 45 people | 50 | 35 | +A1
Maria, head of support, 60 people | 50 | 5 | ~A3
Grace, support agent, 12 people | 10 | 35 | ~C1
Sam, student | −50 | 15 | -C2
pop: users | Maria is as good a fit as Luis | She hasn't asked for anything yet
:::

The two-part label tells a rep how to act. Luis should get a call today, and Maria should get something useful by email. Grace is keen but works at a very small company, so a rep should ask a question or two first.

## HubSpot plans that include lead scoring

You need Professional or Enterprise, and your hub decides what you can score. The table follows HubSpot's help pages, read on December 26, 2026. They don't list the number of scores, so that column is from November 2026.

| Plan | Lead scoring | Number of scores | What it scores |
|---|---|---|---|
| Free and Starter | No | None | None |
| Marketing Hub Professional | Yes | Up to 5 | Contacts and companies |
| Marketing Hub Enterprise | Yes, with AI-built contact scores | Up to 50 | Contacts and companies |
| Sales Hub Professional | Yes | Up to 5 | Companies and deals |
| Sales Hub Enterprise | Yes | Up to 10 | Companies and deals |

Each of these four paid plans also has a one-time onboarding fee:

- **Marketing Hub Professional:** $800 a month billed yearly, or $890 monthly, with 3 core seats, plus $3,000 for onboarding.
- **Marketing Hub Enterprise:** $3,600 a month and $7,000 for onboarding, with 5 core seats.
- **Sales Hub Professional:** from $100 a seat a month, plus $1,500 for onboarding.
- **Sales Hub Enterprise:** from $150 a seat a month, plus $3,500 for onboarding.

We read [Marketing Hub's prices](https://www.hubspot.com/pricing/marketing) on December 22, 2026, and [Sales Hub's](https://www.hubspot.com/products/sales) on December 26. Sales Hub's page didn't show the onboarding fees, so those two are from November 2026.

The chart adds the onboarding fee to twelve months, using the yearly rate for Marketing Hub Professional:

:::chart
title: The first year of HubSpot lead scoring, onboarding included
unit: $
Sales Hub Professional, 1 seat: 2700
Sales Hub Enterprise, 1 seat: 5300
Marketing Hub Professional, 3 seats: 12600
Marketing Hub Enterprise, 5 seats: 50200
:::

The help desk company wants to score contacts, so it needs Marketing Hub Professional, at $12,600 for the first year. If scoring is all you'd use, look at the cheaper CRMs further down first.

## What is predictive lead scoring in HubSpot?

Predictive lead scoring is HubSpot's own estimate of who will buy, worked out from your data instead of rules you write. HubSpot has three kinds of AI scoring for contacts. The details of the first two are from November 2026:

- **Likelihood to close** is the predictive lead score. It estimates the chance, as a percentage, that a contact becomes a customer in the next 90 days. You can't edit how it works, and it needs Marketing Hub or Sales Hub Enterprise.
- **Contact priority** is built from likelihood to close. It sorts contacts into Very High, High, Medium and Low, with a quarter of them in each, plus Closed Won for customers.
- **AI scores in the lead scoring tool** need Marketing Hub Enterprise. HubSpot studies your contacts and builds a fit or engagement score from them.

:::stats
title: What HubSpot's AI scoring works with
50 | contacts, at least, to build an AI score
25 | of those must have converted, and 25 must not have
90 | days ahead is how far likelihood to close looks
:::

Because each priority label holds a quarter of your contacts, some people will be Very High even in your slowest month. Treat it as an order to call in.

Sales Hub also has AI deal scoring, which ranks open deals by how likely they are to close. It's separate from the deal score you build with your own rules.

## What you need to set up HubSpot lead scoring

The plan and permissions take a minute to check. Your data takes longer. You'll need:

- **The right plan:** Marketing Hub to score contacts or Sales Hub to score deals, on Professional or Enterprise.
- **Edit permissions for Lead Scoring:** view permissions only let you see and test scores.
- **Clean properties:** job title, company size and country need real values on most records.
- **A list of your best customers:** ten or twenty won deals are enough to show what good leads share.

To check the properties, count how many contacts have a value in each one you plan to score. The help desk company's records look like this:

:::board
title: How complete the contact records are
columns: Property | Filled in | What to do
Job title | 92% | +Ready to score
Country/Region | 84% | +Ready to score
Company size | 41% | -Ask on every form
Industry | 37% | ~Leave out for now
pop: form | Company size is the gap | It's worth 25 points in this score
:::

You don't need perfect data to begin. Fix the two or three fields you'll score first. The setup then has eight steps, in four stages:

:::steps
title: HubSpot lead scoring setup in four stages
users | Agree what a good lead is | Step 1, with your sales team
plus | Build the score | Steps 2 to 4
gear | Choose who counts and set labels | Steps 5 and 6
check | Test it, then use it | Steps 7 and 8
:::

## Step 1: Define a good lead for lead scoring

Agree with your sales team on what a good lead looks like before you open HubSpot. Reps trust a score more when they helped define it.

Write three lists together. These are the help desk company's:

- **Fit:** software companies with 20 to 200 staff, in a country the company sells to, where the contact is a founder, head of support or operations manager.
- **Interest:** a demo request, a booked meeting, a pricing page visit or a guide download.
- **Bad signs:** students and job seekers. Yours might also include personal email addresses or a country you don't sell to.

***Pro tip:** Ask each rep to name one lead who looked perfect and went nowhere, and one who looked wrong and bought. Those stories often point to a rule nobody has written down.*

## Step 2: Create a lead score in HubSpot

With the lists ready, create an empty score:

1. Click **More**, then go to **Marketing > Lead Scoring**. If your account doesn't show **More**, open **Marketing > Lead Scoring** directly.
2. Click **Create score**. **Create score with AI** needs Marketing Hub Enterprise.
3. Choose what to score: **Contacts** (Marketing Hub), **Companies** or **Deals** (Sales Hub).
4. Choose the type: fit, engagement or combined. Deal scores are combined.
5. Click **Create**, then enter a name at the top of the editor, such as "Inbound contact score."

[![HubSpot Lead Scoring page listing scores with their scored object, score type and on or off status, with Create score with AI and Create score buttons](/assets/blog/vendor/hubspot-lead-scoring-04.webp)](https://knowledge.hubspot.com/scoring/lead-score-history-and-performance)

The help desk company picks Contacts and a combined score. Build one score and work with it for a few weeks before you add another.

## Step 3: Add fit rules to a HubSpot lead score

Fit rules turn your first list into points:

1. Click **+ Add property group** and name it.
2. Click **+ Add property criteria**, then choose **Contact**. If the detail is stored on the company record, choose the associated company instead.
3. Pick the property, an operator and the values, such as **Company size** is equal to any of "20 to 200."
4. Choose whether the rule adds or subtracts points, and enter the number.
5. Enter a group limit, so fit can't outweigh everything else.

These are the help desk company's fit rules, in a group with a limit of 50. Set your own points from your own list:

- 20 to 200 employees: add 25
- Founder, head of support or operations manager: add 15
- In a country you sell to: add 10
- Student or job seeker: take away 50

The last rule is large enough to cancel every good sign in the group. Maria reaches the full 50 points on her first visit:

:::score
title: Maria, head of support at a 60-person software company
20 to 200 employees | +25
Founder, head of support or operations manager | +15
In a country you sell to | +10
verdict: A strong fit
:::

When a rule has several values, they share one set of points by default. Click **Score individually** if one region or role should count for more than another:

[![HubSpot fit rule on the Country/Region property with three regions, each scored on its own with a different number of points](/assets/blog/vendor/hubspot-lead-scoring-05.webp)](https://knowledge.hubspot.com/scoring/build-lead-scores)

## Step 4: Add engagement rules to a HubSpot lead score

Engagement rules score what people do, with extra controls that stop small actions from adding up to a false alarm:

1. Click **+ Add event group** and give it a clear name, such as "Sales actions."
2. Click **+ Add event criteria** and choose the event type, such as a form submission or a meeting.
3. Click **Filter event** to narrow it down, for example to your demo form.
4. Choose whether to add or subtract, and enter the points.
5. For actions that repeat, click **Score every time**, select **Limit to**, and enter the most points that action can earn.
6. Enter a group limit.
7. Turn on **Decay scores** for actions that go stale, such as 50% every 3 months.

[![HubSpot event rule for Meeting booked filtered by form name, scoring two forms individually with different points](/assets/blog/vendor/hubspot-lead-scoring-06.webp)](https://knowledge.hubspot.com/scoring/build-lead-scores)

To choose the points, ask what each action tells you. The help desk company uses two groups:

- **Sales actions, limit 35:** a demo request adds 25 and a booked meeting adds 20. Both mean "I want to talk."
- **Marketing actions, limit 15:** a pricing page visit adds 5, up to 10 points in total. A guide download adds 5, and a newsletter sign-up adds 2. These mean "I'm comparing" or "I'm curious."

The limits matter most for people like Sam, the student. He visited the pricing page six times, downloaded three guides and joined the newsletter:

:::board
title: How the limits count Sam's activity
columns: Action | Without limits | With "Limit to"
6 pricing page visits | 30 | 10
3 guide downloads | 15 | 15
1 newsletter sign-up | 2 | 2
Total | 47 | 27
pop: lock | The group stops at 15 | His final engagement score
:::

Without limits, Sam's 47 points would beat the 35 that Luis earned with a demo request and two visits to the pricing page.

If you score phone calls, only those started through HubSpot's own calling tool count.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to make a demo form that tells you who's serious before you pick up the phone.

## Step 5: Choose which HubSpot records to score

Open the **Contacts**, **Companies** or **Deals** tab in the editor. You can score every record and exclude certain segments, or score only the segments you choose. For a lead score, exclude:

- Current customers, who visit your site to log in or get help
- Your own staff, who open every email you send
- Partners, suppliers and anyone else who will never be a lead

Start with customers, because their support visits would push them above your new leads. Exclusion works by segment, so create one for each group before you open this tab.

## Step 6: Set the score limit and thresholds in HubSpot

The **Score limit** menu at the top of the editor sets the lowest and highest total. The ranges run from -100 to 100 up to -10,000 to 10,000. Use the smallest for a first score, because it's the easiest to read.

[![HubSpot score editor with the Score limit dropdown at the top, above a scoring group with a group limit and an event rule](/assets/blog/vendor/hubspot-lead-scoring-07.webp)](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool)

Next, open the **Settings** tab and click **Score thresholds**. A combined score needs two sets of cut-offs. The help desk company uses these:

| Fit points | Letter | Engagement points | Number |
|---|---|---|---|
| 40 to 50 | A | 25 or more | 1 |
| 20 to 39 | B | 10 to 24 | 2 |
| Below 20 | C | Below 10 | 3 |

A fit score or an engagement score on its own needs one set. HubSpot's example is 70 to 100 for High, 40 to 69 for Medium, and anything lower for Low.

Base your first cut-offs on the time you have. If your reps can make ten good calls a day, the top label should hold about ten new leads a day.

## Step 7: Test and turn on a HubSpot lead score

Click **Test a contact** in the top right and search for someone you know. HubSpot shows the total, a green check beside each rule that matched, and the points it gave.

[![HubSpot score in test mode with a contact picked, showing which rules matched, points from each rule and a total score with a High label](/assets/blog/vendor/hubspot-lead-scoring-08.webp)](https://knowledge.hubspot.com/scoring/test-records-in-scoring-tools)

Write down the label you expect before each test. Include a lead who is close to buying, a good fit who has done very little, and a clear mismatch. The help desk company tested four people:

:::board
title: Test results for the inbound contact score
columns: Contact | Expected | Result | Verdict
Luis, founder | A1 | A1 | +As expected
Maria, head of support | A3 | A3 | +As expected
Kevin, support director | A3 | B3 | -Title isn't in the rule
Sam, student | Any C | C2 | +As expected
pop: pen | Add "support director" | Kevin's fit goes from 35 to 50
:::

A surprise usually comes from a missing value, an empty property, or one rule with too many points. The list of matched rules shows you which.

Then click **Preview distribution** to see how a wider group would score. If almost everyone lands in the top label, your points are too generous.

[![HubSpot distribution preview for a combined score, a grid from A1 to C3 with level of fit on one side and level of engagement on the other, above a score distribution graph](/assets/blog/vendor/hubspot-lead-scoring-03.webp)](https://knowledge.hubspot.com/scoring/test-records-in-scoring-tools)

When the results look right, click **Review and turn on**, check the summary, then click **Turn on**. HubSpot scores your records from their past values and actions, and keeps updating them as things change.

## Step 8: Use a HubSpot lead score

A score helps when it starts something, such as a call or an alert. Decide on one action for each label:

:::board
title: What each label starts
columns: Label | What it means | Action
A1 | Good fit, ready to talk | +Call the same day
A2, A3 | Good fit, needs time | ~Send useful emails
B1 | Possible fit, ready to talk | +Call after the A1s
C1 | Poor fit, very keen | ~Ask a question first
B2, B3, C2, C3 | Little to act on | #Newsletter only
pop: bell | A1 is the only alert | Reps stop reading alerts that come too often
:::

HubSpot's help page suggests four uses:

- A saved view or segment of every contact with a high score
- A workflow that assigns an owner to unworked contacts with a score over 50
- A workflow that alerts the owner when a deal's score goes above 75
- A report that compares scores by the channel each contact came from

Start with the saved view. Have your reps work from it for two weeks and report anyone who doesn't belong, such as a current customer or someone who only read the careers page. Exclude the first kind, fix the rule behind the second, then connect the workflows.

***Pro tip:** Click **Edit columns** in your contact list and add the score property next to the last activity date. A high score with no activity for a month calls for a different conversation than a high score with a visit today.*

## Common HubSpot lead scoring mistakes

When the wrong people keep reaching the top of the list, one of these six mistakes is usually the cause.

### 1. Giving points to every action

Without limits, someone who reads 30 blog posts can rank above someone who asked for a demo. Use limits and decay, and leave out actions that never lead to a sale.

### 2. Leaving out negative points for bad fits

With only positive rules, students and competitors climb the list because they read a lot. Turn the bad signs from step 1 into rules that subtract points.

### 3. Scoring fit on properties that are empty

A fit rule can't score a blank field, so a great lead with no company size looks like a poor one. Ask for the detail on your forms and map each answer to a property. Luis's demo request covers all three fit rules:

:::form
title: See the help desk with your own tickets
Work email | luis@example.com
How many people work at your company? | 1 to 19 / *20 to 200* / More than 200
What's your role? | *Founder* / Head of support / Operations manager / Something else
Which country are you in? | Canada
button: Show me a demo
:::

Set choices match your rules exactly, so nobody has to clean up answers such as "about sixty."

### 4. Mixing up AND and OR rules

Criteria added to the same rule must all be true. If a rule says the role is Founder and the role is also Head of support, nobody matches. For "any of these," choose several values in one criterion. The same three roles, set up in three ways, give Luis different results:

:::board
title: Three ways to score three roles
columns: Setup | HubSpot reads it as | Luis gets
One criterion, three values | Any of these roles | +15 points
Three separate rules | Each role on its own | +15 points
Three criteria in one rule | All three roles at once | -0 points
pop: check | Use the first one | One rule is easier to edit later
:::

For a more complex mix, such as "founder in Canada, or head of support anywhere," build a segment and give points for belonging to it.

### 5. Changing a live score without checking what uses it

HubSpot rescores every record when you update a score, so one small edit can set off workflows and reassign a lot of leads. Check what's connected first. On the Lead Scoring page, click the number in the score's **Properties** column, click the property's name, and open its **Used In** tab.

### 6. Expecting AI scores on a new account

HubSpot needs 25 contacts who converted and 25 who didn't before it can build an AI score. Until you have them, use rules you write yourself.

## Tools to use with HubSpot lead scoring

Claritia fills a HubSpot score with data. Zoho CRM and Freshsales can score leads for less than HubSpot Professional costs.

### 1. Claritia

[Claritia](/) has no lead scoring of its own, and it can't read a HubSpot score. It's an agentic marketing platform that helps when your HubSpot fit rules have nothing to score. It asks for the missing facts in a form, puts each answer in the HubSpot contact property you choose, and follows up with the lead by email.

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

**How it fills a fit score:** start from the rules you wrote in step 3. For each one, add a question with set choices, such as "1 to 19", "20 to 200" and "More than 200". Tia, the AI agent, can draft the whole form from that list. Then sign in to HubSpot under **Apps** and match each question to the property your rule reads. From then on, every submission creates a contact or updates the one with that email, and HubSpot scores it.

The same answer can go to other tools too. Here a new lead reached HubSpot, a Slack channel and a Google Sheet:

![Claritia's Integrations screen with HubSpot, Slack and Sheets switched on, and a note that Ivy Lee's answers went to all three](/assets/blog/ui/ui-forms-integrations.webp)

**What it can do around a score:**

- **Short forms that still ask enough:** form logic shows the budget question only to companies above a size you pick, so small ones see fewer fields.
- **Source as a fact:** hidden fields carry UTM tags, the page and the referrer. Map them to properties, and a rule can add points for people who came from the pricing page.
- **Points inside the form:** a calculation can add up points as someone answers, and the total can go to a number property. It's fixed once the form is sent.
- **Different emails by fit:** a workflow can check the answers with if/else branches. Companies over 200 people can get a demo invitation, and everyone else a guide.
- **Segments and engagement:** Claritia rates each contact from **Not active** to **Very active** by itself. Segments can combine that level with a field, a tag or the source, which is useful for choosing who gets a newsletter.

**Who benefits most:** marketing operations people whose fit rules keep finding empty fields, and small teams that want leads to hear back before HubSpot has finished sorting them.

What you pay depends on where the answers go:

- **Free, $0:** form calculations, logic and segments for 100 submissions a month, without HubSpot.
- **Growth, $59 a month ($47 yearly):** the [HubSpot integration](/integrations/hubspot), 2,500 submissions and 10,000 emails. The 14-day trial has the connection too.
- **Pro, $199 a month ($159 yearly):** 10,000 submissions, follow-ups from your own domain, and the Deliverability screen.
- **Scale, $499 a month ($399 yearly):** unlimited form submissions, and Salesforce, the one CRM that syncs both ways.

**Limits to know first:** your scores still live in HubSpot, so you need a HubSpot plan that has them. The connection only sends form answers, so Claritia can't start an email when a score passes your threshold. Use a HubSpot workflow for that. Claritia also doesn't see page visits. Its answers arrive as contact properties, which suit fit rules, so test any rule that counts form submissions before you rely on it.

:::banner picture
title: Start from a finished enterprise demo form
text: It asks how many people will use the product and when they want to start. Keep the questions you'd score.
button: Open the enterprise demo form
link: /templates/saas-enterprise-demo
show: /assets/blog/ui/tpl-saas-enterprise-demo-cover.webp
:::

### 2. Zoho CRM

[Zoho CRM](https://www.zoho.com/crm/) is a CRM for sales teams, and the one to look at if HubSpot Professional is out of reach. Scoring rules start on Standard, at $14 a user a month billed yearly. Scores from its AI assistant, Zia, start on Professional at $23. We read both prices on December 22, 2026.

[![Zoho CRM home page](/assets/blog/tools/zoho-crm.webp)](https://www.zoho.com/crm/)

It also tracks deals across several pipelines, assigns leads by round robin or by Zia, and runs planned follow-up sequences. A free edition covers 3 users, without scoring. Weigh the move itself, because changing your CRM is a bigger project than adding a score.

### 3. Freshsales

[Freshsales](https://www.freshworks.com/crm/sales/) is a sales CRM from Freshworks with phone, chat and email built in. Contact scoring starts on Pro, at $39 a user a month billed yearly or $47 monthly, read on December 26, 2026. That's more than Zoho CRM charges.

[![Freshsales home page](/assets/blog/tools/freshsales.webp)](https://www.freshworks.com/crm/sales/)

The AI, called Freddy, points you to the best leads and deals and can write emails. Pipelines appear as boards, basic workflows come with every plan, and the trial lasts 14 days.

Our list of the [best lead scoring software](/blog/best-lead-scoring-software) compares these with four more tools.

## FAQs about HubSpot lead scoring

### Is HubSpot lead scoring free?

No. It starts on the Professional plans of Marketing Hub and Sales Hub. The free tools and Starter don't include it.

### Does HubSpot have predictive lead scoring?

Yes, on Marketing Hub or Sales Hub Enterprise. Likelihood to close gives each contact a percentage for the next 90 days, and contact priority sorts people into groups from it.

### What is the difference between fit and engagement scores in HubSpot?

A fit score tells you whether this is the kind of customer you sell to, using details such as job title or company size. An engagement score tells you whether they're interested now, using actions such as form submissions, email clicks and meetings. A combined score gives you both.

### How many lead scores can I create in HubSpot?

In November 2026, the limit was 5 on the Professional plans, 50 on Marketing Hub Enterprise and 10 on Sales Hub Enterprise.

### Can HubSpot lead scores go negative?

Yes. A score goes below zero when more points are subtracted than added. To avoid negative scores, use only rules that add points.

### Can I use lead scores in HubSpot workflows?

Yes. The score is saved as a property, so a workflow can use it like any other field. A common example is assigning an owner when a score passes a set number.

## Get started with Claritia

If your fit rules keep finding empty fields, fix the form first. Three questions give a score plenty to work with:

- How many people work at your company?
- What's your role?
- When are you hoping to start?

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form with those questions and a follow-up email, free for 14 days.

The [HubSpot integration](/integrations/hubspot), which sends those answers to the properties your score reads, is on every paid plan and in the free trial.
