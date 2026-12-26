---
title: What Is Lead Scoring? Models, Examples and How It Works (2026)
description: What is lead scoring? Learn how fit and interest scores work, copy a simple point model, and see how each score decides routing and follow-up.
category: Forms
kind: logic
date: 2026-11-19
---

If you have more leads than time, you need a fair way to decide who gets your first call. Lead scoring gives you one.

You give each lead points for who they are and what they do. The total tells you who to call now, who to keep in touch with, and who you can leave alone.

Without it, you'll probably answer people in the order they arrive. Say twenty come in this week. One is a director at a company that fits you well and asked for a demo, and another is a student writing a paper. If the student got there first, your director waits.

You don't need much to begin. A short list of rules on one page is enough.

**By the end of this guide, you'll know:**

- How lead scoring works, and what the different kinds of score tell you
- How you can build a simple point model, with one you can copy
- What should happen when one of your leads turns hot, warm or cold

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks the questions your score needs and saves every answer, free for 30 days.

## Key takeaways

- With lead scoring, you give each lead points for fit (who they are) and interest (what they do), then use the total to pick your next step.
- A good model also takes points away: for bad fits like students or competitors, and for interest that has gone cold, called score decay.
- Predictive or AI scoring learns from the leads you've won and lost, but it needs enough of your history to work.
- Your score only helps when it triggers something: a rep, a meeting, a nurture email or a decision to do nothing.
- Tools you could look at: [Claritia](/) for collecting the answers your score needs, [HubSpot](https://www.hubspot.com/) and [Salesforce Sales Cloud](https://www.salesforce.com/sales/).

## What is lead scoring?

Lead scoring is a way to rank your leads by giving each one points for how well they fit your ideal customer and how interested they seem.

You probably do a version of it in your head already. A new lead comes in, you glance at it, and you ask yourself:

- Is this the kind of company you can help?
- Is this person able to say yes?
- Do they want something from you now, or are they only reading?

Scoring turns those quick judgments into a number, so software can sort hundreds of leads for you with the care you'd give to ten.

:::figure score
title: Your gut feeling, with a number on it
Every lead starts at zero. Each thing you learn about them nudges the dial up or down.
:::

Scoring is one part of lead qualification, which is the wider job of deciding whether a lead is worth your sales time.

To see it in action, let's give you a company. You make shift scheduling software for warehouses, you have two reps, and more people fill in your form each week than those two can call. (We've made it up, along with its leads.)

## How does lead scoring work?

You'll follow the same six steps whether you score in a spreadsheet or in a CRM, the tool where you keep your customer records:

1. **You describe your best customers.** The deals you've won will tell you a lot. What size were those companies, who bought, and what did they do first?
2. **You turn those traits into rules.** Each rule is one fact you can check, such as "company has 20 to 200 employees" or "visited the pricing page".
3. **You give each rule points.** Strong signals get more. Signs of a bad fit take points away.
4. **The points add up.** Each time a lead's details change or they do something, the score updates.
5. **You set thresholds.** These are the scores that make a lead hot, warm or cold for you, with something that happens at each level.
6. **You check it against results.** After a month or two, you'll see which scores became meetings and deals, and you can adjust the points.

It's tempting to rush step 1, because it feels like homework. But it decides how good the rest will be.

Say operations managers brought in most of your warehouse deals. Then that job title deserves points. If you guess "CEO" because it sounds important, your best leads end up lower on the list.

:::compare
left: Points from a guess
right: Points from your won deals
"CEO", because it sounds important | Operations manager, because they're the ones who bought
"Big companies", because they have money | 20 to 200 people, because that's who stayed
Twenty rules on day one | Five to ten you can explain to a rep
:::

***Pro tip:** It's worth looking at a few deals you lost as well. They often show you the negative rules, such as a company size that always turns out to be too small for you.*

## Types of lead scoring

You'll hear about six kinds of scoring, and you'll most likely end up mixing a few of them in one model.

### 1. Fit score

A fit score looks at who your lead is. When it's high, you're looking at the kind of company you sell to.

You build it from facts that rarely change:

- Company size
- Industry
- Country
- Job title
- Budget

You can get these from your form answers, from your CRM or from an enrichment service, which looks up company details for you.

### 2. Interest score

