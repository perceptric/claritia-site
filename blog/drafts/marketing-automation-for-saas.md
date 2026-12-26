---
title: Marketing Automation for SaaS: Workflows, Setup and Tools (2027)
description: Set up marketing automation for SaaS: the signals your app must send, a signup-to-paid workflow with every wait and check, and an afternoon test plan.
category: Workflows
kind: workflow
date: 2027-01-18
---

If you want trial users to become customers without you chasing each one, your email tool has to know what they're doing inside your app.

It only needs to hear about a few moments: a person signed up, they got the product working, or they paid. Once it can see those, one workflow with four or five messages can look after most of your trials, and it knows when to stop.

When it can't see them, everyone gets the same emails from you. The person who's stuck gets a price, and the person who paid yesterday gets a nudge to upgrade.

This guide covers the wiring. It's for you if you're on a small software team with a developer who can spare an hour or two. The words in your emails matter too, but you'll find them much easier to write once the path makes sense.

**By the end of this guide, you'll know:**

- Which signals your app has to send, and how each one can go wrong
- How to lay out a signup-to-paid workflow, with every wait and check
- How to test it in an afternoon, and which tools can run it for you

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe your trial in a sentence and see the workflow laid out, step by step.

## Key takeaways

- You'll want to sort out your signals first. If your app doesn't report "this person is set up," no tool can treat them differently.
- It works best to split people by what they've done. Someone who's stuck on day four needs your help, and someone who's flying needs your price.
- A payment check right before each email is the easiest way to avoid nagging a new customer.
- You can test the whole thing with four pretend people, each on a different path.
- For a few hundred signups a month, you'd plan on roughly four or five emails for each person.

## Data you need for SaaS marketing automation

You need about six signals from your app and your payment tool. Your email tool can't see inside your product, so it only knows what you tell it.

You'll be telling it two kinds of things:

- **Starters** set a workflow going. "A trial began" is a starter.
- **Facts** wait to be looked up. "The map is ready" doesn't send anything by itself. The workflow checks it later, when it's deciding what to say.

