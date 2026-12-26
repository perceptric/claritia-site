---
title: Marketing Automation for SaaS: Workflows, Setup and Tools (2027)
description: Set up marketing automation for SaaS: the signals your app must send, a signup-to-paid workflow with every wait and check, and an afternoon test plan.
category: Workflows
kind: workflow
date: 2027-01-18
---

Marketing automation for SaaS is software that emails people based on what they do in your product. A new signup gets a welcome, someone who is stuck gets help, and a customer who has paid stops hearing about the trial.

It depends on a few signals from your app: a person signed up, they got the product working, or they paid. With those in place, one workflow of about five emails can look after most of your trials. Without them, everyone gets the same emails. The person who is stuck receives a price, and the person who paid yesterday is asked to upgrade.

This guide is for small software teams with a developer who can spare an hour or two. It covers the signals to send, a complete trial workflow, what to send after payment, how to test it all in an afternoon, and which tools can run it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe your trial in a sentence and see the workflow laid out, step by step.

## Key takeaways

- Set up your signals first. If your app doesn't report "this person is set up," no tool can treat that person differently.
- Split people by what they have done. Someone stuck on day four needs help, and someone who is set up and active is ready to hear the price.
- Check for a payment right before every email. This is the easiest way to avoid sending trial emails to a paying customer.
- Test the whole workflow with four pretend people, each on a different path.
- Expect to send about five emails for each signup.

## Data you need for SaaS marketing automation

A trial workflow needs about six signals from your app and your payment tool. Your email tool can't see inside your product, so it knows only what you send it.

Developers often call these signals **events**: short messages from your app that say who did what. They do two different jobs:

- **Starters** begin a workflow. "A trial began" is a starter.
- **Facts** are stored until the workflow needs them. "The map is ready" doesn't send anything. The workflow checks it later, when it decides what to say.

Teams tend to plan the starters and forget the facts. Every trial then gets the same series, because the workflow has nothing to tell people apart.

Here is an example we'll use throughout this guide. The details are illustrative. Berthside is an app for small marinas that shows which berths are free and who has booked them. Its trial lasts 14 days. These are the six signals its trial workflow uses:

| Signal | Kind | Where it comes from | What can go wrong |
|---|---|---|---|
| Trial began | Starter | Your app, once the account is saved | It fires again when someone refreshes the page |
| Trial end date | Fact | Sent along with the first signal | You extend a trial and nobody updates it |
| Map is ready (five berths added) | Fact | Your app | Someone deletes their test berths later |
| First boat booked | Fact | Your app | A demo booking gets counted as a real one |
| How they joined (new account or invited) | Fact | Your app | It's missing, so staff get the sales emails |
| Payment went through | Starter and fact | Stripe | The card uses a different email address |

With these facts stored, the workflow can treat four people on day four differently:

:::board
title: Berthside trials on day 4
columns: Person | Map ready | First booking | Next email
Ines | -No map yet | -No booking | What got in the way?
Omar | +Map ready | -No booking | What got in the way?
Beth | +Map ready | +Booked | How to take bookings
Karl | +Map ready | +Booked | None, he has paid
pop: flow | Same day, different emails | The stored facts decide
:::

Six signals are enough for the trial. The workflows for paying customers add two more, a failed payment and a cancellation, and we cover those below.

Avoid tracking every click. Each extra signal is something to maintain when your app changes. Before you add one, answer two questions:

- Would we send a different email because of it?
- Who will notice if it stops arriving?

If you can't answer both, leave it out for now.

### How to choose an activation event for a SaaS product

Your activation event is the step that most paying customers took early and most people who left never reached. **Activation** is the point where the product starts to be useful.

You can find it in about an hour from your own accounts:

1. Open the accounts of your last 20 paying customers, and note what each had done by the end of day two.
2. Do the same for 20 people who left.
3. Look for the step that appears often in the first group and rarely in the second.

Berthside's comparison could look like this:

:::board
title: What people had done by the end of day two
columns: Step | People who did it
group: The 20 paying customers
Confirmed their email | 20 of 20
Added five berths to the map | 17 of 20
Invited a teammate | 8 of 20
group: The 20 who left
Confirmed their email | 18 of 20
Added five berths to the map | 4 of 20
Invited a teammate | 2 of 20
pop: flag | The map is the activation event | It has the widest gap
:::

The result makes sense for this product. Before the berths are in, Berthside is an empty screen. Afterward, it shows the whole harbor.

Treat the answer as a first guess, and change it when you have more data.

***Pro tip:** Choose something a person can finish in one sitting. If the step needs a data import or a colleague's approval, look for a smaller one before it. Otherwise your first emails will ask for something people can't do yet.*

## Example of a SaaS trial workflow

