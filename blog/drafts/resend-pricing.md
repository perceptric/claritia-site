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

Resend is free for up to 3,000 emails a month, and paid plans start at $20 for 50,000. It also sells a second plan for newsletters, starting at $40 a month. Many teams end up needing both, so it's worth adding the two together before you commit.

Here you'll find both price lists, what happens when you reach a limit, and a few worked examples you can match to your own app.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send receipts, newsletters and social posts from one plan.

## Key takeaways

- [Resend](https://resend.com/pricing) has two separate plans: Transactional (emails your app sends) and Marketing (newsletters and announcements).
- Transactional is priced by email: free for 3,000 a month, $20 for 50,000, $35 for 100,000.
- Marketing is priced by contact, with unlimited sends: free for 1,000 contacts, $40 for 5,000, $80 for 10,000.
- The free plan stops at 100 emails a day, which is often the first limit a new app meets.
- Sending past your limit is off until you turn it on. Until then, extra emails fail and aren't sent later.

Prices were read on Resend's own site on December 22, 2026, in US dollars.

## How much does Resend cost?

A **transactional** email is one your app sends because someone did something: a receipt, a sign-in code, a password reset. A **marketing** email goes to a list, like a monthly update. Resend prices them in different ways.

### 1. Transactional plans

| Plan | Emails a month | Price | Extra emails | Domains |
|---|---|---|---|---|
| Free | 3,000 (100 a day) | $0 | None | 3 |
| Pro | 50,000 | $20 | $0.90 per 1,000 | 10 |
| Pro | 100,000 | $35 | $0.90 per 1,000 | 10 |
| Scale | 100,000 | $90 | $0.90 per 1,000 | 1,000 |
| Scale | 200,000 | $160 | Less at higher volume | 1,000 |
| Scale | 500,000 | $350 | Less at higher volume | 1,000 |
| Scale | 1,000,000 | $650 | Less at higher volume | 1,000 |

Notice that 100,000 emails costs $35 on Pro and $90 on Scale. The emails are the same. Scale adds room for 1,000 domains, a Slack channel with Resend's team, and the option to add your own IP address. If you don't need those, Pro is the better deal.

### 2. Marketing plans

| Contacts | Price a month | Sends |
|---|---|---|
| 1,000 | Free | Unlimited |
| 5,000 | $40 | Unlimited |
| 10,000 | $80 | Unlimited |
| 25,000 | $180 | Unlimited |
| 50,000 | $250 | Unlimited |
| 100,000 | $450 | Unlimited |

Newsletters sent this way don't use up your transactional emails, so a big announcement won't block someone's password reset.

[![Resend's homepage, an email service for developers](/assets/blog/tools/resend.webp)](https://resend.com/)

## What are examples of Resend monthly costs?

Prices make more sense with a real case beside them.

**A side project.** You send about 40 sign-in codes a day and email 300 people when you ship something. Both parts fit the free plans, so you pay **$0**.

**A growing app.** You send 45,000 app emails a month and keep 5,000 people on your product updates list. That's $20 for transactional and $40 for marketing, so **$60 a month**.

**A busy store or platform.** You send 90,000 receipts and alerts, and your newsletter goes to 25,000 people. That's $35 plus $180, so **$215 a month**. At this size the newsletter side is most of the bill.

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

## What happens when you reach a Resend limit?

This part is worth reading slowly, because a missed limit can mean a customer never gets their sign-in code. Resend explains its rules in its [help pages](https://resend.com/docs/knowledge-base/account-quotas-and-limits), and these are the ones that catch people out.

- **The daily limit on Free.** You can send 100 emails a day, counted from midnight to midnight UTC. A launch day can use that up by lunch.
- **Extra emails are off at first.** On a paid plan, someone on your team has to switch on pay-as-you-go. Until then, sending stops at your limit.
- **Blocked emails aren't saved for later.** Your app gets an error, and Resend won't retry. Your code needs to handle that.
- **Extra emails have a ceiling too.** With pay-as-you-go on, you can send up to five times your plan by default.
- **Every address counts.** One message to three people is three emails, and copies (CC and BCC) count as well.
- **Incoming mail counts.** If you use Resend to receive email, each one comes out of the same monthly number.

A good first step after you upgrade is to turn on pay-as-you-go, then set an alert in your own app for failed sends. That way a busy day costs you a few dollars and nobody is locked out.

## What are the hidden costs of Resend?

- **More domains:** $20 a month for 100 more. This matters if each of your customers sends from their own domain.
- **Your own IP address:** $30 a month, and only on Scale. Most senders do fine without one.
- **Automations:** the first 10,000 runs are included, then $0.0015 each.
- **Extra inboxes:** three are included, then $1 each a month.
- **History:** Free keeps your sending data for 30 days, so save anything you'll want for longer.

There's no yearly discount. Registered nonprofits can [apply for 50% off](https://resend.com/nonprofits).

## Is Resend worth it?

If you have a developer, it's one of the nicest email services to work with. The setup is quick, the docs are clear, and you can build emails in React, a popular way to write web pages. The free plan is generous enough to launch a small product.

It's a harder fit when a marketer runs the emails. Resend is built around sending. You'd still need other tools for social posts, a campaign calendar and forms.

If you only need an API at very high volume, [Amazon SES](https://aws.amazon.com/ses/) is worth pricing too. It takes more setup and gives you fewer screens to work with, so weigh the savings against your team's time.

## How do Resend and Claritia compare?

[Claritia](/) is a marketing platform that also sends app emails. One plan covers both kinds, and there's no charge per contact.

| What you send | Resend | Claritia |
|---|---|---|
| 45,000 app emails, no newsletter | $20 | $89 |
| 5,000 people, 4 newsletters a month | $40 | $59 |
| 25,000 people, 4 newsletters a month | $180 | $119 |
| 50,000 people, 4 newsletters a month | $250 | $189 |

Claritia here is Growth at $49 a month with 10,000 emails, plus extra packs. As you can see, Resend is the cheaper choice for app emails alone, and for smaller newsletters too. Claritia starts to cost less when your list is large, and the same price also covers [social posts](/platform/social), forms and campaigns for your whole team.

![A transactional email in Claritia, with the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

*Design a receipt once, then your app sends it with one call. Names and orders are sample data.*

So if you're a developer who only needs to send, pick Resend with confidence. If your marketer and your app share the same brand and the same customers, one home for both can save you a second tool. You can see how it works on our [email page](/platform/email).

## FAQs about Resend pricing

### Does Resend have a free plan?

Yes. You get 3,000 app emails a month (100 a day), plus newsletters to up to 1,000 contacts. There's no time limit on the free plan.

### How much do 100,000 emails cost on Resend?

$35 a month on Pro, or $90 on Scale. Both are for app emails. Newsletters are priced by how many contacts you keep.

### Does Resend charge for contacts?

Only for marketing emails. App emails can go to anyone and are counted one by one.

### What happens if I go over my Resend plan?

If pay-as-you-go is off, your emails stop with an error until the next month or until you upgrade. If it's on, you pay for each extra 1,000 emails.

### Can I use Resend for newsletters?

Yes. They're called Broadcasts, and they can be written in Resend's own editor. Unsubscribe links are handled for you when you add its placeholder to the message.

### Is Resend cheaper than SendGrid?

They're almost the same at 50,000 emails: $20 on Resend and $19.95 on SendGrid. The bigger gap is the free plan, since SendGrid's is a 60-day trial.

## How do you get started with Claritia?

Look up two numbers before you choose: how many app emails you sent last month, and how many people get your newsletter. Match them to the tables above and you'll have your real price in a minute or two.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if you'd like app emails and newsletters in the same place.

If you're still early, start with Resend's free plan and upgrade when the daily limit gets in your way. It's a kind way to begin, and you can always change your mind later.
