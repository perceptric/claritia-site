---
title: 8 Best Transactional Email Services (2027)
description: Compare 8 transactional email services for 2027 by price, how long they remember an email, and what happens at your limit. With two templates to copy.
category: Email API
kind: workflow
date: 2027-06-25
---

When someone signs in to your app and waits for a six-digit code, that email has to arrive quickly. If it doesn't, they'll check their inbox a couple of times and then give up, and they may not try again.

Transactional emails can also cause trouble much later. A customer writes two weeks after an order to say they never got a receipt, and your support team has to find out what happened. Whether they can depends on how long your email service keeps its records, which is easy to miss when you're comparing prices.

This guide compares eight transactional email services on both points. We look at what each one costs, how long it remembers an email, and what it does when you reach your monthly limit. You won't find a ranking by delivery speed, because we don't have figures we'd trust. There are also two templates near the end, for a sign-in code and a receipt.

## What is a transactional email service?

A transactional email service sends the messages your app or website owes to one person, such as a receipt, a password reset or a shipping notice. The customer does something, your app makes a call, and the service sends the email and records what happened to it.

A newsletter works the other way around. You decide when to send it, and it goes to many people at once. With a receipt, the customer sets the timing, and they're usually looking at their phone waiting for it.

Most services include:

- An API and SMTP, which are two ways for your app to hand over an email
- Templates with placeholders for details like the name, the amount and the order number
- Help with the domain records that prove the email comes from you
- A history of what was sent, delivered, opened or bounced

The first three are similar everywhere. The history varies a lot, from one day to 45.

## Do you need one?

If you have 30 customers, you can send these emails from Gmail and check your sent folder when someone asks.

It stops working once your app sends them automatically. A code that arrives an hour late is no use to anyone, and a mail server that was set up in a hurry can start landing in spam without anybody noticing. A proper service deals with both, and at small volumes most of them are free or close to it.

### What to look for

- **How far back can you look?** Count the days between a typical order and a typical complaint. If customers write after a week or two, a service with three days of history won't help you.
- **What happens at the limit?** Some services stop sending when you've used your monthly emails, and others carry on and charge you. Stopping sounds safer until it blocks sign-in codes on your best day of the year.
- **Who edits the emails?** If the design is stored in the code, only developers can change it. Some services have an editor that anybody can use.

## The 8 best transactional email services in 2027

