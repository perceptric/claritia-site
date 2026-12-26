---
title: "HubSpot Lead Scoring: How It Works and How to Set It Up (2026)"
description: HubSpot lead scoring, step by step. See which HubSpot plans include it, how fit, engagement and predictive scores work, and the mistakes to avoid.
category: Integrations
kind: integration
date: 2026-11-19
---

If you want HubSpot to tell your team who to call first, you need its lead scoring tool, and that comes with Marketing Hub or Sales Hub Professional and up.

Without a score, reps tend to open the newest record. A good lead who filled in a demo form two days ago waits, while someone who only wanted a newsletter gets the first call.

The tool can fix that, but its parts are spread across plans. Contact scores, deal scores, AI scores and the predictive likelihood to close each sit on a different hub or tier. Once you know which part does what, you can build a first score in an afternoon.

**By the end of this guide, you'll know:**

- Which HubSpot plans include lead scoring, and what each one can score
- How to build a score from fit and engagement rules, step by step
- Which mistakes push the wrong leads to the top

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks the questions your score needs and sends each lead a follow-up email.

## Key takeaways

- HubSpot's lead scoring tool needs Marketing Hub or Sales Hub Professional or Enterprise. Free and Starter don't include it.
- Contact scores need Marketing Hub, deal scores need Sales Hub, and company scores work on either.
- You can build fit, engagement or combined scores, with negative points, group limits, score decay and High, Medium and Low labels.
- Predictive lead scoring, the likelihood to close property, needs Marketing Hub or Sales Hub Enterprise. AI-built contact scores need Marketing Hub Enterprise.
- Whatever your HubSpot plan, a form tool such as [Claritia](/) can collect qualifying answers and UTM tags and send them to HubSpot, from Growth at $49 a month. Claritia doesn't score leads itself.

## How does HubSpot lead scoring work?

HubSpot lead scoring gives contacts, companies or deals points for who they are and what they do. The total is saved in a score property, which you can then use in views, segments, workflows and reports. If the idea is new to you, start with our guide to [what lead scoring is](/blog/what-is-lead-scoring).

There are three types of score:

- **Fit scores** look at property values, such as job title, company size, industry or region.
- **Engagement scores** look at actions, such as form submissions, email clicks, page visits and meetings.
- **Combined scores** use both and save three values: the total, the engagement part and the fit part.

Say you work at a 12-person company that sells payroll software to small businesses. (It's an invented company, and we'll build its score as we go.)

An HR manager at a 60-person firm is a good fit, even if she's only visited once. A student who reads every blog post is very engaged and will never buy.

Rules sit in groups. Each rule adds or takes away points, each group can have its own limit, and the whole score has a limit too. So you can cap low-value actions, like page views, and still let a booked meeting count for much more.

![HubSpot lead score editor showing an event scoring group with a group limit box, a Decay scores switch and an event rule worth points](/assets/blog/vendor/hubspot-lead-scoring-01.webp)

*A scoring group in HubSpot's editor, with its own group limit at the top right and an event rule that adds points. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/build-lead-scores).*

### Score decay and thresholds in HubSpot

Score decay makes old activity count for less. For engagement and combined scores, it cuts the points from an action by a set share every 1, 3, 6 or 12 months. A pricing page visit from last spring shouldn't weigh as much as one from this morning.

Decay doesn't work on rules filtered by frequency or time frame.

![HubSpot Decay scores switch turned on, set to reduce by a share every month, above a form submission rule](/assets/blog/vendor/hubspot-lead-scoring-02.webp)

*With decay on, you pick how much to cut and how often, and HubSpot applies it to the rules in that group. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool).*

Thresholds sort records into labels, so a rep doesn't have to guess whether 62 is good. The labels depend on the type of score:

- **Fit and engagement scores** use High, Medium and Low.
- **Combined scores** use A1 to C3. The letter is fit and the number is engagement, so C1 means a poor fit who is very engaged.

At the payroll company, that student is a C1. The HR manager on her first visit is closer to an A3.

![HubSpot distribution preview for a combined score, a grid from A1 to C3 with level of fit on one side and level of engagement on the other, above a score distribution graph](/assets/blog/vendor/hubspot-lead-scoring-03.webp)

*The distribution preview for a combined score lays out the A1 to C3 labels, with fit as the letter and engagement as the number. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/test-records-in-scoring-tools).*

## HubSpot plans that include lead scoring

You need Professional or Enterprise, and the hub decides what you can score: contacts on Marketing Hub, deals on Sales Hub, and companies on both. Plans and prices are from HubSpot's pricing pages and knowledge base, checked November 2026.

