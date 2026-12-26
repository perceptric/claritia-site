---
title: 8 Best Transactional Email Services (2027)
description: Compare 8 transactional email services for 2027 by how far back you can look, what happens at your limit and price, plus a receipt and sign-in email to copy.
category: Email API
kind: workflow
date: 2027-06-25
---

"We've sent a code to your email."

You've been on the other side of that line. You look at your inbox. You refresh it. You try the spam folder, which is a sad place at the best of times. You press "send again," and then two codes land together and the site only takes the second one.

Now it's your app, and somebody else is doing the refreshing. That's what makes these emails different from everything else you send. A person asked for this one, they're waiting for it, and your page is still open in the other tab.

All eight services here can send it. Where they really differ is a few days later, when a customer writes "I never got my receipt" and somebody on your team has to find out if that's true. So start with this question: how far back will you need to look? On the plans below, the answer runs from one day to 45.

We took prices and limits from the companies' own pages on December 22, 2026. We didn't rank anyone on delivery speed, because we have no fair numbers for it. Claritia is ours, and it's first for one kind of company: a small one where whoever looks after the newsletter looks after the receipt as well. If you don't have a newsletter, begin at number two.

## What is a transactional email service?

A transactional email service sends the messages your app owes to one person at a time, because of something they just did. They paid, so they get a receipt. They forgot their password, so they get a link. You make one call to the service, it delivers the email, and it keeps a record of what happened to it.

Most of them include:

- An API and SMTP, the two usual ways for an app to hand over an email
- Templates with gaps for the name, the amount and the order number
- Help with the records that prove an email really came from you
- A history of what was sent, delivered, opened or bounced

## Why do apps use a transactional email service?

You could send these from your own server, or from Gmail while you have nine customers. Here's what changes after that:

- **People act on them right away.** A newsletter that turns up an hour late is still a newsletter. A sign-in code that turns up an hour late is a lost customer.
- **Support needs proof.** "It was delivered on Tuesday at 2:14, could you look in the Promotions tab?" is a good reply. "It should have arrived" isn't.
- **Getting into the inbox is its own job.** Somebody has to watch the bounces and keep the sending address in good standing. You'd like that somebody to be a company that does it all day.

There's one thing it can't do. If your receipt is confusing, it'll be delivered confusing, very reliably. There are two emails further down that you're welcome to copy.

## The 8 best transactional email services in 2027

### Quick match

| If this sounds like you | Start with |
|---|---|
| One or two people run the app and the marketing | Claritia |
| Support gets asked about old emails every week | Postmark |
| You're launching something new on a small budget | Resend |
| You send millions, and you know AWS | Amazon SES |
| Customers reply, and your app should read it | Mailgun |
| You test every release before it goes out | Mailtrap |
| A designer makes the emails | MailerSend |
| You already pay Twilio for texts | SendGrid |

### 1. Claritia

