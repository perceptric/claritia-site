---
title: Marketing Automation for SaaS: Workflows, Setup and Tools (2027)
description: Set up marketing automation for SaaS: the signals your app must send, a signup-to-paid workflow with every wait and check, and an afternoon test plan.
category: Workflows
kind: workflow
date: 2027-01-18
---

Marketing automation for SaaS is software that emails people based on what they do in your product. A new signup gets a welcome, someone who is stuck gets help, and a customer who has paid stops hearing about the trial.

Most teams begin with something simpler: a fixed series of trial emails that goes to everyone on the same days. It is quick to set up, but it treats every signup as the same person. By the second week of a trial, one person has finished the setup and uses the product daily, another closed the tab on the first evening and never came back, and a third has already paid. The fixed series sends all three the same price email. The first may find it useful, the second is asked to pay for something that never worked for them, and the third wonders whether the payment went through.

To treat these people differently, your email tool has to know which one is which. That information is inside your app, so your app has to send it. Once it does, one workflow of about five emails can look after most of your trials.

This guide is for small software teams with a developer who can spare an hour or two. It explains which signals your app should send, walks through a complete trial workflow, and covers what to send after someone pays. It then shows how to test everything in an afternoon and which tools can run it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe your trial in a sentence and see the workflow laid out, step by step.

## Key takeaways

- Set up your signals first. If your app doesn't report "this person is set up," no tool can treat that person differently.
- Split people by what they have done. Someone stuck on day four needs help, and someone who is set up and active is ready to hear the price.
- Check for a payment right before every email. This is the easiest way to avoid sending trial emails to a paying customer.
- Test the whole workflow with four pretend people, each on a different path.
- Expect to send about five emails for each signup.

## Data you need for SaaS marketing automation

An email tool can't see inside your product. It knows an address, and perhaps a name and a signup date, because those are what you gave it. Whether that person finished the setup, invited a colleague or hasn't logged in since Monday is recorded in your app's own database, and it stays there until your app passes it on.

Your app does this by sending signals. Developers often call them **events**: short messages that say who did what, such as "ines@example.com created an account." A trial workflow needs about six of them, from your app and your payment tool, and they do two different jobs:

- **Starters** begin a workflow. "A trial began" is a starter, because the welcome email goes out as soon as it arrives.
- **Facts** are stored until the workflow needs them. "The map is ready" doesn't send anything by itself. The workflow looks it up a day later, when it has to decide what to say.

The difference matters because teams tend to plan the starters and forget the facts. A starter is hard to overlook, since nothing gets sent without it. A missing fact causes no error at all. The emails go out on time, and everyone gets the same ones, because the workflow has nothing to tell people apart.

### An example: six signals for one trial

We'll use one example through the rest of this guide, with illustrative details. Berthside is an app for small marinas. It shows which berths are free and who has booked them, and its trial lasts 14 days. A new customer first draws the harbor by adding berths to a map, and can then take bookings for them. These are the six signals its trial workflow uses:

| Signal | Kind | Where it comes from | What can go wrong |
|---|---|---|---|
| Trial began | Starter | Your app, once the account is saved | It fires again when someone refreshes the page |
| Trial end date | Fact | Sent along with the first signal | You extend a trial and nobody updates it |
| Map is ready (five berths added) | Fact | Your app | Someone deletes their test berths later |
| First boat booked | Fact | Your app | A demo booking gets counted as a real one |
| How they joined (new account or invited) | Fact | Your app | It's missing, so staff get the sales emails |
| Payment went through | Starter and fact | Stripe | The card uses a different email address |

Four of the six are plain facts, and only one does nothing except start a workflow. The payment does both jobs. It starts the welcome for new customers, and it is also stored, so that the trial workflow can look it up and stop.

Here is what those facts make possible. Four people signed up for Berthside on the same day, and it is now day four of their trials:

:::board
title: Berthside trials on day 4
columns: Person | Map ready | First booking | Next email
Ines | -No map yet | -No booking | What got in the way?
Omar | +Map ready | -No booking | What got in the way?
Beth | +Map ready | +Booked | How to take bookings
Karl | +Map ready | +Booked | None, he has paid
pop: flow | Same day, different emails | The stored facts decide
:::

