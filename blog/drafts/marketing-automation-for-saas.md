---
title: Marketing Automation for SaaS: Workflows, Setup and Tools (2027)
description: Set up marketing automation for SaaS: the signals your app must send, a signup-to-paid workflow with every wait and check, and an afternoon test plan.
category: Workflows
kind: workflow
date: 2027-01-18
---

Marketing automation for SaaS comes down to telling your email tool about a few moments: a person signed up, they got the product working, or they paid. Once it can see those, one workflow with four or five messages can look after most trials, and it knows when to stop.

This guide covers the wiring. You'll get a list of the signals your app has to send, the full path with its waits and checks, and a way to test it before a real customer goes through. The words in the emails matter too, but they're much easier to write once the path makes sense.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe your trial in a sentence and see the workflow laid out, step by step.

## Key takeaways

- Sort out your signals first. If your app doesn't report "this person is set up," no tool can treat them differently.
- Split people by what they've done. Someone who's stuck on day four needs help, and someone who's flying needs the price.
- Check for a payment right before each email. It's the easiest way to avoid nagging a new customer.
- Test with four pretend people, each on a different path.
- For a few hundred signups a month, plan on roughly four or five emails for each person.

## What data does SaaS marketing automation need?

Your email tool can't see inside your app. It only knows what it's told, and there are two kinds of telling.

- **Starters** set a workflow going. "A trial began" is a starter.
- **Facts** wait to be looked up. "The map is ready" doesn't send anything by itself. The workflow checks it later, when it's deciding what to say.

