---
title: 8 Best Transactional Email Services (2027)
description: Compare 8 transactional email services for 2027 by price, how long they remember an email, and what happens at your limit. With two templates to copy.
category: Email API
kind: workflow
date: 2027-06-25
---

Somebody is standing in their kitchen with your app open, waiting for a six-digit code. They've checked their email twice. They'll check once more, and then they'll go and do something else, and they may not come back.

That's one way a transactional email can let you down. The other is slower. Two weeks after an order, a customer writes to say the receipt never came, and your support person has to find out if that's true. Whether they can depends on a line in the pricing table that nobody reads when they sign up.

We compared eight services with those two people in mind, the one waiting now and the one who asks later. We looked at price, how long each service remembers an email, and what it does when you reach your limit. We haven't ranked them by delivery speed, because we don't have numbers we'd trust. Everything was read on the companies' own pages on December 22, 2026. Claritia is ours, and it's first for small companies where the same person looks after the newsletter and the receipts. No newsletter? Go straight to Postmark or Resend.

## What Is a Transactional Email Service?

A transactional email service sends the emails your app owes to one person: a receipt, a sign-in code, a password reset, a "your order is on its way". The customer does something, your app makes a call, and the service sends the email and writes down what happened.

It's different from a newsletter in one important way. You decide when a newsletter goes out. The customer decides when a receipt does, because they've just paid you and they're looking at their phone.

Most services give you:

- An API and SMTP, two ways for your app to hand over an email
- Templates with gaps for the name, the amount and the order number
- Help with the domain records that prove the email is from you
- A history of what was sent, delivered, opened or bounced

The first three are much the same everywhere. The last one runs from 1 day to 45, and that's where this list gets interesting.

## Do You Really Need One?

If you have thirty customers, Gmail will do. You can check your sent folder like everybody else.

After that it gets shaky. A sign-in code that's an hour late is useless. A server that somebody set up in a hurry can end up in spam without anyone noticing. And "did it arrive?" becomes a question nobody in the company can answer. A service like the ones below takes care of all three, and at a small volume most of them are free or close to it.

What it won't do is write the email. A confusing receipt gets delivered just as fast as a clear one, which is why there are [two templates](#two-emails-worth-getting-right) further down.

## The 8 Best Transactional Email Services in 2027

### Quick match

