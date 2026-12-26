---
title: 8 Best Transactional Email Services (2027)
description: Compare 8 transactional email services for 2027 by how far back you can look, what happens at your limit and price, plus a receipt and sign-in email to copy.
category: Email API
kind: workflow
date: 2027-06-25
---

A transactional email is one that a person sets off by doing something, such as paying, signing in or booking. For receipts and sign-in codes that have to arrive, Postmark is the best choice for most product teams. It is built for that job, and you can read any message from the last 45 days.

Three others are worth knowing from the start. Resend is the best free start for a new product, Amazon SES costs the least, and Claritia fits when your app emails should match the rest of your marketing.

The person is waiting for this email, often with your page still open. That changes what a good service looks like. This guide compares eight of them on email history, limits and price, then gives you two emails to copy and a short setup list.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to design receipts your customers will recognize, and send them with one call.

## Key takeaways

- Check three things before the price: how long emails are kept, what happens at your monthly limit, and whether bulk email is kept apart.
- Email history runs from a single day on the smallest Mailgun and MailerSend plans to 45 days on Postmark.
- Resend stops sending at your limit unless you allow extras. Most of the others keep sending and bill you.
- 50,000 emails a month cost between $8 and $89 with the tools here.
- If your team is all developers and you have no newsletter, skip our own tool and start at number two.

Prices are for monthly billing. We read them on December 22, 2026.

## The best transactional email services

Start with the line that sounds most like your product:

- **A late sign-in code costs you a customer:** [Postmark](https://postmarkapp.com/)
- **You're building something new on a small budget:** [Resend](https://resend.com/)
- **You send millions of emails:** [Amazon SES](https://aws.amazon.com/ses/)
- **Your app also reads incoming mail:** [Mailgun](https://www.mailgun.com/)
- **You need a safe place to test:** [Mailtrap](https://mailtrap.io/)
- **A designer makes your emails:** [MailerSend](https://www.mailersend.com/)
- **You're already a Twilio customer:** [SendGrid](https://www.twilio.com/en-us/sendgrid)
- **One small team runs the app and the marketing:** [Claritia](/)

## How to choose a transactional email service

Judge each service by the day something goes wrong. When a customer writes in about a missing receipt, you need a record to look at and a clear idea of what your plan does at its limit.

One example will help here. A company rents out furniture, and customers manage their rental online. The details are illustrative. It sends about 50,000 emails a month, in three kinds:

:::board
title: The rental company's emails in one month
columns: Email | Set off by | How many | Needed within
Sign-in code | A customer signs in | 18,000 | #Seconds
Receipt | A monthly payment | 22,000 | #Minutes
Delivery notice | The van leaves | 10,000 | #An hour
pop: bolt | Someone is waiting | The code has to arrive while the page is open
:::

We make Claritia and list it first, so read that entry with this in mind. For the others, we read each company's pricing and feature pages and looked for answers to three questions. We haven't ranked delivery speed. We have no fair numbers for it, and a company's own claims are no substitute for a test.

### 1. Check how long email history is kept

When a customer says a receipt never came, the history is what lets you answer. This is how many days each plan includes:

:::chart
title: Days of email history included
unit:
Postmark, every plan: 45
Resend, every plan: 30
Mailgun Scale: 30
Mailtrap Business: 15
MailerSend Starter: 7
SendGrid Pro: 7
Mailgun Foundation: 5
SendGrid Essentials: 3
Mailgun Basic: 1
MailerSend Hobby: 1
:::

Amazon SES and Claritia don't give a number of days on their pricing pages, so ask before you rely on it.

Short histories cause trouble because people don't write in right away. Suppose a renter asks about a receipt from 12 days ago:

:::board
title: Can support find a receipt from 12 days ago?
columns: Service | Days kept | Result
Postmark, any plan | 45 | +Found
Resend, any plan | 30 | +Found
Mailgun Foundation | 5 | -Gone
SendGrid Essentials | 3 | -Gone
pop: save | Keep your own copy | It solves this on any plan
:::

### 2. Check what happens at the limit

Services handle a used-up plan in one of two ways: they stop, or they keep sending and bill you.

| Service | At your monthly limit |
|---|---|
| Postmark | Paid plans bill for extras. The free plan stops |
| Resend | Stops with an error, unless pay-as-you-go is on |
| Amazon SES | There's no monthly plan to run out of |
| Mailgun | Paid plans bill for extras |
| Mailtrap | Paid plans keep sending and bill. The free plan stops |
| MailerSend | Keeps sending and bills by the thousand |
| SendGrid | Keeps sending and bills the next month |
| Claritia | Add an email pack, from $10 a month |

Each approach protects you from a different problem:

:::compare
left: Sending stops at the limit
right: Sending continues at the limit
A bug sends 40,000 extra emails: your bill stays the same | A bug sends 40,000 extra emails: you pay for them
A record month: new customers get no receipt | A record month: every receipt goes out
:::

If your emails include sign-in codes, choose the second. A customer who can't get a code can't use your product. Then set an alert on your sending volume, so a bug gets noticed early.

### 3. Compare the price at your volume

Compare prices at the volume you expect in six months. The order changes as you grow:

| Service | 10,000 emails | 50,000 | 100,000 |
|---|---|---|---|
| Amazon SES Essentials | $1.60 | $8 | $16 |
| SendGrid Essentials | $19.95 | $19.95 | $34.95 |
| Resend Pro | $20 | $20 | $35 |
| Mailgun | $15 | $35 | $90 |
| MailerSend | About $14.50 | $35 | About $100 |
| Mailtrap | $15 | About $55 | $85 |
| Postmark | $15 | About $66 | About $126 |
| Claritia | $49 | $89 | $119 |

Where it says "about," we took a smaller plan and added its listed price for extra emails. A larger plan may cost less, so ask. SES also charges $0.12 per GB of message data.

For the rental company, the middle column is the one to read. Postmark costs about $46 a month more than Resend there. In return, support can look back 45 days, and extra emails are sent without anyone changing a setting.

## 1. Claritia

[Claritia](/platform/email) is an agentic marketing platform for email, social posts, forms and campaigns, and your app can send its emails through it too. It is our own product. It suits a small company where one or two people look after both the product and the marketing.

Your receipt sits in the same library as your newsletter. When your logo or colors change, whoever runs marketing can update both the same afternoon. The developer connects the send call once:

![A coffee shop's order receipt in Claritia, with the API call above a live log](/assets/blog/ui/ui-email-transactional.webp)

A small Shopify store can add more without extra code. Each order can start a thank-you email, then a question about the product a week later.

- **Strong fit:** small companies that want app emails, campaigns, social posts and forms in one place.
- **Look elsewhere if:** you would never use the marketing side. The other seven are then better value. Dedicated IPs and incoming mail aren't on our plan list.

**Price:** $49 a month with 10,000 emails, after a 30-day trial.

## 2. Postmark

[Postmark](https://postmarkapp.com/) is an email delivery service for developers, made for app email first. It suits any product where a late email means a lost customer.

[![Postmark's homepage, an email delivery service](/assets/blog/tools/postmark.webp)](https://postmarkapp.com/)

It keeps receipts and bulk email in separate streams from the start, so a sale announcement never holds up a password reset. For the rental company, the split would look like this:

:::board
title: Two streams, kept apart
columns: Email | Size | Status
group: Transactional stream
Sign-in codes | One at a time | +Sending
Receipts | One at a time | +Sending
group: Bulk stream
Spring furniture news | 9,000 people | ~Going out
pop: shield | Codes don't wait for the news | Each stream has its own line
:::

It includes templates for the usual emails, such as welcomes and password resets, and a sandbox for testing. Every plan shows the full content of each message in the history, so support sees exactly what the customer saw.

- **Strong fit:** products where support has to answer questions about specific emails.
- **Look elsewhere if:** you send large volumes on a tight budget, or want a dedicated IP early. You need 300,000 emails a month before you can add one, from $50.

**Price:** $15 to $18 a month for 10,000 emails. The free plan has 100, which is only enough to try it.

## 3. Resend

[Resend](https://resend.com/) is an email service that developers can set up quickly, with official code libraries and a test mode that never emails real people. You can write emails as React components.

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

Watch two settings. The free plan stops at 100 emails a day, which even a small launch can use up in a morning. On paid plans, turn on pay-as-you-go if you want emails to continue past your limit. We explain each limit in our [Resend pricing guide](/blog/resend-pricing).

- **Strong fit:** new products, and teams that keep their emails in the same place as their code.
- **Look elsewhere if:** people outside the engineering team need to edit the emails.

**Price:** free up to 3,000 a month, then $20 for up to 50,000.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if someone other than a developer should be able to edit your receipts.

## 4. Amazon SES

[Amazon SES](https://aws.amazon.com/ses/) is Amazon's pay-as-you-go email service, and it sends each email for a small fraction of a cent. Its Essentials plan includes reports that help you spot delivery problems.

[![The Amazon SES page on the AWS site](/assets/blog/tools/amazon-ses.webp)](https://aws.amazon.com/ses/)

You work inside AWS, which takes time to learn if your team is new to it. If support needs to look up emails, plan on building that screen yourself.

The saving is small at low volume. At exactly 50,000 or 100,000 emails a month, SES costs less than $20 below Resend or SendGrid.

- **Strong fit:** large volume, and teams already on AWS.
- **Look elsewhere if:** nobody on your team knows AWS or has time to learn it.

**Price:** $0.16 per 1,000 emails on Essentials, or $0.10 if you pick each feature separately. New AWS customers can get up to $200 in credits.

## 5. Mailgun

[Mailgun](https://www.mailgun.com/) is an email service for developers that both sends and receives. If customers reply to your emails and your app should act on the answer, start here.

[![Mailgun's homepage](/assets/blog/tools/mailgun.webp)](https://www.mailgun.com/)

At the rental company, a reply to a delivery notice could go straight to the right order:

:::steps
title: A reply that finds its order
mail | "Can you come after 5?" | A renter replies to the notice
flow | Mailgun receives the reply | It passes the text to the app
page | The app adds a note | On the right order
users | The driver sees it | Before the van leaves
:::

Mailgun can also check whether an address is real before you send to it, and you can keep data in the US or the EU. Its history is short below the $90 plan. Our [SendGrid vs Mailgun](/blog/sendgrid-vs-mailgun) comparison shows what that means in practice.

- **Strong fit:** support tools, platforms with many domains, and European customers.
- **Look elsewhere if:** you want more than five days of history for less than $90.

**Price:** $15, $35 or $90 a month, by volume.

## 6. Mailtrap

[Mailtrap](https://mailtrap.io/) is an email service for product teams that combines live sending with a safe place to test. The sandbox catches test emails before they can reach real customers.

[![Mailtrap's homepage](/assets/blog/tools/mailtrap.webp)](https://mailtrap.io/)

It also breaks results down by mailbox provider. That tells you where to look when delivery drops. In this illustrative report, one provider explains the whole problem:

:::board
title: Receipts delivered, by mailbox provider
columns: Provider | Delivered
Gmail | 99%
Yahoo | 98%
Outlook | 74%
iCloud | 99%
pop: search | Only Outlook has a problem | Your setup works for everyone else
:::

- **Strong fit:** teams with a testing step before each release.
- **Look elsewhere if:** you want testing and sending on one bill. The sandbox is priced separately, and click tracking and extra logins aren't on the free plan.

**Price:** free up to 4,000 emails a month (150 a day), then $15 for 10,000.

## 7. MailerSend

[MailerSend](https://www.mailersend.com/) is a transactional email and text service with a drag-and-drop builder on every plan. Paid plans let you give each person a role, so a designer can shape the emails while a developer looks after the sending.

[![MailerSend's homepage, with its email builder](/assets/blog/tools/mailersend.webp)](https://www.mailersend.com/)

The $7 plan allows one domain and keeps one day of history. Most growing products will want the $35 plan, which includes ten domains, seven days of history and live chat.

- **Strong fit:** product teams with a designer, and apps that also send texts in the US and Canada.
- **Look elsewhere if:** support has to look back further than a week, because 30 days of history costs $110 a month.

**Price:** free up to 500 emails with a card on file, then from $7 a month.

## 8. SendGrid

[SendGrid](https://www.twilio.com/en-us/sendgrid) is Twilio's email service and a long-standing choice for large senders. Pro includes your own IP address and single sign-on.

[![SendGrid's homepage at Twilio](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

Two limits deserve attention. Essentials has three days of searchable history, and the free trial ends after 60 days, so it can't carry a small product for long.

- **Strong fit:** companies past 100,000 emails a month, and those that already use Twilio for texts.
- **Look elsewhere if:** you want a lasting free plan. Our list of [SendGrid alternatives](/blog/best-sendgrid-alternatives) has several.

**Price:** from $19.95 a month.

## Free transactional email services

Six services have a free plan with no end date. Check the daily cap as well as the monthly number, because one busy day can stop you while most of the month's allowance is unused:

| Service | Free each month | Daily cap |
|---|---|---|
| Mailjet | 6,000 | 200 |
| Mailtrap | 4,000 | 150 |
| Resend | 3,000 | 100 |
| Mailgun | 3,000 | 100 |
| MailerSend | 500 | 100 API requests |
| Postmark | 100 | None listed |

[Mailjet](https://www.mailjet.com/pricing/) isn't among our eight because it leans toward newsletters. For a small app that also has a mailing list, it is a good free start.

## Examples of transactional emails

The service delivers the email, and you still have to write it. These two cover most apps. Replace the parts in brackets.

**A sign-in code**

> **Subject:** [code] is your sign-in code
>
> Hi,
>
> Here's your code for [app name]: **[code]**
>
> It works for [number] minutes. If you didn't ask for it, you can ignore this email and nothing will change.
>
> [App name]

The code goes in the subject, so people can read it from a notification. Leave out links, because a link in a sign-in email can look like a scam.

**A receipt**

> **Subject:** Your [shop name] receipt, order [number]
>
> Hi [first name],
>
> Thanks for your order. We've got it, and we expect to ship it by [date].
>
> [Item], [quantity]: [price]
>
> Shipping: [price]
>
> **Total: [price]**, paid with [card type] ending in [last four]
>
> Need to change something? Reply to this email before [time] and we'll sort it out.
>
> [Your name or shop name]

It says what happens next and how to fix a mistake. Those are the two questions that otherwise become support messages. Filled in for a renter, it could read:

:::email
from: Your furniture rental company
subject: Your rental receipt, order 4417
Hi Mara, thanks for your order. We expect to deliver it by Thursday, June 10.
Oak desk, 1: $38. Delivery: $20. Total: $58, paid with Visa ending in 2210.
Need to change something? Reply to this email before Tuesday at noon and we'll sort it out.
pop: chat | One line prevents a phone call | It says how to change the order
:::

## How to set up a transactional email service

Set aside an hour for these five steps. They prevent most delivery problems, and they are easiest to do before you have customers.

1. **Use a subdomain only for app email,** such as mail.yourapp.com, so newsletters can't affect it.
2. **Add the SPF, DKIM and DMARC records** your service gives you. They prove that the email is really from you.
3. **Set an alert for failed sends.** A message in your team chat is enough at first.
4. **Send each email to yourself on a phone.** Many people will read their sign-in code there.
5. **Keep a copy of important emails** in your own database if your service only stores a few days.

## FAQs about transactional email services

### What is a transactional email service?

It's a service your app uses to send one-to-one emails when something happens, such as a purchase or a password reset. It handles delivery and keeps a record of what was sent.

### Can I use Gmail to send transactional emails?

For a handful a day, it can work. A growing app is better off with a service, because you need delivery records, templates and clear limits.

### Which transactional email service is cheapest?

Amazon SES, at about $16 for 100,000 emails on its Essentials plan. Resend and SendGrid follow at around $35.

### Can you send newsletters from a transactional email service?

Often, yes. Keep them on a separate stream or subdomain. If newsletters are a large part of your plan, choose from our guide to [email APIs for marketing](/blog/email-marketing-api).

### Do I need a dedicated IP for transactional email?

Most apps don't. A shared address with a good reputation works well until you send a lot every day. A dedicated address with little traffic can do worse.

## Get started with Claritia

Pick one service from the list and send yourself the sign-in email above. Check how long it takes to arrive, then look for it in the history. That takes about an hour, and it tells you more than any feature page.

If two services do equally well, choose by the three questions: how far back you can look, what happens at the limit, and the price at your volume in six months.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if you want your receipts and your newsletter to share one design.