| Plan | Lead scoring | Number of scores | What it scores |
|---|---|---|---|
| Free and Starter | No | None | None |
| Marketing Hub Professional | Yes | Up to 5 | Contacts and companies |
| Marketing Hub Enterprise | Yes, with AI scores and AI recommendations | Up to 50 | Contacts and companies |
| Sales Hub Professional | Yes | Up to 5 | Companies and deals |
| Sales Hub Enterprise | Yes | Up to 10 | Companies and deals |

Each of these also has a one-time onboarding fee, so the first year costs more than the monthly price suggests:

- **Marketing Hub Professional:** From $800 a month with 3 core seats, plus a required $3,000 for onboarding.
- **Marketing Hub Enterprise:** From $3,600 a month with 5 core seats, plus $7,000 for onboarding.
- **Sales Hub Professional:** From $90 a seat a month, plus $1,500 for onboarding.
- **Sales Hub Enterprise:** $150 a seat a month, plus $3,500 for onboarding.

That's a lot to pay if scoring is the only thing you'd use, so compare the cheaper CRMs further down first.

## What is predictive lead scoring in HubSpot?

Predictive lead scoring is HubSpot's own estimate of who will buy, worked out from your data instead of rules you write. HubSpot has three kinds of AI scoring for contacts, and they're easy to mix up:

- **Likelihood to close.** HubSpot's predictive lead score. It estimates the chance, as a percentage, that a contact becomes a customer in the next 90 days, and you can't edit how it works. It needs Marketing Hub or Sales Hub Enterprise.
- **Contact priority.** Built from likelihood to close. It sorts contacts into Very High, High, Medium and Low, with a quarter of your contacts in each, plus Closed Won for customers.
- **AI scores in the lead scoring tool.** On Marketing Hub Enterprise, HubSpot can build a contact fit or engagement score for you from your own data. It needs at least 50 contacts to learn from, 25 that converted and 25 that didn't.

Because each contact priority label holds a quarter of your contacts, some people will be Very High even in a slow month. Read it as an order to call in.

Deal scores are separate. They predict the chance of winning each open deal, on Sales Hub Professional and Enterprise. HubSpot notes they shouldn't be the only thing you base a decision on.

## What you need to set up HubSpot lead scoring

The plan and permissions are quick to check. The data is the part that takes time, because a fit rule can't score a blank field. Before you open the tool, look for:

- **The right plan:** Marketing Hub Professional or Enterprise to score contacts, or Sales Hub Professional or Enterprise to score deals.
- **Edit permissions for Lead Scoring:** View permissions only let you see scores.
- **Clean properties:** Job title, company size and region need real values on most records.
- **A list of your best customers:** Ten or twenty won deals are enough to spot what good leads share.

## Step 1: Define a good lead for lead scoring

Before you open HubSpot, agree with your sales team on what a good lead looks like. Otherwise you may build a score that nobody trusts.

Write three lists together:

- **Fit:** The company size, industry, region and roles that buy from you. For payroll, that's an owner, office manager or HR lead at a firm with 20 to 200 staff.
- **Interest:** The actions that come before a sale, like a demo request, a pricing page visit or a booked meeting.
- **Bad signs:** A personal email address, a student title or a region you don't serve. These become negative rules.

***Pro tip:** Ask a rep to name one lead who looked perfect and went nowhere, and one who looked wrong and bought. Those two stories often point to a rule nobody wrote down.*

## Step 2: Create a lead score in HubSpot

With your lists ready, set up the empty score:

1. Go to Marketing, then Lead Scoring. In some accounts it sits under More.
2. Click **Create score**, or **Create score with AI** if you're on Marketing Hub Enterprise.
3. Pick the object: Contacts (Marketing Hub), Companies, or Deals (Sales Hub).
4. Pick the type: fit, engagement or combined. Deal scores are combined by default.
5. Name the score so your team knows what it's for, such as "Inbound contact score".

![HubSpot Lead Scoring page listing scores with their scored object, score type and on or off status, with Create score with AI and Create score buttons](/assets/blog/vendor/hubspot-lead-scoring-04.webp)

*The Lead Scoring page, where Create score and Create score with AI sit at the top right and each score shows its object, type and status. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/lead-score-history-and-performance).*

Professional gives you 5 scores, but it helps to build one and live with it for a while before you add the next.

## Step 3: Add fit rules to a HubSpot lead score

Fit rules turn your first list into points. You'll add one property at a time:

1. Click **+ Add property group**.
2. Add a property rule, such as **Number of employees** is between 20 and 200.
3. Choose to add or subtract points, and enter the number.
4. Add more criteria to a rule only when all of them must be true, since criteria in one rule use AND logic.
5. Add negative rules for bad fits, such as a region you don't serve.

The payroll company's fit rules might look like this (the points are made up, so set yours from your own list):

- 20 to 200 employees: add 40
- Owner, office manager or HR lead: add 30
- In a state it serves: add 15
- Student or job seeker: take away 60