A good trial workflow asks a question before nearly every email, and sometimes sends nothing. This is Berthside's. Before every email after the welcome, it also checks whether the person has paid, and stops if they have.

| When | It checks | If yes | If no |
|---|---|---|---|
| Right away | Nothing | Welcome, with one task: add five berths | |
| 24 hours later | Is the map ready? | Send nothing | Offer to build the map from a photo or a sketch |
| Day 4 | Is there a booking? | Show how to take bookings by phone and web | Ask what got in the way, in two plain lines |
| Day 8 | Has a teammate joined? | Send nothing | Explain why the dock staff will want a login |
| Day 11 | Have they paid? | Leave the workflow | Price, plan and what happens on day 14 |
| Day 15 | Have they paid? | Leave the workflow | One question: what was missing? |

The two "send nothing" results matter as much as the emails. Someone whose map is ready doesn't need a second email about maps. Leaving it out keeps the rest of the series relevant.

For people who are stuck after a day, offer to do the hard part for them. Ines runs a 40-berth marina and closed the tab halfway through setup:

:::email
from: You at Berthside
subject: Send me a sketch and I'll set up your map
Hi Ines, adding the berths is the slowest part of setup, so I can do it for you.
Send me a photo of the plan on your office wall. A hand-drawn sketch works too. I'll add your berths and tell you when the map is ready.
button: Send my plan
:::

If there is still no booking on day 4, the next email can be very short:

> Hi Ines,
>
> I noticed there's no booking in Berthside yet. Was it a busy week, or did something get in the way?
>
> Reply with one line and I'll sort it out with you.

A short question is easy to answer, and the answers often reveal problems you wouldn't have guessed:

:::chat
Ines: My dock manager still writes everything in a paper diary. I can't switch without him.
You: That makes sense. Would it help if Berthside printed the day's bookings each morning?
Ines: It would. Can it do that?
You: Yes. I'll show you both how it works. It takes ten minutes.
:::

### 1. Match the gaps to when people need help

Time each email to a moment when the person can act on it. On the first day, people still have your app open and remember why they signed up, so help for anyone who is stuck comes after 24 hours. By day four they have had a chance to use it in real work, so they can give you a useful answer.

Day 11 leaves three days to talk to a manager or find the company card. If your trial isn't 14 days, adjust the plan:

- **A seven-day trial:** send at hour 3, day 2, day 5 and day 8.
- **A 30-day trial:** keep the first two steps where they are, and spread out the rest.

### 2. Decide what makes the workflow stop

Four events should end the workflow:

1. **They pay.** Run this check before every email after the welcome, because some people buy early. A common mistake is to check only at the end.
2. **They reply.** A person from your team takes over, and the workflow waits or ends. If your tool can't detect replies, agree on who removes people by hand.
3. **They unsubscribe** from marketing. They should still get receipts and password resets, so send those separately.
4. **They cancel or delete the account.** Your app needs to report this too. Nobody should be asked how the trial is going after closing the account.

## Workflows to set up after a customer pays

Set up three short workflows for paying customers: a welcome, a reminder when a card fails, and a goodbye. They start from payments and cancellations, so they need less from your app than the trial does.

### 1. Welcome a new customer with one useful step

Wait an hour, then send one email with the next useful step and the name of a person to ask. Leave out the receipt details, because Stripe or your app usually sends those.

Berthside's next step is printing a dock sign with the booking link. It's a small task that makes the product part of the marina's week:

:::email
from: You at Berthside
subject: Your next step: print your dock sign
Hi Ines, thank you for choosing Berthside. Here is the one thing to do this week.
This sign carries your booking link. Visiting boats can scan it and book their own berth, even when your office is closed.
button: Print my dock sign
:::

### 2. Treat a failed payment as a small chore

Cards expire all the time, so keep the tone calm and the action clear. Three emails are enough:

- **The same day:** a short note with a link to update the card.
- **Day three:** the same link, and what happens if nothing changes.
- **Day seven:** the date the account will pause, and a person to write to.

The wording makes a difference. Both versions below are about the same expired card:

:::compare
left: Causes alarm
right: Explains what to do
"URGENT: payment failed" | "Your card has probably expired"
"Your account is at risk" | "Nothing changes until next Friday"
Comes from a no-reply address | Comes from a person who will answer
:::

Before each email, check whether a payment has gone through since the last one. Nobody likes a warning about a bill they have already settled.

### 3. Make it easy to leave

Send one email when a customer cancels. It has three jobs:

- Confirm the end date
- Explain how to export their data
- Ask one question about why they are leaving

After that, send nothing for at least 60 days. A marina that closes for the winter may come back in spring, and it will remember how you handled the goodbye.

## How to handle SaaS accounts with several users

Send trial emails to the person who created the account, and give invited people one short welcome without prices. That rule covers most small products.

