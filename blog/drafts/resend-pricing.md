---
title: Resend Pricing 2027: Plans, Limits and Costs
description: What Resend costs in 2027 for app emails and newsletters, how its two plans add up, what happens at each limit, and which plan fits how much you send.
category: Email API
kind: price
logos: /assets/logos/resend.svg
logo: /assets/logos/resend.svg
name: Resend
date: 2027-01-08
---

Resend is an email service for developers. It costs nothing for up to 3,000 app emails a month, and $20 a month for 50,000. Newsletters run on a second plan with its own price: free for 1,000 contacts, and then $40 a month for up to 5,000. Many products need both, so your real cost is usually the two added together.

The limits matter as much as the prices. When you reach one, Resend stops sending unless you've told it to continue. For a newsletter that would be an inconvenience. For an app it's more serious, because the email that fails could be the sign-in code a customer is waiting for, and that customer can't use your product until it arrives.

This guide explains what each plan costs, how the two add up for a real product, what happens at every limit, and which setting to change on your first day. It then covers the smaller charges, when Resend is worth the price, and how it compares with our own product.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send receipts, newsletters and social posts from one plan.

## Key takeaways

- [Resend](https://resend.com/pricing) sells two separate plans: Transactional, for the emails your app sends, and Marketing, for newsletters and announcements.
- Transactional is priced by the email: free for 3,000 a month, $20 for 50,000 and $35 for 100,000.
- Marketing is priced by the contact, with unlimited sends: free for 1,000 contacts, $40 for 5,000 and $80 for 10,000.
- The free plan stops at 100 emails a day. A new app often meets that limit before the monthly one.
- Sending past your limit is off until an admin turns it on. Until then, extra emails fail and are not sent later.

All prices come from Resend's own site, in US dollars. We read them on December 22, 2026.

## How much does Resend cost?

Resend costs from $0 to $650 a month for up to a million app emails, plus $0 to $450 a month for newsletters to as many as 100,000 people. There are two prices because Resend splits email into two kinds:

- **Transactional email** is what your app sends because someone did something: a receipt, a sign-in code or a password reset. It goes to one person, who is usually expecting it.
- **Marketing email** goes to a list of people at once: a monthly update or a launch announcement. You decide when it goes out.

Before you can work out your cost, you need to know which kind each of your emails is. We'll use one example for the rest of the guide. The app is illustrative, and the prices are real. Three founders run an app that helps roommates split their bills. Sorted by plan, its emails look like this:

:::board
title: Which plan each email belongs to
columns: Email | Who receives it | Plan
Sign-in code | One person logging in | #Transactional
Payment reminder | One roommate who owes money | #Transactional
Receipt | One person who paid | #Transactional
Dark mode announcement | Everyone on the list | #Marketing
pop: users | One person or a whole list? | The answer tells you the plan
:::

The first three emails are sent one at a time, each because of something that happened in the app. Only the announcement goes to everyone. This is why most products end up with both plans: they start with app emails, and sooner or later they have news to share with all their users.

### 1. Transactional plans are priced by the email

For app emails, you choose a monthly number and pay a flat price for it. It doesn't matter how many users you have, only how many emails they cause:

| Plan | Emails a month | Price | Extra emails | Domains |
|---|---|---|---|---|
| Free | 3,000 (100 a day) | $0 | None | 3 |
| Pro | 50,000 | $20 | $0.90 per 1,000 | 10 |
| Pro | 100,000 | $35 | $0.90 per 1,000 | 10 |
| Scale | 100,000 | $90 | $0.90 per 1,000 | 1,000 |
| Scale | 200,000 | $160 | Less at higher volume | 1,000 |
| Scale | 500,000 | $350 | Less at higher volume | 1,000 |
| Scale | 1,000,000 | $650 | Less at higher volume | 1,000 |

The 100,000-email level appears twice, at $35 on Pro and $90 on Scale, and it's easy to pick the wrong one. Both send the same number of emails. The extra $55 a month buys three things:

- Room for 1,000 sending domains, where Pro has 10
- A Slack channel with Resend's team
- The option to add your own IP address, which is the internet address your mail is sent from

These are useful to a company that sends email for hundreds of other businesses. The bill-splitting app sends from one domain, so it would pay $55 for things it never touches. If you need none of the three, choose Pro. Scale is worth another look when you send well over 100,000 emails a month.

### 2. Marketing plans are priced by the contact

For newsletters, the calculation is the other way around. The size of your list sets the price, and you can write to it as often as you like:

| Contacts | Price a month | Sends |
|---|---|---|
| 1,000 | Free | Unlimited |
| 5,000 | $40 | Unlimited |
| 10,000 | $80 | Unlimited |
| 25,000 | $180 | Unlimited |
| 50,000 | $250 | Unlimited |
| 100,000 | $450 | Unlimited |

Whether this is good value depends on how often you write. With 5,000 contacts, you pay $40 a month. If you send a letter every week, that's about $10 for each one. If you send four times a year, you pay $480 over the year for four emails, which is $120 for each one. The list costs the same in a month when you send nothing.

Keeping the two plans apart also has an advantage. Newsletters don't count toward your transactional emails, so a large announcement can't use up the allowance that your password resets depend on.

[![Resend's homepage, an email service for developers](/assets/blog/tools/resend.webp)](https://resend.com/)

## Examples of Resend monthly costs

A new product can run on Resend for free, and a growing one often pays about $60 a month. The bill-splitting app shows how it gets from one to the other.

**In the first few months,** the app sends about 40 sign-in codes a day, which is roughly 1,200 a month. It also emails the 300 people on its updates list when something new ships. Both parts fit well inside the free plans, so the bill is **$0**.

**Once the app catches on,** each new user brings several emails a month, mostly payment reminders and receipts. The app now sends 45,000 of them, which is far more than the free plan allows. The updates list has grown as well, to 5,000 people. The app needs a paid plan for each part, and together they come to **$60 a month**:

:::board
title: The app's Resend bill for one month
columns: Plan | Included | Used | Price
Transactional Pro | 50,000 emails | 90% | $20
Marketing | 5,000 contacts | 100% | $40
pop: chart | $60 a month in total | Two thirds of it is the newsletter
:::

It may be surprising that the newsletter is the larger part. The app sends 45,000 emails for $20, while the updates list costs twice as much, even in a month when the founders have nothing to announce.

**A busy store or platform** follows the same pattern at a larger size. With 90,000 receipts and alerts and a newsletter to 25,000 people, it pays $35 plus $180, or **$215 a month**. Here the newsletter is more than four fifths of the bill.

So if you want to know what Resend will cost you next year, look at your list first. This is how the price of newsletters rises with it, before any app emails are added:

:::chart
title: Resend's monthly price for newsletters, by list size
unit: $
1,000 contacts: 0
5,000 contacts: 40
10,000 contacts: 80
25,000 contacts: 180
50,000 contacts: 250
100,000 contacts: 450
:::

The price goes up in steps, and every contact you store counts, including the ones who stopped reading. This gives you a simple way to save. Suppose the founders have 5,600 contacts. They've passed the 5,000 step, so they pay $80 for the next one. If they remove the people who haven't opened anything in months and the list falls below 5,000, they pay $40. They lose readers who weren't reading, and they save $40 every month. Do this cleanup each time you're about to move up a step.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to keep a list of any size, and only pay when you write to it.

## What happens when you reach a Resend limit

On the free plan, sending stops. On a paid plan it also stops, until an admin turns on extra emails. Many teams don't expect the second part, because they assume that a paying customer would simply be charged for more.

Resend sets out the rules in its [guide to account quotas and limits](https://resend.com/docs/knowledge-base/account-quotas-and-limits). Four of them cause the most trouble:

- **Free has a daily limit.** You can send 100 emails a day, counted from midnight to midnight UTC. A launch can use that up by lunch, even if you've hardly touched the 3,000 for the month.
- **Extra emails are off by default.** On a paid plan, an admin has to switch on a setting called pay-as-you-go. Until then, sending stops at your monthly number.
- **Blocked emails are not saved.** Your app gets an error, and Resend doesn't try again later. If your code doesn't handle that error, the email is lost and nobody is told.
- **Extra emails have a ceiling.** With pay-as-you-go on, you can send up to five times your plan by default.

Two counting rules also use up your allowance faster than you might expect:

- **Every address counts.** One message to three people is three emails, and CC and BCC copies count as well.
- **Incoming mail counts.** If you receive email through Resend, each message comes out of the same monthly number.

### How the daily limit affects a new app

The daily limit does the most harm on a day when many emails go out together. Suppose the app has 150 users and is still on the free plan. It sends every rent reminder on the first of the month, just after midnight:

:::board
title: Rent day on the free plan
columns: Time (UTC) | Email | To | Status
00:01 | Rent reminder | 100 roommates | +Sent
00:02 | Rent reminder | 50 roommates | -Failed
08:15 | Sign-in code | Theo | -Failed
14:30 | Receipt | Maya | -Failed
pop: flag | The day's limit is gone by 00:01 | Sign-in codes fail along with the reminders
:::

The 50 missing reminders are a problem, but a small one. The rest of the day is worse. Theo wants to log in at 08:15, and his code never arrives. Maya pays in the afternoon and gets no receipt. Neither of them has anything to do with the rent reminders, but all the emails share the same 100, and the reminders took them all in the first minute. Nothing else will be sent until midnight.

Over a whole month, this app is nowhere near 3,000 emails. That's why the daily limit is the one to plan for when you're on the free plan. If you know that a certain day will be busy, spread the emails over several days or upgrade before it comes.

### The setting to change on your first day

Pro removes the daily limit, so only the monthly number matters. It doesn't remove the stop at the end, however. On the day you upgrade, do two things: turn on pay-as-you-go, and set an alert in your own app for emails that fail to send. The comparison shows what each one changes:

:::compare
left: Default settings
right: Settings changed on day one
Sending stops at 50,000 emails | Sending continues past 50,000
A customer tells you something is wrong | Your own alert tells you
Sign-in codes fail until the month ends | 2,000 extra emails cost $1.80
:::

The last row is the reason to do it. In a good month, the app might send 52,000 emails. With the default settings, the last 2,000 fail, and some of those are sign-in codes. With pay-as-you-go on, they're all sent, and they cost $1.80 together.

An open limit does carry some risk, because a bug in your code could send the same email thousands of times. Work out the worst case before you turn the setting on. On Pro with 50,000 emails, the ceiling is five times the plan, which means 200,000 extra emails, or $180. That would be an unpleasant bill, but it has an end. An alert on daily sending will also show you a bug like this long before it reaches that number.

***Pro tip:** Extras suit an occasional busy month. The 100,000-email tier costs $15 more than the 50,000 one, so if you go over by more than about 16,000 emails every month, upgrade.*

## Hidden costs of Resend

The two plans cover everything a small product needs. The extra charges appear when your product sends on behalf of other businesses, or when you start automating:

- **More domains:** $20 a month for 100 more. You need these if each of your customers sends from their own domain.
- **Your own IP address:** $30 a month, and only on Scale. A shared address suits most senders, because other companies' mail keeps it active.
- **Automations:** the first 10,000 runs are included, and then each one costs $0.0015. Another 10,000 runs would cost $15.
- **Extra inboxes:** three are included, and then each costs $1 a month.

There's one more cost, and it never appears on the invoice. Resend keeps your email data for 30 days. After that, you can't look up an older email there. You may not notice until a customer asks about one:

:::chat
Maya: Hi, can you check a receipt for me? It's from about two months ago.
You: Of course. Which bill was it for?
Maya: The water bill. My roommate says I never paid my share.
You: You paid on the 3rd. I'm sending you a copy of the receipt now.
:::

Maya's receipt is two months old, so it's no longer in Resend. The founders can only answer her because their own app kept a copy. Without it, they'd have to tell a paying customer that they can't prove she paid. If you send receipts, invoices or anything else a customer might ask for later, store a copy yourself from the start, because you can't recover the ones you didn't keep.

As for ways to lower the price, Resend has no yearly discount. Registered nonprofits can [apply to Resend for 50% off](https://resend.com/nonprofits).

## Is Resend worth it?

Yes, if you have a developer. Setup is quick, the documentation is clear, and the free plan has enough room to launch a small product. For $20 a month, a growing app gets 50,000 emails without having to run any email system of its own.

The condition matters, though. Resend is built around sending, and most of what it does well is done in code. That makes it a good choice for some teams and an awkward one for others:

- **Strong fit:** apps that send receipts, codes and alerts, teams that build emails in React (a popular way to make web pages), and anyone who writes often to a small list.
- **Consider another tool:** teams where a marketer runs the emails. Social posts, a campaign calendar and sign-up forms all need separate tools next to Resend.

Volume can also change the answer. If you only need an API, which is the connection your code uses to send, and you send a great deal, price [Amazon SES](https://aws.amazon.com/ses/) too. It takes more setup and gives you fewer screens to work with, so part of what you save on emails goes into your team's time.

## Resend vs Claritia comparison

[Claritia](/) is an agentic marketing platform for email, social posts, forms and campaigns, and it sends app emails too. It's our own product, so check these numbers against both pricing pages.

The main difference is how the two count. Resend has one plan for app emails and another for contacts. One Claritia plan covers both kinds of email. It counts every email you send and doesn't charge for contacts. For app emails, and for a newsletter that goes out every week, Resend is cheaper at every size here:

| What you send | Resend | Claritia |
|---|---|---|
| 45,000 app emails, no newsletter | $20 | $199 |
| 5,000 people, 4 newsletters a month | $40 | $74 |
| 25,000 people, 4 newsletters a month | $180 | $249 |
| 50,000 people, 4 newsletters a month | $250 | $499 |

The Claritia prices are for the cheapest plan that fits, plus any extra packs. That's Pro in the first and third rows, Growth in the second and Scale in the last. An app that only sends receipts and codes pays $179 more in Claritia, and if that's all you need, Resend is the better choice. The result only turns around for a large list that you rarely write to. Resend charges for 25,000 people even if you send them one letter a month, while Claritia charges for the 25,000 emails, which comes to $89 against $180.

The bill-splitting app sends both kinds. With 45,000 app emails and a weekly note to 5,000 people, it would pay $219 in Claritia, against $60 on Resend. So for the founders, Claritia would have to be worth another $159 a month.

Part of what they'd get is the same as before. The app sends through Claritia with one API call, and a log shows who opened what:

![A transactional email in Claritia, with the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

The rest of the difference pays for the work around the email:

- [Social posts](/platform/social), sign-up forms and campaigns on the same plan
- Drafts written in your brand, which wait for your approval
- A login for everyone on your team, at no extra charge on paid plans

This matters most when there's something to announce. On Resend, the founders would write the dark mode email, and then open other tools to write and schedule the posts. In Claritia, they could describe the launch in one line of text. It drafts each piece, and nothing goes out until they approve it:

:::board
title: Dark mode launch
columns: Where | Draft | Status
Email | Your bills, now in dark mode | ~Waiting for you
linkedin: LinkedIn | Why our most requested feature took a month | ~Waiting for you
instagram: Instagram | Splitting the bill at midnight? This one's for you. | ~Waiting for you
:::

Choose Resend if you're a developer who only needs to send. Consider Claritia if your app and your marketing share the same brand and the same customers, because one tool then covers both. Our [email page](/platform/email) shows how the two sides work together.

## FAQs about Resend pricing

### Does Resend have a free plan?

Yes, and it doesn't expire. It covers 3,000 app emails a month, with a limit of 100 a day, and newsletters to as many as 1,000 contacts.

### How much do 100,000 emails cost on Resend?

They cost $35 a month on Pro, or $90 on Scale. Both prices are for app emails, because newsletters are billed by the number of contacts you keep.

### Does Resend charge for contacts?

Only for marketing emails. App emails can go to anyone, and each one is counted separately.

### What happens if I go over my Resend plan?

It depends on one setting. With pay-as-you-go off, your emails fail with an error until the next month or until you upgrade. With it on, they continue and you pay for each extra 1,000.

### Can I use Resend for newsletters?

Yes. Resend calls them Broadcasts, and you can write them in its own editor. It handles unsubscribe links when you add its placeholder to the message.

### Is Resend cheaper than SendGrid?

They cost almost the same at 50,000 emails: $20 on Resend and $19.95 on SendGrid. The larger difference is at the start, because SendGrid offers a 60-day trial and Resend's free plan has no end date.

## Get started with Claritia

Resend's price is easy to predict once you treat it as two bills. One follows your app and depends on how many emails it sends. The other follows your list and depends on how many people are on it.

To find your own cost, look up last month's app emails and today's subscriber count, find both in the tables above, and add them together. If you're still early, start on the free plan and upgrade when the daily limit gets in your way.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days if you'd like app emails and newsletters in the same place.
