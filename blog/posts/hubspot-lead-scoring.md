---
title: "HubSpot Lead Scoring: How It Works and How to Set It Up (2026)"
description: HubSpot lead scoring, step by step. See which HubSpot plans include it, how fit, engagement and predictive scores work, and the mistakes to avoid.
category: Integrations
kind: integration
date: 2026-11-19
---

If you want HubSpot to tell you who to call first, you need its lead scoring tool, and that comes with Marketing Hub or Sales Hub Professional and up.

Without a score, you'll probably open the newest record. It's what most of us do. So a good lead who filled in your demo form two days ago waits, while someone who only wanted your newsletter gets the first call.

The tool can fix that for you, but its parts are spread across plans, which is confusing even if you use HubSpot every day. Contact scores, deal scores, AI scores and the predictive likelihood to close each sit on a different hub or tier. Once you know which part does what, you can build your first score in an afternoon.

**By the end of this guide, you'll know:**

- Which HubSpot plans include lead scoring, and what you can score on each one
- How to build a score from fit and engagement rules, step by step
- Which mistakes push the wrong leads to the top of your list

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks the questions your score needs and sends each lead a follow-up email.

## Key takeaways

- You need Marketing Hub or Sales Hub Professional or Enterprise to use HubSpot's lead scoring tool. Free and Starter don't include it.
- You'll need Marketing Hub for contact scores and Sales Hub for deal scores. Company scores work on either.
- You can build fit, engagement or combined scores, with negative points, group limits, score decay and High, Medium and Low labels.
- For predictive lead scoring, the likelihood to close property, you need Marketing Hub or Sales Hub Enterprise. AI-built contact scores need Marketing Hub Enterprise.
- Whatever your HubSpot plan, a form tool such as [Claritia](/) can collect qualifying answers and UTM tags for you and send them to HubSpot, from Growth at $49 a month. Claritia doesn't score leads itself.

## How does HubSpot lead scoring work?

HubSpot lead scoring gives your contacts, companies or deals points for who they are and what they do. The total is saved in a score property, which you can then use in views, segments, workflows and reports. If the idea is new to you, our guide to [what lead scoring is](/blog/what-is-lead-scoring) is a gentler place to start.

You can choose from three types of score:

- **Fit scores** look at property values, such as job title, company size, industry or region.
- **Engagement scores** look at actions, such as form submissions, email clicks, page visits and meetings.
- **Combined scores** use both and save three values for you: the total, the engagement part and the fit part.

Say you work at a 12-person company that sells payroll software to small businesses. (It's an invented company, and you'll build its score as we go.)

An HR manager at a 60-person firm is a good fit for you, even if she's only visited once. A student who reads every blog post you publish is very engaged and will never buy.

In HubSpot, your rules sit in groups. Each rule adds or takes away points, each group can have its own limit, and the whole score has a limit too. So you can cap low-value actions, like page views, and still let a booked meeting count for much more.

![HubSpot lead score editor showing an event scoring group with a group limit box, a Decay scores switch and an event rule worth points](/assets/blog/vendor/hubspot-lead-scoring-01.webp)

*A scoring group in HubSpot's editor, with its own group limit at the top right and an event rule that adds points. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/build-lead-scores).*

### Score decay and thresholds in HubSpot

Score decay makes old activity count for less. For engagement and combined scores, it cuts the points from an action by a set share every 1, 3, 6 or 12 months. You wouldn't want a pricing page visit from last spring to weigh as much as one from this morning.

One thing to watch for: decay doesn't work on rules you've filtered by frequency or time frame.

![HubSpot Decay scores switch turned on, set to reduce by a share every month, above a form submission rule](/assets/blog/vendor/hubspot-lead-scoring-02.webp)

*With decay on, you pick how much to cut and how often, and HubSpot applies it to the rules in that group. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool).*

Thresholds sort your records into labels, so you don't have to guess whether 62 is good. The labels depend on the type of score you pick:

- **Fit and engagement scores** use High, Medium and Low.
- **Combined scores** use A1 to C3. The letter is fit and the number is engagement, so C1 means a poor fit who is very engaged.

At your payroll company, that student is a C1. The HR manager on her first visit is closer to an A3.

![HubSpot distribution preview for a combined score, a grid from A1 to C3 with level of fit on one side and level of engagement on the other, above a score distribution graph](/assets/blog/vendor/hubspot-lead-scoring-03.webp)

*The distribution preview for a combined score lays out the A1 to C3 labels, with fit as the letter and engagement as the number. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/test-records-in-scoring-tools).*

## HubSpot plans that include lead scoring

You need Professional or Enterprise, and your hub decides what you can score: contacts on Marketing Hub, deals on Sales Hub, and companies on both. Plans and prices are from HubSpot's pricing pages and knowledge base, checked November 2026.

| Plan | Lead scoring | Number of scores | What it scores |
|---|---|---|---|
| Free and Starter | No | None | None |
| Marketing Hub Professional | Yes | Up to 5 | Contacts and companies |
| Marketing Hub Enterprise | Yes, with AI scores and AI recommendations | Up to 50 | Contacts and companies |
| Sales Hub Professional | Yes | Up to 5 | Companies and deals |
| Sales Hub Enterprise | Yes | Up to 10 | Companies and deals |

Here's the part that's easy to miss when you're budgeting. Each of these also has a one-time onboarding fee, so your first year costs more than the monthly price suggests:

- **Marketing Hub Professional:** From $800 a month with 3 core seats, plus a required $3,000 for onboarding.
- **Marketing Hub Enterprise:** From $3,600 a month with 5 core seats, plus $7,000 for onboarding.
- **Sales Hub Professional:** From $90 a seat a month, plus $1,500 for onboarding.
- **Sales Hub Enterprise:** $150 a seat a month, plus $3,500 for onboarding.

If you add 12 months to the onboarding fee, your first year starts at about this much. Sales Hub is shown for one seat, so you'd add more for each person on your team:

:::chart
title: Your first year with HubSpot lead scoring, onboarding included
Sales Hub Professional, 1 seat: 2,580
Sales Hub Enterprise, 1 seat: 5,300
Marketing Hub Professional, 3 seats: 12,600
Marketing Hub Enterprise, 5 seats: 50,200
note: 12 times the monthly price above, plus onboarding. The $800 for Marketing Hub Professional is HubSpot's price when you're billed yearly. Prices checked November 2026.
:::

That's a lot to pay if scoring is the only thing you'd use, so you may want to compare the cheaper CRMs further down first.

## What is predictive lead scoring in HubSpot?

Predictive lead scoring is HubSpot's own estimate of who will buy from you, worked out from your data instead of rules you write. HubSpot has three kinds of AI scoring for contacts, and you'd be forgiven for mixing them up:

- **Likelihood to close.** This is HubSpot's predictive lead score. It estimates the chance, as a percentage, that a contact becomes your customer in the next 90 days, and you can't edit how it works. You need Marketing Hub or Sales Hub Enterprise.
- **Contact priority.** It's built from likelihood to close. It sorts your contacts into Very High, High, Medium and Low, with a quarter of them in each, plus Closed Won for customers.
- **AI scores in the lead scoring tool.** On Marketing Hub Enterprise, HubSpot can build a contact fit or engagement score for you from your own data. It needs at least 50 contacts to learn from, 25 that converted and 25 that didn't.

:::stats
title: The numbers behind HubSpot's AI scoring
50 | contacts it needs before it can build you an AI score
25 | of those have to be people who converted
90 | days ahead is how far likelihood to close looks
note: From HubSpot's knowledge base, checked November 2026.
:::

Because each contact priority label holds a quarter of your contacts, some people will be Very High even in your slowest month. It helps to read it as an order to call in.

Deal scores are separate. They predict your chance of winning each open deal, on Sales Hub Professional and Enterprise. HubSpot notes they shouldn't be the only thing you base a decision on.

