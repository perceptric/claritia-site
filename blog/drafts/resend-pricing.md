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

Resend costs nothing for up to 3,000 app emails a month, and $20 a month for 50,000. Newsletters run on a second plan with its own price: free for 1,000 contacts, then $40 a month for up to 5,000. Many products need both, so add the two together before you commit.

The limits matter as much as the prices. When you reach one, Resend stops sending unless you have told it to continue, and the email that fails could be a customer's sign-in code.

This guide covers what each plan costs, what happens at every limit, which setting to change first, and which plan fits the amount you send.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send receipts, newsletters and social posts from one plan.

## Key takeaways

- [Resend](https://resend.com/pricing) is an email service for developers. It sells two separate plans: Transactional, for emails your app sends, and Marketing, for newsletters and announcements.
- Transactional is priced by the email: free for 3,000 a month, $20 for 50,000 and $35 for 100,000.
- Marketing is priced by the contact, with unlimited sends: free for 1,000 contacts, $40 for 5,000 and $80 for 10,000.
- The free plan stops at 100 emails a day. A new app often meets that limit first.
- Sending past your limit is off until an admin turns it on. Until then, extra emails fail and are not sent later.

All prices come from Resend's own site, in US dollars. We read them on December 22, 2026.

## How much does Resend cost?

Resend costs from $0 to $650 a month for up to a million app emails, plus $0 to $450 a month for newsletters to as many as 100,000 people. There are two prices because Resend splits email into two kinds:

- **Transactional email** is what your app sends because someone did something: a receipt, a sign-in code or a password reset.
- **Marketing email** goes to a list of people at once: a monthly update or a launch announcement.

Here is an example we'll use for the rest of the guide. The app is illustrative, and the prices are real. Three founders run an app that helps roommates split their bills. Sorted by plan, its emails look like this:

:::board
title: Which plan each email belongs to
columns: Email | Who receives it | Plan
Sign-in code | One person logging in | #Transactional
Payment reminder | One roommate who owes money | #Transactional
Receipt | One person who paid | #Transactional
Dark mode announcement | Everyone on the list | #Marketing
pop: users | One person or a whole list? | The answer tells you the plan
:::

### 1. Transactional plans are priced by the email

You choose a monthly number of emails and pay a flat price for it:

| Plan | Emails a month | Price | Extra emails | Domains |
|---|---|---|---|---|
| Free | 3,000 (100 a day) | $0 | None | 3 |
| Pro | 50,000 | $20 | $0.90 per 1,000 | 10 |
| Pro | 100,000 | $35 | $0.90 per 1,000 | 10 |
| Scale | 100,000 | $90 | $0.90 per 1,000 | 1,000 |
| Scale | 200,000 | $160 | Less at higher volume | 1,000 |
| Scale | 500,000 | $350 | Less at higher volume | 1,000 |
| Scale | 1,000,000 | $650 | Less at higher volume | 1,000 |

The 100,000-email level appears twice. It costs $35 on Pro and $90 on Scale. The extra $55 a month buys three things:

- Room for 1,000 sending domains, where Pro has 10
- A Slack channel with Resend's team
- The option to add your own IP address, the internet address your mail is sent from

If you need none of these, choose Pro.

### 2. Marketing plans are priced by the contact

The size of your list sets the price, and you can write to it as often as you like:

| Contacts | Price a month | Sends |
|---|---|---|
| 1,000 | Free | Unlimited |
| 5,000 | $40 | Unlimited |
| 10,000 | $80 | Unlimited |
| 25,000 | $180 | Unlimited |
| 50,000 | $250 | Unlimited |
| 100,000 | $450 | Unlimited |

This is good value if you write every week. If you send four times a year, you pay every month for people you rarely contact.

Newsletters don't count toward your transactional emails, so a large announcement can't use up the allowance your password resets depend on.

[![Resend's homepage, an email service for developers](/assets/blog/tools/resend.webp)](https://resend.com/)

## Examples of Resend monthly costs

A new product can run on Resend for free, and a growing one often pays about $60 a month. The bill-splitting app shows how the cost builds.

**In the first few months,** it sends about 40 sign-in codes a day and emails 300 people when something ships. Both parts fit the free plans, so the bill is **$0**.

**Once the app catches on,** it sends 45,000 emails a month, mostly payment reminders and receipts. The updates list has grown to 5,000 people. That adds up to **$60 a month**:

:::board
title: The app's Resend bill for one month
columns: Plan | Included | Used | Price
Transactional Pro | 50,000 emails | 90% | $20
Marketing | 5,000 contacts | 100% | $40
pop: chart | $60 a month in total | Two thirds of it is the newsletter
:::

**A busy store or platform** follows the same pattern at a larger size. With 90,000 receipts and alerts, and a newsletter to 25,000 people, it pays $35 plus $180, or **$215 a month**.

The newsletter is usually the part that grows. This is how its price rises with the list, before any app emails are added:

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

Because every stored contact counts toward your tier, clear out people who haven't opened anything in months before you move up. A list trimmed from 5,600 contacts to under 5,000 costs $40 a month instead of $80.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to keep a list of any size, and only pay when you write to it.

## What happens when you reach a Resend limit

On the free plan, sending stops. On a paid plan it also stops, until an admin turns on extra emails. Resend sets out the rules in its [guide to account quotas and limits](https://resend.com/docs/knowledge-base/account-quotas-and-limits). Four of them cause the most trouble:

- **Free has a daily limit.** You can send 100 emails a day, counted from midnight to midnight UTC. A launch can use that up by lunch.
- **Extra emails are off by default.** On a paid plan, an admin has to switch on pay-as-you-go. Until then, sending stops at your monthly number.
- **Blocked emails are not saved.** Your app gets an error and Resend doesn't retry, so your code has to handle the failure.
- **Extra emails have a ceiling.** With pay-as-you-go on, you can send up to five times your plan by default.

Two counting rules also use up your allowance faster than you might expect:

- **Every address counts.** One message to three people is three emails, and CC and BCC copies count as well.
- **Incoming mail counts.** If you receive email through Resend, each message comes out of the same monthly number.

The daily limit does the most harm on a day when many emails go out together. Suppose the app has 150 users, is still on the free plan, and sends every rent reminder on the first of the month:

:::board
title: Rent day on the free plan
columns: Time (UTC) | Email | To | Status
00:01 | Rent reminder | 100 roommates | +Sent
00:02 | Rent reminder | 50 roommates | -Failed
08:15 | Sign-in code | Theo | -Failed
14:30 | Receipt | Maya | -Failed
pop: flag | The day's limit is gone by 00:01 | Sign-in codes fail along with the reminders
:::

Pro removes the daily limit, so only the monthly number matters. When you upgrade, do two things the same day: turn on pay-as-you-go, and set an alert in your own app for failed sends.

:::compare
left: Default settings
right: Settings changed on day one
Sending stops at 50,000 emails | Sending continues past 50,000
A customer tells you something is wrong | Your own alert tells you
Sign-in codes fail until the month ends | 2,000 extra emails cost $1.80
:::

An open limit does carry some risk, so work out the worst case first. On Pro with 50,000 emails, five times the plan is 200,000 extra emails, or $180. An alert on daily sending will show you a runaway bug long before it reaches that number.

***Pro tip:** Extras suit an occasional busy month. The 100,000-email tier costs $15 more than the 50,000 one, so if you go over by more than about 16,000 emails every month, upgrade.*

## Hidden costs of Resend

The extras appear when your product sends on behalf of other businesses, or when you start automating:

- **More domains:** $20 a month for 100 more. You need these if each customer sends from their own domain.
- **Your own IP address:** $30 a month, and only on Scale. A shared one suits most senders, because other companies' mail keeps it active.
- **Automations:** the first 10,000 runs are included, then each costs $0.0015. Another 10,000 runs would cost $15.
- **Extra inboxes:** three are included, then each costs $1 a month.

One cost never appears on the invoice. Resend keeps your email data for 30 days, so an older email can't be looked up there. That matters when a customer asks about one:

:::chat
Maya: Hi, can you check a receipt for me? It's from about two months ago.
You: Of course. Which bill was it for?
Maya: The water bill. My roommate says I never paid my share.
You: You paid on the 3rd. I'm sending you a copy of the receipt now.
:::

You can only give that answer if your own app saved the receipt. Store a copy of anything a customer might ask for later.

Resend has no yearly discount. Registered nonprofits can [apply to Resend for 50% off](https://resend.com/nonprofits).

## Is Resend worth it?

Yes, if you have a developer. Setup is quick, the documentation is clear, and the free plan has enough room to launch a small product.

- **Strong fit:** apps that send receipts, codes and alerts, teams that build emails in React (a popular way to make web pages), and anyone who writes often to a small list.
- **Consider another tool:** teams where a marketer runs the emails. Resend is built around sending, so social posts, a campaign calendar and sign-up forms all need separate tools.

Volume can change the answer. If you only need an API, the connection your code uses to send, and you send a great deal, price [Amazon SES](https://aws.amazon.com/ses/) too. It takes more setup and gives you fewer screens to work with, so weigh the savings against your team's time.

## Resend vs Claritia comparison

[Claritia](/) is an agentic marketing platform for email, social posts, forms and campaigns, and it sends app emails too. It's our own product. Resend costs less for app emails and smaller lists. Claritia costs less once the list is large.

One Claritia plan covers both kinds of email, with no charge per contact:

| What you send | Resend | Claritia |
|---|---|---|
| 45,000 app emails, no newsletter | $20 | $89 |
| 5,000 people, 4 newsletters a month | $40 | $59 |
| 25,000 people, 4 newsletters a month | $180 | $119 |
| 50,000 people, 4 newsletters a month | $250 | $189 |

The Claritia prices are for Growth, at $49 a month with 10,000 emails, plus extra packs. The bill-splitting app, with 45,000 app emails and a weekly note to 5,000 people, would pay $99, against $60 on Resend.

Your app sends through Claritia with one API call, and a log shows who opened what:

![A transactional email in Claritia, with the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

The difference in price pays for the work around the email:

- [Social posts](/platform/social), sign-up forms and campaigns on the same plan
- Drafts written in your brand, which wait for your approval
- A login for everyone on your team, at no extra charge

For example, the founders could announce dark mode from one line of text. Claritia drafts each piece, and nothing goes out until they approve it:

:::board
title: Dark mode launch
columns: Where | Draft | Status
Email | Your bills, now in dark mode | ~Waiting for you
linkedin: LinkedIn | Why our most requested feature took a month | ~Waiting for you
instagram: Instagram | Splitting the bill at midnight? This one's for you. | ~Waiting for you
:::

Choose Resend if you're a developer who only needs to send. Consider Claritia if your app and your marketing share the same brand and customers, because one tool then covers both. Our [email page](/platform/email) shows how the two sides work together.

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

Resend's price is easy to predict once you treat it as two bills: one that follows your app, and one that follows your list.

Look up last month's app emails and today's subscriber count, find both in the tables above, and add them together. If you're still early, start on the free plan and upgrade when the daily limit gets in your way.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if you'd like app emails and newsletters in the same place.
