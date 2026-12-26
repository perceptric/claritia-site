---
title: SendGrid vs Mailgun: Deliverability, Price and Setup (2027)
description: SendGrid costs less at 50,000 emails, and Mailgun keeps longer logs at the top. Compare price, deliverability tools and setup in 2027, with clear picks.
category: Email API
kind: versus
logos: /assets/logos/sendgrid.png, /assets/logos/mailgun.png
date: 2027-02-03
---

SendGrid is Twilio's email service, with an API your app can send through and a separate product for newsletters. It's the cheaper choice from about 13,000 emails a month up to 100,000.

Mailgun is an email service made for developers, for sending and receiving through an API. It's the better choice if you send from many domains, read incoming email, or need a month of logs along with your own IP address.

Neither one can promise you the inbox. They differ in the tools they give you to protect your reputation, and in how far back you can look when a customer says an email never arrived.

This comparison covers cost from 10,000 to 300,000 emails a month, deliverability tools, logs, setup and newsletters, with a recommendation for each kind of sender.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if someone other than a developer needs to write your emails.

## Key takeaways

- At 50,000 emails a month, [SendGrid](https://www.twilio.com/en-us/products/email-api/pricing) costs $19.95 and [Mailgun](https://www.mailgun.com/pricing/) costs $35.
- At 100,000 with a dedicated IP, they're five cents apart: $89.95 and $90.
- At that level, Mailgun stores 30 days of logs. SendGrid stores 7.
- Mailgun has a free plan with no end date. SendGrid's is a 60-day trial.
- Mailgun's Basic plan allows one sending domain. The jump to 1,000 domains comes at $35.

Prices are for monthly billing, and we read them on December 22, 2026.

## Which should you choose, SendGrid or Mailgun?

Choose SendGrid if your app only sends email. Choose Mailgun if it also receives email, or sends on behalf of other companies. Find the row that describes you:

| You are | Pick | Because |
|---|---|---|
| A new app sending under 3,000 a month | Mailgun | The free plan lasts |
| An app sending 3,000 to about 13,000 | Mailgun | Basic starts at $15 |
| An app sending 13,000 to 100,000 | SendGrid | Essentials costs less and has room to grow |
| A platform where each customer has a domain | Mailgun | 1,000 domains at $35 |
| A sender at 100,000 or more that often looks up old emails | Mailgun | 30 days of logs on Scale |
| A team that also sends newsletters | SendGrid | Marketing Campaigns is a sister product |
| An app that reads replies | Mailgun | Inbound routes are on every plan |

An inbound route is a rule for email that comes in to you. It lets someone answer a message from their own inbox and have the reply appear inside your app.

We'll use one example from here on, and its details are illustrative. A ticket app for small music venues sends about 50,000 emails a month from a single domain, nearly all of them tickets and receipts. If it let buyers reply to a receipt, an inbound route would sort the answers like this:

:::board
title: Replies to ticket emails
columns: From | Reply | Inbound route sends it to
Leo | Can I change the name on one ticket? | #Support
Nadia | The show moved. Can I get a refund? | #Refunds
Out-of-office reply | I'm away until Monday | #Ignored
pop: flow | One rule for each kind | The app reads the email and files it
:::

The ticket app doesn't need replies yet, so on price alone it points to SendGrid. Logs may change that, as the section below on missing emails shows.

## SendGrid vs Mailgun pricing

SendGrid costs less between about 13,000 and 100,000 emails a month. Outside that range, the lead changes more than once.

Above 100,000, the chart uses SendGrid's 300,000-email Pro plan. For Mailgun it uses Scale plus extra emails at $1.10 per 1,000, which we worked out ourselves. A larger Mailgun plan may cost less if you ask for a price.

:::chart
title: Monthly cost by number of emails
unit: $
series: SendGrid | Mailgun
10,000 emails: 19.95 | 15
50,000 emails: 19.95 | 35
100,000, shared IP: 34.95 | 90
100,000, own IP: 89.95 | 90
200,000 emails: 249 | 200
300,000 emails: 249 | 310
:::

Four points explain the pattern:

- **At 10,000:** Mailgun is cheaper because it sells a plan that small.
- **Up to 100,000 on a shared address:** SendGrid is cheaper all the way.
- **Between 100,000 and roughly 240,000:** Mailgun's extra emails cost less than SendGrid's next plan.
- **At 300,000:** SendGrid's larger plan is in full use, so each email costs less.

The ticket app would pay $19.95 with SendGrid or $35 with Mailgun, a gap of about $180 a year.

### Cost of extra emails on SendGrid and Mailgun

Mailgun publishes its price for extra emails, and SendGrid's pricing page doesn't show one. If your app has sudden busy weeks, compare this before you sign up.

Mailgun's extras cost from $1.80 per 1,000 on Basic and $1.30 on Foundation. A 60,000-email month on Foundation costs $35 plus $13, or $48. On SendGrid, the same month fits the 100,000-email Essentials plan at $34.95. If your volume changes a lot from month to month, ask SendGrid for its rate first.

Count every kind of email when you estimate your volume. Codes, resets and staff alerts use the same monthly total as receipts, and they're easy to forget. This is the ticket app's full month:

:::board
title: The ticket app's 50,000 emails
columns: Type of email | Emails a month | In the first estimate?
Tickets and receipts | 44,000 | +Yes
Sign-in codes | 3,500 | -Forgotten
Alerts to venue staff | 1,600 | -Forgotten
Password resets | 900 | -Forgotten
pop: search | 6,000 emails were missed | They fill the rest of a 50,000 plan
:::

## Deliverability

Both tools give you the same basic protection, and Mailgun includes slightly more on its $90 plan. Deliverability is about whether your email reaches the inbox or the spam folder.

Most of it comes from your own habits, such as emailing only people who expect to hear from you. These tools make those habits easier to keep:

| Tool | SendGrid | Mailgun |
|---|---|---|
| Your own IP address | 1 included on Pro | 1 included on Scale, or available from 50,000 on Foundation |
| Slow warm-up for a new IP | Automated | Automated |
| Address checks included | 2,500 on Pro | 5,000 on Scale |
| Inbox placement tests | Not listed on the API plans | In a separate product, Optimize |
| Email content tests | 60 credits a month on Pro | In a separate product, Inspect |
| Picks the best send time | Not listed on the API plans | On Scale |

Two of these rows affect most apps:

- **An address check** looks at an email address before you send and tells you whether it's likely to bounce. Mailgun includes twice as many at this price, which helps if people type their address on a phone and make typos.
- **A dedicated IP** is an address that only you send from. It helps when you send a lot, every day. With small or uneven volume it can hurt you, because inboxes don't see enough email to trust it.

The ticket app's volume is uneven. In a week when a tour goes on sale, most of its email leaves on one morning:

:::board
title: One week of ticket emails
columns: Day | Emails sent | Pattern
Monday | 800 | ~Quiet
Tuesday, tour on sale | 9,000 | -Sudden spike
Wednesday | 700 | ~Quiet
Thursday | 900 | ~Quiet
Friday | 1,100 | ~Quiet
pop: chart | 72% on one morning | A shared address absorbs this better
:::

With a pattern like this, stay on a shared address. Other senders keep it busy on the quiet days.

### Google's sender rules

You have to meet Google's rules yourself, whichever tool you pick. Once your app sends to 5,000 Gmail addresses in a day, [Google asks for](https://support.google.com/a/answer/14229414):

- Three domain records, called SPF, DKIM and DMARC, that prove the email really comes from you
- A one-click unsubscribe on your marketing email
- Spam reports under 0.1%

SendGrid and Mailgun both help you create the records, and you copy them into your domain settings. The ticket app can pass that volume on sale days, so it checks itself against the list first:

:::board
title: Ready for Google's rules?
columns: Google asks for | Ticket app today | Status
SPF record | In place | +Ready
DKIM record | In place | +Ready
DMARC record | Not added | -Missing
Spam reports under 0.1% | 0.04% | +Ready
pop: flag | Add DMARC before the next sale | It's one more record to copy
:::

The unsubscribe rule doesn't apply to its tickets and receipts, because it covers marketing email only.

## Email logs

Mailgun keeps logs longer on the $90 plans, and neither tool keeps much below that. Logs are the record of what happened to each email, so they're the first place to look when a customer says something never arrived.

A typical request shows why the number of days matters. This one comes in on a Monday morning:

:::chat
Amira: Hi, I bought two tickets last Tuesday and never got the email.
You: I'm sorry about that. Which address did you use?
Amira: amira@example.com. The show is tomorrow.
You: Thank you. I'll check what happened to it and send your tickets again now.
:::

Last Tuesday was six days ago. Whether you can look it up depends on your plan:

- **SendGrid Essentials ($19.95):** No. You can search three days back.
- **Mailgun Foundation ($35):** No. Logs last five days.
- **SendGrid Pro ($89.95):** Yes, with a day to spare.
- **Mailgun Scale ($90):** Yes, and it would still be there three weeks later.

Paying Mailgun's extra $15 a month would not have helped in this case. The large gap is at the top:

:::chart
title: How many days back you can look for an email
unit: &nbsp;days
pick: Mailgun Scale, $90
SendGrid Essentials, $19.95: 3
Mailgun Foundation, $35: 5
SendGrid Pro, $89.95: 7
Mailgun Scale, $90: 30
:::

There are two ways to get a longer record on a smaller plan:

- **Buy longer history from SendGrid,** which sells it as an extra.
- **Keep your own record,** which works with either tool. Your developer saves each delivery event in your own database as it happens. It's a small project, and the record lasts as long as you need it.

***Pro tip:** Save the message ID that comes back when you send, next to the order it belongs to. Your support staff can then go straight from the order to the email.*

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to write your next receipt in plain words and see who opened it.

## How to set up SendGrid or Mailgun

Both follow the same four steps. The code is quick, and the wait for your domain records to take effect usually takes longer, so start there.

1. Add the domain you'll send from.
2. Put a few records in your domain settings.
3. Copy a key, which works like a password for your app.
4. Send through an API or SMTP (the older, standard way for apps to send email).

Both have code libraries for common languages. The differences are in the account around them.

**SendGrid** sits on Twilio's site beside many other products, so allow some time to find your way around. Templates come with every plan. Essentials includes one teammate besides you, so three or more logins require Pro.

[![Twilio SendGrid's homepage](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

**Mailgun** lets you choose US or EU servers in the same account, which helps if some customers ask for their data to stay in Europe. The template builder starts on the $35 plan. Basic has one key and one domain, so plan early how you will keep test email apart from live email.

[![The Mailgun homepage](/assets/blog/tools/mailgun.webp)](https://www.mailgun.com/)

Before real customers see anything, run a short check:

- Send a test to a Gmail, an Outlook and a Yahoo address.
- Look at what each one shows as the sender.
- Open the email on a phone, at arm's length and in poor light, because that is how a ticket is read at the door.

A ticket that passes the last test names the app as the sender, puts the show in the subject line and shows the code first:

:::email
from: Your ticket app
subject: Two tickets for Friday, doors at 8
Code: 7K4-20418. Show this at the door.
Hi Leo, you have two tickets for the late show. There's nothing to print.
button: Open my tickets
pop: search | The code comes first | Nobody scrolls while a line is waiting
:::

You can write the email this way in either tool.

## Email marketing

SendGrid covers newsletters, and Mailgun mostly leaves them to other products. If you want one supplier for marketing and app email, this can settle the choice.

SendGrid offers two things here:

- **The template editor:** someone on your team who doesn't code can change the look of an email.
- **Marketing Campaigns:** a separate plan that covers newsletters from $15 a month. Automated emails, such as a welcome series, need the $60 Advanced plan.

Our [SendGrid pricing guide](/blog/sendgrid-pricing) lists every tier.

Mailgun says it's "built for developers" and "shared with marketers." It has mailing lists and a template builder, but its pricing page doesn't show campaigns or automation. Its parent company, Sinch, points marketers to a different brand, Mailjet.

## How Mailjet and Resend compare

These two often appear in the same comparisons, and each does something better than SendGrid and Mailgun:

- **[Mailjet](https://www.mailjet.com/pricing/)** is an email tool for marketers and developers together, from the same owner as Mailgun. The free plan covers 6,000 emails a month, and paid plans start at $9 for 8,000. Automation is on the $29 plan.
- **[Resend](https://resend.com/pricing)** is an email API for developers. It costs $20 for 50,000 emails and keeps 30 days of history, even on its free plan. See it beside SendGrid in [our Resend vs SendGrid comparison](/blog/resend-vs-sendgrid).

If you want long logs on a small budget, Resend beats both tools in this article. It would cost the ticket app five cents more a month than SendGrid, and Amira's email would still be on record.

## Claritia as an alternative to SendGrid and Mailgun

[Claritia](/platform/email) is an agentic marketing platform, and it can send your app's receipts and codes as well as your newsletters. We build it ourselves. It makes sense when the person who wants to change an email isn't the person who can.

SendGrid and Mailgun are built for developers first. Both have template tools, but in many teams the receipt still belongs to a developer, and every change of wording becomes a request in their queue. Claritia lets the marketer make that change:

:::compare
left: The receipt belongs to a developer
right: The marketer edits it in Claritia
The marketer sends a request | The marketer opens the receipt
It waits behind other work | They change the wording
The developer edits and tests it | They approve it, and the app's call stays the same
:::

Your app keeps sending with the same call as before, and the log shows what happened to each email:

![A receipt, a sending call and a delivery log in Claritia](/assets/blog/ui/ui-email-transactional.webp)

Welcome emails, launches and social posts are in the same place, all in your brand. You pay more per email than with either tool above. On monthly billing:

- **10,000 emails:** $49
- **50,000 emails:** $89
- **100,000 emails:** $119

Claritia doesn't list a dedicated IP or address checks either. If you're a developer who only needs to send, SendGrid or Mailgun is the better choice.

## FAQs about SendGrid vs Mailgun

### Is Mailgun better than SendGrid?

It's better for platforms with many domains, apps that receive email, and anyone who needs 30 days of logs. SendGrid is better on price for most apps and has more for newsletters.

### Which has better deliverability, SendGrid or Mailgun?

We don't have fair data to name a winner, and your results depend on how you send. Both support the same domain records and include a dedicated IP at around $90. A clean list makes a bigger difference than the brand you pick.

### Is Mailgun free?

Yes, up to 3,000 emails a month with a limit of 100 a day. Logs last one day on that plan.

### Do you need a dedicated IP with SendGrid or Mailgun?

Usually not. If you send a few hundred codes a day, other senders keep a shared address busy, and that steady traffic works in your favor.

### Can you switch from SendGrid to Mailgun later?

Yes. The sending code is short. Templates take longer, because each tool has its own format, so keep a plain copy of your designs outside the tool. Our list of [SendGrid alternatives](/blog/best-sendgrid-alternatives) has a step-by-step plan.

## Get started with Claritia

Price and logs decide between SendGrid and Mailgun for most apps.

Look up your busiest month from last year and find that row in the first chart. Then check how many days had passed the last three times a customer reported a missing email. Those two facts will usually settle it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days and let your marketer edit a real receipt without waiting for a developer.