| Your situation | Start with |
|---|---|
| The same person does the receipts and the newsletter | [Claritia](#1-claritia) |
| Support looks up old emails every week | [Postmark](#2-postmark) |
| You're launching something and money is tight | [Resend](#3-resend) |
| Millions of emails, and you know AWS | [Amazon SES](#4-amazon-ses) |
| Customers answer your automatic emails | [Mailgun](#5-mailgun) |
| You once sent a test to real people | [Mailtrap](#6-mailtrap) |
| A designer makes the emails | [MailerSend](#7-mailersend) |
| Your texts already go through Twilio | [SendGrid](#8-sendgrid) |

### 1. Claritia

![A coffee shop's order receipt in Claritia, with the API call above a live log](/assets/blog/ui/ui-email-transactional.webp)

**Best for:** small companies that want the receipt to look like it's from them

[Claritia](/platform/email) is an AI marketing platform that sends your app's emails as well, and it's our own product. In most small companies the newsletter gets attention every month and the receipt got attention once. You change your logo, and for the next two years every paying customer sees the old one.

In Claritia both live in the same library with the same colors. A developer adds one call at the start, and after that whoever writes for the company can change the words. The newsletter, the social posts and the sign-up form come out of the same account.

Most of the price is for that second half, so if you won't use it, don't buy it. The seven services below cost less for sending alone. We don't list dedicated IP addresses or incoming mail on our plans, either.

**When a customer says it never came:** there's a log of who got each email and who opened it. Our pricing page doesn't say how far back it goes, so ask us if your support team depends on it.

**Pros:**
- One look for receipts and campaigns
- Anyone on the team can fix a typo
- Unlimited contacts, and unlimited teammates on paid plans

**Cons:**
- The highest price here for 50,000 emails
- No dedicated IP or incoming mail listed
- The Free plan stops at 500 emails a month

**[Pricing](/pricing):**
- Free: $0, 500 emails a month
- Growth: $59/month, 10,000 emails
- Pro: $199/month, 50,000 emails
- Extra emails: $15 for 10,000 on Growth, or $10 on Pro

### 2. Postmark

[![Postmark's homepage, an email delivery service](/assets/blog/tools/postmark.webp)](https://postmarkapp.com/)

**Best for:** any product where people write in about their emails

[Postmark](https://postmarkapp.com/) is an email delivery service that cares about this kind of email more than any other. If you asked us for one name and didn't tell us anything else, we'd say this one.

It keeps your app's emails and your bulk emails in separate streams. That matters on the day you announce something to 9,000 people and one of them forgets her password at that very moment. Her reset doesn't stand in line behind the announcement.

Look at all three plans before you pick the cheapest. Basic starts at $15 and Platform at $18, but Platform's extra emails cost less. At 50,000 a month, Basic comes to $87 and Platform to $66.

**When a customer says it never came:** you can open the email itself, as they got it, for 45 days. On every plan.

**Pros:**
- The longest history on this list
- Separate streams for app and bulk email
- Ready-made welcome and password templates

**Cons:**
- About $46 a month more than Resend at 50,000 emails
- Only 100 free emails a month
- A dedicated IP needs 300,000 emails a month

**[Pricing](https://postmarkapp.com/pricing) (10,000 emails a month):**
- Basic: $15/month, then $1.80 per 1,000
- Pro: $16.50/month, then $1.30 per 1,000
- Platform: $18/month, then $1.20 per 1,000

### 3. Resend

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

**Best for:** new products that want to send their first email today

[Resend](https://resend.com/) is an email service for developers, and it's quick to get going. There are official libraries, a test mode that doesn't email real people, and you can write emails as React components next to the rest of your code.

It's good value while you're small. 3,000 emails a month cost nothing, and 50,000 cost $20. Mind the daily limit, though, which is 100 emails on the free plan. That's plenty until the launch goes well, and then sign-up number 101 waits for a confirmation that isn't coming.

The paid plan has no daily limit but it does have a monthly one, and sending [stops there](https://resend.com/docs/knowledge-base/account-quotas-and-limits) unless an admin has turned on extra emails. Turn that on the day you upgrade. You won't remember it later.

**When a customer says it never came:** you can look back 30 days, even on the free plan.

**Pros:**
- 30 days of history on every plan
- Free up to 3,000 emails a month
- Fast to set up

**Cons:**
- Stops at the limit unless you change a setting
- 100 emails a day on the free plan
- Less friendly if you don't write code

**[Pricing](https://resend.com/pricing):**
- Free: 3,000 emails/month
- Pro: $20/month for 50,000, $35 for 100,000

### 4. Amazon SES

[![The Amazon SES page on the AWS site](/assets/blog/tools/amazon-ses.webp)](https://aws.amazon.com/ses/)

**Best for:** companies that send enormous amounts and have someone who speaks AWS

[Amazon SES](https://aws.amazon.com/ses/) is Amazon's pay-as-you-go email service. It costs 16 cents per 1,000 emails. There's no plan, so there's no limit to hit, and nobody on this list comes close.

Whether it's worth it is a question of size. At 100,000 emails a month you'd pay $16 where Resend charges $35, and $19 won't buy much of an engineer's time. At 2.5 million it's $400 against $1,150. Now you're saving $750 every month, and the engineer looks cheap.

**When a customer says it never came:** somebody with an AWS login can [search by recipient](https://repost.aws/knowledge-center/ses-track-email-vdm), once the right dashboard is turned on. You probably don't want to give everyone in support that login, so an engineer builds them a screen.

**Pros:**
- Cheapest by a mile
- Nothing to outgrow
- Up to $200 in credits for new AWS customers

**Cons:**
- AWS takes some learning
- The pricing page doesn't say how long records are kept
- The friendly parts are yours to build

**[Pricing](https://aws.amazon.com/ses/pricing/):**
- Essentials: $0.16 per 1,000 emails
- Data: $0.12 per GB
- À la carte: $0.10 per 1,000, if you'd like to pay for each feature by itself

### 5. Mailgun

[![Mailgun's homepage](/assets/blog/tools/mailgun.webp)](https://www.mailgun.com/)

**Best for:** apps whose customers write back

[Mailgun](https://www.mailgun.com/) is an email service for developers that's as good at receiving as it is at sending. You tell a customer the van comes at three. She answers, "Could you make it after five?" If that notice came from a no-reply address, her question goes nowhere and your driver rings a doorbell for nothing. Mailgun takes the reply and hands it to your app.

It can also check that an address is real before you send to it, and one account can send from the US or the EU.

**When a customer says it never came:** she'd better be quick. Free and Basic remember one day, and the $35 plan remembers five. You get 30 days at $90. On the smaller plans, keep your own copy of anything important.

**Pros:**
- Turns replies into something your app can use
- 1,000 sending domains from the $35 plan
- US and EU sending

**Cons:**
- One day of logs on Free and Basic
- One sending domain below $35
- Phone and chat support only at $90

**[Pricing](https://www.mailgun.com/pricing/):**
- Free: 3,000 emails/month, 100 a day
- Basic: from $15/month, 10,000 emails
- Foundation: $35/month, 50,000 emails
- Scale: $90/month, 100,000 emails

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and make a receipt you'd be happy to get yourself.

### 6. Mailtrap

[![Mailtrap's homepage](/assets/blog/tools/mailtrap.webp)](https://mailtrap.io/)

**Best for:** teams who've sent "test test please ignore" to 4,000 customers, or fear they will

[Mailtrap](https://mailtrap.io/) is an email service with a sandbox. Your app sends its test emails there and that's as far as they get. You can use realistic orders, real-looking names and every strange combination you can think of, and nobody outside the team sees any of it.

For live email, it shows your results for each mailbox provider separately. If Gmail is accepting everything and Outlook isn't, one average number hides that. Two numbers don't.

The sandbox and the live sending are separate products with separate prices. The page we read only listed prices for sending.

**When a customer says it never came:** five days of logs on the $15 plan, and fifteen on the $85 one.

**Pros:**
- A safe place to test
- Results for each mailbox provider
- 4,000 free emails a month

**Cons:**
- Testing and sending are two purchases
- 150 emails a day on the free plan, and then it stops
- Short logs on the cheaper plan

**[Pricing](https://mailtrap.io/pricing/) (live sending):**
- Free: 4,000 emails/month
- Basic: $15/month, 10,000 emails
- Business: $85/month, 100,000 emails
- Extra emails: $1 per 1,000 on Basic, $0.88 on Business

### 7. MailerSend

[![MailerSend's homepage, with its email builder](/assets/blog/tools/mailersend.webp)](https://www.mailersend.com/)

**Best for:** teams where the person with taste doesn't code

[MailerSend](https://www.mailersend.com/) is an app email and text service with a drag-and-drop builder on every plan. Usually a designer draws the receipt, a developer rebuilds it, and the designer points out that the spacing is wrong. Here the designer makes the actual email, and the developer connects it once.

The $7 plan is tempting. It comes with one domain and one day of history, so think of $35 as the real starting price if you have customers who ask questions.

**When a customer says it never came:** one day on Hobby, seven on Starter. Thirty days costs $110 a month.

**Pros:**
- A builder on every plan, even the free one
- Keeps sending when you pass your limit
- Texts to the US and Canada from $35

**Cons:**
- Almost no history on Hobby
- The free plan wants a card
- A big jump for a longer history

**[Pricing](https://www.mailersend.com/pricing):**
- Free: 500 emails/month
- Hobby: $7/month, 5,000 emails
- Starter: $35/month, 50,000 emails
- Professional: $110/month, 50,000 emails

### 8. SendGrid

[![SendGrid's homepage at Twilio](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

**Best for:** bigger senders who are with Twilio already

[SendGrid](https://www.twilio.com/en-us/sendgrid) is Twilio's email service. It makes most sense on the Pro plan, from $89.95 a month, where you get your own IP address and people can log in with their company account. If your texts go through Twilio too, that's one supplier fewer to chase.

The smaller plan is harder to get excited about. It's $19.95 for 50,000 emails, and Resend asks five cents more and remembers ten times as long.

There's a 60-day trial and no free plan after it. If that's what brought you here, we have a longer list of [SendGrid alternatives](/blog/best-sendgrid-alternatives).

**When a customer says it never came:** three days on Essentials, seven on Pro.

**Pros:**
- Clear prices up to 2.5 million emails
- Your own IP address on Pro
- Email and texts from one company

**Cons:**
- Three days of history on Essentials
- No lasting free plan
- One extra teammate on Essentials

**[Pricing](https://www.twilio.com/en-us/products/email-api/pricing):**
- Essentials: $19.95/month for 50,000, $34.95 for 100,000
- Pro: from $89.95/month

## Transactional Email Services Comparison

Take a company that delivers vegetable boxes. People sign in to skip a week, they get a receipt, and they get a note when the box is on its way. That's about 50,000 emails a month. Today a customer wrote in about a receipt from 12 days ago. Can support find it?

| Service and plan | 50,000 emails | Remembers | Finds the receipt? | At your limit |
|---|---|---|---|---|
| Amazon SES Essentials | $8 | Not listed | Maybe, with an AWS login | No limit |
| SendGrid Essentials | $19.95 | 3 days | No | Keeps sending, bills you next month |
| Resend Pro | $20 | 30 days | Yes | Stops, unless you change it |
| Mailgun Foundation | $35 | 5 days | No | Keeps sending, bills you |
| MailerSend Starter | $35 | 7 days | No | Keeps sending, bills you |
| Mailtrap Basic | $55 | 5 days | No | Keeps sending, bills you |
| Postmark Platform | $66 | 45 days | Yes | Keeps sending, bills you |
| [Claritia](/pricing) Pro | $199 | Not listed | Ask us | You add a pack, $10 for 10,000 |

For Mailtrap and Postmark we added extra emails to a smaller plan, so a bigger plan might come out cheaper.

Only two rows say yes, and they aren't next to each other in price. If you get one of these questions a month, Resend is enough. If you get one a day, the extra $46 for Postmark is about the best money you'll spend.

### About that last column

It's tempting to like the services that stop. They protect you from a bug that sends the same email 40,000 times.

But a service can't tell a bug from a good week. If your orders double, it stops then, too, and the person in the kitchen never gets her code. Meanwhile, those 40,000 mistakes would cost about $48 on Postmark's Platform plan. That's an annoying morning. Locking out your customers is worse. Pick one that keeps going, and set an alert so you hear about it early.

## Two Emails Worth Getting Right

Most teams spend two weeks choosing the service and four minutes on the words. These are the two emails nearly every app sends. Take them.

:::copy Sign-in code
**Subject:** [code] is your sign-in code

Hi,

Here's your code for [app name]: **[code]**

It works for [number] minutes. If you didn't ask for it, you can ignore this email and nothing will change.

[App name]
:::

The code is in the subject line, so people can read it on the lock screen and never open the email. There's no link in it, because "click here to sign in" is what the scammers write.

:::copy Order receipt
**Subject:** Your [shop name] receipt, order [number]

Hi [first name],

Thank you for your order. We expect to deliver it by [date].

[Item], [quantity]: [price]

Delivery: [price]

**Total: [price]**, paid with [card type] ending in [last four]

If you need to change something, reply to this email before [time] and we'll help you.

[Your name or shop name]
:::

When will it come, and can I still change it? Those are the two things people write to you about after they've paid. This answers both, so they don't have to. Just make sure somebody reads the replies.

## How to Choose

Open your support inbox and find the last five messages about an email that didn't arrive. For each one, count the days between the email and the complaint.

That's how much history you need. If people write within the hour, nearly everything here will do and you can go by price. If they write after a week or two, it's Postmark or Resend. If you can't find five messages, you're still small, so take a free plan and get back to work.

Before real customers get anything:

- Send app emails from their own subdomain, like mail.yourapp.com, so a bad newsletter can't hurt them.
- Add the SPF, DKIM and DMARC records the service gives you.
- Find out what happens at your limit, and set an alert below it.
- Open every email on your phone. All of them, including the refund.

## Conclusion

Postmark, if people ask you about old emails. Resend, if you're new and careful with money. SES, once you're sending millions. And if the receipt and the newsletter are on the same person's list for Monday, have a look at what we've made.

Then sign up and send yourself the code email. Stand in your kitchen and count the seconds.

## FAQ

### What is the cheapest transactional email service?

Amazon SES, at about $16 for 100,000 emails. Resend and SendGrid are both around $35 for that many and take a lot less setting up.

### Are there free transactional email services?

Yes. Every month you get 4,000 emails with Mailtrap, 3,000 with Resend or Mailgun, 500 with MailerSend and 100 with Postmark. [Mailjet](https://www.mailjet.com/pricing/) gives you 6,000, though it leans more towards newsletters. Most of them have a daily limit too, between 100 and 200.

### Can I send transactional emails from Gmail?

For a handful a day, sure. Once a customer is waiting for one, use a service with a record of what it sent.

### Can the same service send my newsletter?

Often. Keep it on a separate stream or subdomain. If the newsletter matters as much to you as the receipts, read our list of [email APIs for marketing](/blog/email-marketing-api).

### Do I need my own IP address?

Probably not yet. It needs steady traffic to build a good name, and a quiet one can do worse than a shared one. Think about it when you're sending a lot every single day.