## What you need to set up HubSpot lead scoring

You can check the plan and permissions in a minute. Your data is the part that takes time, because a fit rule can't score a blank field. Before you open the tool, you'll need:

- **The right plan:** Marketing Hub Professional or Enterprise to score contacts, or Sales Hub Professional or Enterprise to score deals.
- **Edit permissions for Lead Scoring:** With view permissions, you can only see scores.
- **Clean properties:** Job title, company size and region need real values on most of your records.
- **A list of your best customers:** Ten or twenty won deals are enough for you to spot what good leads share.

:::figure contact
title: A blank field scores nothing
Your best lead can look like a poor one if nobody ever asked how big the company is.
:::

If your records are a bit of a mess, you're in very good company. You can still go ahead and tidy the two or three fields you'll score first.

From here, it's eight steps. They look like a lot on the page, but they fall into four short stretches:

:::steps
title: Your afternoon with HubSpot lead scoring
users | Agree what "good" means | Step 1, away from the screen
plus | Build the score | Steps 2 to 4
gear | Set who counts and how high | Steps 5 and 6
check | Test it, then use it | Steps 7 and 8
:::

## Step 1: Define a good lead for lead scoring

Before you open HubSpot, you'll want to agree with your sales team on what a good lead looks like. Otherwise you may build a score that nobody trusts.

It helps to write three lists together:

- **Fit:** The company size, industry, region and roles that buy from you. For payroll, that's an owner, office manager or HR lead at a firm with 20 to 200 staff.
- **Interest:** The actions that come before a sale, like a demo request, a pricing page visit or a booked meeting.
- **Bad signs:** A personal email address, a student title or a region you don't serve. You'll turn these into negative rules.

:::photo two-women-meeting
note: list | Fit, interest, bad signs | Three lists, one table
You'll get further with the people who take the calls in the room than with any setting in HubSpot.
:::

If the conversation stalls, stories usually get it moving again.

***Pro tip:** You could ask a rep to name one lead who looked perfect and went nowhere, and one who looked wrong and bought. Those two stories often point you to a rule nobody wrote down.*

## Step 2: Create a lead score in HubSpot

With your lists ready, you can set up the empty score:

1. Go to Marketing, then Lead Scoring. In some accounts it sits under More.
2. Click **Create score**, or **Create score with AI** if you're on Marketing Hub Enterprise.
3. Pick the object: Contacts (Marketing Hub), Companies, or Deals (Sales Hub).
4. Pick the type: fit, engagement or combined. Deal scores are combined by default.
5. Name the score so your team knows what it's for, such as "Inbound contact score".

![HubSpot Lead Scoring page listing scores with their scored object, score type and on or off status, with Create score with AI and Create score buttons](/assets/blog/vendor/hubspot-lead-scoring-04.webp)

*The Lead Scoring page, where Create score and Create score with AI sit at the top right and each score shows its object, type and status. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/lead-score-history-and-performance).*

On Professional you get 5 scores, but it helps to build one and live with it for a while before you add your next.

## Step 3: Add fit rules to a HubSpot lead score

Fit rules turn your first list into points. You'll add one property at a time:

1. Click **+ Add property group**.
2. Add a property rule, such as **Number of employees** is between 20 and 200.
3. Choose to add or subtract points, and enter the number.
4. Add more criteria to a rule only when all of them must be true, since criteria in one rule use AND logic.
5. Add negative rules for bad fits, such as a region you don't serve.

Your payroll company's fit rules might look like this (the points are made up, so you'll want to set yours from your own list):

- 20 to 200 employees: add 40
- Owner, office manager or HR lead: add 30
- In a state you serve: add 15
- Student or job seeker: take away 60

The last one is big on purpose, so it can cancel out a few good signs. Now you can see what your HR manager gets, even on her first visit:

:::score
title: Elena, HR lead at a 60-person firm
20 to 200 employees | +40
Owner, office manager or HR lead | +30
In a state you serve | +15
verdict: A strong fit, so say hello
note: A sample fit score, using the payroll rules above.
:::