Ines and Omar haven't taken a booking, so both are asked what stopped them. Beth has, so she is shown how to take more. Karl has already paid, and the right email for him is none. Without the stored facts, the workflow would know only that all four signed up on the same day, and it would have to send them the same thing.

Six signals are enough for the trial. The workflows for paying customers add two more, a failed payment and a cancellation, which we cover further down.

It can be tempting to track every click while a developer is working on this. We'd avoid it, because each signal is something to maintain. When a button moves or a page is rebuilt, someone has to remember that a signal depended on it. Before you add one, answer two questions:

- Would we send a different email because of it?
- Who will notice if it stops arriving?

If you can't answer both, leave it out for now. You can add it later, when an email needs it.

### How to choose an activation event for a SaaS product

The most important fact in Berthside's table is "map is ready." It tells the workflow whether someone has reached the point where the product starts to be useful, which is called **activation**. Your product has a step like this too, and the trial workflow is built around it, so it's worth choosing with evidence.

The step you're looking for is one that most paying customers took early and most people who left never reached. You can find it in about an hour from your own accounts:

1. Open the accounts of your last 20 paying customers, and note what each had done by the end of day two.
2. Do the same for 20 people who left.
3. Look for the step that appears often in the first group and rarely in the second.

The second group is the one that people skip, and the comparison doesn't work without it. A step that every paying customer took looks important until you see that everyone who left took it as well. Berthside's comparison shows this:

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

All 20 paying customers confirmed their email, but so did 18 of the 20 who left, so that step says almost nothing about who will stay. Inviting a teammate separates the groups a little better. However, most paying customers hadn't done it by day two either, so it can't be what the product depends on. The map has the widest gap by far, with 17 people in one group and 4 in the other.

The result also makes sense for this product. Before the berths are in, Berthside is an empty screen. Afterward, it shows the whole harbor. If your numbers point to a step and you can't explain why it would matter to a customer, look at a few of those accounts again before you build on it.

Twenty accounts is a small sample, so treat the answer as a first guess and change it when you have more data.

***Pro tip:** Choose something a person can finish in one sitting. If the step needs a data import or a colleague's approval, look for a smaller one before it. Otherwise your first emails will ask for something people can't do yet.*

## Example of a SaaS trial workflow

With the signals in place, you can plan the workflow itself. A simple series is a list of emails with a day next to each. A workflow adds a question before nearly every email, and the answer decides what goes out, or whether anything does.

This is Berthside's. The table shows the main question at each step. Before every email after the welcome, the workflow also checks whether the person has paid, and stops if they have.

| When | It checks | If yes | If no |
|---|---|---|---|
| Right away | Nothing | Welcome, with one task: add five berths | |
| 24 hours later | Is the map ready? | Send nothing | Offer to build the map from a photo or a sketch |
| Day 4 | Is there a booking? | Show how to take bookings by phone and web | Ask what got in the way, in two plain lines |
| Day 8 | Has a teammate joined? | Send nothing | Explain why the dock staff will want a login |
| Day 11 | Have they paid? | Leave the workflow | Price, plan and what happens on day 14 |
| Day 15 | Have they paid? | Leave the workflow | One question: what was missing? |

The welcome has a single task because everything else depends on it. Someone who adds five berths has reached the activation event, and the rest of the product becomes easier to explain. A welcome that lists eight features leaves the reader to work out which one comes first.

Two of the results say "send nothing," and they matter as much as the emails. Someone whose map is ready doesn't need another email about maps. If they receive one anyway, they learn that your emails aren't about them, and they're less likely to open the one on day 11, which is the one you need them to read.

### What to send people who are stuck

The people in the "if no" column are the ones a workflow helps most, and the first of those emails goes out after 24 hours. Take Ines, who runs a 40-berth marina and closed the tab halfway through setup. A reminder to finish wouldn't help her much, because she knows it isn't finished. What stopped her is that adding 40 berths is slow work, so the most useful thing to offer is to do that work for her:

:::email
from: You at Berthside
subject: Send me a sketch and I'll set up your map
Hi Ines, adding the berths is the slowest part of setup, so I can do it for you.
Send me a photo of the plan on your office wall. A hand-drawn sketch works too. I'll add your berths and tell you when the map is ready.
button: Send my plan
:::

