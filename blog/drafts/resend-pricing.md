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

Resend is free for up to 3,000 app emails a month, and paid plans start at $20 for 50,000. Your newsletter sits on a second plan with its own price, starting at $40 a month once you pass 1,000 contacts. You may well end up with both, so it's worth adding them together before you commit.

The limits matter to you as much as the price. When you reach one, Resend stops sending unless you've told it to carry on, and the email that doesn't arrive could be someone's sign-in code.

**By the end of this guide, you'll know:**

- What each Resend plan costs you, and how the two plans add up
- What happens at every limit, and which setting you'll want to change first
- Which plan fits the amount you send, with worked examples

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send receipts, newsletters and social posts from one plan.

## Key takeaways

- [Resend](https://resend.com/pricing) is an email service for developers, with two separate plans: Transactional (emails your app sends) and Marketing (newsletters and announcements).
- You pay for Transactional by the email: it's free for 3,000 a month, $20 for 50,000 and $35 for 100,000.
- You pay for Marketing by the contact, with unlimited sends: it's free for 1,000 contacts, $40 for 5,000 and $80 for 10,000.
- The free plan stops you at 100 emails a day, which is often the first limit a new app meets.
- Sending past your limit is off until you turn it on. Until then, your extra emails fail and aren't sent later.

We read these prices on Resend's own site on December 22, 2026, in US dollars.

## How much does Resend cost?

Resend costs you from $0 to $650 a month for up to a million app emails, plus $0 to $450 a month for newsletters to as many as 100,000 people.

You see two prices because Resend splits your email into two kinds:

- **Transactional email** is what your app sends because someone did something: a receipt, a sign-in code, a password reset.
- **Marketing email** goes to a list of people at once, like your monthly update or a launch announcement.

Let's say you and two friends have built an app that helps roommates split their bills. (We made it up, but the prices are real.) When someone logs in, your app sends them an email like this one, and that's transactional:

:::email
from: Your bill-splitting app
subject: 482 913 is your sign-in code
Hi Theo, here's your code. It works for the next ten minutes.
If you didn't ask for it, you can ignore this email, and nobody gets in.
:::

When you write to everybody about your new dark mode, that's marketing. Each kind goes on its own bill.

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

You'll spot 100,000 emails in there twice. You'd pay $35 on Pro and $90 on Scale, for the same number of emails.

:::stats
title: The same 100,000 emails, at two prices
$35 | a month on Pro
$90 | a month on Scale
$55 | the difference
:::

For that extra $55 on Scale, you get:

- Room for 1,000 sending domains, where Pro has 10
- A Slack channel with Resend's team
- The option to add your own IP address, the internet address your mail is sent from

If none of those is on your list, Pro is the better deal for you.

### 2. Marketing plans are priced by the contact

Here the size of your list sets your price, and you can write to it as often as you like:

| Contacts | Price a month | Sends |
|---|---|---|
| 1,000 | Free | Unlimited |
| 5,000 | $40 | Unlimited |
| 10,000 | $80 | Unlimited |
| 25,000 | $180 | Unlimited |
| 50,000 | $250 | Unlimited |
| 100,000 | $450 | Unlimited |

That's generous if you write every week. If you only send four times a year, you're paying each month for people you rarely write to.

Newsletters you send this way don't use up your transactional emails, so your big announcement won't block someone's password reset.

[![Resend's homepage, an email service for developers](/assets/blog/tools/resend.webp)](https://resend.com/)

So what does it look like when you put the two bills together?

## Examples of Resend monthly costs

Your new product can run on Resend for nothing, and once it's growing you'll often pay about $60 a month. You can see how it gets there with your bill-splitting app.

**In the first few months,** your app sends about 40 sign-in codes a day, and you email 300 people when you ship something. Both parts fit the free plans, so you pay **$0**.

**Once the app catches on,** it sends 45,000 emails a month, mostly payment reminders and receipts. (It turns out a lot of roommates go out for dinner.)

:::photo evening-restaurants
note: mail | You owe Theo for the noodles | A reminder, sent by your app
:::

Your updates list has grown to 5,000 people by now, so your bill has two lines:

- Transactional Pro, 50,000 emails: $20
- Marketing, 5,000 contacts: $40

That's **$60 a month**, and two thirds of it is your newsletter.

**If you run a busy store or platform,** you'll see the same pattern at a larger size. With 90,000 receipts and alerts and a newsletter to 25,000 people, you'd pay $35 plus $180, so **$215 a month**.

Your newsletter is usually the part that grows, so here's how its price climbs with your list. (Your app's emails come on top.)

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

We read those on resend.com on December 22, 2026, along with the rest.

***Pro tip:** Before you move up a marketing tier, you can clear out contacts who haven't opened anything in months. On Resend you pay for every contact on your plan, whether or not they read you.*

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to keep a list of any size, and only pay when you write to it.

## What happens when you reach a Resend limit

On the free plan, your sending stops. On a paid plan it also stops, until someone on your team turns on extra emails. It's worth slowing down for this part, because a missed limit can leave your customer staring at an empty inbox.

You'll find the rules in Resend's [guide to account quotas and limits](https://resend.com/docs/knowledge-base/account-quotas-and-limits), and these are the ones that might catch you out:

- **The daily limit on Free.** You can send 100 emails a day, counted from midnight to midnight UTC. Your launch day can use that up by lunch.
- **Extra emails are off at first.** On a paid plan, an admin has to switch on pay-as-you-go. Until then, your sending stops at your monthly number.
- **Blocked emails aren't saved for later.** Your app gets an error, and Resend won't retry. Your code needs to handle that.
- **Extra emails have a ceiling too.** With pay-as-you-go on, you can send up to five times your plan by default.

Two more rules make your count climb faster than you'd expect:

- **Every address counts.** One message to three people is three emails, and copies (CC and BCC) count as well.
- **Incoming mail counts.** If you use Resend to receive email, each one comes out of your same monthly number.

Going back to your app, picture the first of the month, when everyone's rent reminder goes out at once. You have 150 users, and you're still on the free plan.

:::steps
title: Rent day on the free plan
cal | Midnight on the 1st | 150 reminders are ready to go
send | The first 100 go out | That's your limit for the day
x | The other 50 fail | Your app gets an error for each one
bell | Fifty roommates hear nothing | And Resend won't try again
:::

On Pro, that daily cap is gone, and only your monthly number matters.

A good first step after you upgrade is to turn on pay-as-you-go, then set an alert in your own app for failed sends. A slightly busy month then costs you a few dollars. If you go 2,000 over on Pro, for example, you'd add $1.80.

:::compare
left: You leave the settings alone
right: You change them on day one
Your emails stop at 50,000 | Your emails keep going
You hear about it from an upset customer | You hear about it from your own alert
Someone can't sign in | You pay $1.80 for 2,000 more emails
:::

If you're a little nervous about an open tab, that's fair, and you can put a number on it.

***Pro tip:** You can work out your worst case before you flip that switch. On Pro with 50,000 emails, five times the plan is 200,000 extra emails, or $180. An alert on your daily sending will tell you about a runaway bug long before then.*

## Hidden costs of Resend

You'll mostly meet the extras when your product sends on behalf of other businesses, or when you start automating:

- **More domains:** $20 a month for 100 more. This matters if each of your customers sends from their own domain.
- **Your own IP address:** $30 a month, and only on Scale. You'll most likely do fine on a shared one, where other companies' mail helps keep it active.
- **Automations:** your first 10,000 runs are included, then you pay $0.0015 each. Another 10,000 runs would cost you $15.
- **Extra inboxes:** you get three, then they're $1 each a month.

One cost never appears on your invoice: Resend keeps your email data for 30 days. That sounds like a small detail until someone writes to you like this:

:::chat
Maya: Hi, could you check a receipt for me? It's from about two months ago.
You: Of course. Was it for the water bill?
Maya: Yes, and my roommate swears I never paid it.
You: You did, on the 3rd. I'm sending you a copy now.
:::

You can only be that helpful if your own app saved the receipt, because by then Resend no longer has it.

There's no yearly discount to look for. If you're a registered nonprofit, you can [apply to Resend for 50% off](https://resend.com/nonprofits).

## Is Resend worth it?

Yes, if you have a developer. Your setup is quick, the docs are clear, and the free plan gives you enough room to launch a small product.

It suits you especially well if:

- Your app sends the usual receipts, codes and alerts
- Your team likes building emails in React, a popular way for developers to make web pages
- You write to a small list often, since your sends are unlimited

It's a harder fit if a marketer runs your emails. Resend is built around sending, so you'd still need other tools for your social posts, your campaign calendar and your sign-up forms.

Your volume can change the answer as well. If you only need an API (the connection your code uses to send) and you send a great deal, [Amazon SES](https://aws.amazon.com/ses/) is worth pricing too. It takes you more setup and gives you fewer screens to work with, so you'd weigh the savings against your team's time.

## Resend vs Claritia comparison

[Claritia](/) is an agentic marketing platform for email, social posts, forms and campaigns, and it sends your app's emails too. It's our own product, so here's the fair version: Resend costs you less for app emails and smaller lists, and Claritia starts to cost less as your list grows large.

You get both kinds of email on one Claritia plan, and you're never charged per contact:

| What you send | Resend | Claritia |
|---|---|---|
| 45,000 app emails, no newsletter | $20 | $89 |
| 5,000 people, 4 newsletters a month | $40 | $59 |
| 25,000 people, 4 newsletters a month | $180 | $119 |
| 50,000 people, 4 newsletters a month | $250 | $189 |

The Claritia prices are for Growth at $49 a month with 10,000 emails, plus extra packs. For your bill-splitting app, with its 45,000 app emails and a weekly note to 5,000 people, you'd pay $99 against $60 on Resend.

Your app sends through Claritia with one API call, and you can see who opened what:

![A transactional email in Claritia, with the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

What you'd be paying the difference for is the work around your email:

- [Social posts](/platform/social), sign-up forms and campaigns on the same plan
- Drafts written in your brand, which wait for your approval
- A login for everyone on your team, at no extra charge

So the day your app gets its dark mode, you could announce it everywhere from one line of text, the way this sample coffee brand does:

:::window post
:::

If you're a developer who only needs to send, you can pick Resend with confidence. If your marketer and your app share the same brand and the same customers, one home for both can save you a second tool. You can see how the two sides work together on our [email page](/platform/email).

## FAQs about Resend pricing

### Does Resend have a free plan?

Yes, and it doesn't expire. You get 3,000 app emails a month, with a cap of 100 a day, and newsletters to as many as 1,000 contacts.

### How much do 100,000 emails cost on Resend?

You'd pay $35 a month on Pro, or $90 on Scale. Both prices are for app emails, since your newsletters are billed by how many contacts you keep.

### Does Resend charge for contacts?

Only for your marketing emails. Your app emails can go to anyone and are counted one by one.

### What happens if I go over my Resend plan?

It depends on one setting. With pay-as-you-go off, your emails fail with an error until the next month or until you upgrade. With it on, they keep going and you pay for each extra 1,000.

### Can I use Resend for newsletters?

Yes. They're called Broadcasts, and you can write them in Resend's own editor. Unsubscribe links are handled for you when you add its placeholder to your message.

### Is Resend cheaper than SendGrid?

They're almost the same at 50,000 emails: you'd pay $20 on Resend and $19.95 on SendGrid. The bigger gap is at the start, because SendGrid gives you a 60-day trial where Resend has a lasting free plan.

## Get started with Claritia

Resend's price is easy to predict once you treat it as two bills: one that follows your app, and one that follows your list.

If you look up last month's app emails and today's subscriber count, you can find both in the tables above. It takes you a minute or two, and then you'll have your real number.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if you'd like app emails and newsletters in the same place.

If you're still early, Resend's free plan is a kind way to begin, and you can upgrade when the daily limit gets in your way. You can always change your mind later.