You can also score on segment membership, which helps when you need OR logic. You'd build a segment for "any of these job titles", then give points for belonging to it.

![HubSpot fit rule on the Country/Region property with three regions, each scored on its own with a different number of points](/assets/blog/vendor/hubspot-lead-scoring-05.webp)

*A fit rule on a property, with each value scored on its own so every region can earn different points. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/build-lead-scores).*

## Step 4: Add engagement rules to a HubSpot lead score

Engagement rules score what people do. You get a few extra controls here that stop small actions from adding up to a false alarm:

1. Click **+ Add event group** and give it a clear name, like "Sales actions".
2. Add an event rule, such as a form submission on your demo form, or a meeting booked.
3. Set points for each action. A demo form should count far more than a newsletter sign-up.
4. Use **Limit to** for actions that repeat, so ten page views don't outweigh one demo request.
5. Set a group limit, so a whole group of small actions can't push a lead to the top.
6. Turn on **Decay scores** for actions that go stale, for example 50% after 3 months.

![HubSpot event rule for Meeting booked filtered by form name, scoring two forms individually with different points](/assets/blog/vendor/hubspot-lead-scoring-06.webp)

*An event rule where each form is scored on its own, so a Contact Us form can count for more than a newsletter form. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/build-lead-scores).*

If you're staring at the points box and wondering what to type, you can ask yourself what each action is telling you:

- **"I want to talk":** A demo request or a booked meeting. These deserve your most points.
- **"I'm comparing":** A pricing page visit or a click in your product email. These are worth a fair amount.
- **"I'm curious":** A blog visit or a newsletter sign-up. You'd give these a little, with a limit.

There's one catch if you phone people a lot: your calls only count toward scores when you make them with HubSpot's own calling tool.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to make a demo form that tells you who's serious before you pick up the phone.

## Step 5: Choose which HubSpot records to score

On the Contacts, Companies or Deals tab, you choose to score all your records or only some. If you leave some people out, their scores won't skew your reports. You'll usually want to exclude:

- Current customers, who visit your site to log in or get help
- Your own staff, who open every email you send
- Partners, suppliers and anyone else who will never be a lead

At your payroll company, customers would be the first to go. They'd fill the top of your list with help visits and hide the new leads.

## Step 6: Set the score limit and thresholds in HubSpot

You pick the score limit first, then decide which part of the range counts as High. The ranges run from -100 to 100 up to -10,000 to 10,000. For your first score, the smallest one is the easiest to read.

Then you set the thresholds. For example:

- 70 to 100 is High
- 40 to 69 is Medium
- Anything below 40 is Low

![HubSpot score editor with the Score limit dropdown at the top, above a scoring group with a group limit and an event rule](/assets/blog/vendor/hubspot-lead-scoring-07.webp)

*The score limit dropdown sits at the top of the Criteria tab, above every group in the score. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool).*

Your first cut-offs will be a guess, and that's fine. You could set High by the time you have: if you and your reps can make ten good calls a day, High should hold about that many new leads.

## Step 7: Test and turn on a HubSpot lead score

This is the fun part, and it's worth doing before your score touches anything live. HubSpot's test records option shows you how a contact would score, rule by rule.

You'll want to try it on at least three people you know:

- A recent customer, who should come out near the top
- A good open lead, who should be High or close to it
- A poor fit, who should land in Low

You can preview the score spread too. If almost everyone is High, your points are too generous.

![HubSpot score in test mode with a contact picked, showing which rules matched, points from each rule and a total score with a High label](/assets/blog/vendor/hubspot-lead-scoring-08.webp)

*Testing a contact shows which rules matched, the points from each one, and the total score with its label. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/test-records-in-scoring-tools).*

When someone lands in the wrong place, a look at which rules matched will usually tell you why. It tends to be one rule with too many points, or an empty property. Once you turn the score on, HubSpot scores your records from their past values and actions, then keeps updating as things change.