An offer like this takes some of your time for each person who accepts it. For a small product that is usually a good trade, because you see exactly where new customers get stuck, and someone who sends you a plan is showing that they still want the product to work.

If there is still no booking on day 4, the map was probably not the only problem. You can't know what the other one is, so the next email asks, and it can be very short:

> Hi Ines,
>
> I noticed there's no booking in Berthside yet. Was it a busy week, or did something get in the way?
>
> Reply with one line and I'll sort it out with you.

It has no button and no list of features, because the only thing it wants is an answer. A short question is easy to answer, and the answers often reveal problems that aren't visible in your data:

:::chat
Ines: My dock manager still writes everything in a paper diary. I can't switch without him.
You: That makes sense. Would it help if Berthside printed the day's bookings each morning?
Ines: It would. Can it do that?
You: Yes. I'll show you both how it works. It takes ten minutes.
:::

Nothing in Ines's account would have shown this. From the outside she looks like someone who lost interest, when in fact she wants to switch and has to bring a colleague with her. The signals tell you that a person is stuck, and only the person can tell you why.

### Match the gaps to when people need help

The waits in the table aren't arbitrary. Each email is timed for a moment when the person can act on it.

On the first day, people still have your app open and remember why they signed up, so there's no reason to interrupt them with offers of help. After 24 hours, someone who hasn't finished has probably stopped, and that's when help is useful. By day four they have had a chance to use the product in real work, so they can give you a proper answer about what got in the way. Day 11 leaves three days to talk to a manager or find the company card. If the price arrives on the last day, a person who would like to pay may simply not have enough time to arrange it.

If your trial isn't 14 days, keep the reasoning and change the days:

- **A seven-day trial:** send at hour 3, day 2, day 5 and day 8.
- **A 30-day trial:** keep the first two steps where they are, and spread out the rest. People get stuck in the first few days however long the trial is.

### Decide what makes the workflow stop

A workflow keeps running until something tells it to end. If you plan only the emails, it will continue to write to people whose situation has changed, and those are the messages that customers complain about. Four events should end it:

1. **They pay.** Run this check before every email after the welcome, because some people buy early. A common mistake is to check only at the end, on the assumption that nobody pays before the price email arrives.
2. **They reply.** A person from your team takes over, and the workflow waits or ends. It would be odd for Ines to discuss her dock manager with you in the morning and receive an automatic email in the afternoon. If your tool can't detect replies, agree on who removes people by hand.
3. **They unsubscribe** from marketing. They should still get receipts and password resets, so send those separately.
4. **They cancel or delete the account.** Your app needs to report this too. Nobody should be asked how the trial is going after closing the account.

## Workflows to set up after a customer pays

The trial workflow ends when someone pays, and in many small companies the emails end there too. The customer goes from several helpful messages in two weeks to nothing except receipts, at the moment when they've just committed to your product.

Three short workflows cover this period: a welcome, a reminder when a card fails, and a goodbye. They start from payments and cancellations, so they need less from your app than the trial does.

### 1. Welcome a new customer with one useful step

Wait an hour after the payment, then send one email with the next useful step and the name of a person to ask. The hour keeps it apart from the receipt, which Stripe or your app usually sends right away. For the same reason, leave the receipt details out of it.

The step should make the product part of the customer's normal week. A customer who has only set things up could still go back to the old way of working. For Berthside, the next step is printing a sign for the dock with the booking link on it:

:::email
from: You at Berthside
subject: Your next step: print your dock sign
Hi Ines, thank you for choosing Berthside. Here is the one thing to do this week.
This sign carries your booking link. Visiting boats can scan it and book their own berth, even when your office is closed.
button: Print my dock sign
:::

Printing a sign is a small task, but its effect lasts. Once the sign is up, bookings arrive through Berthside without anyone at the marina having to remember to use it.

### 2. Treat a failed payment as a small chore

Cards expire all the time. A failed payment is therefore usually a customer who wants to keep paying and hasn't noticed that the card ran out. If you write to them as though they were avoiding the bill, you worry someone who did nothing wrong. Keep the tone calm and the action clear. Three emails are enough:

- **The same day:** a short note with a link to update the card.
- **Day three:** the same link, and what happens if nothing changes.
- **Day seven:** the date the account will pause, and a person to write to.