The last one is big on purpose, so it can cancel out a few good signs.

You can also score on segment membership, which helps with OR logic. Build a segment for "any of these job titles", then give points for belonging to it.

![HubSpot fit rule on the Country/Region property with three regions, each scored on its own with a different number of points](/assets/blog/vendor/hubspot-lead-scoring-05.webp)

*A fit rule on a property, with each value scored on its own so every region can earn different points. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/build-lead-scores).*

## Step 4: Add engagement rules to a HubSpot lead score

Engagement rules score what people do. They have a few extra controls that stop small actions from adding up to a false alarm:

1. Click **+ Add event group** and give it a clear name, like "Sales actions".
2. Add an event rule, such as a form submission on your demo form, or a meeting booked.
3. Set points for each action. A demo form should count far more than a newsletter sign-up.
4. Use **Limit to** for actions that repeat, so ten page views don't outweigh one demo request.
5. Set a group limit, so a whole group of small actions can't push a lead to the top.
6. Turn on **Decay scores** for actions that go stale, for example 50% after 3 months.

![HubSpot event rule for Meeting booked filtered by form name, scoring two forms individually with different points](/assets/blog/vendor/hubspot-lead-scoring-06.webp)

*An event rule where each form is scored on its own, so a Contact Us form can count for more than a newsletter form. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/build-lead-scores).*

A handy way to set the points is to ask what each action tells you:

- **"I want to talk":** A demo request or a booked meeting. Give these the most.
- **"I'm comparing":** A pricing page visit or a click in a product email. Give these a fair amount.
- **"I'm curious":** A blog visit or a newsletter sign-up. Give these a little, with a limit.

One catch for teams that phone a lot: calls only count toward scores when they're made with HubSpot's own calling tool.

## Step 5: Choose which HubSpot records to score

On the Contacts, Companies or Deals tab, choose to score all records or only some. Leaving some people out keeps their scores from skewing your reports. Good segments to exclude are:

- Current customers, who visit your site to log in or get help
- Your own staff, who open every email you send
- Partners, suppliers and anyone else who will never be a lead

The payroll company would leave out customers first. They'd fill the top of the list with help visits and hide the new leads.

## Step 6: Set the score limit and thresholds in HubSpot

Pick the score limit first, then decide which part of the range counts as High. The ranges run from -100 to 100 up to -10,000 to 10,000. For a first score, the smallest one is the easiest to read.

Then set the thresholds. For example:

- 70 to 100 is High
- 40 to 69 is Medium
- Anything below 40 is Low

![HubSpot score editor with the Score limit dropdown at the top, above a scoring group with a group limit and an event rule](/assets/blog/vendor/hubspot-lead-scoring-07.webp)

*The score limit dropdown sits at the top of the Criteria tab, above every group in the score. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool).*

Your first cut-offs will be a guess, and that's fine. Try setting High by the time you have: if your reps can make ten good calls a day, High should hold about that many new leads.

## Step 7: Test and turn on a HubSpot lead score

Test the score on people you know before it touches anything live. HubSpot's test records option shows how a contact would score, rule by rule.

Try at least three:

- A recent customer, who should come out near the top
- A good open lead, who should be High or close to it
- A poor fit, who should land in Low

Preview the score spread too. If almost everyone is High, your points are too generous.

![HubSpot score in test mode with a contact picked, showing which rules matched, points from each rule and a total score with a High label](/assets/blog/vendor/hubspot-lead-scoring-08.webp)

*Testing a contact shows which rules matched, the points from each one, and the total score with its label. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/scoring/test-records-in-scoring-tools).*

When someone lands in the wrong place, look at which rules matched. It's usually one rule with too many points, or an empty property. Once you turn the score on, HubSpot scores records from their past values and actions, then keeps updating as things change.

## Step 8: Use a HubSpot lead score

A score only helps when it starts something, like a call or an alert. HubSpot itself suggests:

- A saved view or segment of every contact with a High score
- A workflow that assigns an owner to unworked contacts with a score over 50
- A workflow that alerts the deal owner when a deal score goes above 75
- A report that compares scores by the channel each contact came from

The saved view is the gentlest place to begin. The payroll company's reps could work from it for two weeks and say which leads don't belong, before a workflow starts assigning them.

***Pro tip:** Put the score property in the contact list columns, next to the last activity date. A High score with no activity for a month is a different call from a High score with a visit today.*

## Common HubSpot lead scoring mistakes

If the wrong people keep showing up at the top, one of these six is usually why.

### 1. Giving points to every action

Page views pile up and drown out the actions that matter. Someone who reads 30 blog posts can end up above someone who asked for a demo. Use limits and decay, and leave out actions that never lead to a sale.

### 2. Leaving out negative points for bad fits

With only positive rules, students and competitors climb the list, because they read a lot. Take points away for the bad signs you listed in step 1.