## Step 8: Use a HubSpot lead score

Your score only helps when it starts something, like a call or an alert. HubSpot itself suggests:

- A saved view or segment of every contact with a High score
- A workflow that assigns an owner to unworked contacts with a score over 50
- A workflow that alerts the deal owner when a deal score goes above 75
- A report that compares scores by the channel each contact came from

The saved view is the gentlest place for you to begin. Your reps could work from it for two weeks and tell you which leads don't belong, before a workflow starts assigning them. You'd get messages a bit like these:

:::chat
Omar: The top three on today's list were great. Number four is already a customer though
You: Good catch. I'll leave customers out of the score
Omar: Also, who gave 20 points for reading the careers page?
You: That was me. It's gone
note: A sample chat with a rep in week one. Two small fixes, and nobody's trust was lost.
:::

It can feel a little humbling, but you'll fix more in those two weeks than in a month of guessing.

***Pro tip:** It's handy to put the score property in your contact list columns, next to the last activity date. A High score with no activity for a month is a different call from a High score with a visit today.*

## Common HubSpot lead scoring mistakes

If the wrong people keep showing up at the top of your list, one of these six is usually why.

### 1. Giving points to every action

Page views pile up and drown out the actions you care about. Someone who reads 30 of your blog posts can end up above someone who asked you for a demo. Limits and decay help you here, and so does leaving out actions that never lead to a sale.

### 2. Leaving out negative points for bad fits

With only positive rules, students and competitors climb your list, because they read a lot. The bad signs you listed in step 1 are the ones to take points away for.

### 3. Scoring fit on properties that are empty

A fit rule can't score a blank field, so a great lead with no company size looks like a poor one. You can ask for the details on your forms and map them to properties, and it doesn't take many questions:

:::form
title: See payroll done in a few minutes
Work email | elena@example.com
How many people do you pay? | 1 to 19 / *20 to 200* / More than 200
What's your role? | Owner / Office manager / *HR lead*
Which state are you in? | Ohio
button: Show me a demo
note: A sample form for your payroll company. Three of these answers feed the fit rules from step 3.
:::

Set choices like these also save you from cleaning up "about sixty" and "60ish" later.

### 4. Mixing up AND and OR rules

Criteria inside one rule must all match. If you add "owner" and "HR lead" to the same rule, it looks for one person who is both. When you mean "any of", you'll want a segment.

### 5. Changing a live score without checking what uses it

HubSpot rescores every record when you edit a score. That can change the workflows and segments that depend on it, so your small edit could reassign a lot of leads. You can see what's connected in the property's Used In tab first.

:::figure connect
Your score is plugged into more places than you'd think. A quick look at the Used In tab shows you which ones.
:::

### 6. Expecting AI scores on a new account

HubSpot needs 25 converted and 25 non-converted contacts before it can build you an AI score. Until you have them, you can start with rules you write yourself and switch later.

## Tools to use with HubSpot lead scoring

HubSpot's own scoring works well once you're on Professional. Claritia helps you fill the score with data, while Zoho CRM and Freshsales can score your leads for less.

### 1. Claritia

[Claritia](/) is our tool, and it helps when your HubSpot fit rules have nothing to score. It builds the form that asks for company size or job title (from a sentence or one of 1,000 templates), sends the answers to HubSpot and follows up with your lead by email. It has no lead scoring of its own.

On Growth, the HubSpot connection is two-way, and you map each question to a contact property. Hidden fields carry UTM tags, the page and the referrer, so you can score by source too.

:::window sync
When a contact changes in HubSpot, it changes here too, and the other way round. This is Claritia with sample data.
:::

What you get depends on your plan:

- **Every plan:** Form calculations add up points as a lead answers, and the total can travel with the other answers.
- **Growth, $49 a month ($39 yearly):** The [HubSpot integration](/integrations/hubspot), two-way.
- **Pro, $149 a month ($119 yearly):** You get partial answers, with the question each person stopped on.
- **Scale, $399 a month ($319 yearly):** Unlimited form submissions, and two-way sync with Salesforce.