Each email adds one piece of information, and the consequence appears only when it becomes relevant. The wording should match. Both versions below are about the same expired card:

:::compare
left: Causes alarm
right: Explains what to do
"URGENT: payment failed" | "Your card has probably expired"
"Your account is at risk" | "Nothing changes until next Friday"
Comes from a no-reply address | Comes from a person who will answer
:::

The version on the right tells the customer what probably happened, how long they have and who to ask. The version on the left tells them only that something is wrong.

Before each of the three emails, check whether a payment has gone through since the last one. A customer who updated the card on day one shouldn't get a warning on day three about a bill they have already settled.

### 3. Make it easy to leave

When a customer cancels, send one email. It has three jobs:

- Confirm the end date
- Explain how to export their data
- Ask one question about why they are leaving

The first two are what the customer needs, and they come first because the third is a favor to you. Avoid adding an offer to win them back. They've made a decision, and an email that argues with it makes them less likely to answer your question.

After that, send nothing for at least 60 days. A marina that closes for the winter may cancel in October and need the same software in spring, and it will remember how you handled the goodbye.

## How to handle SaaS accounts with several users

So far we've treated one signup as one person. In business software, one account often includes several people, and they don't all have the same questions. This is how it looks at Ines's marina:

:::board
title: One marina account, three people
columns: Person | Their question | What Berthside sends
Ines, office manager | Does it work for us? | #Trial workflow
Her dock manager | What do I click? | #Invited welcome
The marina's owner | What does it cost? | #Price note, forwarded by Ines
pop: users | One trial, one workflow | Only Ines created the account
:::

Problems start when a workflow treats each new login as a new trial. Ines invites her dock manager and four seasonal staff, and all of them enter the trial workflow. On day 11, five people who have no say in the purchase receive the price, and Ines may have to explain to them why the marina is being asked for money.

A simple rule avoids this in most small products: send trial emails to the person who created the account, and give invited people one short welcome without prices. The signal that makes it work is "how they joined." It sends the two groups down different paths, and it has a second use, because it tells the day-8 check whether a teammate has joined.

The marina's owner doesn't have a login, so your workflow can't reach that person at all. Ines will forward the price note, which is a good reason to write it so that someone who has never seen the product can understand it.

If most of your customers are teams of ten or more, choose a tool that understands companies as well as people. With that many users in one account, you'll want to ask questions about the company as a whole, such as whether anyone there has taken a booking. Userlist, covered below, is built around that idea.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and have a welcome for each of those people drafted this afternoon.

## How to test a SaaS marketing automation workflow

You can't judge a workflow by reading it. The steps look correct on the screen, and the mistakes appear only when a person takes a path you didn't think about. The way to find them is to be that person before your customers are.

Create four accounts with addresses you own, shorten every wait to a few minutes, and act out each role. It usually takes an afternoon. Ask the person who answers support messages to help, because they know how customers really behave.

| Pretend person | What you do | What should arrive |
|---|---|---|
| The keen one | Set up the map, take a booking, invite someone, pay on day 5 | Welcome, the bookings tip, then the first-payment note |
| The stuck one | Sign up and close the tab | Every "no" email, five in all after the welcome |
| The early buyer | Pay within an hour | Welcome and the first-payment note only |
| The invited one | Join from an invitation | One short welcome, no prices |

Write down the third column before you start, then compare it with what arrived. It's much harder to notice a missing email if you decide afterward what you were expecting.

The early buyer is the most important of the four, because this test finds a very common mistake. Suppose your result looks like this:

:::board
title: Test 3, the early buyer
columns: Email received | In the plan | Result
Welcome | Expected | +Correct
First-payment note | Expected | +Correct
Offer to build the map | Not expected | -Sent by mistake
What got in the way? | Not expected | -Sent by mistake
pop: flag | Fix this first | Check for a payment before every email
:::

The two correct emails show that the payment signal arrived. The two mistakes show that the trial workflow never looked at it, because it checks for a payment only at the end. The solution is to add the same check before each email. If you hadn't tested this path, the first people to find the problem would have been the customers who liked your product enough to pay on the first day.

Keep the four accounts, because a workflow that works today can break when something around it changes. Run the tests again whenever you:

- Rename a plan or change a price
- Change the trial length
- Move something in the signup