| Service | Best for | Remembers emails for | Price a month |
|---|---|---|---|
| [Claritia](#1-claritia) | Receipts and newsletters done by the same person | 30 days | $59, or a free plan |
| [Postmark](#2-postmark) | Support teams that look up old emails | 45 days | $15, or a free plan |
| [Resend](#3-resend) | New products on a small budget | 30 days | $20, or a free plan |
| [Amazon SES](#4-amazon-ses) | Very high volumes | Not listed | $0.16 per 1,000 emails |
| [Mailgun](#5-mailgun) | Apps whose customers reply | 1, 5 or 30 days | $15, or a free plan |
| [Mailtrap](#6-mailtrap) | Testing before you send | 3 to 30 days | $15, or a free plan |
| [MailerSend](#7-mailersend) | Emails made by a designer | 1, 7 or 30 days | $7, or a free plan |
| [SendGrid](#8-sendgrid) | Companies that already use Twilio | 3 or 7 days | $19.95 |

Everything here was read on the companies' own pages on December 22, 2026, except Claritia's plans and features, which were checked on January 2, 2027.

### 1. Claritia

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

- **Best for:** small software companies where one person looks after both app emails and marketing emails
- **Pricing:** Free plan with 100 transactional emails a month; paid plans from $59/month with 10,000
- **What stands out:** app emails and campaigns share one editor, one brand and one contact list

[Claritia](/platform/email) is an AI marketing platform with a transactional email API. Your app calls it to send receipts, sign-in codes, password resets and trial notices, and the emails themselves are designed in the same editor as your newsletters. Transactional sends have their own monthly count, so a big campaign doesn't use up the emails your app needs.

![A receipt designed in Claritia, the API call that sends it, and the log of recent sends](/assets/blog/ui/ui-email-transactional.webp)

#### How transactional email works in Claritia

1. **Import your brand.** Claritia reads your website and saves the logo, colors, fonts, button style and tone. Every template starts from them.
2. **Get the first set of emails.** "Connect your app" drafts the emails a product usually needs: seven for software, six for a store, five for a booking business. You can also describe one to Tia, the AI agent, or start from a template.
3. **Add the call to your code.** A developer sends the template's ID, the recipient and the data to `POST /api/v1/emails/send`. Claritia gives you the code, or a prompt to paste into an AI coding tool such as Cursor.
4. **Edit without a deploy.** The template lives in Claritia, so a marketer or support lead can change the wording and publish it. The code keeps calling the same ID.

#### Key features

- **Sending options:** each call takes up to 5 attachments (10 MB in total), 5 cc and 5 bcc addresses, and a send time up to 7 days ahead. A batch call takes 100 emails.
- **Protection against bad sends:** an idempotency key stops a retry from sending the same receipt twice. If a template needs an invoice number and your app didn't pass one, the call is refused and the customer never sees a blank.
- **Conditional content:** a block can appear only for people on a certain plan or with a certain tag, so one receipt template can cover monthly and yearly customers.
- **Logs for support:** every send is listed as delivered, scheduled or a problem. Opening one shows its timeline, the email as it looked and the data behind it, with a Resend button. The data and the button are available for 30 days.
- **Webhooks:** your app can hear when an email is sent, delivered, bounced, marked as spam, blocked, failed or replied to.
- **Follow-ups from the same events:** your app can also send an event such as "trial started" to begin a [workflow](/workflow-templates) with delays and if/else branches. The ready-made trial workflow sends four emails over 11 days and stops when Stripe records a payment.

#### Who benefits most

- **Founders and small product teams** get a full set of branded app emails without designing each one.
- **Marketers** can fix a receipt or an onboarding email themselves, and a rebrand doesn't leave the app emails behind.
- **Support** can look up what a customer was sent in the past month and send it again.
- **Developers** keep one short API call in the code and hand the wording to someone else.

#### Claritia pros and cons

Claritia makes sense if you'd otherwise pay for a transactional service, a newsletter tool and a form builder, and the same few people would be using all of them.

If a developer looks after your app's emails and there's no newsletter, go for Postmark or Resend. They cost less and are built around the API.

**Where Claritia shines:**
- **Anyone can edit the emails**: Wording and design are separate from your code, so a typo in a receipt doesn't need a developer.
- **30 days of history on every plan**: That includes Free. Mailgun and MailerSend ask for their higher plans to go back that far.
- **Two separate email counts**: Growth gives you 10,000 transactional emails on top of 10,000 campaign and workflow emails.

**What could be improved:**
- **No open or click tracking on transactional emails**: You can see that a receipt was delivered, but not whether it was read.
- **It stops at the limit**: Once the month's transactional emails are used, the API refuses new ones. Owners get a warning at 80% and again at 100%.
- **Slower than the specialists**: Growth sends 2 emails a second and Scale 30. New workspaces also start at 1,000 a day, and that limit is gone after six weeks.
- **No dedicated IP**: If you need your own sending address, or full incoming email, Mailgun or Postmark is the better choice.

#### Claritia pricing

There's no charge for contacts on any of the [plans](/pricing), and each one covers campaigns, social posts and forms too:

- **Free**: $0, for 100 transactional and 500 marketing emails a month.
- **Growth**: $59/month, for 10,000 of each.
- **Pro**: $199/month, for 50,000 of each.
- **Scale**: $499/month, for 250,000 transactional and 200,000 marketing emails.

### 2. Postmark

[![Postmark's homepage, an email delivery service](/assets/blog/tools/postmark.webp)](https://postmarkapp.com/)

- **Best for:** products whose customers regularly ask about their emails
- **Pricing:** 100 emails a month free; paid plans from $15 to $18 for 10,000 emails
- **What stands out:** you can open the full email as it was sent, up to 45 days later

[Postmark](https://postmarkapp.com/) is an email delivery service for developers. It handles bulk email as well, but the features that set it apart are the ones for app email, and it's the safest general recommendation on this list.

The history is the best example. Every plan stores the complete message for 45 days, so your support team can see exactly what a customer was sent and whether it was delivered. Most services here keep only a few days of records on their cheaper plans.

It also keeps app emails and bulk emails in separate streams. If you announce something to 9,000 people and one of them asks for a new password at that moment, the password email doesn't have to wait behind the announcement.

When you reach your limit, paid plans keep sending and charge for the extra emails. That's convenient, but the rate depends on your plan, and the cheapest plan has the highest rate. At 50,000 emails a month, Basic comes to $87 and Platform to $66.

#### Postmark pros and cons

If you don't know which service to choose and your customers depend on your emails, Postmark is a very good place to start.

If you're watching every dollar, Resend sends the same 50,000 emails for $20 and still keeps 30 days of history.

**Where Postmark shines:**
- **Support can answer the question**: They can check the actual message, and won't have to guess from a delivery status.
- **Urgent emails stay out of the queue**: Bulk sends go through their own stream.
- **Useful starting templates**: Welcome and password emails are ready to adapt.

**What could be improved:**
- **It costs more at higher volumes**: At 50,000 emails, you'd pay about $46 a month more than with Resend.
- **The free plan is only for testing**: 100 emails a month is too few for a live product.
- **No incoming email on Basic**: You need Pro or Platform if your app has to process replies.

#### Postmark pricing

All three [paid plans](https://postmarkapp.com/pricing) include 10,000 emails and differ in what you pay after that:

- **Basic**: $15/month, plus $1.80 for each extra 1,000. Up to 5 domains.
- **Pro**: $16.50/month, plus $1.30 for each extra 1,000. Up to 10 domains.
- **Platform**: $18/month, plus $1.20 for each extra 1,000. No limit on domains or users.

A dedicated IP starts at $50 a month and requires 300,000 emails a month.

### 3. Resend

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

- **Best for:** new products that need to start sending today
- **Pricing:** 3,000 emails a month free; $20 for 50,000; $35 for 100,000
- **What stands out:** a low price combined with a 30-day history

[Resend](https://resend.com/) is an email service for developers that's quick to set up. It has official libraries for your code, a test mode that doesn't email real people, and support for writing emails as React components.

It offers the best balance of price and history on this list. Thirty days of records come with every plan, including the free one, and 50,000 emails cost $20 a month. SendGrid charges five cents less for that volume and keeps three days.

The limits need some attention. The free plan allows 100 emails a day, so if your launch goes well, the 101st person to sign up won't get their confirmation. The paid plan has no daily limit, but it does [stop sending](https://resend.com/docs/knowledge-base/account-quotas-and-limits) once you've used your monthly emails, unless an admin has turned on pay-as-you-go. Do that on the day you upgrade.

#### Resend pros and cons

Resend is a great fit for a small team with a developer who wants to get this done quickly and cheaply.

If nobody on your team writes code, it will feel technical. MailerSend has a visual editor and is easier for non-developers.

**Where Resend shines:**
- **Long history at a low price**: You'd have to pay Mailgun $90 or MailerSend $110 a month for the same 30 days.
- **A useful free plan**: 3,000 emails a month can carry a new product through its first months.
- **Fits into your code**: Developers can keep emails next to the features that send them.

**What could be improved:**
- **It stops by default**: Reaching the monthly limit blocks sign-in codes and receipts until someone changes the setting.
- **A tight daily limit on Free**: You could reach 100 emails in an hour on launch day.
- **Every recipient counts**: Each address in To, CC and BCC uses up one email, and so does each email you receive.

#### Resend pricing

These are the [transactional plans](https://resend.com/pricing). Newsletters are priced separately, by contact:

- **Free**: 3,000 emails a month on up to 3 domains.
- **Pro**: $20/month for 50,000 emails, up to 10 domains.
- **Scale**: $90/month for 100,000 emails, up to 1,000 domains.
- **Enterprise**: custom pricing, with single sign-on and an uptime promise.

### 4. Amazon SES

[![The Amazon SES page on the AWS site](/assets/blog/tools/amazon-ses.webp)](https://aws.amazon.com/ses/)

- **Best for:** companies that send millions of emails and already use AWS
- **Pricing:** $0.16 for every 1,000 emails, with no monthly plan on Essentials
- **What stands out:** at high volumes it costs a fraction of the others

[Amazon SES](https://aws.amazon.com/ses/) is Amazon's email service. There's no monthly plan on Essentials, so there's no plan limit to reach. You send what you need and pay for that amount.

Whether it's worth choosing depends mostly on size. At 100,000 emails a month, you'd pay $16 where Resend charges $35, and the $19 difference won't cover much of a developer's time. At 2.5 million, it's $400 compared with $1,150. Saving $750 every month is a much better reason to take on the extra work.

There is extra work, because SES gives you the sending and little else. When a customer reports a missing email, someone with access to AWS can [search by recipient](https://repost.aws/knowledge-center/ses-track-email-vdm), once the right dashboard has been turned on. You probably won't want to give your whole support team that access, so a developer would need to build them a simple search page.

#### Amazon SES pros and cons

Choose SES if email is a noticeable part of your costs and you have developers who know AWS.

At smaller volumes, the time you'd spend on it is worth more than the savings. Resend or SendGrid will have you sending much sooner for around $20.

**Where Amazon SES shines:**
- **The price barely matters**: You can send 50,000 emails for about $8.
- **It grows with you**: There are no plan changes to plan around, and the rates drop after 10 million emails a month.
- **Credits for new customers**: New AWS accounts get up to $200 to use within a year.

**What could be improved:**
- **You need to know AWS**: Setting up access, tracking and alerts takes some learning.
- **Record keeping isn't explained**: The pricing page doesn't say how long you can look back.
- **No editor for your team**: Changing a receipt will be a developer's task.

#### Amazon SES pricing

[SES](https://aws.amazon.com/ses/pricing/) charges per recipient, and attachments are extra at $0.12 per GB:

- **À la carte**: $0.10 per 1,000 emails if you only want sending.
- **Essentials**: $0.16 per 1,000, with tools for checking delivery.
- **Pro**: $0.22 per 1,000 and $105 a month, with managed dedicated IPs.
- **Enterprise**: $0.23 per 1,000 and $500 a month, with sending across two regions.

### 5. Mailgun

[![Mailgun's homepage](/assets/blog/tools/mailgun.webp)](https://www.mailgun.com/)

- **Best for:** apps whose customers reply to automatic emails
- **Pricing:** 3,000 emails free; then $15, $35 or $90 a month depending on volume
- **What stands out:** incoming replies can go straight into your app

[Mailgun](https://www.mailgun.com/) is an email service for developers that pays as much attention to receiving as to sending.

Think of an app that tells a customer her yearly plan renews on Friday. She replies and asks to remove five seats first. If the notice came from a no-reply address, nobody reads her answer and she's charged for seats she doesn't want. With Mailgun, the reply goes to your app, where you can show it to the right person or change the order.

It can also check that an address is real before you send to it, and you can use servers in the US or the EU from one account. If you go past your monthly emails, it keeps sending and charges for the extra.

Its weak point is history. Free and Basic keep logs for one day and Foundation for five, so support would have to be quick. You get 30 days on Scale at $90. On the smaller plans, save your own copy of anything important.

#### Mailgun pros and cons

If your customers often answer your emails, or you send from many different domains, Mailgun handles both better than most.

If replies aren't important and you'd rather have a longer record, choose Resend. It costs $20 for the volume that Mailgun charges $35 for.

**Where Mailgun shines:**
- **Two-way email**: Replies become data your app can use, on every plan.
- **Address checks**: You can catch typos before they turn into bounces. Checks are charged separately on the smaller plans.
- **Many domains**: Foundation includes 1,000, which suits software that sends in its customers' names.

**What could be improved:**
- **One day of logs on the cheap plans**: That's too short to answer most questions from customers.
- **A single sending domain below $35**: You can't separate two brands on Free or Basic.
- **Ticket support only at first**: You need Scale to call or chat with someone.

#### Mailgun pricing

Extra emails cost between $1.10 and $1.80 per 1,000, depending on the [plan](https://www.mailgun.com/pricing/):

- **Free**: up to 100 emails a day and 3,000 a month.
- **Basic**: from $15/month, including 10,000 emails.
- **Foundation**: $35/month, including 50,000 emails and five days of logs.
- **Scale**: $90/month, including 100,000 emails and 5,000 address checks.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and design a receipt that looks like the rest of your brand.

### 6. Mailtrap

[![Mailtrap's homepage](/assets/blog/tools/mailtrap.webp)](https://mailtrap.io/)

- **Best for:** teams that want to be sure a test never reaches a customer
- **Pricing:** 4,000 emails a month free; Basic $15/month; Business $85/month
- **What stands out:** its Email Sandbox catches test emails before they go out

[Mailtrap](https://mailtrap.io/) is an email service with a testing area called Email Sandbox. While you're working on your app, its emails go to the sandbox and stay there. You can test with realistic orders and unusual combinations, and nobody outside your team gets anything.

For live email, Mailtrap shows separate statistics for each mailbox provider. Suppose Gmail is accepting your messages and Outlook is rejecting some of them. An overall delivery rate might still look fine, while separate numbers would show you where the problem is.

Testing and live sending are sold as two products, and the page we read only had prices for live sending. If you want both, find out the total before you compare it with the others.

Logs are kept for five days on Basic and 15 on Business. Paid plans keep sending past the limit and charge you for the extra. The free plan stops until your next billing period.

#### Mailtrap pros and cons

Mailtrap suits a team that changes its emails often and has several people checking them before a release.

If your emails rarely change, the sandbox won't get much use. Postmark and Resend both have a simpler test mode and a longer history.

**Where Mailtrap shines:**
- **Realistic tests without the risk**: You don't need fake addresses or a separate list of safe recipients.
- **Problems are easier to locate**: You can see at a glance if one provider is treating your email differently.
- **Generous free sending**: 4,000 emails a month is the most of any service on this list.

**What could be improved:**
- **Separate products to buy**: Testing isn't included in the live sending price.
- **150 emails a day on Free**: The monthly number is high, but you can't use it all at once.
- **A longer history is expensive**: You need the $85 plan for 15 days, and Resend gives you 30 for free.

#### Mailtrap pricing

The [prices](https://mailtrap.io/pricing/) here are for live sending, billed monthly:

- **Free**: $0, with 4,000 emails a month and one domain.
- **Basic**: $15/month, with 10,000 emails and 5 domains. Extra emails are $1 per 1,000.
- **Business**: $85/month, with 100,000 emails and 100 domains. Extra emails are $0.88 per 1,000.
- **Enterprise**: $750/month, with 1.5 million emails and 30 days of logs.

### 7. MailerSend

[![MailerSend's homepage, with its email builder](/assets/blog/tools/mailersend.webp)](https://www.mailersend.com/)

- **Best for:** teams where the person designing the emails doesn't code
- **Pricing:** 500 emails a month free; then from $7, $35 or $110 a month
- **What stands out:** every plan includes a drag-and-drop email builder

[MailerSend](https://www.mailersend.com/) is a service for app email and texts with its own visual builder. Normally a designer draws a receipt, a developer rebuilds it in code, and then they go back and forth about the spacing. In MailerSend the designer makes the real email, and the developer connects it to the app.

The rest is what you'd expect from a transactional service: an API, SMTP, and an activity log. From Starter, you can also send texts in the US and Canada, which is handy for delivery updates.

The $7 Hobby plan looks attractive, but it has one domain and keeps one day of activity. If customers are likely to ask about their emails, $35 a month is a more realistic starting point, and even that only covers seven days.

You won't be cut off at your limit. MailerSend keeps sending and charges $1.30 to $1.50 per 1,000 extra emails.

#### MailerSend pros and cons

Choose MailerSend if your receipts and notices need regular design changes and your developers have better things to do.

If a long history matters more than the editor, it's poor value. Thirty days costs $110 a month here and nothing on Resend's free plan.

**Where MailerSend shines:**
- **Designers can work directly**: What they make is what customers get, so nothing is lost in between.
- **It doesn't stop at the limit**: A busy week costs a little more, and your customers still get their codes.
- **Texts as a backup**: You can reach people by phone when an email might be too slow.

**What could be improved:**
- **Almost no history on Hobby**: One day isn't enough for a business that takes orders.
- **A card is needed for the free plan**: It isn't charged, but not everyone will like that.
- **Expensive steps between plans**: Hobby to Starter is five times the price, and the next one is about three times more.

#### MailerSend pricing

Nonprofits get 30% off these monthly [prices](https://www.mailersend.com/pricing):

- **Free**: $0/month for 500 emails.
- **Hobby**: $7/month for 5,000 emails and 5 seats.
- **Starter**: $35/month for 50,000 emails and 7 days of activity.
- **Professional**: $110/month for 50,000 emails and 30 days of activity.

### 8. SendGrid

[![SendGrid's homepage at Twilio](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

- **Best for:** larger senders who already use Twilio for texts
- **Pricing:** Essentials from $19.95/month; Pro from $89.95/month; 60-day trial
- **What stands out:** listed prices for up to 2.5 million emails a month

[SendGrid](https://www.twilio.com/en-us/sendgrid) is Twilio's email service, and its Email API is the product for transactional messages. A separate product covers newsletters.

It makes the most sense on the Pro plan, from $89.95 a month. You get your own IP address, your team can log in with their company accounts, and prices are published for much higher volumes. If you already send texts through Twilio, you'd also have one supplier for both.

Essentials is less convincing. It costs $19.95 for 50,000 emails, which is a fair price, but you can only search the last three days. Pro extends that to seven, which still wouldn't help a customer who writes after two weeks.

There's a 60-day trial and no free plan after it. If that's the reason you're looking around, we have a longer list of [SendGrid alternatives](/blog/best-sendgrid-alternatives).

#### SendGrid pros and cons

SendGrid is a solid option for a company sending hundreds of thousands of emails a month, particularly one that's on Twilio already.

If you're starting something new, Resend is easier to like. It costs about the same, has a permanent free plan and remembers emails for ten times as long.

**Where SendGrid shines:**
- **Clear prices at high volume**: 1.5 million emails cost $799 a month, slightly less than on Resend.
- **A dedicated IP on Pro**: It's part of the plan, along with 2,500 address checks.
- **Texts and email from one company**: That means fewer contracts and invoices to deal with.

**What could be improved:**
- **Very short history**: Three days on Essentials is among the shortest here.
- **Charges arrive late**: Extra emails appear on the next month's invoice, so a mistake can go unnoticed for weeks.
- **One extra teammate on Essentials**: Support and marketing can't both have a login.

#### SendGrid pricing

The [Email API](https://www.twilio.com/en-us/products/email-api/pricing) has two plans with public prices:

- **Essentials**: $19.95/month for 50,000 emails, or $34.95/month for 100,000.
- **Pro**: $89.95/month for 100,000 emails, $249 for 300,000 and $1,099 for 2.5 million.
- **Premier**: a custom quote for larger senders.

## Transactional email services compared

Take a company that sells smart home sensors with an app, and sends about 50,000 codes, receipts and delivery notices a month. A customer has just asked about a receipt from 12 days ago. Here's what each service would cost, and whether support could find that email:

| Service and plan | 50,000 emails | Remembers | Finds the receipt? | At your limit |
|---|---|---|---|---|
| Amazon SES Essentials | $8 | Not listed | Maybe, with AWS access | No plan limit |
| SendGrid Essentials | $19.95 | 3 days | No | Keeps sending, bills you next month |
| Resend Pro | $20 | 30 days | Yes | Stops, unless you change it |
| Mailgun Foundation | $35 | 5 days | No | Keeps sending, bills you |
| MailerSend Starter | $35 | 7 days | No | Keeps sending, bills you |
| Mailtrap Basic | $55 | 5 days | No | Keeps sending, bills you |
| Postmark Platform | $66 | 45 days | Yes | Keeps sending, bills you |
| [Claritia](/pricing) Pro | $199 | 30 days | Yes | Refuses new emails until next month or an upgrade |

For Mailtrap and Postmark, we added extra emails to a plan with 10,000.

Resend, Postmark and Claritia can answer the customer. If you get a question like that once a month, Resend is enough. If it happens most days, the extra $46 for Postmark will probably save your support team more than it costs.

### Should a service stop at the limit?

A hard stop protects you if a bug sends the same email 40,000 times. The trouble is that a service can't tell a bug from a very good week. If your orders double, it stops then too, and customers can't sign in.

The mistake is also cheaper than you might expect. Those 40,000 extra emails would cost about $48 on Postmark's Platform plan. For most companies, that's better than locking customers out. Choose a service that keeps sending, or turn that setting on, and add an alert so you hear about it early.

## Which transactional email service should you choose?

- The same person writes your newsletter and your receipts: **Claritia**
- Your support team often looks up old emails: **Postmark**
- You're launching something new and money is tight: **Resend**
- You send millions of emails and know AWS: **Amazon SES**
- Your customers reply to your automatic emails: **Mailgun**
- You change your emails often and need to test them: **Mailtrap**
- A designer should be able to edit the emails: **MailerSend**
- You use Twilio already and want a dedicated IP: **SendGrid**

If you're unsure, find the last five support messages about an email that didn't arrive and count how many days had passed each time. That tells you how much history you need. If you can't find five, you can start on a free plan and decide later.

## Two emails worth getting right

A service delivers a confusing receipt just as quickly as a clear one, so spend a little time on the wording. These are the two emails that nearly every app sends. Copy them and fill in your own details:

:::copy Sign-in code
**Subject:** [code] is your sign-in code

Hi,

Here's your code for [app name]: **[code]**

It works for [number] minutes. If you didn't ask for it, you can ignore this email and nothing will change.

[App name]
:::

The code is in the subject line so that people can read it on their lock screen without opening the email. We left out any link on purpose, since "click here to sign in" is a common trick in scam emails.

:::copy Order receipt
**Subject:** Your [store name] receipt, order [number]

Hi [first name],

Thank you for your order. We expect to deliver it by [date].

[Item], [quantity]: [price]

Delivery: [price]

**Total: [price]**, paid with [card type] ending in [last four]

If you need to change something, reply to this email before [time] and we'll help you.

[Your name or store name]
:::

After paying, most people want to know when the order will arrive and whether they can still change it. This receipt answers both, which should mean fewer messages for you. Make sure somebody reads the replies.

## Before you send to real customers

- Send app emails from their own subdomain, such as mail.yourapp.com, so that a newsletter with complaints is less likely to affect them.
- Add the SPF, DKIM and DMARC records the service gives you.
- Check what happens at your monthly limit, and set an alert below it.
- Open every email on your phone, including the ones you rarely send, like the refund notice.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and paste the receipt above into your first design. You don't need a card for the 14-day trial.

## Transactional email FAQs

### What is the cheapest transactional email service?

Amazon SES, at about $16 for 100,000 emails. Resend and SendGrid both cost around $35 for that many and take much less setting up.

### Are there free transactional email services?

Yes. Each month you get 4,000 emails with Mailtrap, 3,000 with Resend or Mailgun, 500 with MailerSend, and 100 with Postmark or Claritia. [Mailjet](https://www.mailjet.com/pricing/) gives you 6,000, although it's more of a newsletter tool. Several of them have a daily limit between 100 and 200 emails.

### Can I send transactional emails from Gmail?

You can for a handful a day. Once customers are waiting for them, use a service that sends automatically and keeps a record.

### Can the same service send my newsletter?

Often, yes. Keep newsletters on a separate stream or subdomain. If they're as important to you as the receipts, see our list of [email APIs for marketing](/blog/best-email-marketing-apis).

### Do I need my own IP address?

Probably not at first. A dedicated IP needs steady traffic to build a good reputation, and one that's rarely used can do worse than a shared one. Consider it once you're sending large volumes every day.