Where it falls short: your scores still live in HubSpot, so you need a HubSpot plan that has them. Its marketplace is smaller than HubSpot's, and its Zapier and Make apps aren't listed yet.

:::banner picture
title: Need a form that asks about company size?
text: This one is written for larger accounts. You can keep the questions you'd score and drop the rest.
button: Open the enterprise demo form
link: /templates/saas-enterprise-demo
show: /assets/blog/ui/tpl-saas-enterprise-demo-cover.webp
:::

### 2. Zoho CRM

If HubSpot Professional is out of your reach, [Zoho CRM](https://www.zoho.com/crm/) is the one to look at. You get scoring rules from its Standard edition, at $14 a user a month billed yearly, and AI scores from its assistant Zia on Professional, at $23.

[![Zoho CRM home page](/assets/blog/tools/zoho-crm.webp)](https://www.zoho.com/crm/)

It's a full sales CRM, so you also get:

- Leads, contacts and deals tracked across your pipelines
- Scores based on engagement and on a lead's details
- Leads assigned by round robin or by Zia
- Follow-up cadences

There's also a free edition for 3 users. The trade-off is that you'd be moving your CRM, and that's a bigger project than adding a score.

### 3. Freshsales

You might like [Freshsales](https://www.freshworks.com/crm/sales/) if you're a startup or a growing team and want the phone, chat and email built in. It's a sales CRM from Freshworks, and its Pro plan adds AI contact scoring at $39 a user a month billed yearly, which is more than Zoho CRM asks.

[![Freshsales home page](/assets/blog/tools/freshsales.webp)](https://www.freshworks.com/crm/sales/)

The AI is called Freddy. It points you to the best leads and deals, and it can write emails for you. Around it you get:

- Leads captured from your campaigns, then qualified, routed and tracked
- Kanban pipelines, where deals move across columns like cards on a board
- Built-in chat, email and phone
- Automated workflows

If you'd like more options, you'll find them in our list of the [best lead scoring software](/blog/best-lead-scoring-software).

## FAQs about HubSpot lead scoring

### Is HubSpot lead scoring free?

No. It starts on the Professional plans of Marketing Hub and Sales Hub, so you won't find it in the free CRM or on Starter.

### Does HubSpot have predictive lead scoring?

Yes, if you're on Marketing Hub or Sales Hub Enterprise. Two properties do the work: likelihood to close gives each of your contacts a percentage for the next 90 days, and contact priority sorts people into groups from it.

### What is the difference between fit and engagement scores in HubSpot?

A fit score tells you whether this is the kind of customer you sell to, and it uses details like job title or company size. An engagement score tells you whether they're interested right now, and it uses actions like form submissions, email clicks and meetings. Combined scores give you both.

### How many lead scores can I create in HubSpot?

You can create up to 5 on the Professional plans. Marketing Hub Enterprise gives you up to 50, and Sales Hub Enterprise up to 10.

### Can HubSpot lead scores go negative?

Yes. A score goes below zero when you take away more points than you add. If you'd rather not see negative scores, you can use only rules that add points.

### Can I use lead scores in HubSpot workflows?

Yes. Your score is saved as a property, so you can use it in workflow triggers and branches like any other field. You might use it to assign an owner when a score passes a set number.

## Get started with Claritia

You've got the whole path now: you agree on what a good lead looks like, check your HubSpot plan, then build one score and test it on people you know.

If your fit rules keep finding empty fields, your form is the place to start. A few good questions give your score something to work with:

- How many people work at your company?
- What's your role?
- When are you hoping to start?

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form with those questions and a follow-up email, free for 30 days.

When you're ready to feed your score, the [HubSpot integration](/integrations/hubspot) starts on Growth and maps each answer to a contact property. You can take it one rule at a time, and we hope you enjoy the shorter call list.
