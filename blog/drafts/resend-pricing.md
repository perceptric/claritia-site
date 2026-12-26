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

If you want to know what Resend will cost you, you need two numbers: how many emails your app sends in a month, and how many people get your newsletter.

Resend is free for up to 3,000 app emails a month, and paid plans start at $20 for 50,000. Newsletters are a second plan with its own price, starting at $40 a month once you pass 1,000 contacts. Many teams end up with both, so it's worth adding them together before you commit.

The limits matter as much as the price. When you reach one, Resend stops sending unless you've told it to carry on, and the email that doesn't arrive could be someone's sign-in code.

**By the end of this guide, you'll know:**

- What each Resend plan costs, and how the two plans add up
- What happens at every limit, and which setting to change first
- Which plan fits the amount you send, with worked examples

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send receipts, newsletters and social posts from one plan.

## Key takeaways

- [Resend](https://resend.com/pricing) has two separate plans: Transactional (emails your app sends) and Marketing (newsletters and announcements).
- Transactional is priced by email: free for 3,000 a month, $20 for 50,000, $35 for 100,000.
- Marketing is priced by contact, with unlimited sends: free for 1,000 contacts, $40 for 5,000, $80 for 10,000.
- The free plan stops at 100 emails a day, which is often the first limit a new app meets.
- Sending past your limit is off until you turn it on. Until then, extra emails fail and aren't sent later.

Prices were read on Resend's own site on December 22, 2026, in US dollars.

## How much does Resend cost?

Resend costs from $0 to $650 a month for up to a million app emails, plus $0 to $450 a month for newsletters to as many as 100,000 people.

The two prices exist because Resend splits email into two kinds:

- **Transactional email** is what your app sends because someone did something: a receipt, a sign-in code, a password reset.
- **Marketing email** goes to a list of people at once, like a monthly update or a launch announcement.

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

Look at the two rows for 100,000 emails. Pro is $35 and Scale is $90, for the same number of emails.

The extra $55 on Scale buys:

- Room for 1,000 sending domains, where Pro has 10
- A Slack channel with Resend's team
- The option to add your own IP address, the internet address your mail is sent from

If none of those is on your list, Pro is the better deal.

### 2. Marketing plans are priced by the contact

Here the size of your list sets the price, and you can write to it as often as you like:

| Contacts | Price a month | Sends |
|---|---|---|
| 1,000 | Free | Unlimited |
| 5,000 | $40 | Unlimited |
| 10,000 | $80 | Unlimited |
| 25,000 | $180 | Unlimited |
| 50,000 | $250 | Unlimited |
| 100,000 | $450 | Unlimited |

That's generous if you write every week. If you only send four times a year, you're paying each month for people you rarely write to.

Newsletters sent this way don't use up your transactional emails, so a big announcement won't block someone's password reset.

[![Resend's homepage, an email service for developers](/assets/blog/tools/resend.webp)](https://resend.com/)

## Examples of Resend monthly costs

A new product can run on Resend for nothing, and a growing one often pays about $60 a month. To see how it gets there, picture a three-person team with an app that helps roommates split their bills. (We made them up, but the prices are real.)

**In the first few months,** the app sends about 40 sign-in codes a day, and the team emails 300 people when they ship something. Both parts fit the free plans, so they pay **$0**.

**Once the app catches on,** it sends 45,000 emails a month, mostly payment reminders and receipts. The updates list has grown to 5,000 people. Their bill now has two lines:

- Transactional Pro, 50,000 emails: $20
- Marketing, 5,000 contacts: $40

That's **$60 a month**, and two thirds of it is the newsletter.

**A busy store or platform** sees the same pattern at a larger size. With 90,000 receipts and alerts and a newsletter to 25,000 people, that's $35 plus $180, so **$215 a month**.

:::chart
title: Resend's monthly price for newsletters, by list size
unit: $
1,000 contacts: 0
5,000 contacts: 40
10,000 contacts: 80
25,000 contacts: 180
50,000 contacts: 250
100,000 contacts: 450
note: Marketing plans only, read on resend.com on December 22, 2026. App emails are billed on a separate plan.
:::

***Pro tip:** Clear out contacts who haven't opened anything in months before you move up a marketing tier. On Resend you pay for every contact on the plan, whether or not they read you.*

## What happens when you reach a Resend limit

On the free plan, sending stops. On a paid plan it also stops, until someone on your team turns on extra emails. This part is worth reading slowly, because a missed limit can leave a customer staring at an empty inbox.

Resend explains its rules in its [guide to account quotas and limits](https://resend.com/docs/knowledge-base/account-quotas-and-limits), and these are the ones that catch people out:

- **The daily limit on Free.** You can send 100 emails a day, counted from midnight to midnight UTC. A launch day can use that up by lunch.
- **Extra emails are off at first.** On a paid plan, an admin has to switch on pay-as-you-go. Until then, sending stops at your monthly number.
- **Blocked emails aren't saved for later.** Your app gets an error, and Resend won't retry. Your code needs to handle that.
- **Extra emails have a ceiling too.** With pay-as-you-go on, you can send up to five times your plan by default.

Two more rules make the count climb faster than you'd expect:

- **Every address counts.** One message to three people is three emails, and copies (CC and BCC) count as well.
- **Incoming mail counts.** If you use Resend to receive email, each one comes out of the same monthly number.

Going back to the roommates app: on the first of the month, everyone's rent reminder goes out at once. If the team is still on the free plan with 150 users, 50 of them hear nothing. On Pro, the daily cap is gone and only the monthly number matters.

A good first step after you upgrade is to turn on pay-as-you-go, then set an alert in your own app for failed sends. A slightly busy month then costs you a few dollars. Going 2,000 over on Pro, for example, adds $1.80.

***Pro tip:** Work out your worst case before you flip that switch. On Pro with 50,000 emails, five times the plan is 200,000 extra emails, or $180. An alert on your daily sending will tell you about a runaway bug long before then.*

## Hidden costs of Resend

The extras tend to show up when your product sends on behalf of other businesses, or when you start automating:

- **More domains:** $20 a month for 100 more. This matters if each of your customers sends from their own domain.
- **Your own IP address:** $30 a month, and only on Scale. Most senders do fine on a shared one, where other companies' mail helps keep it active.
- **Automations:** the first 10,000 runs are included, then $0.0015 each. Another 10,000 runs would be $15.
- **Extra inboxes:** three are included, then $1 each a month.

One cost never appears on an invoice: Resend keeps your email data for 30 days. If a customer asks about a receipt from two months ago, you'll only have an answer if your own app saved it.

There's no yearly discount. Registered nonprofits can [apply to Resend for 50% off](https://resend.com/nonprofits).

## Is Resend worth it?

Yes, if you have a developer. The setup is quick, the docs are clear, and the free plan is generous enough to launch a small product on.

It suits you especially well if:

- Your app sends the usual receipts, codes and alerts
- Your team likes building emails in React, a popular way for developers to make web pages
- You write to a small list often, since sends are unlimited

It's a harder fit when a marketer runs the emails. Resend is built around sending, so you'd still need other tools for social posts, a campaign calendar and sign-up forms.

Volume can change the answer as well. If you only need an API (the connection your code uses to send) and you send a great deal, [Amazon SES](https://aws.amazon.com/ses/) is worth pricing too. It takes more setup and gives you fewer screens to work with, so weigh the savings against your team's time.

## Resend vs Claritia comparison

Resend is cheaper for app emails and smaller lists, and Claritia starts to cost less as a list grows large. [Claritia](/) is a marketing platform that also sends app emails, so one plan covers both kinds and there's no charge per contact.

| What you send | Resend | Claritia |
|---|---|---|
| 45,000 app emails, no newsletter | $20 | $89 |
| 5,000 people, 4 newsletters a month | $40 | $59 |
| 25,000 people, 4 newsletters a month | $180 | $119 |
| 50,000 people, 4 newsletters a month | $250 | $189 |

Claritia here is Growth at $49 a month with 10,000 emails, plus extra packs. For the roommates app, with its 45,000 app emails and a weekly note to 5,000 people, that comes to $99 against $60 on Resend.

What the difference pays for is the work around the email:

- [Social posts](/platform/social), sign-up forms and campaigns on the same plan
- Drafts written in your brand, which wait for your approval
- A login for everyone on the team, at no extra charge

![A transactional email in Claritia, with the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

*Design a receipt once, then your app sends it with one call. Names and orders are sample data.*

So if you're a developer who only needs to send, pick Resend with confidence. If your marketer and your app share the same brand and the same customers, one home for both can save you a second tool. Our [email page](/platform/email) shows how the two sides work together.

## FAQs about Resend pricing

### Does Resend have a free plan?

Yes, and it doesn't expire. It covers 3,000 app emails a month, with a cap of 100 a day, and newsletters to as many as 1,000 contacts.

### How much do 100,000 emails cost on Resend?

$35 a month on Pro, or $90 on Scale. Both prices are for app emails, since newsletters are billed by how many contacts you keep.

### Does Resend charge for contacts?

Only for marketing emails. App emails can go to anyone and are counted one by one.

### What happens if I go over my Resend plan?

It depends on one setting. With pay-as-you-go off, your emails fail with an error until the next month or until you upgrade. With it on, they keep going and you pay for each extra 1,000.

### Can I use Resend for newsletters?

Yes. They're called Broadcasts, and you can write them in Resend's own editor. Unsubscribe links are handled for you when you add its placeholder to the message.

### Is Resend cheaper than SendGrid?

They're almost the same at 50,000 emails: $20 on Resend and $19.95 on SendGrid. The bigger gap is at the start, because SendGrid offers a 60-day trial where Resend has a lasting free plan.

## Get started with Claritia

Resend's price is easy to predict once you treat it as two bills: one that follows your app, and one that follows your list.

Look up last month's app emails and today's subscriber count, then find both in the tables above. It takes a minute or two, and you'll have your real number.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if you'd like app emails and newsletters in the same place.

If you're still early, start with Resend's free plan and upgrade when the daily limit gets in your way. It's a kind way to begin, and you can always change your mind later.