It's easy to plan the starters and forget the facts. Then every trial gets the same five emails, because there's nothing to tell people apart. (You'll also hear both kinds called **events**, which means a short note your app sends to say who did what.)

Our example is Berthside, an app we've made up for small marinas. It shows which berths are free and who's booked them, and the trial lasts 14 days. Here's everything its workflows need.

| Signal | Kind | Where it comes from | How it can let you down |
|---|---|---|---|
| Trial began | Starter | Your app, once the account is saved | It fires again when someone refreshes the page |
| Trial end date | Fact | Sent along with the first signal | You extend a trial and nobody updates it |
| Map is ready (five berths added) | Fact | Your app | Someone deletes their test berths later |
| First boat booked | Fact | Your app | A demo booking gets counted as a real one |
| How they joined (new account or invited) | Fact | Your app | It's missing, so staff get the sales emails |
| Payment went through | Starter and fact | Stripe | The card uses a different email address |

Six signals will carry you a long way. It's tempting to track every click, but each one you add is another thing to keep working when the app changes.

### How to choose an activation event for a SaaS product

Most products have a point where they begin to make sense. People call it **activation**. To find yours, open the accounts of your last 20 paying customers and note what they'd done by the end of day two. Then look at 20 who left. The step that most payers took and most leavers didn't is a good first guess.

For Berthside it's the map. Before the berths are in, it's an empty screen. Afterward, the owner can see the whole harbor from the kitchen table.

## What is an example of a SaaS trial workflow?

Read this table from top to bottom. At each time, the workflow asks its question and then sends one of two things, or nothing at all.

| When | It checks | If yes | If no |
|---|---|---|---|
| Right away | Nothing | Welcome, with one task: add five berths | |
| 24 hours later | Is the map ready? | Send nothing | Offer to build the map from a photo or a sketch |
| Day 4 | Is there a booking? | Show how to take bookings by phone and web | Ask what got in the way, in two plain lines |
| Day 8 | Has a teammate joined? | Send nothing | Explain why the dock staff will want a login |
| Day 11 | Have they paid? | Leave the workflow | Price, plan and what happens on day 14 |
| Day 15 | Have they paid? | Leave the workflow | One question: what was missing? |

Two of those boxes say "send nothing," and they're doing useful work. A person who has their map ready doesn't need a second email about maps. Leaving a gap there makes the next message feel like it was sent on purpose.

### 1. Time between trial emails

The first day is when people have the tab open and still remember why they signed up. That's why help for anyone who's stuck comes after 24 hours. By day four they've had a chance to try it during real work, so a question gets a real answer.

Day 11 leaves three days to talk to a boss or find the company card. If your trial is seven days, squeeze it to hour 3, day 2, day 5 and day 8. For a 30-day trial, keep the first two steps where they are and spread out the rest.

### 2. When the workflow stops

1. **They pay.** The most common slip is to check this only at the end. Put the check before every email after the welcome, since some people buy early.
2. **They reply.** A person from your team takes over, and the workflow waits or ends. If your tool can't see replies, agree on who will remove people by hand.
3. **They unsubscribe** from marketing. They should still get receipts and password resets, so send those separately.
4. **They cancel or delete the account.** Your app should report this one too. "How's your trial going?" is an awkward thing to receive after you've closed the door.

## Which SaaS workflows do you need after a customer pays?

These start from the payment side, so they don't need much help from your app.

**First payment.** Wait an hour, then send one note with the next useful step and the name of a person to ask. Skip the receipt details, because Stripe or your app usually sends those.

**A payment that fails.** Send a calm note on the same day with a link to update the card, then again on day three and day seven. Before each one, check whether a payment has gone through since. Cards expire all the time, so write as if it's a small chore. For most people it is.

**A cancellation.** Send one email that confirms the end date, explains how to export their data and asks a single question. Then leave them be for at least 60 days.

## How do you handle SaaS accounts with several users?

SaaS has a wrinkle that shops don't: the person who tries your product, the person who uses it every day and the person with the card may all be different. If the workflow treats each login as a new trial, the dock staff at one marina will all be told the price on day 11.

A simple rule covers most small products. Trial emails go to whoever created the account. People who are invited get one short welcome that explains their part, and no sales emails. That's why "how they joined" is in the table above. It lets the workflow send the two groups down different paths.

If most of your customers are teams of ten or more, choose a tool that understands companies as well as people. Userlist is built around that idea.

## How to test a SaaS marketing automation workflow

Set up four accounts with addresses you own, shorten every wait to a few minutes, and act out each role. It usually takes an afternoon, and we'd suggest doing it with the person who writes your support replies, because they know how people really behave.

| Pretend person | What you do | What should arrive |
|---|---|---|
| The keen one | Set up the map, take a booking, invite someone, pay on day 5 | Welcome, the bookings tip, then the first-payment note |
| The stuck one | Sign up and close the tab | Every "no" email, five in all after the welcome |
| The early buyer | Pay within an hour | Welcome and the first-payment note only |
| The invited one | Join from an invitation | One short welcome, no prices |

If the early buyer gets an email about the trial ending, you've found a very common bug. It's worth fixing before anything else.

Keep these four accounts. Run them again whenever you rename a plan, change the trial length or move something in the signup.

## What are common problems with SaaS marketing automation?

- **The same signal arrives twice.** Apps often try again when a connection drops. Make sure a second "trial began" for the same person doesn't restart the welcome.
- **There's no email address on it.** Some signups go through Google or a company login, and the address may be saved a second later. Send the signal once the address is there.
- **Someone gets a longer trial.** You kindly add a week, and the workflow still says "three days left." Pass the trial end date as a detail and update it when it changes.
- **Everyone gets the welcome.** Importing 2,000 old users can look like 2,000 new signups. Switch the workflow on after the import, or limit it to accounts created from today.
- **A plan gets renamed.** Emails with the old price keep going out for months. Link to your pricing page, so there's one place to change.

Careful teams run into these too, because two systems are passing notes to each other. A look at the first 20 people who go through will catch most of them.

## How many emails does SaaS marketing automation send?

Let's say Berthside gets 120 signups a month. The numbers are invented, but the sum is one you can redo with yours.

| Step | Who gets it | Emails |
|---|---|---|
| Welcome | Everyone | 120 |
| Map help, after 24 hours | 70 who aren't set up | 70 |
| Day 4, either version | 118 who haven't paid | 118 |
| Teammate note, day 8 | 80 working alone | 80 |
| Price note, day 11 | 105 who haven't paid | 105 |
| Last question, day 15 | 92 who haven't paid | 92 |
| First-payment note | 28 new customers | 28 |
| **Total** | | **613** |

That's about five emails for each signup. Add a product update to 1,500 people twice a month and the total reaches 3,613, which is well inside the 10,000 emails on Claritia's smallest plan.

## What are the best marketing automation tools for SaaS?

We read these pricing pages on December 22, 2026.

| Tool | Best when | Price a month |
|---|---|---|
| [Loops](https://loops.so/pricing) | You want one tool for product, marketing and receipt emails, and nothing else | Free to 1,000 contacts and 4,000 emails; from $49 for up to 5,000 contacts |
| [Customer.io](https://customer.io/pricing) | You also need push, texts or messages inside the app | Pay as you go; its own example with 50,000 emails comes to $163 |
| [Userlist](https://userlist.com/pricing/) | You sell to companies with many users each | $149 for up to 10,000 users, as we read the page |
| [Claritia](/pricing) | You also need launch posts, forms and landing pages | $49 for 10,000 emails, with no contact limit |

[![The Loops homepage, an email tool made for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

Loops has a feature that suits this job well. You can set a rule on the workflow, such as "still on trial," and it removes anyone who stops matching. If product email is the only thing on your list, it's a lovely fit and it's free while you're small.

If you'd rather build the logic yourself and only need something to deliver the mail, a sending API costs less. Our [Resend pricing guide](/blog/resend-pricing) covers one of them.

## How to set up SaaS marketing automation in Claritia

In [Claritia](/solutions/saas), a workflow can start from an event your app sends through the API or through Segment. It can also start from a [Stripe](/integrations/stripe) event, a filled-in form or a name added to a list.

You'd write something like: "When an account is created, welcome them. After a day, offer to build the map if it isn't ready. Stop when they pay." It lays out the steps and drafts each email for an owner to approve.

A few practical notes before you start:

- **Payment checks are branches.** You add a check for a Stripe payment ahead of an email, and anyone who's paid skips the rest.
- **Try the "is the map ready?" step early.** This plan leans on it, so build it in the first week of your trial and watch it work with a test account.
- **Clerk and Auth0 aren't on our integrations page.** If you use one of them for logins, have your own app send the event after it creates the account.
- **Failed payments need a quick look.** During your trial, make sure the Stripe event you want is one you can choose as a start.
- **App messages aren't included.** Claritia sends email, plus texts through your own Twilio account. For pop-ups inside your product, look at Customer.io or Userlist.

![A receipt designed in Claritia, the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

*Your app can also send receipts and sign-in codes with one call. The coffee brand is sample data.*

Where it earns its place is the rest of your week. The feature you're announcing on Thursday needs an email, a few posts and a page, and those come from the same plan. We explain that way of working in our guide to [agentic marketing](/blog/agentic-marketing).

## FAQs about marketing automation for SaaS

### What is marketing automation in SaaS?

It's software that sends messages based on what people do in your product. A new signup gets a welcome, someone who's stuck gets help, and a customer who's paid stops hearing about the trial.

### Which SaaS workflow should I build first?

The signup-to-paid one, with only three steps: a welcome, a check after 24 hours and a price note three days before the trial ends. You can add the others once you've watched people go through it.

### Do I need a developer for SaaS marketing automation?

For an hour or two, usually yes. Someone has to send the events from your app. After that, whoever writes your emails can change the waits and the wording without them.

### Can I start SaaS marketing automation without app events?

You can. Use the signup as the start and Stripe as the finish, with timed emails in between. You won't be able to tell who's stuck, so offer help to everyone on day two.

### How long should a SaaS trial workflow be?

As long as the trial, plus one or two days. Anything after that belongs in a separate, slower series for people who weren't ready.

### What should I measure in SaaS marketing automation?

Two numbers will do at first: the share of signups who reach your set-up moment, and the share who pay. If the first is low, work on the early help. If it's high and few people pay, look at the price note.

## How do you get started with Claritia?

Copy the signals table, swap in your own six and send it to whoever looks after your app. Ask them one question: "Which of these do we already record?" You may be closer than you think.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days and build the three-step version while you wait for the rest.

If you haven't sent much email before, our [beginner's guide to email](/blog/email-marketing-for-small-business) covers domains and lists, which you'll want in place first. Good luck with it. Waking up to a new customer who found their own way through is a very nice start to a morning.
