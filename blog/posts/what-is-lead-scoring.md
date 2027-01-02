---
title: What Is Lead Scoring? Models, Examples and How It Works (2027)
description: What is lead scoring? Learn how fit and interest scores work, copy a simple point model, and see how each score decides routing and follow-up.
category: Forms
kind: logic
date: 2026-11-19
updated: 2027-01-02
---

Lead scoring ranks your leads by giving each one points for who they are and what they do. The total tells you who to call now, who to keep in touch with, and who to leave alone.

Without a score, most teams answer leads in the order they arrive. A student writing a paper can then get a reply before a director who asked for a demo.

This guide explains how lead scoring works, the six types of score, a point model you can copy, what to do at each score, and the tools that can run it. A short list of rules on one page is enough to start.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks the questions your score needs and saves every answer, free for 14 days.

## Key takeaways

- Lead scoring gives points for fit (who the lead is) and interest (what the lead does). The total decides your next step.
- A good model also takes points away for bad fits, such as students and competitors, and for interest that has gone cold.
- Predictive or AI scoring learns from leads you've won and lost, so it needs enough history to work.
- A score only helps when it triggers something: a call, a nurture email or a decision to do nothing.
- Tools to consider: [HubSpot](https://www.hubspot.com/) and [Salesforce Sales Cloud](https://www.salesforce.com/sales/) for the scoring itself, and [Claritia](/) for collecting the answers a score needs.

## What is lead scoring?

Lead scoring is a way to rank leads with points, based on how well they fit your ideal customer and how interested they seem. It puts a number on three judgments that salespeople already make:

- Is this the kind of company we can help?
- Can this person say yes?
- Do they want something now, or are they only reading?

With a number on each lead, software can sort hundreds of them by the same standard you'd apply to ten.

Our example is a company that makes shift scheduling software for warehouses. It has two sales reps and more new leads each week than they can call. The company, its leads and their scores are illustrative. Here is one morning's list, sorted by score:

:::board
title: This morning's leads, highest score first
columns: Lead | Last active | Score | Next step
Jane, operations director | 9:40 | 75 | +Call today
Nadia, head of operations | 9:15 | 45 | ~Useful emails
Tom, personal email | 8:50 | 5 | #Newsletter
Eli, student | 8:30 | −5 | #No action
pop: users | Jane came in last | Her score puts her first
:::

## How does lead scoring work?

The process has six steps, whether you score in a spreadsheet or in a CRM, the tool where you keep customer records:

1. **Describe your best customers.** Look at the deals you've won. What size were the companies, who bought, and what did they do first?
2. **Turn those traits into rules.** Each rule is one fact you can check, such as "company has 20 to 200 employees" or "visited the pricing page".
3. **Give each rule points.** Strong signals get more. Signs of a bad fit take points away.
4. **Add up the points.** The score updates each time a lead's details change or the lead does something.
5. **Set thresholds.** These are the scores that make a lead hot, warm or cold, with one action for each level.
6. **Check the scores against results.** After a month or two, see which scores became meetings and deals, then adjust the points.

Don't rush step 1, because every later step depends on it. The scheduling company starts with four deals it has won:

:::board
title: What four won deals have in common
columns: Customer | People | Who bought | First step
Food importer | 60 | +Operations manager | Asked for a demo
Furniture retailer | 140 | +Operations manager | Asked for a demo
Parts supplier | 85 | +Operations director | Asked for a quote
Book distributor | 190 | #HR manager | Came to a webinar
pop: search | Three of four | Operations people bought
:::

The deals point to three rules: points for operations titles, points for companies of 20 to 200 people, and the most points for a demo or quote request. A guess might have given those points to "CEO" because it sounds important, and pushed the best leads down the list.

***Pro tip:** Look at a few deals you lost as well. They often show you the negative rules, such as a company size that always turns out to be too small.*

## Types of lead scoring

There are six types, and most models mix a few of them.

### 1. Fit score

A fit score looks at who the lead is. A high one means the lead comes from the kind of company you sell to. It uses facts that rarely change:

- Company size
- Industry
- Country
- Job title
- Budget

These facts come from form answers, your CRM or an enrichment service, which looks up company details for you.

### 2. Interest score

An interest score looks at what the lead does. It's also called an engagement or behavior score. A high one means the lead is paying attention to you now. Common signals are:

- Asking for a demo
- Visiting your pricing page
- Opening your emails
- Attending your webinar

These signals aren't equal. Someone who asks for a demo has told you what they want, while someone who opened an email may only have liked the subject line. Give the demo request far more points.

### 3. Combined score

A combined score uses fit and interest together. You can add them into one number or keep them as a pair.

Keep both numbers visible even if you also show a total, because the same total can hide two very different leads. Nadia and Ray both score 45 at the scheduling company:

:::board
title: Two leads with the same total
columns: Lead | Fit | Interest | Total | What to do
Nadia | 45 | 0 | 45 | ~Send useful emails
Ray | 10 | 35 | 45 | ~Ask two questions first
pop: search | Same score, different reasons | Nadia fits, Ray is interested
:::

Nadia runs operations at a company that fits perfectly, but so far has only joined the newsletter. Ray asked for a demo and opens every email, but his company size and job title are unknown, so a rep needs to check the fit before booking a call.

### 4. Negative scoring

Negative scoring takes points away. It stops a student who reads every blog post from outscoring someone who's ready to buy. Subtract points for:

- A personal email address on a B2B form
- A job title such as student or job seeker
- A competitor's domain
- A country you don't sell to
- An unsubscribe

Match the penalty to the strength of the sign. Some real buyers type a personal address into a work form, so that rule deserves only a small penalty.

### 5. Score decay

Score decay lowers interest points as time passes. Someone who checked your prices last week is a warmer call than someone who did it a year ago.

A simple version cuts interest points in half for every 30 days without activity. Fit points stay the same, because a company's size rarely changes from month to month. This is what happens to a lead who visits the pricing page, comes to a webinar and then goes silent:

:::board
title: One lead over 60 silent days
columns: Day | Fit | Interest | Total
First day | 45 | 20 | +65, hot
After 30 days | 45 | 10 | ~55, warm
After 60 days | 45 | 5 | ~50, warm
pop: down | Hot for one month only | A new visit adds points again
:::

### 6. Predictive lead scoring

Predictive scoring, also called AI lead scoring, replaces hand-written rules with a model. It compares leads that became customers with leads that didn't, finds what the winners had in common, and scores new leads by how closely they match.

It needs history to learn from. In HubSpot, for example, an AI score needs at least 50 contacts to train on:

- 25 that converted
- 25 that didn't

If you have only a few deals so far, start with simple rules.

## Example of a lead scoring model

This is the scheduling company's model, and it's a fair starting point for a small B2B team. Copy it, then change the rules to match your own won deals:

| Rule | Type | Points |
|---|---|---|
| Company has 20 to 200 employees | Fit | +20 |
| Job title is operations manager, head of, director, VP or founder | Fit | +15 |
| Based in a country you sell to | Fit | +10 |
| Uses a tool you connect with | Fit | +5 |
| Asked for a demo or a quote | Interest | +30 |
| Visited the pricing page | Interest | +10 |
| Came to a webinar | Interest | +10 |
| Opened 3 or more emails in 30 days | Interest | +5 |
| Personal email address on a B2B form | Negative | -10 |
| Unsubscribed from emails | Negative | -20 |
| Student or job seeker | Negative | -30 |
| Works at a competitor | Negative | -50 |

Among the interest rules, a demo request counts three times as much as the next strongest signal:

:::chart
title: What each sign of interest is worth in this sample
unit: &nbsp;points
pick: Asked for a demo or a quote
Asked for a demo or a quote: 30
Visited the pricing page: 10
Came to a webinar: 10
Opened 3 or more emails in 30 days: 5
:::

The totals then fall into three levels, each with its own action:

- **60 or more, hot:** the lead goes to a rep and gets offered a meeting right away.
- **30 to 59, warm:** the lead gets nurture emails, and the score moves as they act.
- **Under 30, cold:** the lead stays on the newsletter and takes up no rep time.

The hot threshold sits at 60 for a reason. Fit alone adds up to 50 points at most, and interest alone to 55, so a lead needs some of both before a rep calls.

Jane is an operations director at an 80-person company in a country the business sells to, and she has asked for a demo. Her points put her well above the line:

:::score
title: Jane, operations director
80 people at the company | +20
Director in the job title | +15
In a country you sell to | +10
Asked for a demo | +30
verdict: Hot. Call today
:::

Tom signed up with a personal email, visited the pricing page and opened three emails. He scores -10 + 10 + 5 = 5, so he stays on the newsletter for now. If he asks for a demo next week, those 30 points lift him to 35 and into the warm group.

## How to use a lead score for routing and follow-up

Tie each threshold to one clear action. A score in a CRM field does nothing until a person or a workflow acts on it. The usual actions are:

- **Hot leads go to a rep fast.** The lead gets an owner, and the rep gets an alert.
- **The score picks the team.** Senior reps take the high fit scores, while smaller leads go to a shared round robin, where reps take turns.
- **Warm leads get nurture.** They receive useful emails until their score crosses the line.
- **Crossing a threshold starts a workflow.** When a score passes 60, the CRM can assign an owner, so a lead that warms up slowly isn't missed.

Speed matters most for hot leads. If Jane waits a day for a reply, she may already be talking to another company:

:::steps
title: Jane's request, from form to phone call
form | Jane asks for a demo | 9:40, with role and size
plus | Her points reach 75 | Hot starts at 60
bell | A rep gets an alert | With the reasons
chat | They talk the same day | While it's fresh
:::

Warm leads need a different message. Nadia fits well and hasn't asked for anything, so a sales call would be too early. The company sends something she can use at work instead:

:::email
from: Your warehouse scheduling company
subject: A checklist for next week's shifts
Hi Nadia, thanks for joining our newsletter. Many operations teams plan the week's shifts on a Friday, so this may save you some time.
It's a one-page checklist for planning a week of warehouse shifts. It works with any tool, including a whiteboard.
button: Get the checklist
pop: chart | One visit moves the score | Pricing page, +10
:::

If the checklist brings Nadia to the pricing page, her score rises to 55. A demo request would make her hot.

## Lead scoring best practices

A model only works when the reps believe it. These five habits keep it accurate and easy to trust.

### 1. Start with five to ten rules

You can explain a short model to a rep in two minutes, and a rep who understands it is more likely to use it. It's also easier to fix. When a bad lead reaches the top of the list, you can see which rule put it there.

The model above has twelve rules. If that feels like a lot, begin with company size, job title, demo requests and the negative rules.

### 2. Ask on the form for what the score needs

Rules can only use facts you have. If company size matters, ask for it on the form, and give people set choices:

- **Easy to score:** "1 to 19", "20 to 200" or "More than 200"
- **Hard to score:** an empty box where people type "about fifty", "50ish" or "small"

Set choices are also quicker for the visitor. This is the form Jane filled in, and each of her four answers feeds a rule:

:::form
title: See your shifts in one place
text: Four quick questions, and we'll reply today.
Work email | jane@example.com
Your role | *Operations director* / Operations manager / HR / Student
People at your company | 1 to 19 / *20 to 200* / More than 200
What brings you here? | *I'd like a demo* / Just looking
button: Ask for a demo
:::

### 3. Keep fit and interest as two numbers

Two numbers tell a rep how to open the call. High fit with low interest needs a gentle introduction. High interest with an unclear fit needs a couple of questions first.

### 4. Agree on the thresholds with sales

Reps trust the leads they get when they helped decide what "hot" means. Go through ten recent leads together and ask which ones they would have wanted to call. Every disagreement points to a rule that needs work:

:::board
title: Lead review with the two sales reps
columns: Lead | Score | Would you call? | Change to make
Jane, director | 75, hot | +Yes | None
Paul, VP | 60, hot | -No | Fewer points for webinars
Marta, shift planner | 45, warm | +Yes | Add her job title
Tom, personal email | 5, cold | -No | None
pop: pen | Two rules to change | Paul and Marta show where
:::

Paul reached 60 without asking for anything, because a webinar and a few opened emails topped up a high fit score. Marta scored too low because no rule covered shift planners, and the reps know they often choose the software.

### 5. Review the points every quarter

Your customers change, and so does what they do before they buy. Every three months, compare the scores with:

- Meetings you held
- Deals you won
- Good customers who scored low

The last group is the most useful, because it shows you which rule is missing.

***Pro tip:** Write down why each rule exists, next to its points. A year from now, the note tells you whether a webinar should still be worth 10.*

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to ask company size, role and timing in a short form that matches your website.

## Common lead scoring mistakes

A score can look right and still send reps to the wrong people. These four mistakes are the usual causes.

### 1. Scoring everything a lead does

Points for every page view make a score noisy. Ten blog posts don't make someone ten times more likely to buy. Save points for actions that show real intent, such as asking for a quote.

### 2. Leaving out negative rules

Without them, students and competitors climb the list, because they read a lot and an interest score rewards that. Eli, the student from this morning's list, would be on 25 points and close to the warm group. One negative rule corrects it:

:::score
title: Eli, a student with a paper to write
Visited the pricing page | +10
Came to a webinar | +10
Opened 3 or more emails | +5
Student | -30
verdict: Stays off the call list
:::

### 3. Letting old interest count forever

If nothing brings the score down, someone who was active a year ago stays hot. The rep calls, and the person has long since bought something else. Add decay from the first month.

### 4. Having a score with no action attached

If nothing happens when a lead turns hot, the scoring work is wasted. Decide on the action first, then pick the number that should trigger it.

## Tools for lead scoring

Many CRMs include lead scoring, often on their higher plans, so check the one you already pay for first. Our list of the [best lead scoring software](/blog/best-lead-scoring-software) has more tools and prices.

### 1. Claritia

[Claritia](/) doesn't score leads. It's an AI marketing platform for forms, email, social posts and campaigns, and it doesn't replace the tools below. It does the work on both sides of a score: it collects the answers the rules need, and it sends the emails for each group of leads.

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

**Before the score:**

- **Questions with set choices:** you describe what you need to know, and Tia, the AI agent, writes questions about company size, role and timing with options a rule can read.
- **Form logic:** a question can depend on an earlier answer. "I'd like a demo" can open a question about timing, while "Just looking" ends the form early.
- **Hidden fields:** these save the page, the referrer and UTM tags, the small labels in a link that name a campaign.
- **Calculations:** a form can add up points as someone answers and save the total as one more field. The total never changes after that.

**Sending answers on:** each question can fill a field in your CRM. HubSpot, Pipedrive, Zoho CRM, Freshsales and others are on every paid plan, and only receive answers. Salesforce is on Scale and syncs both ways. The connections live on one screen, where you switch on each tool that should receive new leads:

![Claritia's Integrations screen with HubSpot, Slack and Google Sheets switched on](/assets/blog/ui/ui-forms-integrations.webp)

**Sorting people without a score:** a small team can get some of the benefit from two other features.

- **Engagement levels:** each contact is rated from **Not active** to **Very active** automatically. It's close to an interest score, except that you can't set the points and it can't see page visits.
- **Segments:** a segment groups people by answers, tags, source, engagement level or recent campaign activity. "Operations directors at companies over 200 people who are very active" is a fair list of who to call first. People join as soon as they match.

![A Claritia segment built from one sentence, with two rules, three sample people and a count of 312](/assets/blog/ui/ui-email-segment.webp)

**After the score:** workflows send a different series to each group. A branch checks up to 10 conditions, and a step can post hot requests in Slack. The branch reads form answers and clicks, so it can't react to a score that changes in your CRM.

**Who benefits most:** marketers whose CRM already scores leads but whose forms collect too little, and founders with a short list who aren't ready to pay for scoring.

**Price:** forms, calculations, segments and workflows are on the Free plan, with 100 submissions and 500 emails a month. Growth, with the CRM connections, costs $59 a month or $47 billed yearly.

- **Strong fit:** teams that need better answers and a prompt reply next to a CRM that scores.
- **Look elsewhere if:** you want points that change with emails and page visits. HubSpot does that from Professional, and Salesforce Sales Cloud can predict the score for you.

### 2. HubSpot

[HubSpot](https://www.hubspot.com/) is a customer platform built around one CRM that marketing, sales and customer service share. It suits teams that want the score, the contacts and the emails in one place.

[![HubSpot home page](/assets/blog/tools/hubspot.webp)](https://www.hubspot.com/)

Its products, called hubs, cover marketing, sales, service, content, data management, and quotes and billing. The lead scoring tool builds fit, engagement and combined scores, with group limits, negative points and score decay. What it needs:

- **Rule-based scores:** Marketing Hub or Sales Hub, on Professional or Enterprise.
- **AI-built contact scores:** Marketing Hub Enterprise.

Marketing Hub Professional costs $890 a month, or $800 billed yearly, plus $3,000 for onboarding. We read those prices on December 22, 2026, and HubSpot's help pages on scoring on December 26.

- **Strong fit:** teams already on HubSpot Professional.
- **Look elsewhere if:** scoring is the only reason you'd upgrade. Try a ten-rule model in a spreadsheet first.

Our [HubSpot lead scoring guide](/blog/hubspot-lead-scoring) covers the setup.

### 3. Salesforce Sales Cloud

[Salesforce Sales Cloud](https://www.salesforce.com/sales/) is a CRM for sales teams, made by Salesforce. It saves calls, emails and meetings on each account, gives managers pipelines and forecasts, and has AI agents that research prospects and prepare deals.

Its lead scoring is predictive. It uses your own data to rank the leads most likely to convert, and it shows the factors behind each score. Salesforce's pricing page lists it on the Advanced and Max editions, and as a paid extra on Core. We read that page in November 2026.

- **Strong fit:** teams that already track every deal in Salesforce and have enough past leads for a prediction to mean something.
- **Look elsewhere if:** you're new to scoring or have a short sales history. Start with rules you can explain.

## FAQs about lead scoring

### What is a lead scoring model?

It's the set of rules and points you use to score leads, plus the thresholds that say what each total means. A simple one has five to ten fit and interest rules, a few negative rules and three levels: hot, warm and cold.

### What is a good lead score?

There's no universal number. A good score is one that turns into meetings and deals more often than your lower scores do. After a month, check which scores became customers.

### What is the difference between fit and interest scores?

A fit score describes the person and their company, such as job title or size. An interest score describes what they do, such as asking for a demo. A lead can be high on one and low on the other, so use both.

### How is lead scoring different from lead qualification?

Lead qualification is the wider job of deciding whether a lead is worth your sales time. Lead scoring is one way to decide, by adding up points. Another is a framework such as BANT, which checks budget, authority, need and timing. You can use both together.

### Do small teams need lead scoring?

Often they don't. If you can read every lead each day, a few clear questions on your form may be enough. Scoring earns its place when leads arrive faster than you can read them.

## Get started with Claritia

A short list of rules, checked against real deals, works better than a clever model nobody on the team can explain. A first version needs only:

- Up to ten fit and interest rules
- A few negative rules
- Three levels, each with one action

Run it for a month, then compare the scores with the meetings and deals you got. The rules can only use the answers you collect, so start with the form.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks your qualifying questions and adds up points as people answer.

If you already use HubSpot, set up the score there. From Growth, your Claritia form can send it every answer.