### 3. Scoring fit on properties that are empty

A fit rule can't score a blank field, so a great lead with no company size looks like a poor one. Ask for the details on your forms and map them to properties.

### 4. Mixing up AND and OR rules

Criteria inside one rule must all match. If you add "owner" and "HR lead" to the same rule, it looks for one person who is both. Use a segment for "any of".

### 5. Changing a live score without checking what uses it

HubSpot rescores every record when you edit a score. That can change the workflows and segments that depend on it, so a small edit could reassign a lot of leads. Check the property's Used In tab first.

### 6. Expecting AI scores on a new account

HubSpot needs 25 converted and 25 non-converted contacts before it can build an AI score. Until you have them, start with rules you write yourself and switch later.

## Tools to use with HubSpot lead scoring

HubSpot's own scoring works well once you're on Professional. Claritia helps you fill the score with data, while Zoho CRM and Freshsales can score leads for less.

### 1. Claritia

[Claritia](/) helps when your HubSpot fit rules have nothing to score. It builds the form that asks for company size or job title (from a sentence or one of 1,000 templates), sends the answers to HubSpot and follows up with the lead by email. It has no lead scoring of its own.

On Growth, the HubSpot connection is two-way, and you map each question to a contact property. Hidden fields carry UTM tags, the page and the referrer, so you can score by source too.

What you get depends on the plan:

- **Every plan:** Form calculations add up points as a lead answers, and the total can travel with the other answers.
- **Growth, $49 a month ($39 yearly):** The [HubSpot integration](/integrations/hubspot), two-way.
- **Pro, $149 a month ($119 yearly):** You get partial answers, with the question each person stopped on.
- **Scale, $399 a month ($319 yearly):** Unlimited form submissions, and two-way sync with Salesforce.

Where it falls short: your scores still live in HubSpot, so you need a HubSpot plan that has them. Its marketplace is smaller than HubSpot's, and its Zapier and Make apps aren't listed yet.

### 2. Zoho CRM

[Zoho CRM](https://www.zoho.com/crm/) is the one to look at if HubSpot Professional is out of reach. It has scoring rules from its Standard edition, at $14 a user a month billed yearly, and AI scores from its assistant Zia on Professional, at $23.

It's a full sales CRM, so you also get:

- Leads, contacts and deals tracked across pipelines
- Scores based on engagement and on a lead's details
- Leads assigned by round robin or by Zia
- Follow-up cadences

There's also a free edition for 3 users. The trade-off is that you'd be moving your CRM.

### 3. Freshsales

[Freshsales](https://www.freshworks.com/crm/sales/) is a sales CRM from Freshworks for startups and growing teams. Its Pro plan adds AI contact scoring at $39 a user a month billed yearly.

The AI is called Freddy. It points out the best leads and deals, and it can write emails. Around it you get:

- Leads captured from campaigns, then qualified, routed and tracked
- Kanban pipelines, where deals move across columns like cards on a board
- Built-in chat, email and phone
- Automated workflows

For more options, see our list of the [best lead scoring software](/blog/best-lead-scoring-software).

## FAQs about HubSpot lead scoring

### Is HubSpot lead scoring free?

No. It starts on the Professional plans of Marketing Hub and Sales Hub, so neither the free CRM nor Starter has it.

### Does HubSpot have predictive lead scoring?

Yes, on Marketing Hub or Sales Hub Enterprise. Two properties do the work: likelihood to close gives each contact a percentage for the next 90 days, and contact priority sorts people into groups from it.

### What is the difference between fit and engagement scores in HubSpot?

A fit score asks "Is this the kind of customer we sell to?" and uses details like job title or company size. An engagement score asks "Are they interested right now?" and uses actions like form submissions, email clicks and meetings. Combined scores use both.

### How many lead scores can I create in HubSpot?

Up to 5 on the Professional plans. Marketing Hub Enterprise allows up to 50, and Sales Hub Enterprise up to 10.

### Can HubSpot lead scores go negative?

Yes. A score goes below zero when more points are taken away than added. If you'd rather not see negative scores, use only rules that add points.

### Can I use lead scores in HubSpot workflows?

Yes. The score is saved as a property, so it works in workflow triggers and branches like any other field. A common use is assigning an owner when a score passes a set number.

## Get started with Claritia

The bottom line: agree on what a good lead looks like, check your HubSpot plan, then build one score and test it on people you know.

If your fit rules keep finding empty fields, start with the form. A few good questions give your score something to work with:

- How many people work at your company?
- What's your role?
- When are you hoping to start?

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form with those questions and a follow-up email, free for 30 days.

When you're ready to feed your score, the [HubSpot integration](/integrations/hubspot) starts on Growth and maps each answer to a contact property. Take it one rule at a time, and enjoy the shorter call list.