An interest score looks at what your lead does. You'll also see it called an engagement or behavior score. When it's high, they're paying attention to you right now.

You'd usually add points when someone:

- Asks you for a demo
- Visits your pricing page
- Opens your emails
- Comes to your webinar

These aren't equal. If someone asks for a demo, they've told you what they want. If they opened an email, they may only have liked your subject line. That's why a demo request should earn far more points.

### 3. Combined score

A combined score uses fit and interest together, and that's what most teams do. You can add the two into one number or keep them as a pair.

You'll learn more if you keep them apart, because the same total can hide two very different people:

- **Perfect fit, no interest yet:** They need nurture from you, which means useful emails until they're ready.
- **Poor fit, lots of interest:** They might be a student.

:::figure nurture
Two people can land on the same total and still need different things from you. One gets a few useful emails, and the other doesn't need chasing.
:::

### 4. Negative scoring

Negative scoring takes points away. It stops a curious student who reads all your blog posts from outscoring someone who's ready to buy from you.

You might subtract points for:

- A personal email address on a B2B form
- A job title like student or job seeker
- A competitor's domain
- A country you don't sell to
- An unsubscribe

It helps if the penalty matches the sign. You've probably typed a personal address into a work form yourself, and so do some real buyers, so that one deserves only a small penalty.

### 5. Score decay

Score decay lowers interest points as time passes. Someone who checked your prices last week is a warmer call than someone who did it a year ago.

A simple version cuts interest points by half after 30 days. A visit worth 10 points today would count for 5 next month, unless your lead comes back.

You can usually leave fit points alone, since a company's size rarely changes month to month.

### 6. Predictive lead scoring

With predictive scoring, sometimes called AI lead scoring, you skip the hand-written rules. A model compares leads that became your customers with leads that didn't, finds what the winners had in common, and scores your new leads by how much they look like them.

The catch is that it needs history to learn from. In HubSpot, for example, an AI score needs at least 50 of your contacts to train on:

- 25 that converted
- 25 that didn't

If you're new and only have a few deals so far, you're better off with simple rules.

## Example of a lead scoring model

Here's a starting model for a small B2B team, like your warehouse software company. You're welcome to copy it and change the rules to match the customers you really have.

| Rule | Type | Points |
|---|---|---|
| Company has 20 to 200 employees | Fit | +20 |
| Job title is founder, head of, director or VP | Fit | +15 |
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

If you look only at the interest rules, a demo request is much louder than everything else:

:::chart
title: What each sign of interest is worth in this model
unit: &nbsp;points
pick: Asked for a demo or a quote
Asked for a demo or a quote: 30
Visited the pricing page: 10
Came to a webinar: 10
Opened 3 or more emails in 30 days: 5
note: The points come from the sample model above. Yours will differ.
:::

Then you'll need three thresholds:

- **60 or more, hot:** Your lead goes to a rep and gets offered a meeting right away.
- **30 to 59, warm:** They get nurture emails from you, and their score moves as they act.
- **Under 30, cold:** They stay on your newsletter and take up no rep time.

Two of your made-up leads show how it plays out.

Jane is an operations director at an 80-person firm in a country you sell to, and she asks you for a demo. She scores 20 + 15 + 10 + 30 = 75, so she's hot and goes straight to a rep.

:::score
title: Jane, operations director
80 people at the company | +20
Director in the job title | +15
In a country you sell to | +10
Asked for a demo | +30
verdict: Hot. Call today
note: Jane's sample score, using the model above.
:::

Tom signs up with a personal email, visits your pricing page and opens a few emails. He scores -10 + 10 + 5 = 5, so he stays on your newsletter until he does more.

You haven't thrown Tom away, though. If he asks you for a demo next week, those 30 points lift him to 35 and into your warm group.

## How to use a lead score for routing and follow-up

You'll want to tie each threshold to one clear action. A score sitting in a CRM field does nothing for you until someone, or some workflow, acts on it.

Here's what that usually looks like:

- **Your hot leads go to a rep fast.** The lead gets an owner, your rep gets an alert, and in the best setups the lead books a meeting on the spot.
- **The score picks the team.** Your senior reps can take the high fit scores, while smaller leads go to a shared round robin, where reps take turns.
- **Your warm leads get nurture.** You send them useful emails until their interest score crosses the line.
- **Crossing a threshold is an event.** When a score passes 60, a workflow in your CRM can assign an owner, so you don't miss a lead that warms up slowly.