![A coffee shop's order receipt in Claritia, with the API call above a live log](/assets/blog/ui/ui-email-transactional.webp)

**Best for:** small companies that want the receipt to look like it came from the same place as the newsletter

[Claritia](/platform/email) is an agentic marketing platform for email, social posts, forms and campaigns, and your app can send its emails through it too. It's our own product. Your receipt sits in the same library as your newsletter, in the same colors. When the logo changes, you fix both that afternoon, and you don't have to find the developer who set up the receipt in 2024.

That developer has one job, once: a single call with the name of the email, the address and the details to fill in. After that, whoever writes for the company can change the wording.

It's a marketing platform first, though, and you should judge it as one. If you'd never open the campaigns, the posts or the forms, all seven services below are better value. Dedicated IP addresses and incoming mail aren't on our plan list. Our pricing page doesn't say how long sent emails stay searchable either, so ask us before you rely on it.

**Pros:**
- Receipts, campaigns and posts share one design
- Anyone on the team can edit an email
- Unlimited teammates and contacts
- API and webhooks on every plan

**Cons:**
- The highest price in our 50,000-email example
- No dedicated IP or incoming mail on the plan list
- No free plan after the 30-day trial

**Pricing (billed monthly):**
- Growth: $49, with 10,000 emails
- Extra emails: 10,000 for $10, or 50,000 for $40

### 2. Postmark

[![Postmark's homepage, an email delivery service](/assets/blog/tools/postmark.webp)](https://postmarkapp.com/)

**Best for:** any product where "did you send it?" is a question you hear a lot

[Postmark](https://postmarkapp.com/) is an email delivery service for developers, made for app email first. It's the one I'd choose for most products. You get [45 days of history](https://postmarkapp.com/pricing) on every plan, with the full message in it, so whoever answers the customer sees what the customer saw.

It also keeps app email and bulk email in separate streams. That sounds fussy until the day you send a sale announcement to 9,000 people and somebody needs to reset a password at the same moment. The reset doesn't stand behind the sale.

The pricing has a small trap that works in your favor. Platform is the most expensive plan on the page, at $18, and extra emails cost less on it. By 50,000 emails a month it's the cheapest of the three.

**Pros:**
- The longest history on this list, on every plan
- Separate streams for app email and bulk email
- Ready-made templates for welcomes and password resets
- A sandbox for testing

**Cons:**
- 50,000 emails cost about $46 a month more than on Resend
- The free plan is 100 emails, enough to say hello
- A dedicated IP needs 300,000 emails a month

**Pricing (10,000 emails, billed monthly):**
- Basic: $15, extra emails $1.80 per 1,000
- Pro: $16.50, extras $1.30
- Platform: $18, extras $1.20

### 3. Resend

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

**Best for:** a new product that has to send its first email today

[Resend](https://resend.com/) is an email service that developers can get going quickly, with official code libraries and a test mode that never emails real people. You can write the emails as React components, so they sit in the same place as everything else you build.

For a new app, the free plan and the $20 plan are both hard to beat. Both keep 30 days of history, which is more than Mailgun or MailerSend give you for $35.

Two settings can spoil a good day. The free plan stops at 100 emails a day, and a decent launch uses that up before lunch. On paid plans, [sending stops at your limit](https://resend.com/docs/knowledge-base/account-quotas-and-limits) unless an admin has turned on pay-as-you-go. Turn it on the day you upgrade. Our [Resend pricing guide](/blog/resend-pricing) goes through the rest.

**Pros:**
- Free for 3,000 emails a month
- 30 days of history on every plan
- Quick to set up, with good code libraries

**Cons:**
- Stops at the limit unless you change a setting
- 100 emails a day on the free plan
- Less comfortable for people who don't write code

**Pricing (billed monthly):**
- Free: 3,000 emails
- Pro: $20 for 50,000, $35 for 100,000

### 4. Amazon SES

[![The Amazon SES page on the AWS site](/assets/blog/tools/amazon-ses.webp)](https://aws.amazon.com/ses/)

**Best for:** big senders with somebody on the team who already speaks AWS

[Amazon SES](https://aws.amazon.com/ses/) is Amazon's pay-as-you-go email service, and it's the cheapest thing on this page by a wide margin. A thousand emails cost [16 cents](https://aws.amazon.com/ses/pricing/) on the Essentials plan. There's no monthly plan, so there's no monthly limit to hit on the 28th.

You get what you'd expect for 16 cents. It sends the email and tells your systems what happened. With its deliverability dashboard switched on, someone with an AWS login can [search sent messages by recipient](https://repost.aws/knowledge-center/ses-track-email-vdm). If support should be able to do that without one, one of your engineers builds the screen.

At small volumes the saving is mostly a feeling. At 100,000 emails a month you're $19 better off than on Resend. At 2.5 million it's $400 against $1,150, and now it's a real conversation.

**Pros:**
- Costs a fraction of everything else here
- No plan to outgrow
- Up to $200 in credits for new AWS customers

**Cons:**
- AWS takes time to learn
- No history length on its pricing page
- You build the parts your support team would use

**Pricing:**
- Essentials: $0.16 per 1,000 emails, and $0.12 per GB of data on top
- À la carte: $0.10 per 1,000, and you pay for each feature you switch on

### 5. Mailgun

[![Mailgun's homepage](/assets/blog/tools/mailgun.webp)](https://www.mailgun.com/)

**Best for:** apps that need to read the answer

[Mailgun](https://www.mailgun.com/) is an email service for developers that's as good at receiving as it is at sending. Say you email a customer that the van comes at three, and they reply "can you make it after five?" Mailgun catches that reply and passes the text to your app, which can put it on the right order before the driver leaves. With a no-reply address, nobody would've seen it.

It also checks whether an address is real before you send to it, and you can send from the US or the EU in one account.

What lets it down is memory. [Below the $90 plan](https://www.mailgun.com/pricing/) you get five days of logs, or one. We looked at what that means day to day in [SendGrid vs Mailgun](/blog/sendgrid-vs-mailgun).

**Pros:**
- Turns replies into something your app can use
- Up to 1,000 sending domains from Foundation
- US and EU sending in one account

**Cons:**
- One day of logs on Free and Basic
- Phone and chat support only on Scale
- One sending domain below the $35 plan

**Pricing (billed monthly):**
- Free: 3,000 emails, 100 a day
- Basic: from $15 for 10,000
- Foundation: $35 for 50,000
- Scale: $90 for 100,000, with 30 days of logs

### 6. Mailtrap

[![Mailtrap's homepage](/assets/blog/tools/mailtrap.webp)](https://mailtrap.io/)

**Best for:** teams that have once emailed "test test 123" to every customer

[Mailtrap](https://mailtrap.io/) is an email service for product teams, with live sending on one side and a safe place to test on the other. The sandbox catches your test emails before they reach a real person. If the line above made you wince, you already know whether you need it.

Its reports are split by mailbox provider, and that's more useful than it sounds. "Delivery fell to 91%" is a worry. "Gmail is fine and Outlook isn't" is something you can fix this afternoon.

Mind that the sandbox and the sending are [sold separately](https://mailtrap.io/pricing/), each with its own free plan. We couldn't see the sandbox prices on the page we read.

**Pros:**
- Test emails can't escape
- Results for each mailbox provider
- Incoming email on every plan
- A good free plan, at 4,000 emails a month

**Cons:**
- Testing and sending are two purchases
- Free stops at 150 emails a day
- Five days of logs on the $15 plan

**Pricing (live sending, billed monthly):**
- Free: 4,000 emails
- Basic: $15 for 10,000, extras $1 per 1,000
- Business: $85 for 100,000

### 7. MailerSend

[![MailerSend's homepage, with its email builder](/assets/blog/tools/mailersend.webp)](https://www.mailersend.com/)

**Best for:** companies where a designer cares what the receipt looks like

[MailerSend](https://www.mailersend.com/) is a transactional email and text service with a drag-and-drop builder on every plan. The designer moves things around, the developer looks after the sending, and neither has to explain their job to the other.

Don't be charmed by the $7 plan. It has one domain and [one day of history](https://www.mailersend.com/pricing), so a complaint about Monday's email can't be checked on Wednesday. The $35 plan is the real starting point, with ten domains, a week of history and live chat.

It sends texts as well, in the US and Canada, from the $35 plan up.

**Pros:**
- Drag-and-drop builder, even for free
- Keeps sending past your limit
- 30% off for nonprofits

**Cons:**
- One day of history on Hobby
- 30 days of history costs $110 a month
- The free plan asks for a card

**Pricing (billed monthly):**
- Free: 500 emails
- Hobby: $7 for 5,000
- Starter: $35 for 50,000
- Professional: $110 for 50,000

### 8. SendGrid

[![SendGrid's homepage at Twilio](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

**Best for:** companies past 100,000 emails a month that already have a Twilio bill

[SendGrid](https://www.twilio.com/en-us/sendgrid) is Twilio's email service, and it's been the default answer to "how do we send email?" for so long that you may already have an account from a previous job. The API Pro plan comes with your own IP address and single sign-on, which is the point where larger companies start to nod.

On the small plan, it's harder to love. [Essentials](https://www.twilio.com/en-us/products/email-api/pricing) can search back three days. The free trial is over after 60, so a side project can't live here.

If you're here because the free plan ended, our [SendGrid alternatives](/blog/best-sendgrid-alternatives) list has several that still have one.

**Pros:**
- Clear prices up to 2.5 million emails a month
- Your own IP address on Pro
- Email and texts from one company

**Cons:**
- Three days of history on Essentials, seven on Pro
- No lasting free plan
- One extra teammate on Essentials

**Pricing (billed monthly):**
- Essentials: $19.95 for 50,000, $34.95 for 100,000
- Pro: from $89.95

## Transactional email services comparison

Here's one company for all eight. It's made up: it rents out furniture, and customers manage everything online. In a month it sends 18,000 sign-in codes, 22,000 receipts and 10,000 "the van is on its way" notices. That's 50,000 emails.

Then Mara, who rents a desk, writes to say that her receipt from 12 days ago never came. Can support find it?

| Service and plan | 50,000 emails | Days you can look back | Mara's receipt | At the limit |
|---|---|---|---|---|
| [Amazon SES](https://aws.amazon.com/ses/pricing/) Essentials | $8 | Not listed | Maybe, in the AWS console | No monthly limit |
| [SendGrid](https://www.twilio.com/en-us/products/email-api/pricing) Essentials | $19.95 | 3 | Gone | Sends, bills next month |
| [Resend](https://resend.com/pricing) Pro | $20 | 30 | Found | Stops, unless you change it |
| [Mailgun](https://www.mailgun.com/pricing/) Foundation | $35 | 5 | Gone | Sends and bills |
| [MailerSend](https://www.mailersend.com/pricing) Starter | $35 | 7 | Gone | Sends and bills |
| [Mailtrap](https://mailtrap.io/pricing/) Basic | About $55 | 5 | Gone | Sends and bills |
| [Postmark](https://postmarkapp.com/pricing) Platform | About $66 | 45 | Found | Sends and bills |
| [Claritia](/pricing) Growth | $89 | Not listed | Ask us | Add a pack, from $10 |

For Mailtrap and Postmark we added the listed price for extra emails to a smaller plan. A bigger plan may cost less, so ask them.

Only two of the eight, on these plans, list a history long enough to find Mara's receipt. Between those two, I'd take Resend if questions like hers come once a month, and Postmark if they come every day. The $46 between them is about an hour of somebody's time.

The last column deserves a minute as well. Stopping at the limit protects you from a bug. If something loops and sends 40,000 extra emails, your bill doesn't move. But a record month looks exactly the same to the service, and then your best week ever is the week nobody can sign in.

If you send codes, I'd choose the kind that keeps going. Those 40,000 extra emails would cost about $48 on Postmark's Platform plan. You'd be annoyed, and you'd get over it.

## 2 transactional emails to copy

The service delivers the email. You still have to write it, and most of us leave that to whoever is finishing the feature at six in the evening. Change the parts in brackets.

:::copy A sign-in code
**Subject:** [code] is your sign-in code

Hi,

Here's your code for [app name]: **[code]**

It works for [number] minutes. If you didn't ask for it, you can ignore this email and nothing will change.

[App name]
:::

The code is in the subject so people can read it from the notification and never open the email. There's no link on purpose, because a link in a sign-in email is what a scam looks like.

:::copy A receipt
**Subject:** Your [shop name] receipt, order [number]

Hi [first name],

Thanks for your order. We've got it, and we expect to deliver it by [date].

[Item], [quantity]: [price]

Delivery: [price]

**Total: [price]**, paid with [card type] ending in [last four]

Need to change something? Reply to this email before [time] and we'll sort it out.

[Your name or shop name]
:::

It answers the two questions that would otherwise reach your support inbox: when does it come, and how do I change it. If you send this one, make sure a person reads the replies.

## How to choose a transactional email service

Go through your support inbox and find the last five messages about an email that didn't arrive. Look at the gap between the day it was sent and the day they wrote.

If it's hours, nearly anything here will do, and you can choose by price. If it's a week or two, you want Postmark or Resend, or you want to keep your own copy of important emails. If you can't find five such messages, enjoy that, and start on a free plan.

Then sign up for one and send yourself the code email above. Watch how long it takes on your phone. When it works, do these before your customers arrive:

:::checklist Before you send the first real one
- Use a subdomain only for app email, such as mail.yourapp.com, so a newsletter can't hurt it
- Add the SPF, DKIM and DMARC records the service gives you
- Find out what happens at your monthly limit, and set an alert before you reach it
- Send every email to yourself and open it on a phone
- Keep your own copy of receipts if the history is short
:::

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to design one receipt in your own colors and send it to yourself with a single call.

## FAQs about transactional email services

### Which transactional email service is the cheapest?

Amazon SES, at about $16 for 100,000 emails on Essentials. Resend and SendGrid come next at around $35, and they're a lot less work.

### Which transactional email services are free?

Mailtrap gives you 4,000 emails a month, Resend and Mailgun 3,000, MailerSend 500 and Postmark 100. [Mailjet](https://www.mailjet.com/pricing/) isn't on our list because it leans toward newsletters, but it has 6,000. Look at the daily caps too: they're between 100 and 200 emails on most of these.

### Can I use Gmail to send transactional emails?

For a handful a day, yes. Once strangers depend on it, you'll want delivery records, templates and a limit you can see coming.

### Can I send newsletters from the same service?

Often you can. Keep them on their own stream or subdomain. If the newsletter matters as much as the receipts, you'll be happier with one of these [email APIs for marketing](/blog/email-marketing-api).

### Do I need a dedicated IP address?

Probably not yet. An address of your own needs steady traffic to build up a good name, and a quiet one can do worse than a shared one. Think about it when you send a lot every day.