It's easy to plan the starters and forget the facts. Then every trial gets the same five emails, because you've given it nothing to tell people apart. (You'll also hear both kinds called **events**, which means a short note your app sends to say who did what.)

:::figure collect
title: Your app keeps a few notes on each person
They signed up, they set up their map, they paid. Your workflow reads the notes before it says a word.
:::

Our example is Berthside, an app we've made up for small marinas. It shows which berths are free and who's booked them, and the trial lasts 14 days. Here's everything its workflows need, and you can swap in your own six as you read.

| Signal | Kind | Where it comes from | How it can let you down |
|---|---|---|---|
| Trial began | Starter | Your app, once the account is saved | It fires again when someone refreshes the page |
| Trial end date | Fact | Sent along with the first signal | You extend a trial and nobody updates it |
| Map is ready (five berths added) | Fact | Your app | Someone deletes their test berths later |
| First boat booked | Fact | Your app | A demo booking gets counted as a real one |
| How they joined (new account or invited) | Fact | Your app | It's missing, so staff get the sales emails |
| Payment went through | Starter and fact | Stripe | The card uses a different email address |

Six signals will carry you a long way. You might be tempted to track every click, but each one you add is another thing to keep working when your app changes.

Before you add a seventh, it's worth asking yourself two questions:

- Would we send a different email because of it?
- Who'll notice if it stops arriving?

If you can't answer both, you can leave it out for now.

### How to choose an activation event for a SaaS product

You're looking for the step that most of your paying customers took early and most leavers never reached. People call that point **activation**, because it's where your product begins to make sense.

You can find yours in an hour with your own accounts:

1. Open the accounts of your last 20 paying customers, and note what they'd done by the end of day two.
2. Do the same for 20 people who left.
3. Look for the step that appears often in the first group and rarely in the second.

If you do this with a colleague and a stack of sticky notes, you'll enjoy it more than you'd expect.

![A man at a whiteboard full of sticky notes, explaining a plan to a small group](/assets/email-photos/saas-product-webinar-welcome.jpg)

What you end up with is a good first guess, and you can change it later.

For Berthside it's the map. Before the berths are in, you'd be looking at an empty screen. Afterward, you can see the whole harbor from your kitchen table.

***Pro tip:** You'll want something a person can finish in one sitting. If your activation step needs a data import or a colleague's sign-off, it helps to look for a smaller one before it. Otherwise your day-one emails will ask for something people can't do yet.*

## Example of a SaaS trial workflow

A good trial workflow asks a question before nearly every email, and it's happy to send nothing. You can read this table from top to bottom. At each time, your workflow asks its question and then sends one of two things, or nothing at all.

| When | It checks | If yes | If no |
|---|---|---|---|
| Right away | Nothing | Welcome, with one task: add five berths | |
| 24 hours later | Is the map ready? | Send nothing | Offer to build the map from a photo or a sketch |
| Day 4 | Is there a booking? | Show how to take bookings by phone and web | Ask what got in the way, in two plain lines |
| Day 8 | Has a teammate joined? | Send nothing | Explain why the dock staff will want a login |
| Day 11 | Have they paid? | Leave the workflow | Price, plan and what happens on day 14 |
| Day 15 | Have they paid? | Leave the workflow | One question: what was missing? |

Two of those boxes say "send nothing," and they're doing useful work for you. If someone has their map ready, they don't need a second email about maps. When you leave a gap there, your next message feels like you sent it on purpose.

:::figure nurture
:::

For the people who are stuck after a day, your email can take the work off their hands. Say Ines runs a 40-berth marina and closed the tab halfway through:

:::email
from: You at Berthside
subject: Send me a sketch and I'll draw your harbor
Hi Ines, setting up the map is the fiddly part, and it's easier with two of us.
If you send me a photo of the plan on your office wall, I'll put your berths in for you. A sketch on the back of an envelope works too.
button: Send my plan
:::

If day 4 comes and there's still no booking, your note can be as short as this:

> Hi Ines,
>
> I noticed there's no booking in Berthside yet. Was it a busy week, or did something get in the way?
>
> Reply with one line and I'll sort it out with you.

Short questions get answers, and the answers are often things you'd never have guessed:

:::chat
Ines: Honestly, my dock manager still writes everything in a paper diary. I can't switch without him.
You: That's fair. Would he like it better if it printed out each morning?
Ines: He would. Can it do that?
You: It can. I'll show you both, it takes ten minutes.
:::

### 1. Match the gaps to when people need help

On the first day, people have your tab open and still remember why they signed up. That's why your help for anyone who's stuck comes after 24 hours. By day four they've had a chance to try it during real work, so you'll get a real answer to your question.

Day 11 leaves them three days to talk to a boss or find the company card. If your trial isn't 14 days, you can stretch or squeeze the same plan:

- **A seven-day trial:** Hour 3, day 2, day 5 and day 8.
- **A 30-day trial:** You'd keep the first two steps where they are, and spread out the rest.

### 2. Decide what makes the workflow stop

Four things should end it, and each one saves someone from an awkward email:

1. **They pay.** The most common slip is to check this only at the end. You'll want the check before every email after the welcome, since some people buy early.
2. **They reply.** A person from your team takes over, and the workflow waits or ends. If your tool can't see replies, you'll need to agree on who removes people by hand.
3. **They unsubscribe** from marketing. They should still get receipts and password resets, so you'd send those separately.
4. **They cancel or delete the account.** Your app should report this one too. "How's your trial going?" is an awkward thing to receive after you've closed the door.

## Workflows to set up after a customer pays

You'll want three short workflows for the time after a payment: a welcome for new customers, a nudge when a card fails, and a goodbye. They start from the payment side, so they don't need much help from your app.

### 1. Welcome a new customer with one useful step

You can wait an hour, then send one note with the next useful step and the name of a person to ask. The receipt details can stay out of it, because Stripe or your app usually sends those.

If you're Berthside, that next step might be printing the dock sign with the booking link on it. It's a small thing that makes your product part of their week:

:::email
from: You at Berthside
subject: One sign, and your phone rings less
Hi Ines, thank you for choosing Berthside. Here's the thing our busiest marinas would tell you to do first, and it takes a printer and some tape.
This is your dock sign. Visiting boats can scan it and book their own berth, even when your office is closed.
button: Print my dock sign
:::

### 2. Treat a failed payment as a small chore

Cards expire all the time, so you can write as if it's a small chore. For most people it is. A calm version runs like this:

- **The same day:** A short note with a link to update the card.
- **Day three:** The same link, and what happens if nothing changes.
- **Day seven:** The date the account will pause, and a person to write to.

:::compare
left: Sounds like an alarm
right: Sounds like a small chore
"URGENT: payment failed" | "Your card has probably expired"
"Your account is at risk" | "Nothing changes until next Friday"
Comes from a no-reply address | Comes from you, and you'll answer
:::

Before each one, your workflow should check whether a payment has gone through since. You know how it feels to get a warning about a bill you've already settled.

### 3. Make it easy to leave

This one's a little sad to write, and it's worth doing well. You only need one email, and it does three jobs:

- Confirms the end date
- Explains how to export their data
- Asks a single question about why they're going

After that, you'd leave them be for at least 60 days. A marina that closes for the winter may well be back in spring, and it'll remember how you handled the goodbye.

## How to handle SaaS accounts with several users

You can send trial emails to whoever created the account, and give invited people one short welcome with no prices. That simple rule covers most small products.

SaaS has a wrinkle that shops don't, because three people can sit behind one of your accounts:

- **The person who tries it,** who wants to know if it works.
- **The people who use it every day,** who want to know what to click.
- **The person with the card,** who wants to know what it costs and what happens if they stop.

If your workflow treats each login as a new trial, the dock staff at one marina will all be told the price on day 11.

:::figure contact
title: One marina, three different people
Ines is trying it out, her dock manager uses it, and the owner pays. You'd say something different to each of them.
:::

That's why "how they joined" is in the signals table. It lets you send the two groups down different paths, and the invited group's welcome only has to explain their part.

If most of your customers are teams of ten or more, you'll want a tool that understands companies as well as people. Userlist is built around that idea.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and have a welcome for each of those people drafted this afternoon.

## How to test a SaaS marketing automation workflow

You can set up four accounts with addresses you own, shorten every wait to a few minutes, and act out each role. It usually takes an afternoon.

We'd suggest doing it with the person who writes your support replies, because they know how people really behave. (It's also more fun with two.)