Speed matters most at the top. If Jane waits a day for your reply, she may already be talking to someone else.

:::steps
title: Jane's morning, from form to phone call
form | Jane asks for a demo | With her role and company size
plus | Her points add up to 75 | You set hot at 60
bell | Your rep gets an alert | The reasons are right there with the score
chat | You talk the same day | While she's still thinking about it
:::

It makes your mornings calmer too. Your two reps open one list and call everyone at 60 or above.

And Tom? If he'd reached your warm group, he'd get something gentler from you, a bit like this:

:::email
from: Your warehouse scheduling company
subject: Next week's shifts, planned before Friday lunch
Hi Tom, you were reading about shift planning, so here's something you might like.
It's a one-page checklist for planning a week of warehouse shifts. You can use it with any tool, even a whiteboard.
button: Get the checklist
note: A sample nurture email. You help first, and every email Tom opens counts toward the score.
:::

It doesn't push for a call, because someone who's only half interested in you usually needs a reason to come back first.

## Lead scoring best practices

Your model only works when your reps believe it. (If you've ever watched a team ignore a dashboard, you know the feeling.) These five habits help.

### 1. Start with five to ten rules

You can explain a short model to a rep in two minutes, and a rep who understands it is more likely to use it.

It's easier to fix as well. If a bad lead reaches the top of your ten-rule model, you can see why in a moment.

### 2. Ask on the form for what the score needs

Your rules can only use facts you have. So if company size matters to you, it belongs on your form.

For anything you'll score, you'll be glad you gave people set choices:

- **Easy to score:** "1 to 19", "20 to 200" or "More than 200"
- **Hard to score:** An empty box where people type "about fifty", "50ish" or "small"

:::form
title: See your shifts in one place
text: Four quick questions, then you'll hear from us today.
Work email | jane@example.com
Your role | *Operations* / Site manager / HR / Student
People at your company | 1 to 19 / *20 to 200* / More than 200
What brings you here? | *I'd like a demo* / Just looking
button: Ask for a demo
note: A sample demo form. Every tap here matches a rule in your model.
:::

It's kinder to your visitor too, because tapping is quicker than typing.

### 3. Keep fit and interest as two numbers

Two numbers tell you how to open the call. High fit with low interest needs a gentle introduction from you, while high interest with an unclear fit needs a couple of questions first.

### 4. Agree on the thresholds with sales

Your reps will trust the leads they get when they've helped decide what "hot" means. Try going through ten recent leads together, and ask which ones they'd have wanted to call.

:::photo interview-notes
note: users | Would you have called this one? | Lead 4 of 10
Half an hour with ten real leads can settle an argument your spreadsheet can't.
:::

### 5. Review the points every quarter

Your customers change, and so does what they do before they buy from you. Every three months, you can compare your scores with:

- Meetings you held
- Deals you won
- Good customers who scored low

You'll get the most from that last group, because it shows you which rule is missing.

***Pro tip:** It helps to write down why each rule exists, right next to its points. In a year, you won't remember why a webinar was worth 10, and your note tells you whether it still should be.*

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to ask company size, role and timing in a form people like filling in.

## Common lead scoring mistakes

Your score can look right and still send your reps to the wrong people. These four slips are easy to make.

### 1. Scoring everything a lead does

Points for every page view make your score noisy. Ten blog posts don't make someone ten times more likely to buy from you, so it's better to save points for actions that show real intent, such as asking you for a quote.

### 2. Leaving out negative rules

Without them, students and competitors climb your list and take up your reps' time. They can read a lot, and an interest score rewards that.

Here's that student from the start of this guide:

:::score
title: The student with a paper to write
Visited the pricing page | +10
Came to a webinar | +10
Opened 3 or more emails | +5
Student | -30
verdict: Stays off your call list
note: A sample score. Without the last rule, this would be 25 and climbing.
:::

One negative rule did all the work there.

### 3. Letting old interest count forever

If nothing brings the score down, someone who was active a year ago stays "hot" on your list. Your rep calls, and the person has long since bought something else.

### 4. Having a score with no action attached

If nothing happens when your lead turns hot, your scoring work was wasted. You'll have an easier time if you decide on the action first, then pick the number that should trigger it.

## Tools for lead scoring

You may already own a tool that does this, because lead scoring is built into many CRMs, often on their higher plans. You'll find prices and more tools in our list of the [best lead scoring software](/blog/best-lead-scoring-software).

### 1. Claritia

This one's ours, so we'll be upfront: [Claritia](/) has no built-in lead scoring, and it doesn't replace the tools below. It suits you if you need better answers going into your score, because it collects them and passes them to the CRM where your scoring happens.

Here's what it can add before the score:

- **Questions with set choices:** You can ask about company size, role and budget in a form.
- **Hidden fields:** These catch UTM tags (the small labels in a link that name a campaign), the page and the referrer, so you know where each lead came from.
- **Calculations, on every plan:** Your form can add up points as someone answers, and you can save the total as one more field.
- **CRM connections, from Growth:** You can send leads to HubSpot (two-way) and other CRMs. Salesforce (two-way) is on Scale.

:::window tools
Once you've connected your CRM on a paid plan, each answer turns up where your score is worked out. This is Claritia with sample data.
:::

Where it falls short: the calculations only see what someone enters in your form. If you want points that change with emails and page visits, you'll need a CRM that scores.

### 2. HubSpot

If you'd like the score, the contacts and the emails in one place, [HubSpot](https://www.hubspot.com/) is a natural fit for you. It's built around a shared CRM that your marketing, sales and customer service people all use, with separate products, called hubs, for:

- Marketing, sales and service
- Content and data management
- Quotes and billing

[![HubSpot home page](/assets/blog/tools/hubspot.webp)](https://www.hubspot.com/)

Between them, the hubs give you forms and chat, email campaigns, deals, a help desk, web pages and AI agents.

With its lead scoring tool, you can build fit, engagement and combined scores, with group limits, negative points and score decay. You'll need Marketing Hub or Sales Hub Professional or Enterprise for it, and AI-built contact scores need Marketing Hub Enterprise.

Our guide to [HubSpot lead scoring](/blog/hubspot-lead-scoring) walks you through the setup.

### 3. Salesforce Sales Cloud

[Salesforce Sales Cloud](https://www.salesforce.com/sales/) suits you if your sales team already tracks every account and deal there, and you have enough past leads for a prediction to mean something.

You get a lot from the CRM itself:

- **Records:** Your calls, emails and meetings are saved on each account.
- **Planning:** Your managers get pipelines and forecasts.
- **AI agents:** They research prospects, prepare deals and watch accounts for you.

Its lead scoring is predictive. It works from your own data to rank the leads most likely to convert, and it shows you the factors behind each score.

Salesforce's pricing page lists it on the Advanced and Max editions, and as a paid extra on Core. Prices checked November 2026.

## FAQs about lead scoring

### What is a lead scoring model?

It's the set of rules and points you use to score your leads, plus the thresholds that say what each total means. A simple one gives you five to ten fit and interest rules, a few negative rules and three levels: hot, warm and cold.

### What is a good lead score?

There's no universal number. For you, a good score is one that turns into meetings and deals more often than your lower scores do. After a month, you can check which scores became customers.

### What is the difference between fit and interest scores?

A fit score is about the person and their company, such as job title or size. An interest score is about what they do, such as asking you for a demo. Your lead can be high on one and low on the other, which is why most teams use both.

### How is lead scoring different from lead qualification?

Lead qualification is where you decide whether a lead is worth your sales time. Lead scoring is one way to decide, by adding up points. Another is a framework like BANT, which checks budget, authority, need and timing, and you can use both together.

### Do small teams need lead scoring?

Often you don't. If you can read every lead each day, a few clear questions on your form may be enough. Scoring earns its place when your leads pile up faster than you can read them.

## Get started with Claritia

If you remember one thing, we hope it's this: a short list of rules, checked against your real deals, beats a clever model that nobody on your team can explain.

Your first version could look like this:

- Five fit rules
- Five interest rules
- A few negative rules
- Three thresholds, each with one action

After a month, you can check the results. And since your rules can only use the answers you collect, your form is a sensible place to begin.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks your qualifying questions and adds up points as people answer.

Already using HubSpot? Our [HubSpot lead scoring guide](/blog/hubspot-lead-scoring) shows you where each setting lives. Either way, we hope your next first call is a good one.
