---
title: Resend vs SendGrid: Pricing, Features and Limits (2027)
description: Resend and SendGrid cost nearly the same for app email. See how they differ on limits, setup, teams and newsletters in 2027, with a clear pick for each case.
category: Email API
kind: versus
logos: /assets/logos/resend.svg, /assets/logos/twilio.svg
date: 2027-01-21
---

Resend and SendGrid cost almost the same for app email: they are five cents apart at 50,000 emails a month. The choice comes down to your team, your volume, and what you want to happen when you reach a limit.

[Resend](https://resend.com/) is an email service for developers, covering app emails and newsletters. It suits small teams building something new, because its free plan has no end date and setup is quick.

[SendGrid](https://www.twilio.com/en-us/sendgrid) is Twilio's email service, with an API for your app and a separate product for newsletters. It suits companies that send hundreds of thousands of emails a month or need separate accounts for many customers.

Both do the same basic job. Your app needs to send a receipt, a sign-in code or a booking confirmation, and sending these reliably yourself is hard work, so the app hands each message to a service that delivers it. On a normal day you wouldn't notice which of the two you had picked. The differences show up later, when you reach the end of your plan, when a large customer asks about security, or when someone wants to send a newsletter as well. By then, moving means changing code that already works.

This comparison covers those moments one by one: price, setup, limits, deliverability, newsletters and sending for many customers. It ends with a recommendation for each case.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if you'd like your app emails and newsletters to come from one place.

## Key takeaways

- At 50,000 emails a month, [Resend](https://resend.com/pricing) costs $20 and [SendGrid](https://www.twilio.com/en-us/products/email-api/pricing) costs $19.95.
- Resend is free for your first 3,000 emails a month, with no end date. SendGrid's trial lasts 60 days.
- Resend stops at your limit unless you turn on extra emails. SendGrid keeps sending and bills you for them.
- SendGrid's Pro plan includes your own IP address. On Resend it costs $30 more, on the Scale plan.
- For newsletters, Resend charges by contact with unlimited sends. SendGrid limits both contacts and emails.

All prices were read on December 22, 2026, except Claritia's, which are from December 29.

## Resend vs SendGrid comparison

The table below puts the two side by side. The prices nearly match, so the rows under them matter more. Two terms need explaining first. Your **own IP address**, also called a dedicated IP, is an internet address nobody else sends from. **Single sign-on** lets your staff log in with their company account.

| | Resend | SendGrid |
|---|---|---|
| Best for | New apps, small developer teams | High volume, many sub-accounts |
| Free | 3,000 a month, 100 a day | 100 a day for 60 days |
| 50,000 emails | $20 | $19.95 |
| 100,000 emails | $35 | $34.95 |
| 1,500,000 emails | $825 | $799 |
| Your own IP address | $30 extra, on Scale | Included on Pro |
| Past your limit | Stops, unless you allow extras | Keeps going, billed next month |
| Single sign-on | An extra on Scale | Included on Pro |
| Email history you can look up | 30 days | 3 days on Essentials, 7 on Pro |
| Newsletter plan | From $40, unlimited sends | From $15, sends limited |

One row that is easy to pass over is the email history. When a customer writes to say that a receipt never arrived, you look it up in the log to see what happened. If the customer waits a week before asking, you can still find the record in Resend. On SendGrid's Essentials plan, you can only search the last three days.

"App email" means the messages your software sends when someone does something. We'll follow one example through this comparison, and its details are illustrative. Two founders are building court-booking software for tennis clubs. Four clubs use it so far, and the app emails every player who books:

:::email
from: Your booking app
subject: Court 2 is yours, Saturday at 10:00
Hi Priya, your court is booked for one hour.
If your plans change, please cancel by Friday evening so someone else can play.
button: Move or cancel
pop: bolt | Sent by the app | Nobody at the club has to press send
:::

An email like this is part of the product. If it doesn't arrive, Priya can't be sure that she has a court, so the founders need a service they can depend on more than they need a long list of features.

## Resend vs SendGrid pricing

Price is a tie for most teams. The difference is five cents at 50,000 emails and at 100,000, and only $26 at 1.5 million. You could choose either one and never notice it on the bill.

What you get for the money does differ. At 100,000 emails, each company sells two plans, and the two pairs line up almost exactly:

| At 100,000 emails | Lower plan | Higher plan |
|---|---|---|
| Resend | Pro, $35 | Scale, $90 |
| SendGrid | Essentials, $34.95 | Pro, $89.95 |

**On the lower plans, Resend gives your team more room.** You can use ten domains, and its pricing page doesn't charge by seat. SendGrid's Essentials allows one more teammate besides you. For the two founders that is just enough, and the first person they hire would be the one without a login.

**On the higher plans, SendGrid includes more.** Pro comes with a dedicated IP and single sign-on. Resend sells them as extras on Scale, at $30 and $150 a month. The two plans look the same price until you need both, and then the same setup costs $270 on Resend against $89.95:

:::chart
title: 100,000 emails a month with your own IP and single sign-on
unit: $
SendGrid Pro: 89.95
Resend Scale with both extras: 270
:::

You may never need either one. Most small companies don't, and in that case the gap means nothing. The usual reason to need single sign-on is a large customer whose security team requires it before they sign a contract. If you sell to companies of that size, include the $270 in your comparison from the start.

The tennis app is a long way from that. Four clubs send few enough emails to stay under 3,000 a month and 100 a day, so on Resend's free plan the founders pay $0 while they find their first customers. SendGrid's daily allowance is the same, but it ends after 60 days, and from then on they'd pay $19.95 a month for a product that may not have earned anything yet.

## How easy they are to set up

Resend is faster to start with, and SendGrid takes longer to learn. Any developer can handle either one, so this is a question of how much time you have rather than how skilled you are.

**Resend** takes three steps to a first email. You add your domain, copy a key into your app, and send:

:::steps
title: Your first email with Resend
globe | Add your domain | The address your emails come from
lock | Copy a key | It works like a password for your app
send | Send | With a few lines of code
:::

You can also build your emails in React, a popular way of making web pages. If your app already uses it, your team designs the emails with tools it knows, and the booking confirmation can use the same colors and parts as the app itself.

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

**SendGrid** is well documented too, with helper libraries for most programming languages. It has grown over many years and serves very different kinds of companies, so there are more settings to learn before you find your way around. Many of them exist for large senders. If you become one, you'll be glad they're there, but a small team has to work out which ones it can ignore. Allow extra time for that.

## What happens when you reach the Resend or SendGrid limit

This is the largest practical difference between the two. When you've used all the emails in your plan, Resend stops sending. SendGrid continues and bills you.

It sounds like a small billing detail, but consider when it happens. You're most likely to reach the limit in an unusually busy month, and that is when your customers are waiting for the most emails.

**With Resend,** sending stops at your monthly limit until an admin [turns on pay-as-you-go](https://resend.com/docs/knowledge-base/account-quotas-and-limits). The rules are:

- Blocked emails return an error to your app, and they aren't sent later
- With pay-as-you-go on, you can send up to five times your plan
- On Pro, each extra 1,000 costs $0.90

**With SendGrid,** extra emails go out and the charge lands on your next invoice. That is safer in an emergency, but it carries the opposite risk. If a bug makes your app send the same email thousands of times, those go out too, and you may learn about it from the bill. Set a usage alert, so you hear about a jump on the day it happens.

Here is what the difference would mean for the tennis app. Suppose it has grown onto a paid plan and has 100 emails left this month. It rains on Saturday, every club cancels, and the app has to tell 250 players:

:::board
title: 250 cancellations, 100 emails left
columns: Cancellation emails | Resend, extras off | SendGrid
First 100 | +Resend sends | +SendGrid sends
Next 150 | -Resend fails | +SendGrid sends
Charge for the extras | None on Resend | SendGrid's next invoice
pop: flag | 150 players aren't told | Some will drive to a closed court
:::

On Resend's Pro plan, those 150 emails would have cost about 14 cents. The founders didn't save that money on purpose. They had simply never turned on the setting, and the players paid for it with a wasted trip.

One small habit prevents the problem with each tool:

- **If you pick Resend,** turn on pay-as-you-go the day you upgrade.
- **If you pick SendGrid,** check your usage once a week.

The setting covers only one reason that an email can fail, though. Either service can also have a short outage, and your own connection can drop. What your code does with a failed email therefore matters just as much, and you control that with either tool:

:::compare
left: An app that loses emails
right: An app that recovers them
Sends once and ignores the error | Saves every failed email in a list
Nobody on the team is told | An alert goes out after a few failures
The player finds out at the court | The app tries again a few minutes later
:::

The app on the right would have handled the rainy Saturday even with pay-as-you-go turned off. The 150 failed emails would be in the list, someone would get an alert, and they'd go out as soon as the setting was changed.

***Pro tip:** Build the retry before you launch. Resend doesn't retry a blocked email, and the same code covers a short outage at either company.*

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send your first receipt and your first newsletter in the same brand.

## Deliverability

Sending an email and having it arrive in the inbox are two different things. Deliverability is the share of your email that lands there and not in spam. Many people hope that one service will be clearly better at this. We have no fair data to name a winner, and most of the result depends on you: your domain setup, how clean your list is and what you send.

The domain setup comes first. Anyone can type your address into the "from" line of an email, so inboxes look for proof that a message really came from you. The proof is three short lines in your domain's settings, called SPF, DKIM and DMARC. Both tools support all three. Set them up before you send to customers.

After that, your reputation depends on how people and inboxes react to your emails, and both companies publish rules about it. Resend asks you to keep bounces (emails that can't be delivered) under 4 percent, and spam reports under 0.08 percent. The second limit is stricter than it looks. This is what both mean for 50,000 emails, with an illustrative month beside them:

:::board
title: A month of 50,000 emails against Resend's limits
columns: What Resend checks | Limit | This month | Status
Bounces, under 4% | 2,000 at most | 600 so far | +Fine
Spam reports, under 0.08% | 40 at most | 52 so far | -Too high
pop: bell | 52 reports are too many | That's about one email in 960
:::

This sender could have 2,000 emails bounce without breaking the rule, but only 40 people may press the spam button. A single newsletter that readers didn't expect could be enough. That's a good reason to keep newsletters and app emails apart, so that a mistake in one doesn't stop the other. Three habits help with either tool:

- **Split your sending.** Use different subdomains for app emails and newsletters, such as mail.yourapp.com and news.yourapp.com. A poor newsletter is then less likely to hurt your sign-in codes.
- **Check addresses as people type them,** so typos don't become bounces.
- **Remove addresses that bounce** right away, before you write to them again.

## Newsletters

Sooner or later, someone will want to tell all your users about a new feature. This is a different job from app email, and both companies sell a separate plan for it.

The two plans count in different ways. Resend charges for the number of contacts and lets you write to them as often as you like. SendGrid sets a limit on contacts and another on emails. As a result, Resend suits a small list that you write to often, and SendGrid suits a large list that you write to now and then:

| Contacts | Resend Marketing | SendGrid Basic | SendGrid Advanced |
|---|---|---|---|
| 10,000 | $80 | $25 | $60 |
| 50,000 | $250 | $120 | $250 |
| 100,000 | $450 | $200 | $450 |

Basic is the cheapest option in every row, and for some lists it's the right one. Check two limits before you choose it:

- **How often you write.** SendGrid's smallest Basic plan has 15,000 emails for 5,000 contacts, which is three each per month. A weekly newsletter needs four or five, so it won't fit.
- **Automation.** Basic has none, so a welcome email that goes out by itself requires Advanced.

If either of these rules out Basic, compare Resend with Advanced instead. At 10,000 contacts, Advanced is $20 cheaper. At 50,000 and 100,000, the two cost the same. Our guides to [Resend's prices](/blog/resend-pricing) and [SendGrid's prices](/blog/sendgrid-pricing) cover every tier.

[![Twilio SendGrid's homepage](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

## Sending for many customers

Some products send email on behalf of the businesses that use them. The tennis app is one: its emails go to the players of Riverside Tennis, and the club would like them to look as though they came from the club. This raises two questions, about reputation and about addresses.

The first is what happens when one customer behaves badly. If they all send through one account, a club that emails an old list and collects spam reports can harm the delivery of every other club. SendGrid's Pro plan has sub-accounts, which keep each customer's sending and reputation apart. For a product that sends on behalf of hundreds of businesses, that separation is worth paying for, and it makes SendGrid the stronger choice.

With fewer customers, the second question decides the price. Each customer may want email to come from its own address, and every address on a different domain counts toward your limit. On Resend, the steps are:

- **Up to 3 domains:** the free plan.
- **Up to 10 domains:** Pro, from $20 a month.
- **More than 10:** Scale covers 1,000 domains, from $90. Resend also sells 100 more domains for $20 a month, so price that option before you move to Scale.

Many customers won't mind which address you use, so ask before you plan for the worst case. You can add the question to a form such as our [new customer onboarding survey](/templates/saas-onboarding-survey). The tennis app's four clubs answer like this:

:::board
title: Which address should your reminders come from?
columns: Club | Answer | Domains needed
Riverside Tennis | Our own address | 1 domain
Oak Hill Courts | Yours is fine | None
Northgate Club | Yours is fine | None
Lakeside Tennis | Our own address | 1 domain
The booking app | Its own address | 1 domain
pop: globe | 3 domains in total | The free plan still covers them
:::

Two clubs want their own address and two don't care, so the app needs three domains and can stay on the free plan. If all four had asked for their own, it would need five domains and Resend Pro. One question on a form is worth $20 a month here.

## Which should you choose, Resend or SendGrid?

Choose Resend for most small teams, and SendGrid for most large senders. The sections above come down to a few situations, and the first one that describes you is usually the answer:

- **You're launching something new:** Resend. The free plan lasts as long as you're small, and setup takes three steps.
- **Your team already builds in React:** Resend, because you can design emails the way you design the app.
- **You already use Twilio for texts:** SendGrid keeps it on one bill.
- **You send over 100,000 a month and want your own IP:** SendGrid Pro includes it.
- **You send for many separate customers:** SendGrid, for its sub-accounts.

The two founders are in the first situation, so they start on Resend's free plan. They also decide when to look at the question again: once more than three domains are in use, and once more as they get near ten. Those are the points where their price changes, so there's no need to think about it in between.

### Mailgun as an alternative to Resend and SendGrid

If your product needs many domains early on, there's a third service to price. [Mailgun](https://www.mailgun.com/pricing/) is an email sending service for developers. It's free for 100 emails a day, then $15 for 10,000 a month or $35 for 50,000.

At 50,000 emails, that is more than Resend or SendGrid. In return, the $35 plan covers 1,000 domains. Resend's plan with that many costs $90, so Mailgun can be the cheaper of the two if most of your customers want their own address.

## Claritia as an alternative to Resend and SendGrid

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

[Claritia](/) is an agentic marketing platform that writes and sends your emails, social posts and forms, and it can send your app's receipts and codes too. It's ours. It suits companies where a developer and a marketer both send email from the same brand.

Resend and SendGrid are made for developers first. That works well until someone who doesn't write code has to use them. A marketer who wants to announce a feature also needs posts to go with the email and a form where people sign up, so you add more tools around the first one, and the brand has to be set up again in each. Claritia covers both sides:

- **Your app** sends receipts and codes with one call
- **Your marketer** runs [emails](/platform/email), posts and campaigns in the same brand
- **Everyone** gets a login on a paid plan, at no extra charge

The receipt your app sends and the newsletter your marketer writes then look like they come from the same company, and both appear in the same place:

![A receipt template in Claritia beside a log showing which emails were opened](/assets/blog/ui/ui-email-transactional.webp)

If you work with an AI assistant, you can connect it to Claritia and ask how an email did. The founders' question might look like this, with illustrative numbers:

:::chat
You: How did the winter league email do?
Assistant: It went to 420 players. 189 opened it, which is 45 percent, and 38 clicked through to sign up.
You: Draft a reminder for next week. I'll read it before it goes.
:::

Growth costs $59 a month with 10,000 emails, and for 50,000 you need Pro, at $199. That is about ten times what an API alone costs at that size, so it only makes sense if you use the rest. If you need email for your app and nothing else, choose Resend or SendGrid.

## FAQs about Resend vs SendGrid

### Is Resend better than SendGrid?

For a new project or a small developer team, usually. SendGrid is stronger for very high volume and for platforms that need many sub-accounts.

### Does SendGrid have a free plan?

No. It has a 60-day trial with 100 emails a day. After that, paid plans start at $19.95 a month for app email.

### Is it hard to switch from SendGrid to Resend?

It's usually a small job for a developer. You verify your domain, change the sending code and move your templates. Run both for two weeks, so you can go back if something looks wrong.

### Can I use Resend and SendGrid together?

Yes. Some teams keep one as a backup in case the other has trouble. Maintaining both takes extra work, so save it for apps where a missed email is serious.

### Do I need a dedicated IP address with Resend or SendGrid?

Probably not. It helps once you send large amounts on a steady schedule. With low or uneven volume, a shared address often does better, because other senders keep it active.

## Get started with Claritia

Resend is the better start for a small, new product. SendGrid is worth its longer setup when you send at high volume or on behalf of many customers.

Find the line in the list above that describes you, then send yourself a real receipt today. One test email shows you the setup, the template and the log in a single pass, and it will tell you more about how the tool feels than another comparison will.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days if your app and your newsletter ought to share a home.