It matters because one SaaS account can include several people with different questions:

:::board
title: One marina account, three people
columns: Person | Their question | What Berthside sends
Ines, office manager | Does it work for us? | #Trial workflow
Her dock manager | What do I click? | #Invited welcome
The marina's owner | What does it cost? | #Price note, forwarded by Ines
pop: users | One trial, one workflow | Only Ines created the account
:::

If your workflow treats each login as a new trial, everyone on the dock staff will receive the price note on day 11. The "how they joined" signal prevents this. It sends the two groups down different paths, and it tells you when a teammate has joined.

If most of your customers are teams of ten or more, choose a tool that understands companies as well as people. Userlist is built around that idea.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and have a welcome for each of those people drafted this afternoon.

## How to test a SaaS marketing automation workflow

Create four accounts with addresses you own, shorten every wait to a few minutes, and act out each role. It usually takes an afternoon. Ask the person who answers support messages to help, because they know how customers really behave.

| Pretend person | What you do | What should arrive |
|---|---|---|
| The keen one | Set up the map, take a booking, invite someone, pay on day 5 | Welcome, the bookings tip, then the first-payment note |
| The stuck one | Sign up and close the tab | Every "no" email, five in all after the welcome |
| The early buyer | Pay within an hour | Welcome and the first-payment note only |
| The invited one | Join from an invitation | One short welcome, no prices |

Compare what arrived with what should have arrived. The early buyer comes first, because this test finds a very common mistake. A result like this one means the workflow checks for a payment only at the end:

:::board
title: Test 3, the early buyer
columns: Email received | In the plan | Result
Welcome | Expected | +Correct
First-payment note | Expected | +Correct
Offer to build the map | Not expected | -Sent by mistake
What got in the way? | Not expected | -Sent by mistake
pop: flag | Fix this first | Check for a payment before every email
:::

Keep the four accounts, and run the tests again whenever you:

- Rename a plan or change a price
- Change the trial length
- Move something in the signup

***Pro tip:** Many inboxes ignore anything after a plus sign, so you+keen@yourcompany.com and you+stuck@yourcompany.com can both arrive in your own mailbox. Test one first, because some signup forms refuse the plus.*

## Common problems with SaaS marketing automation

Most problems happen where two systems exchange data, and a signal goes missing or arrives twice. These are the usual ones:

- **The same signal arrives twice.** Apps often retry when a connection drops. Make sure a second "trial began" for the same person doesn't restart the welcome.
- **The signal has no email address.** When people sign up through Google or a company login, the address may be saved a second later. Send the signal once the address is there.
- **A trial is extended.** You add a week, and the workflow still says "three days left." Pass the trial end date as a detail, so you can update it.
- **Existing users get the welcome.** Importing 2,000 old users can look like 2,000 new signups. Switch the workflow on after the import, or limit it to accounts created from today.
- **A plan is renamed.** Emails with the old price keep going out for months. Link to your pricing page, so there is only one place to change.

To catch most of these, review the first 20 people who go through the workflow. Open each person's history and check that the emails match what they had done. When all 20 look right, you can stop checking every morning.

## How many emails SaaS marketing automation sends

Plan for about five emails for each signup. The number matters if your tool charges by volume, and it's a good check that you aren't writing too often.

Suppose Berthside gets 120 signups a month:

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

If it also sends a product update to 1,500 people twice a month, the total is 3,613. The updates account for most of it:

:::chart
title: Where Berthside's 3,613 emails go in a month
unit:
Trial and payment emails: 613
Two product updates: 3,000
:::

That fits within the 10,000 emails on Claritia's smallest plan. To calculate your own total, you need four numbers:

- Your signups in a normal month
- The share who are stuck after a day
- The number who pay, and roughly when
- How many people get your product updates

## The best marketing automation tools for SaaS

Loops is the easiest place to start if you only need product email. The others earn their price when you need more channels, company accounts or launch marketing. We read these pricing pages on December 22, 2026.