| Pretend person | What you do | What should arrive |
|---|---|---|
| The keen one | Set up the map, take a booking, invite someone, pay on day 5 | Welcome, the bookings tip, then the first-payment note |
| The stuck one | Sign up and close the tab | Every "no" email, five in all after the welcome |
| The early buyer | Pay within an hour | Welcome and the first-payment note only |
| The invited one | Join from an invitation | One short welcome, no prices |

If your early buyer gets an email about the trial ending, you've found a very common bug. You'll want to fix that one before anything else.

It's worth keeping these four accounts, so you can run them again whenever you:

- Rename a plan or change a price
- Change the trial length
- Move something in the signup

***Pro tip:** Many inboxes ignore anything after a plus sign, so you+keen@yourcompany.com and you+stuck@yourcompany.com can both land in your own mailbox. You'd better try one first, because some signup forms refuse the plus.*

## Common problems with SaaS marketing automation

Most problems come from two systems passing notes to each other, and one of the notes going missing or arriving twice. If you run into these, you're in careful company:

- **The same signal arrives twice.** Apps often try again when a connection drops. You'll want to be sure a second "trial began" for the same person doesn't restart your welcome.
- **There's no email address on it.** Some signups go through Google or a company login, and the address may be saved a second later. Your app should send the signal once the address is there.
- **Someone gets a longer trial.** You kindly add a week, and your workflow still says "three days left." If you pass the trial end date as a detail, you can update it when it changes.
- **Everyone gets the welcome.** Importing 2,000 old users can look like 2,000 new signups. You can switch the workflow on after the import, or limit it to accounts created from today.
- **A plan gets renamed.** Your emails with the old price keep going out for months. If they link to your pricing page, you've only got one place to change.

A look at the first 20 people who go through will catch most of them. You'd open each person's history and ask yourself whether the emails they got make sense for what they'd done.

:::figure learn
title: You switch it on, and you keep watching for a while
Once 20 people have been through and nothing looks odd, you can stop checking every morning.
:::

You'll be surprised how quickly you start to trust it after that.

## How many emails SaaS marketing automation sends

You can expect about five emails for each signup. That number matters if your tool charges you by volume, and it's a good check that you aren't writing too often.

Let's say Berthside gets 120 signups a month. The numbers are invented, but you can redo the sum with yours.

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

If you also send a product update to 1,500 people twice a month, your total reaches 3,613. That's well inside the 10,000 emails on Claritia's smallest plan, and most of it is the update:

:::chart
title: Where Berthside's 3,613 emails go in a month
unit:
Trial and payment emails: 613
Two product updates: 3,000
:::

To redo it for your own product, you'll need:

- Your signups in a normal month
- The share who are stuck after a day
- The number who pay, and roughly when
- How many people get your product updates

## The best marketing automation tools for SaaS

If you only need product email, Loops is the easiest place for you to start. The others earn their price when you need more channels, company accounts or launch marketing. We read these pricing pages on December 22, 2026.