***Pro tip:** Many inboxes ignore anything after a plus sign, so you+keen@yourcompany.com and you+stuck@yourcompany.com can both arrive in your own mailbox. Test one first, because some signup forms refuse the plus.*

## Common problems with SaaS marketing automation

A test with four accounts covers the paths that people take. It won't show every problem with the signals themselves, because those often appear only with real traffic. Most of them happen where two systems exchange data, and a signal goes missing or arrives twice:

- **The same signal arrives twice.** Apps often retry when a connection drops, so your email tool may hear about one trial two times. Make sure a second "trial began" for the same person doesn't restart the welcome.
- **The signal has no email address.** When people sign up through Google or a company login, the address may be saved a second later than the account. If the signal leaves too early, the workflow has nobody to write to. Send it once the address is there.
- **A trial is extended.** You add a week for a customer who asked, and the workflow still says "three days left." If the emails count days from the signup, they can't know about the change. Pass the trial end date as a detail, so you can update it.
- **Existing users get the welcome.** Importing 2,000 old users can look like 2,000 new signups. Switch the workflow on after the import, or limit it to accounts created from today.
- **A plan is renamed.** Emails with the old price keep going out for months, because nobody remembers that the price was written in them. Link to your pricing page, so there is only one place to change.

To catch most of these, review the first 20 people who go through the workflow. Open each person's history and check that the emails match what they had done. When all 20 look right, you can stop checking every morning.

## How many emails SaaS marketing automation sends

Plan for about five emails for each signup. You need this number if your tool charges by volume, and it's also a check on yourself: if your own total is much higher, you may be writing to people more often than they want.

Here is how the figure comes about. Suppose Berthside gets 120 signups in a month. Everyone gets the welcome. Each later email goes to fewer people, because its check leaves out those who have already paid or don't need it:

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

Divided by 120 signups, 613 emails is just over five each. A person who is stuck throughout gets more than that, and one who buys in the first hour gets two.

The workflow is rarely what fills your sending limit, though. If Berthside also sends a product update to 1,500 people twice a month, that adds 3,000 emails, and the total becomes 3,613:

:::chart
title: Where Berthside's 3,613 emails go in a month
unit:
Trial and payment emails: 613
Two product updates: 3,000
:::

More than four fifths of the volume comes from two ordinary newsletters. This is useful to know when you compare prices, because the size of your update list will affect the bill more than the number of steps in your workflow. Berthside's total fits within the 10,000 emails on Claritia's smallest plan. To calculate your own, you need four numbers:

- Your signups in a normal month
- The share who are stuck after a day
- The number who pay, and roughly when
- How many people get your product updates

## The best marketing automation tools for SaaS

Any of the four tools below can run a workflow like Berthside's. They differ in what else they do, so the choice depends on what you need besides trial emails. If the answer is nothing, Loops is the easiest place to start. The others earn their price when you need more channels, company accounts or launch marketing.

We read these pricing pages on December 22, 2026:

| Tool | Best when | Price a month |
|---|---|---|
| [Loops](https://loops.so/pricing) | You want one tool for product, marketing and receipt emails, and nothing else | Free to 1,000 contacts and 4,000 emails; from $49 for up to 5,000 contacts |
| [Customer.io](https://customer.io/pricing) | You also need push, texts or messages inside the app | Pay as you go; its own example with 50,000 emails comes to $163 |
| [Userlist](https://userlist.com/pricing/) | You sell to companies with many users each | $149 for up to 10,000 users, as we read the page |
| [Claritia](/pricing) | You also need launch posts, forms and landing pages | $49 for 10,000 emails, with no contact limit |

[Loops](https://loops.so/) is an email platform for software companies, with marketing, product and receipt emails in one place. It's free while your list is small, and Berthside's 3,613 emails would stay under its free limit of 4,000. The 1,500 people who receive the updates wouldn't fit, however, because the free plan stops at 1,000 contacts.

It also has a feature that suits trial emails well. You can set a rule on a workflow, such as "still on trial," and Loops removes anyone who stops matching it. That does the work of the payment checks described above, without adding one before each email.

[![The Loops homepage, an email tool made for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

The other three each do something Loops doesn't, and each has a drawback to weigh:

- **Customer.io** is a messaging platform that adds push, texts and in-app messages to email. It's a good fit when people use your product on a phone, or when a message is more useful inside the app than in an inbox. You buy credits first, and sending pauses if they run out, so someone has to watch the balance.
- **Userlist** is an email automation tool for software companies that groups users by company. That helps with accounts like the marina's, where three people share one trial. It costs $149 from the first user, which is a lot for a product with 50 accounts.
- **Claritia** is an agentic marketing platform that covers launches as well as trials. It's useful when the people who write the trial emails also announce new features. It has no in-app messages, so you would need another tool for those.

If you would rather build the logic yourself and only need delivery, a sending API costs less. Your own code then decides who gets what, and the API delivers it. Our [Resend pricing guide](/blog/resend-pricing) covers one of them.

## How to set up SaaS marketing automation in Claritia

[Claritia](/solutions/saas) is an agentic marketing platform for email, social posts, forms and campaigns, and it's our product. It suits teams where the same few people handle trial emails and launches. You describe a workflow in plain words, and it lays out the steps and drafts each email for an owner to approve.

Berthside's request could be:

> When an account is created, welcome them. After a day, offer to build the map if it isn't ready. Stop when they pay.

That sentence contains a starter, a wait, a fact to check and a reason to stop, which is everything the first part of the workflow needs. The starter still has to come from somewhere. A workflow in Claritia can start from:

- An event your app sends through the API, which is on every plan
- An event that comes through Segment, from Growth
- A [Stripe](/integrations/stripe) event, also from Growth
- A filled-in form, or a name added to a list

For most teams the first option is enough to begin with, and it works during the trial. Your developer can use the same API to send single emails, such as a receipt or a sign-in code. The log shows what happened to each one:

![A receipt designed in Claritia, the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

There are a few points to know before you start:

- **Payment checks are branches.** Add a check for a Stripe payment ahead of an email, and anyone who has paid skips the rest.
- **Test the "is the map ready?" step early.** The workflow in this guide depends on it, so build it in the first week of your trial and confirm that it works with a test account.
- **Clerk and Auth0 aren't on our integrations page.** If you use one of them for logins, your own app can send the event after it creates the account.
- **Ask about failed payments first.** You can't connect Stripe during the trial, so ask us whether the Stripe event you want can start a workflow before you pick a plan.
- **In-app messages aren't included.** Claritia sends email, plus texts through your own Twilio account. For pop-ups inside your product, look at Customer.io or Userlist.

If trial emails are all you need, Loops costs less to begin with. The advantage of Claritia shows when you launch something, because a launch needs more than an email. People have to hear about the feature, read what it does and have somewhere to sign up. In Claritia, one plan covers the email, the posts and the page. When Berthside releases a waiting list for full weekends, the week could look like this:

:::week
title: One feature launch, planned from one request
Tue | linkedin | Why full weekends lose bookings | 9:00
Thu | mail | The waiting list is live | 10:00
Thu | page | Waiting list landing page | Same day
Fri | x | How a canceled berth gets filled | 12:00
pop: check | You approve every piece | Nothing goes out before that
:::

The first post explains the problem two days before the feature is announced, and the last one shows the feature in use. Our guide to [agentic marketing](/blog/agentic-marketing) explains this way of working.

It also helps to learn what each new user wants before the first email goes out. Your signals show what people do, and a short survey right after signup can tell you what they came to do:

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

It should last as long as your trial, plus one or two days for a final question. Anything after that belongs in a separate, slower series for people who weren't ready.

### What should I measure in SaaS marketing automation?

Start with two numbers: the share of signups who reach your activation event, and the share who pay. If the first is low, people aren't getting far enough to judge the product, so improve the early help. If the first is high and few people pay, review your price note.

## Get started with Claritia

A SaaS workflow is only as good as its signals. Once your app can report "they're set up" and "they've paid," the emails and the waits are straightforward to add, and you can change them later without a developer.

Start with the signals table. Copy it, replace Berthside's six signals with your own, and ask whoever looks after your app: "Which of these do we already record?" Some of them may already be there, and the rest are a short, clear list for your developer.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days and draft the three-step version while you wait for the rest.

If you haven't sent much email before, read our [beginner's guide to email](/blog/email-marketing-for-small-business) first. It covers domains and lists, which need to be in place before any workflow goes live.