| Tool | Best when | Price a month |
|---|---|---|
| [Loops](https://loops.so/pricing) | You want one tool for product, marketing and receipt emails, and nothing else | Free to 1,000 contacts and 4,000 emails; from $49 for up to 5,000 contacts |
| [Customer.io](https://customer.io/pricing) | You also need push, texts or messages inside the app | Pay as you go; its own example with 50,000 emails comes to $163 |
| [Userlist](https://userlist.com/pricing/) | You sell to companies with many users each | $149 for up to 10,000 users, as we read the page |
| [Claritia](/pricing) | You also need launch posts, forms and landing pages | $49 for 10,000 emails, with no contact limit |

[Loops](https://loops.so/) is an email platform for software companies, with marketing, product and receipt emails in one place. It's free while your list is small, and it has a feature that suits trial emails well. You can set a rule on a workflow, such as "still on trial," and Loops removes anyone who stops matching it.

[![The Loops homepage, an email tool made for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

The other three each have a drawback to weigh:

- **Customer.io** is a messaging platform that adds push, texts and in-app messages to email. You buy credits first, and sending pauses if they run out, so someone has to watch the balance.
- **Userlist** is an email automation tool for software companies that groups users by company. That helps with accounts like the marina's. It costs $149 from the first user, which is a lot for a product with 50 accounts.
- **Claritia** is an agentic marketing platform that covers launches as well as trials. It has no in-app messages, so you would need another tool for those.

If you would rather build the logic yourself and only need delivery, a sending API costs less. Our [Resend pricing guide](/blog/resend-pricing) covers one of them.

## How to set up SaaS marketing automation in Claritia

[Claritia](/solutions/saas) is an agentic marketing platform for email, social posts, forms and campaigns, and it's our product. It suits teams where the same few people handle trial emails and launches. You describe a workflow in plain words, and it lays out the steps and drafts each email for an owner to approve.

Berthside's request could be:

> When an account is created, welcome them. After a day, offer to build the map if it isn't ready. Stop when they pay.

A workflow can start from:

- An event your app sends through the API, which is on every plan
- An event that comes through Segment, from Growth
- A [Stripe](/integrations/stripe) event, also from Growth
- A filled-in form, or a name added to a list

Your developer can use the same API to send single emails, such as a receipt or a sign-in code. The log shows what happened to each one:

![A receipt designed in Claritia, the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

Know these points before you start:

- **Payment checks are branches.** Add a check for a Stripe payment ahead of an email, and anyone who has paid skips the rest.
- **Test the "is the map ready?" step early.** The workflow in this guide depends on it, so build it in the first week of your trial and confirm that it works with a test account.
- **Clerk and Auth0 aren't on our integrations page.** If you use one of them for logins, your own app can send the event after it creates the account.
- **Ask about failed payments first.** You can't connect Stripe during the trial, so ask us whether the Stripe event you want can start a workflow before you pick a plan.
- **In-app messages aren't included.** Claritia sends email, plus texts through your own Twilio account. For pop-ups inside your product, look at Customer.io or Userlist.

The advantage over an email-only tool shows when you launch something. The same plan covers the email, the posts and the page. Berthside's release of a waiting list for full weekends could run like this:

:::week
title: One feature launch, planned from one request
Tue | linkedin | Why full weekends lose bookings | 9:00
Thu | mail | The waiting list is live | 10:00
Thu | page | Waiting list landing page | Same day
Fri | x | How a canceled berth gets filled | 12:00
pop: check | You approve every piece | Nothing goes out before that
:::

Our guide to [agentic marketing](/blog/agentic-marketing) explains this way of working.

It also helps to learn what each new user wants before the first email goes out. A short survey right after signup can tell you:

:::banner picture
title: Would you like to ask new users what they came for?
text: You can change the questions to fit your own product.
button: Open the onboarding survey
link: /templates/saas-onboarding-survey
show: /assets/blog/ui/tpl-saas-onboarding-survey-cover.webp
:::

## FAQs about marketing automation for SaaS

### What is marketing automation in SaaS?

It's software that sends messages based on what people do in your product. Signing up, reaching a setup step and paying can each start, change or stop a series of emails.

### Which SaaS workflow should I build first?

Build the signup-to-paid workflow first, with three steps: a welcome, a check after 24 hours, and a price note three days before the trial ends. Add the others once you have watched people go through it.

### Do I need a developer for SaaS marketing automation?

Usually yes, for an hour or two. Someone has to send the events from your app. After that, whoever writes your emails can change the waits and the wording alone.

### Can I start SaaS marketing automation without app events?

Yes. Use the signup as the start and Stripe as the finish, with timed emails in between. You won't know who is stuck, so offer help to everyone on day two.

### How long should a SaaS trial workflow be?

As long as your trial, plus one or two days. Anything after that belongs in a separate, slower series for people who weren't ready.

### What should I measure in SaaS marketing automation?

Start with two numbers: the share of signups who reach your activation event, and the share who pay. If the first is low, improve the early help. If it's high and few people pay, review your price note.

## Get started with Claritia

A SaaS workflow is only as good as its signals. Once your app can report "they're set up" and "they've paid," the emails and the waits are straightforward to add.

Start with the signals table. Copy it, replace Berthside's six signals with your own, and ask whoever looks after your app: "Which of these do we already record?" Some of them may already be there.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days and draft the three-step version while you wait for the rest.

If you haven't sent much email before, read our [beginner's guide to email](/blog/email-marketing-for-small-business) first. It covers domains and lists, which need to be in place before any workflow goes live.