| Tool | Best when | Price a month |
|---|---|---|
| [Loops](https://loops.so/pricing) | You want one tool for product, marketing and receipt emails, and nothing else | Free to 1,000 contacts and 4,000 emails; from $49 for up to 5,000 contacts |
| [Customer.io](https://customer.io/pricing) | You also need push, texts or messages inside the app | Pay as you go; its own example with 50,000 emails comes to $163 |
| [Userlist](https://userlist.com/pricing/) | You sell to companies with many users each | $149 for up to 10,000 users, as we read the page |
| [Claritia](/pricing) | You also need launch posts, forms and landing pages | $49 for 10,000 emails, with no contact limit |

[Loops](https://loops.so/) is an email platform for software companies, with marketing, product and receipt emails in one place. If product email is the only thing on your list, it's a lovely fit, and it's free while you're small.

[![The Loops homepage, an email tool made for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

It also has a feature that suits this job well. You can set a rule on your workflow, such as "still on trial," and it removes anyone who stops matching.

The other three each come with a catch you should know about:

- **Customer.io** is a messaging platform that adds push, texts and messages inside your app to its email. You buy credits first, and sending pauses if they run out, so someone has to watch the balance.
- **Userlist** is an email automation tool for software companies, and it thinks in whole companies, which helps with the marina's dock staff. It costs you $149 from the first user, so it's a lot if your product has 50 accounts.
- **Claritia** is an agentic marketing platform that covers your launch as well as your trial. It has no messages inside your app, so you'd need another tool for those.

If you'd rather build the logic yourself and only need something to deliver the mail, a sending API costs you less. Our [Resend pricing guide](/blog/resend-pricing) covers one of them.

## How to set up SaaS marketing automation in Claritia

[Claritia](/solutions/saas) is an agentic marketing platform for email, social posts, forms and campaigns, and yes, it's ours. It suits you if the same few people look after your trial emails and your launches. You describe a workflow in plain words, and it lays out the steps and drafts each email for an owner to approve.

You'd write something like: "When an account is created, welcome them. After a day, offer to build the map if it isn't ready. Stop when they pay."

Your workflow can start from:

- An event your app sends through the API, which is on every plan
- An event that comes through Segment, from Growth
- A [Stripe](/integrations/stripe) event, also from Growth
- A filled-in form, or a name added to a list

Your developer can also send one-off emails through the same API, such as a receipt or a sign-in code, and you'll see what happened to each one:

![A receipt designed in Claritia, the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

There are a few practical things you'll want to know before you start:

- **Payment checks are branches.** You add a check for a Stripe payment ahead of an email, and anyone who's paid skips the rest.
- **The "is the map ready?" step deserves an early try.** This plan leans on it, so you'll want to build it in the first week of your trial and watch it work with a test account.
- **Clerk and Auth0 aren't on our integrations page.** If you use one of them for logins, your own app can send the event after it creates the account.
- **Failed payments need a quick look.** You can't connect Stripe during the trial, so it's best to ask us whether the Stripe event you want can start a workflow before you pick a plan.
- **App messages aren't included.** Claritia sends email, plus texts through your own Twilio account. For pop-ups inside your product, you'd look at Customer.io or Userlist.

Where it earns its place is the rest of your week. The feature you're announcing on Thursday needs an email, a few posts and a page, and you'd get those from the same plan.

:::window landing
:::

We explain that way of working in our guide to [agentic marketing](/blog/agentic-marketing).

If you'd like to know what each new user is hoping for before the first email goes out, a short survey right after signup can tell you:

:::banner picture
title: Would you like to ask new users what they came for?
text: You can change the questions to fit your own product.
button: Open the onboarding survey
link: /templates/saas-onboarding-survey
show: /assets/blog/ui/tpl-saas-onboarding-survey-cover.webp
:::

## FAQs about marketing automation for SaaS

### What is marketing automation in SaaS?

It's software that sends messages based on what people do in your product. A new signup gets a welcome from you, someone who's stuck gets help, and a customer who's paid stops hearing about the trial.

### Which SaaS workflow should I build first?

You'll want the signup-to-paid one, with only three steps: a welcome, a check after 24 hours and a price note three days before the trial ends. You can add the others once you've watched people go through it.

### Do I need a developer for SaaS marketing automation?

For an hour or two, usually yes. Someone has to send the events from your app. After that, whoever writes your emails can change the waits and the wording without them.

### Can I start SaaS marketing automation without app events?

You can. You'd use the signup as the start and Stripe as the finish, with timed emails in between. You won't be able to tell who's stuck, so it's kind to offer help to everyone on day two.

### How long should a SaaS trial workflow be?

As long as your trial, plus one or two days. Anything after that belongs in a separate, slower series for people who weren't ready.

### What should I measure in SaaS marketing automation?

Two numbers will do at first: the share of your signups who reach your set-up moment, and the share who pay. If the first is low, you can work on the early help. If it's high and few people pay, it's worth looking at your price note.

## Get started with Claritia

Once your app can say "they're set up" and "they've paid," the rest of this is mostly waiting and good manners.

A good place for you to begin is the signals table. You can copy it, swap in your own six and send it to whoever looks after your app with one question: "Which of these do we already record?" You may be closer than you think.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days and draft the three-step version while you wait for the rest.

If you haven't sent much email before, our [beginner's guide to email](/blog/email-marketing-for-small-business) covers domains and lists, which you'll want in place first.

Good luck with it. Waking up to a new customer who found their own way through is a very nice start to your morning.
