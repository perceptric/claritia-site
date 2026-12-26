---
title: What Is Lead Scoring? Models, Examples and How It Works (2026)
description: What is lead scoring? Learn how fit and interest scores work, copy a simple point model, and see how each score decides routing and follow-up.
category: Forms
kind: logic
date: 2026-11-19
---

If your team has more leads than time, you need a fair way to decide who gets a call first. Lead scoring gives you one.

Each lead gets points for who they are and what they do. The total tells your team who to call now, who to keep in touch with, and who to leave alone.

Without it, leads get answered in the order they arrive. Say twenty come in this week. One is a director at a company that fits you well and asked for a demo, and another is a student writing a paper. If the student got there first, the director waits.

A short list of rules on one page is enough to start.

**By the end of this guide, you'll know:**

- How lead scoring works, and what the different kinds of score mean
- How to build a simple point model, with one you can copy
- What should happen when a lead turns hot, warm or cold

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks the questions your score needs and saves every answer, free for 30 days.

## Key takeaways

- Lead scoring gives each lead points for fit (who they are) and interest (what they do), then uses the total to pick the next step.
- A good model also takes points away: for bad fits like students or competitors, and for interest that has gone cold, called score decay.
- Predictive or AI scoring learns from your past won and lost leads, but it needs enough history to work.
- A score only helps when it triggers something: a rep, a meeting, a nurture email or a decision to do nothing.
- Tools to look at: [Claritia](/) for collecting the answers scoring needs, [HubSpot](https://www.hubspot.com/) and [Salesforce Sales Cloud](https://www.salesforce.com/sales/).

## What is lead scoring?

Lead scoring is a way to rank leads by giving each one points for how well they fit your ideal customer and how interested they seem.

It's a bit like how a good rep already thinks. When a new lead comes in, they glance at it and ask themselves:

- Is this the kind of company we can help?
- Is this person able to say yes?
- Do they want something now, or are they only reading?

Scoring turns those quick judgments into a number, so software can sort hundreds of leads the way a careful rep would sort ten.

It's one part of lead qualification, which is the wider job of deciding whether a lead is worth sales time.

To see it in action, imagine a small software company that makes shift scheduling for warehouses. We've made it up, along with its leads. It has two reps, and more people fill in its form each week than those two can call.

## How does lead scoring work?

Most scoring follows the same six steps, whether you do it in a spreadsheet or in a CRM:

1. **Describe your best customers.** Look at the deals you won. What size were those companies, who bought, and what did they do first?
2. **Turn those traits into rules.** Each rule is one fact you can check, such as "company has 20 to 200 employees" or "visited the pricing page".
3. **Give each rule points.** Strong signals get more points. Signs of a bad fit take points away.
4. **Add up the score.** Each time a lead's details change or they do something, the score updates.
5. **Set thresholds.** Decide what score makes a lead hot, warm or cold, and what happens at each level.
6. **Check it against results.** After a month or two, see which scores became meetings and deals, and adjust the points.

Step 1 decides how good the rest will be. If operations managers brought in most of the warehouse software company's deals, that job title deserves points. If the team guesses "CEO" because it sounds important, the best leads end up lower on the list.

***Pro tip:** Look at a few deals you lost as well. They often show you the negative rules, such as a company size that always turns out to be too small.*

## Types of lead scoring

There are six kinds of scoring you'll hear about, and most teams mix several of them.

### 1. Fit score

A fit score looks at who the lead is. A high one means "this is the kind of company we sell to."

It's built from facts that rarely change:

- Company size
- Industry
- Country
- Job title
- Budget

You can get these from your form answers, your CRM or an enrichment service, which looks up company details for you.

### 2. Interest score

An interest score looks at what the lead does. You'll also see it called an engagement or behavior score, and a high one means "they're paying attention right now."

Actions that usually add points:

- Asking for a demo
- Visiting the pricing page
- Opening emails
- Coming to a webinar

Someone who asks for a demo has told you what they want, while someone who opened an email may only have liked the subject line. That's why a demo request should earn far more points.

### 3. Combined score

A combined score uses fit and interest together, and most teams use both. You can add the two into one number or keep them as a pair.

Keeping them apart tells you more, because the same total can hide two very different people:

- **Perfect fit, no interest yet:** They need nurture, which means useful emails until they're ready.
- **Poor fit, lots of interest:** They might be a student.

### 4. Negative scoring

Negative scoring takes points away. It stops a curious student who reads every blog post from outscoring a real buyer.

Common reasons to subtract:

- A personal email address on a B2B form
- A job title like student or job seeker
- A competitor's domain
- A country you don't sell to
- An unsubscribe

Match the penalty to the sign. Some real buyers type in a personal address out of habit, so that one deserves only a small one.

### 5. Score decay

Score decay lowers interest points as time passes, because a pricing page visit last week means more than one a year ago.

A simple version cuts interest points by half after 30 days. A visit worth 10 points today would count for 5 next month, unless the lead comes back.

Fit points usually don't decay, since a company's size rarely changes month to month.

### 6. Predictive lead scoring

Predictive scoring, sometimes called AI lead scoring, skips the hand-written rules. A model compares leads that became customers with leads that didn't, finds what the winners had in common, and scores new leads by how much they look like them.

The catch is that it needs history to learn from. In HubSpot, for example, an AI score needs at least 50 contacts to train on:

- 25 that converted
- 25 that didn't

A new team with few deals is better off with simple rules.

## Example of a lead scoring model

Here's a starting model for a small B2B team, like our warehouse software company. Change the rules to match your own customers.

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

Then set three thresholds:

- **60 or more, hot:** Send the lead to a rep and offer a meeting right away.
- **30 to 59, warm:** Send nurture emails and score again as they act.
- **Under 30, cold:** Keep them on the newsletter and spend no rep time.

Two leads show how it plays out.

Jane is an operations director at an 80-person firm in a country the company sells to, and she asks for a demo. She scores 20 + 15 + 10 + 30 = 75, so she's hot and goes straight to a rep.

Tom signs up with a personal email, visits the pricing page and opens a few emails. He scores -10 + 10 + 5 = 5, so he stays on the newsletter until he does more.

Tom isn't thrown away, though. If he asks for a demo next week, those 30 points lift him to 35 and into the warm group.

## How to use a lead score for routing and follow-up

Tie each threshold to one clear action. A score sitting in a CRM field does nothing until someone, or some workflow, acts on it.

Here's what that usually looks like:

- **Hot leads go to a rep fast.** The lead gets an owner, the rep gets an alert, and in the best setups the lead books a meeting on the spot.
- **The score picks the team.** High fit scores can go to senior reps, while smaller leads go to a shared round robin, where reps take turns.
- **Warm leads get nurture.** They receive useful emails until their interest score crosses the line.
- **Crossing a threshold is an event.** When a score passes 60, a workflow can assign an owner, so a lead that warms up slowly isn't missed.

Speed matters most at the top. If Jane waits a day for a reply, she may already be talking to someone else.

For the two reps at the warehouse software company, the morning gets simpler. They open one list and call everyone at 60 or above.

## Lead scoring best practices

A model only works when your reps believe it, and these five habits help with that.

### 1. Start with five to ten rules

A short model takes two minutes to explain to a rep, and a rep who understands it is more likely to use it.

It's also easier to fix. If a bad lead reaches the top of a ten-rule model, you can see why in a moment.

### 2. Ask on the form for what the score needs

Your rules can only use facts you have. If company size matters, put it on the form.

Give people set choices for anything you'll score:

- **Easy to score:** "1 to 19", "20 to 200" or "More than 200"
- **Hard to score:** An empty box where people type "about fifty", "50ish" or "small"

### 3. Keep fit and interest as two numbers

Two numbers tell a rep how to open the call. High fit with low interest needs a gentle introduction, while high interest with an unclear fit needs a couple of questions first.

### 4. Agree on the thresholds with sales

When both teams sign off on what "hot" means, reps trust the leads they get. Try going through ten recent leads together, and ask which ones the reps would have wanted to call.

### 5. Review the points every quarter

Your customers change, and so does what they do before they buy. Every three months, compare scores with:

- Meetings held
- Deals won
- Good customers who scored low

The last group is the most useful, because it shows you which rule is missing.

***Pro tip:** Write down why each rule exists next to its points. In a year, nobody will remember why a webinar was worth 10, and the note tells you whether it still should be.*

## Common lead scoring mistakes

A score can look right and still send reps to the wrong people. These four slips are easy to make.

### 1. Scoring everything a lead does

Points for every page view make the score noisy. Ten blog posts don't make a lead ten times more likely to buy, so save points for actions that show real intent, such as asking for a quote.

### 2. Leaving out negative rules

Without them, students and competitors climb the list and take up your reps' time. They can read a lot, and an interest score rewards that.

### 3. Letting old interest count forever

Leads who were active a year ago stay "hot" if nothing brings their score down. A rep calls, and the person has long since bought something else.

### 4. Having a score with no action attached

If nothing happens when a lead turns hot, the scoring work was wasted. Decide on the action first, then pick the number that should trigger it.

## Tools for lead scoring

Lead scoring is built into many CRMs, often on their higher plans. For prices and more tools, see our list of the [best lead scoring software](/blog/best-lead-scoring-software).

### 1. Claritia

[Claritia](/) suits teams that need better answers going into their score. It has no built-in lead scoring, so it doesn't replace the tools below. Its job here is to collect what a score needs and pass it to the CRM where the scoring happens.

What it adds before the score:

- **Questions with set choices:** Ask about company size, role and budget in a form.
- **Hidden fields:** Catch UTM tags, the page and the referrer, so you know where each lead came from.
- **Calculations, on every plan:** Add up points as a lead answers, and save the total as one more field.
- **CRM connections, from Growth:** HubSpot (two-way) and other CRMs. Salesforce (two-way) is on Scale.

Where it falls short: calculations only see what someone enters in the form. For points that change with emails and page visits, you'll need a CRM that scores.

### 2. HubSpot

[HubSpot](https://www.hubspot.com/) fits teams that want the score, the contacts and the emails in the same place. It's built around a shared CRM that marketing, sales and customer service all use, with separate products, called hubs, for:

- Marketing, sales and service
- Content and data management
- Quotes and billing

Between them, the hubs handle forms and chat, email campaigns, deals, a help desk, web pages and AI agents.

Its lead scoring tool builds fit, engagement and combined scores, with group limits, negative points and score decay. It needs Marketing Hub or Sales Hub Professional or Enterprise, and AI-built contact scores need Marketing Hub Enterprise.

Our guide to [HubSpot lead scoring](/blog/hubspot-lead-scoring) walks through the setup.

### 3. Salesforce Sales Cloud

[Salesforce Sales Cloud](https://www.salesforce.com/sales/) fits sales teams that already track every account and deal in Salesforce, and have enough past leads for a prediction to mean something.

The CRM itself covers a lot of ground:

- **Records:** Calls, emails and meetings are saved on each account.
- **Planning:** Managers get pipelines and forecasts.
- **AI agents:** They research prospects, prepare deals and watch accounts.

Its lead scoring is predictive. It works from your own data to rank the leads most likely to convert, and it shows the factors behind each score.

Salesforce's pricing page lists it on the Advanced and Max editions, and as a paid extra on Core. Prices checked November 2026.

## FAQs about lead scoring

### What is a lead scoring model?

It's the set of rules and points you use to score leads, plus the thresholds that say what each total means. A simple one has five to ten fit and interest rules, a few negative rules and three levels: hot, warm and cold.

### What is a good lead score?

There's no universal number. A good score is one that, in your own data, turns into meetings and deals more often than lower scores do. Check after a month which scores became customers.

### What is the difference between fit and interest scores?

A fit score is about the person and their company, such as job title or size. An interest score is about their actions, such as asking for a demo. A lead can be high on one and low on the other, which is why most teams use both.

### How is lead scoring different from lead qualification?

Lead qualification decides whether a lead is worth sales time. Lead scoring is one way to decide, by adding up points. Another is a framework like BANT, which checks budget, authority, need and timing, and many teams use both.

### Do small teams need lead scoring?

Often they don't. If a rep can read every lead each day, a few clear questions on your form may be enough. Scoring earns its place when leads pile up faster than your team can read them.

## Get started with Claritia

The bottom line: a short list of rules, checked against real deals, beats a clever model that nobody on your team can explain.

A first version could look like this:

- Five fit rules
- Five interest rules
- A few negative rules
- Three thresholds, each with one action

Then check the results after a month. Your rules can only use the answers you collect, so the form is a sensible place to start.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that asks your qualifying questions and adds up points as people answer.

Already using HubSpot? Our [HubSpot lead scoring guide](/blog/hubspot-lead-scoring) shows you where each setting lives.
