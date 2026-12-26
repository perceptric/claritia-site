---
title: 7 Best Email APIs for Marketing and App Email (2027)
description: Choosing an email marketing API? Compare 7 for 2027 on the jobs they cover, speed limits and price at 10,000, 50,000 and 100,000 emails a month.
category: Email API
kind: workflow
date: 2027-05-28
---

An email marketing API lets your app do what a marketer does by hand: add a person to a list, start a welcome series or send a campaign. Loops is the easiest choice for a software product, and Resend gives developers the most control in code. Claritia fits teams where a marketer designs the emails and the app sends them. Amazon SES costs the least per email.

Read the pricing pages carefully, because "email API" can mean two different products. Some APIs only send, and leave lists, consent and campaigns for you to build. Others include all of it.

This guide explains how to tell the two apart, compares seven APIs by price and speed, and ends with five tests to run before you write much code.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to let your team design the emails and your app send them.

## Key takeaways

- A sending API delivers one email. A marketing API also handles contacts, consent, series and campaigns.
- [Resend](https://resend.com/pricing), [Loops](https://loops.so/pricing), [SendGrid](https://www.twilio.com/en-us/products/marketing-campaigns/pricing) and [Customer.io](https://customer.io/pricing) cover both. [Amazon SES](https://aws.amazon.com/ses/pricing/) covers sending and leaves the marketing to you.
- At 100,000 emails a month, prices run from $16 on SES to $119 on [Claritia](/pricing). The two buy different things.
- Speed limits matter for campaigns. At ten requests a second, 50,000 single sends take about 83 minutes.
- Test what happens when someone unsubscribes before you commit. It is an easy step to get wrong.

We read every price and limit on December 22, 2026, on the companies' own pages. Prices are for monthly billing.

## What to look for in an email marketing API

Start with the jobs you need done. There are five, and most products don't need all of them on day one:

1. **Keep contacts up to date.** Your app adds a person, changes their plan or city, and removes them when they ask.
2. **Respect consent.** One unsubscribe should stop marketing email everywhere, while receipts still arrive.
3. **Send one email with details filled in.** This is the receipt or sign-in code, with a name and an order number.
4. **Start a series when something happens.** Your app says "trial started," and the right emails follow over the next two weeks.
5. **Report back.** The API tells your app about deliveries, bounces and clicks, usually through a **webhook**, which is a message sent to an address you choose.

Take an app that helps small landlords collect rent and track repairs. Its details are illustrative, while the prices we use for it are real. Idris is the only developer, and Nell runs the marketing. Set against the five jobs, their needs look like this:

:::board
title: What the rent app needs from its API
columns: Job | In the rent app | Needs
Contacts | A landlord upgrades to the paid plan | #Marketing API
Consent | A landlord leaves the newsletter | #Marketing API
Single email | A rent receipt for a tenant | #Sending API
Series | Five emails during the trial | #Marketing API
Reports | A receipt bounces | #Either kind
pop: check | Three jobs need more than sending | So this team compares marketing APIs
:::

If you only need the third job, choose a sending API and save the money. SES and Resend are the two to look at first.

## The best email marketing APIs compared

The last column often decides it. If only a developer can edit an email, every wording change waits for one.

| API | Contacts and lists | Series from an event | Campaigns | Who can design an email |
|---|---|---|---|---|
| [Claritia](/platform/email) | Yes, in the app | Forms, orders, payments, list joins | Yes | Anyone |
| [Resend](https://resend.com/) | Yes | Yes | Yes | Developers, or in its editor |
| [Loops](https://loops.so/) | Yes | Yes | Yes | Anyone |
| [Customer.io](https://customer.io/) | Yes | Yes, its specialty | Yes | Marketers with some practice |
| [SendGrid](https://www.twilio.com/en-us/sendgrid) | Yes | On the $60 plan | Yes | Marketers and developers |
| [Mailjet](https://www.mailjet.com/) | Yes | On the $29 plan | Yes | Marketers and developers |
| [Amazon SES](https://aws.amazon.com/ses/) | You build it | You build it | You build it | Developers |

This comes from each tool's public pages. Documentation changes often, so read the exact endpoint you'll depend on before you plan work around it.

## How much do email marketing APIs cost?

Sending 50,000 emails a month costs between $8 and $89. The last column shows what comes on top, and that is where the real differences are:

| Emails a month | 10,000 | 50,000 | 100,000 | What else you pay |
|---|---|---|---|---|
| Amazon SES Essentials | $1.60 | $8 | $16 | $0.12 per GB of message data |
| Customer.io Flex | $5.50 | $27.50 | $55 | $0.02 for each active profile past 250, storage from $30 |
| SendGrid Email API | $19.95 | $19.95 | $34.95 | Newsletters, from $15 |
| Resend | $20 | $20 | $35 | Newsletters, from $40 over 1,000 contacts |
| Loops | $49 | $49 | $49 | More above 5,000 contacts |
| Claritia | $49 | $89 | $119 | Nothing for contacts or teammates |

Mailjet starts at $9 for 8,000 emails and $19 for 15,000. For larger volumes, use the slider on its page.

To compare the tools fairly, price app email and marketing email together. The rent app sends 50,000 emails a month: 34,000 receipts, codes and alerts, plus four emails to each of its 4,000 subscribers.

:::chart
title: The rent app's monthly bill for app and marketing email
unit: $
pick: Claritia
Amazon SES: 8
Loops: 49
Resend: 60
SendGrid: 79.95
Claritia: 89
Customer.io: 132.50
:::

Four of those bars need an explanation:

- **SES** covers sending only. Idris would have to build the lists, the unsubscribe page and the editor.
- **Resend** is two plans: $20 for app email and $40 for up to 5,000 marketing contacts.
- **SendGrid** is also two: $19.95 for the Email API and $60 for the plan with automation.
- **Customer.io** counts all 4,000 subscribers as active in the month. If fewer are, the bill drops. If tenants count as profiles too, it rises, so ask first.

## Email marketing API sending speeds

Most APIs limit how fast you can send, and the limit is often buried in the documentation. It rarely matters for receipts. It matters a great deal when 50,000 people should get the same news on the same morning.

**Resend** allows ten requests a second for your whole team, on every plan. How long a large send takes depends on how you use those requests:

:::compare
left: One email per request
right: Batches of 100 emails
50,000 requests | 500 requests
About 83 minutes | Under a minute
Receipts wait behind the campaign | The limit is free again right away
:::

If you go over the limit, you get an error and your code has to try again.

**Loops** lets paid accounts send up to 1,000 emails a second and free accounts 10. Anything faster waits in a queue, so your code doesn't have to handle it.

While you're reading the limits, check how many webhook addresses each plan includes. You need at least two if you run a test system next to the live one.

## 1. Claritia

[Claritia](/platform/email) is an agentic marketing platform for email, social posts, forms and campaigns, with an API for the emails your app sends. It is our own product. It suits a team where a marketer and a developer share the work.

You or your marketer design the email and give it a name. Your app then calls `POST /api/v1/emails/send` with that name, the person's address and the details to fill in. After that, a wording change doesn't need a deploy. This is how one call becomes a finished receipt:

![The send call, the finished receipt and a delivery log in Claritia](/assets/blog/ui/ui-email-transactional.webp)

A series can start from a form, a [Shopify](/integrations/shopify) order or a [Stripe](/integrations/stripe) payment without code. The API, webhooks and an MCP server for AI assistants come with every plan.

- **Strong fit:** a marketer writes the emails, and the same person also looks after campaigns, posts and forms.
- **Look elsewhere if:** you want to run whole campaigns from code, because those are planned and approved inside the app. A team of developers only will also find cheaper choices below.

Ask us about the contact endpoints you need before you build around them.

**Price:** from $49 a month with 10,000 emails, after a 30-day trial.

## 2. Resend

[Resend](https://resend.com/) is an email service for developers that covers both app email and marketing. Contacts, segments, automations and campaigns, which it calls broadcasts, can all be reached by API.

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

You can write emails as React components, so they live beside the rest of your product. For a team without a marketer, that is a real convenience.

Broadcasts only go to saved contacts, and contacts have their own price. It is tempting to send a newsletter through the regular email call instead. Compare the two before you do:

:::board
title: Two ways to send a newsletter with Resend
columns: What you compare | Broadcast | Regular email call
Paid by | Contacts | Emails
Unsubscribe link | +Handled | -You add it
Unsubscribe headers | +Handled | -You add them
Goes to | Saved contacts | Any address
pop: shield | The regular call is more work | You are responsible for every opt-out
:::

- **Strong fit:** developers who want contacts, templates and automations in code.
- **Look elsewhere if:** someone outside the engineering team edits emails every week.

**Price:** free for 3,000 app emails a month and 1,000 marketing contacts. Paid app email starts at $20, and paid marketing at $40.

## 3. Loops

[Loops](https://loops.so/) is an email platform for software companies, and it puts marketing, product and app email on one plan. It is the closest match for a small team with one product.

[![Loops, an email platform for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

Your app sends an event such as "project created," and Loops can start, branch or stop a series. App emails go out with one call. Your teammates edit the words in a visual editor that keeps every email in one theme. In the rent app, one event could run the whole trial series:

:::steps
title: One event starts the trial series
bolt | "Trial started" | Sent by the app
mail | How to add your first property | The same day
flow | Has a property been added? | Checked on day 3
check | "Plan upgraded" | The series stops
:::

You pay by subscribed contact. An app with many free users who all joined the newsletter will notice that sooner than a sender who pays by the email. Our [Loops pricing guide](/blog/loops-pricing) shows where the bill goes up.

- **Strong fit:** software companies with up to 5,000 subscribers who want one flat price.
- **Look elsewhere if:** most of your subscribers never pay you, because you pay for each of them.

**Price:** free for 1,000 contacts and 4,000 emails in 30 days, then from $49 a month.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have the first email of your trial series drafted in your own brand.

## 4. Customer.io

[Customer.io](https://customer.io/) is a messaging platform that sends email, push, texts and in-app messages based on what people do. It suits products where timing depends closely on behavior.

[![The homepage of Customer.io](/assets/blog/tools/customer-io.webp)](https://customer.io/)

It takes in events and profile changes with no charge for API calls. You can choose to keep your data in the US or the EU.

The bill takes more work to predict, because it counts people as well as emails. For the rent app, it breaks down like this:

:::board
title: The rent app's bill on Customer.io Flex
columns: What it counts | Amount | Monthly cost
Emails | 50,000 | $27.50
Active profiles past the first 250 | 3,750 | $75
Stored profiles | Up to 5,000 | $30
Total | One month | $132.50
pop: users | People cost more than emails | $105 of the $132.50 is for profiles
:::

Calls that Customer.io makes to your webhooks are billed as well. Try its calculator with your own numbers.

- **Strong fit:** apps that message people in several channels and have a developer to send the events.
- **Look elsewhere if:** you mostly send receipts and one newsletter.

**Price:** Flex is free to start, then $0.55 for 1,000 emails plus profiles. Premium starts at $1,000 a month.

## 5. SendGrid

[SendGrid](https://www.twilio.com/en-us/sendgrid) is Twilio's email service, with one API for sending and a separate product for marketing campaigns. It suits high volume and companies with a separate marketing team.

[![SendGrid on Twilio's site](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

Large companies like the separation, because each team controls its own side. A team of two or three has to set up and pay for both. At 100,000 app emails, $34.95 for the API looks lower than $49 for Loops. Add the $60 Advanced plan for automation, and the total is $94.95.

Past activity can be searched for three days on Essentials. If you need more, save the webhook events yourself from day one. Every tier is in our [SendGrid pricing guide](/blog/sendgrid-pricing).

- **Strong fit:** senders above 100,000 emails a month, with separate product and marketing teams.
- **Look elsewhere if:** you want newsletters and receipts on one bill.

**Price:** $19.95 for 50,000 app emails. Marketing starts at $15 without automation, and $60 with it.

## 6. Mailjet

[Mailjet](https://www.mailjet.com/) is an email tool for campaigns and app email together, priced by emails sent. It suits emails with many parts that change from one reader to the next.

[![The Mailjet homepage](/assets/blog/tools/mailjet.webp)](https://www.mailjet.com/)

It has a templating language, so one design can show different products or languages to different people. It also supports MJML, a simpler way to code emails that look right on phones.

- **Strong fit:** teams that send one design in several versions and want to pay by the email.
- **Look elsewhere if:** you need automations on the cheapest plan. They start on Premium.

**Price:** free for 6,000 emails a month, with a cap of 200 a day. Paid plans start at $9, and Premium costs $29 for 15,000 emails.

## 7. Amazon SES

[Amazon SES](https://aws.amazon.com/ses/) is Amazon's pay-as-you-go service for sending and receiving email. It suits teams with engineers and a tight budget.

[![Amazon's SES page](/assets/blog/tools/amazon-ses.webp)](https://aws.amazon.com/ses/)

It sends, receives and reports for a fraction of a cent per email. Everything above that layer is yours to build: lists, unsubscribe pages, an editor and reports.

Include your team's time in the comparison. At 50,000 emails, SES saves about $12 a month against Resend's app email plan. A day of a developer's time costs far more than that. At several million emails a month, the saving is large enough to justify the work.

- **Strong fit:** very high volume, or a product already built on AWS.
- **Look elsewhere if:** nobody on your team wants to maintain an email system.

**Price:** $0.16 per 1,000 emails on Essentials, plus $0.12 per GB of message data.

## How to test an email marketing API

Run these five tests with a free account or trial. Each one takes a few minutes, and together they show you what the documentation leaves out.

1. **Unsubscribe, then trigger a receipt.** The newsletter should stop and the receipt should still arrive.
2. **Leave out a detail.** Send a receipt with no name filled in, and see what the customer gets.
3. **Test a bounce.** Resend has test addresses for this, so ask the others whether they do too. Check how quickly your app hears that the email failed.
4. **Ask a colleague to change one word.** Measure how long it takes from the request to the live email.
5. **Look up an email from last week.** You learn how long the history really lasts.

The second test is easy to skip, because your own test data always has a name in it. If the API sends the email anyway, the customer sees the gap:

:::email
from: Your rent app
subject: We received your rent for May
Hi , we received your payment of $1,150 for 14 Alder Street. Your landlord has been told.
Keep this email as your receipt.
button: See your payment history
pop: flag | The name is missing | Set a fallback, or have your code get an error
:::

An error is the better result for a missing amount, because a receipt without one is useless. For a missing name, a fallback greeting such as "Hello" is enough.

## FAQs about email marketing APIs

### What's the difference between an email API and an email marketing API?

An email API sends the messages your code asks for. An email marketing API also manages the list, the consent and the series, so marketing can run without a developer for each send.

### Is there a free email marketing API?

Yes. Resend, Loops and Mailjet all have free plans that include marketing email. Compare their daily and monthly caps with your busiest day. Resend stops at 100 app emails a day, and Mailjet at 200 emails a day.

### Can you use one email API for receipts and newsletters?

Yes. Use a separate subdomain for each kind, so a complaint about a newsletter has less effect on your receipts.

### Do you need a developer to use an email marketing API?

For the first setup, yes. After that it depends on the tool. In Claritia, Loops and Customer.io, someone else can edit and send without touching code.

### Are Brevo, Mailgun and Postmark good email APIs?

Yes. Brevo covers both kinds of email on one allowance, and we compare it with Resend in [Resend vs Brevo](/blog/resend-vs-brevo). Mailgun and Postmark focus on app email.

## Get started with Claritia

Go back to the five jobs and count the ones you need. If it's only the single email, choose a sending API such as SES or Resend. If it's three or more, pay for a tool that handles the marketing part.

Then connect one email from one event, and run the five tests on it before you move anything else. The rent app starts with its receipt, because every tenant gets one and a mistake shows up the same day.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days and send your first receipt from a design your marketer made.
