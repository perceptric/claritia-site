---
title: 7 Best Email APIs for Marketing and App Email (2027)
description: Compare 7 email marketing APIs for 2027 by what you'd still have to build yourself, who can edit the emails, and the full monthly bill for one app.
category: Email API
kind: workflow
date: 2027-05-28
---

Sending a newsletter from your app sounds like a small job. You already have an email API for receipts, so you could loop over your users and call it a few thousand times.

The work starts after that. Someone unsubscribes, and you need to remember it while still sending them receipts. Marketing asks who clicked, and then asks to change the headline without waiting for a release. Before long you're building your own email platform, which probably wasn't on the roadmap.

An email marketing API takes care of those parts for you. This guide compares seven of them. For each one, we look at what it handles, what you'd still have to build yourself, who on your team can edit the emails, and what it would cost for the same app.

## What is an email marketing API?

An email marketing API connects your app to a system that keeps track of people. Your app tells it who signed up and what they did, and it manages the list, the unsubscribes, the timing and the reports.

A plain email API is simpler. You give it one message, it delivers that message, and everything else is up to you. Here's how the work is divided:

| The job | Plain email API | Email marketing API |
|---|---|---|
| Send one receipt with the right name and total | Yes | Yes |
| Tell you if it bounced | Yes | Yes |
| Remember who's subscribed | You build it | Yes |
| Stop newsletters but keep receipts coming | You build it | Yes |
| Start a series when someone signs up | You build it | Yes |
| Let a colleague fix a typo | You build it | Usually |

If you only need the first two rows, a plain API such as Amazon SES or Resend's app plan will do, and it will cost you very little.

## Why use one instead of building it?

- **Your app already knows the important moments.** It knows when a trial starts or when someone stops logging in. With a connection, the right email can go out by itself. Without one, somebody ends up exporting a spreadsheet every week.
- **Consent has details that are easy to get wrong.** A person can say no to your newsletter and still need their invoices. If you mix up the two, you either annoy them or fail to send something they need.
- **You won't be the only one who can edit an email.** When the text lives in your code, every small change needs a release, and marketing has to wait for you.

These tools cost more than sending alone. For most small teams that's still cheaper than the developer time it would take to build and maintain the same thing.

### What to look for

- **Do you need events?** If your emails depend on what people do in the app, pick a tool that accepts events from your code. If they only depend on sign-ups and orders, you have more choice.
- **Who writes the emails?** A tool that keeps emails as code is great for a team of developers and awkward once a marketer joins.
- **How fast can it send?** A newsletter goes to everybody at the same time, so a limit of 10 emails a second can hold up your sign-in codes. There's more on this below.

## The 7 best email marketing APIs in 2027

| Tool | Best for | What you'd still build | Price a month |
|---|---|---|---|
| [Claritia](#1-claritia) | A marketer who writes and a developer who connects | The events that start a series | $59, or a free plan |
| [Resend](#2-resend) | Teams of developers | Sign-up forms | $20 for app email, $40 for marketing |
| [Loops](#3-loops) | Small software companies | Landing pages and texts | $49, or a free plan |
| [Customer.io](#4-customer-io) | Apps that also need push and texts | The events it reacts to | Pay as you go |
| [SendGrid](#5-sendgrid) | Separate engineering and marketing teams | Longer delivery history | $19.95 for the API, $15 for marketing |
| [Mailjet](#6-mailjet) | One email in several languages | Little on Premium | $9, or a free plan |
| [Amazon SES](#7-amazon-ses) | Engineers with time and a tight budget | Almost everything except sending | $0.16 per 1,000 emails |

Prices and limits are from the companies' own pages, read on December 22, 2026, and on January 2, 2027 for Claritia.

### 1. Claritia

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

- **Best for:** teams where one person writes the emails and another writes the code
- **Pricing:** Free for testing; Growth $59/month with 10,000 app and 10,000 marketing emails; Pro $199/month with 50,000 of each
- **What stands out:** your code sends data and events, and a marketer controls every word and delay

[Claritia](/platform/email) is an AI marketing platform with a REST API. The API does two things for your app: it sends a transactional email, and it reports an event that can start an automated series. Lists, unsubscribes, templates, timing and reports are handled in Claritia by whoever writes the emails. Newsletters are written and scheduled in the app, so this isn't an API for running whole campaigns from code.

#### How the API works

1. **Send one email.** Your code posts to `/api/v1/emails/send` with a template's ID and a data object, or with HTML of your own. For several at a time, `/send-batch` takes up to 100.
2. **Claritia checks the data.** If the template expects a value that isn't there, the request is refused before anything is sent. That answers the second test at the end of this guide.
3. **Report what happened in your app.** You send an event, such as "trial started," with the person's address and a few properties.
4. **A workflow begins.** Any live workflow with that event as its trigger starts for the person. Up to ten "only if" conditions decide who gets in, and a block in an email can be shown or hidden by a detail from the event.
5. **Get the results back.** Signed webhooks tell your app that a message was sent, delivered, bounced, complained about, suppressed, failed or answered.

![An onboarding workflow in Claritia that waits two days between emails, started by a new customer in Stripe](/assets/blog/ui/ui-email-workflow.webp)

#### Key features

- **Triggers you don't have to code:** a series can also begin with a submitted form, a [Shopify](/integrations/shopify) order, a [Stripe](/integrations/stripe) payment, or a new account in Clerk, Auth0 or Supabase Auth. For those, you connect the app and write no event.
- **Series with real logic:** up to 50 steps, with delays of up to 365 days, if/else branches with ten conditions, webhooks to your own systems, and messages to Slack. A person already inside stays on the version they started, so an edit doesn't disturb them.
- **Safe retries:** a repeated request with the same idempotency key isn't sent twice, which matters when a payment webhook fires again.
- **Two limits that don't mix:** transactional email has its own monthly count. A newsletter to the full list leaves the sign-in codes alone.
- **Consent per person:** each contact has a recorded basis for being emailed, marketing emails carry one-click unsubscribe, and someone can be subscribed to one topic and not another. Frequency is capped at three marketing emails in seven days unless you change it.
- **Help with the integration:** "Connect your app" drafts the emails a software product needs and gives you the code, or a prompt for Cursor, Claude Code or Codex. Those tools can also connect to Claritia directly to write and test emails.

![A POST request with a customer's name and invoice number, and the receipt that Claritia built from it](/assets/blog/ui/ui-email-transactional.webp)

**What you'd still build:** very little for receipts, newsletters and sign-up emails. For product onboarding, you add the events that start each series. Steps that depend on later activity in your app would have to live in your own code.

#### Who benefits most

- **Developers on a small team** write one integration and don't get asked to change headlines after that.
- **Marketers** build and edit the onboarding series themselves, and can test the path for a real contact before publishing.
- **Founders using Stripe and Supabase or Clerk** can have a welcome series and a payment follow-up running with almost no code.
- **Product teams with a shared brand** get app emails and newsletters from the same templates.

#### Claritia pros and cons

Claritia suits a company where marketing keeps asking the developers for small changes, and where forms and social posts are on the same people's list.

If the same person writes the code and the emails, there's less to gain. Resend or Loops would be a better fit at a lower price.

**Where Claritia shines:**
- **New wording without a release**: Templates, delays and conditions are changed in Claritia, and your requests stay as they are.
- **Events and emails in one API**: The app can send a receipt and start a series without a second service.
- **More than email**: Forms, social posts and campaign planning are included, so there are fewer tools to connect.

**What could be improved:**
- **You can't run campaigns from code**: Newsletters, posts and segments are made in the app.
- **A series can't wait for a second event**: The wait step listens for an email click or a form, and nothing else. Your code can only stop a person's series. Loops can check whether someone finished setting up.
- **Low sending speed**: Transactional requests are limited to 2 a second on Growth, 10 on Pro and 30 on Scale. Loops allows 1,000. A new workspace also starts at 1,000 transactional emails a day, and the limit doubles weekly until it ends after six weeks.
- **The highest bill in our example**: At 50,000 emails a month it's $199, and there's no click tracking on the transactional part.

#### Claritia pricing

API access, webhooks and workflows are part of [each plan](/pricing), and contacts are unlimited:

- **Free**: $0/month. 100 transactional and 500 marketing emails, one user, 1 transactional email a second.
- **Growth**: $59/month. 10,000 of each and unlimited teammates.
- **Pro**: $199/month. 50,000 of each, with up to five packs of 10,000 more marketing emails at $10.
- **Scale**: $499/month. 250,000 transactional and 200,000 marketing emails, plus two-way Salesforce sync.

### 2. Resend

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

- **Best for:** developers who want to keep emails in the same code as everything else
- **Pricing:** 3,000 app emails and 1,000 marketing contacts free; then $20 and $40 a month
- **What stands out:** you can write emails as React components

[Resend](https://resend.com/) is an email service for developers that covers both app email and marketing. You can build an email as a React component, so it's reviewed, tested and released like any other change to your product. If something looks wrong, you can see who changed it and when.

On the marketing side, you get contacts, segments, automations and broadcasts, which is Resend's name for newsletters. There's a visual editor for newsletters and templates too. The emails you've written as components stay in the code, though, so decide early which emails a marketer should be able to change.

Marketing is a separate plan that charges by contact and lets you send as many newsletters as you want. It can be tempting to save the $40 and send newsletters through the ordinary email call. If you do that, storing unsubscribes becomes your job again, which is exactly what you were trying to avoid.

**What you'd still build:** sign-up forms, since the page doesn't mention any. If you skip the marketing plan, you'd build the unsubscribe handling too.

#### Resend pros and cons

Resend is a great choice for a team of developers who want email to work like the rest of their code. It's quick to set up, and the free plan covers both kinds of email.

If you have a marketer who wants to work alone, they'll run into the limits of that setup. Loops gives them more to do without you.

**Where Resend shines:**
- **Emails go through your normal process**: Version control and code review apply to them as they do to everything else.
- **Unlimited newsletters**: You pay for contacts, so a weekly send costs the same as a monthly one.
- **Good value for app email**: 50,000 emails cost $20 a month.

**What could be improved:**
- **Two plans to pay for**: App email and marketing have separate prices that grow at different speeds.
- **A limit on requests**: Your whole team shares [10 requests a second](https://resend.com/docs/knowledge-base/account-quotas-and-limits), so large sends should go through broadcasts.
- **Sending stops at the quota**: An admin has to turn on pay-as-you-go before extra emails are sent.

#### Resend pricing

You choose one plan for each type of email, billed monthly. The [prices](https://resend.com/pricing) are:

- **App email, Free**: 3,000 emails a month, at most 100 a day.
- **App email, Pro**: $20/month for 50,000 or $35/month for 100,000.
- **Marketing, Free**: up to 1,000 contacts.
- **Marketing, Pro**: $40/month for 5,000 contacts or $80/month for 10,000.

### 3. Loops

[![Loops, an email platform for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

- **Best for:** small software companies with one product
- **Pricing:** Free for 1,000 contacts; $49/month for up to 5,000, with unlimited emails
- **What stands out:** receipts, onboarding and newsletters share one plan

[Loops](https://loops.so/) is an email platform for software companies. It combines the three kinds of email an app usually sends, and there's only one bill to pay.

It works with events. Your code sends something like "trial started," and Loops begins a series. It can wait three days, check whether the person has created anything yet, and choose the next email based on that. When your app reports "plan upgraded," the series ends, so a new customer isn't asked to upgrade the next morning.

You connect the events once, and a colleague can write and rearrange the emails from there. That split is similar to Claritia's. Loops can check later activity inside a series, which Claritia can't, and it has nothing for social media or forms.

The price depends on subscribed contacts. For 4,000 paying customers, $49 a month with unlimited emails is cheap. For 40,000 free users it's a different matter, because each of them counts, and Loops doesn't publish prices for lists that size.

**What you'd still build:** landing pages and text messages, if you need them. The site doesn't mention either one.

#### Loops pros and cons

For a small software team that needs trial emails, receipts and a newsletter, Loops is the easiest recommendation here. You could have a working setup without buying anything else.

If you have a large base of inactive free users, compare it with a tool that charges per email. Mailjet has unlimited contacts from $19 a month.

**Where Loops shines:**
- **Made for product email**: Sign-ups, events and changes to a user's details can all start a workflow.
- **High sending speed**: Paid accounts can send up to 1,000 emails a second, and anything above that waits in a queue.
- **All features on every plan**: You can build the whole thing on the free plan and pay when your list grows.

**What could be improved:**
- **Free users cost as much as customers**: The bill follows your list, whether or not those people bring in money.
- **You have to ask for larger prices**: Nothing is listed between 5,000 contacts and the Enterprise plan.
- **Slower on Free**: The free plan sends up to 10 emails a second and adds a Loops footer.

#### Loops pricing

Team seats don't cost extra on any [plan](https://loops.so/pricing):

- **Free**: $0/month. Up to 1,000 contacts, with 4,000 emails in any 30 days.
- **Growth**: from $49/month. Up to 5,000 contacts, unlimited marketing and transactional email.
- **Enterprise**: custom. From 1.5 million contacts, with help to migrate.

### 4. Customer.io

[![The homepage of Customer.io](/assets/blog/tools/customer-io.webp)](https://customer.io/)

- **Best for:** apps with messages that can't wait until someone checks their email
- **Pricing:** Pay as you go on Flex, from $0; Premium from $1,000 a month
- **What stands out:** email, push, texts, WhatsApp and in-app messages in one workflow

[Customer.io](https://customer.io/) is a messaging platform that reacts to what people do. Email is one of several ways it can reach them.

That matters when timing is important. If tonight's maintenance has to start two hours early, some people won't read an email about it until tomorrow. You could build a workflow that sends the email, waits an hour, and sends a push message to anyone who hasn't opened it. None of the other tools here can do that in a single series.

The data comes from your app, and the quality of your emails depends on it. Agree on names for your events at the start and keep them consistent, or your colleagues won't know which ones to use.

The Flex plan has three separate charges, for messages, for people active that month and for everyone you store. You buy credit in advance, and sending pauses if it runs out, so set yourself a reminder to check the balance.

**What you'd still build:** the event tracking in your app. Customer.io can only react to what you send it.

#### Customer.io pros and cons

It's the right choice when a late message causes a real problem and your app already sends push notifications or texts.

If you only plan to send email, it's more complicated and more expensive than you need. Loops covers onboarding emails for less than half the price in our example.

**Where Customer.io shines:**
- **It reaches people in the right place**: One workflow can switch from email to push to text.
- **No charge for users**: Your whole team can log in on every plan.
- **A choice of data region**: Customer data can be stored in the US or the EU.

**What could be improved:**
- **The bill has several moving parts**: A busy month raises both the message charge and the active-people charge.
- **Prepaid credit**: An empty balance means your messages stop until someone tops it up.
- **A big gap between plans**: After Flex, the next plan starts at $1,000 a month on a yearly contract.

#### Customer.io pricing

[Flex](https://customer.io/pricing) includes 250 active and 250 stored people. Beyond that, you pay for:

- **Emails**: $0.55 per 1,000.
- **Active people**: $0.02 each per month.
- **Stored people**: from $30/month for 5,000.
- **Unlimited segments**: $250/month extra on Flex, which includes 50.

Premium starts at $1,000/month and includes unlimited segments and more integrations.

### 5. SendGrid

[![SendGrid on Twilio's site](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

- **Best for:** companies where engineering and marketing have separate budgets
- **Pricing:** Email API from $19.95/month; Marketing Campaigns from $15, or $60 with automation
- **What stands out:** public prices all the way up to 2.5 million emails a month

[SendGrid](https://www.twilio.com/en-us/sendgrid) is Twilio's email service, and it comes as two products. Engineers use the Email API for app messages, and marketers use Marketing Campaigns for newsletters.

In a large company, that separation is useful. Marketing can work freely without any risk of breaking the password reset, and each team pays for its own part. In a company of six, it mostly means paying twice for the same six people.

The marketing product's first price needs a closer look. The $15 plan has forms, segments and A/B tests, but no automation. To send a welcome series, you need Advanced from $60 a month.

You should also plan for the short email history. The Essentials plan only lets you search the last three days. SendGrid can send delivery events to a webhook, so store those yourself from the beginning if you'll need to answer questions about older emails.

**What you'd still build:** a place to keep delivery history for longer than three days.

#### SendGrid pros and cons

SendGrid works best for a company that sends a lot of email and has two teams who'd rather not share a tool.

For a small team that wants app and marketing email together, Mailjet or Loops is easier to manage and costs less.

**Where SendGrid shines:**
- **You can plan far ahead**: Prices are listed up to 2.5 million emails, so you don't need a sales call to estimate next year's bill.
- **Marketing and app email can't interfere**: Each team has its own product and its own plan, so a mistake on one side stays there.
- **A dedicated IP at a fair price**: API Pro includes one, starting at $89.95 a month.

**What could be improved:**
- **Two bills**: With automation, the smallest combination is $79.95 a month.
- **Only a trial**: You get 60 days with 100 emails a day, and no permanent free plan.
- **Little history by default**: Three days on Essentials and seven on Pro won't cover most support questions.

#### SendGrid pricing

The first two are for the [Email API](https://www.twilio.com/en-us/products/email-api/pricing) and the others are for Marketing Campaigns:

- **API Essentials**: $19.95/month for 50,000 emails or $34.95/month for 100,000.
- **API Pro**: from $89.95/month for 100,000 emails, with a dedicated IP.
- **Marketing Basic**: from $15/month for 5,000 contacts.
- **Marketing Advanced**: from $60/month for 10,000 contacts, with automation.

### 6. Mailjet

[![The Mailjet homepage](/assets/blog/tools/mailjet.webp)](https://www.mailjet.com/)

- **Best for:** teams that send the same email in several languages or versions
- **Pricing:** Free for 200 emails a day; paid plans at $9, $19 and $29 a month
- **What stands out:** one template can hold every version of an email

[Mailjet](https://www.mailjet.com/) is an email tool for campaigns and app email, and it charges for the number of emails you send. Marketers get an editor and developers get an API and SMTP.

Its template language is the most interesting part for a developer. Say you write to people in English, French, German and Spanish. With four copies of the newsletter, somebody has to correct a wrong date four times. In Mailjet you can keep a single template that shows each reader their own language, so the date only appears once.

It also supports MJML, which lets you write a short, readable layout and get HTML that works in email programs. If you've ever built an email with nested tables, you'll appreciate that.

Before you promise anything to marketing, check the plan. Automations and landing pages are only on Premium, and segments start on Essential.

**What you'd still build:** nothing for campaigns and receipts. On plans below Premium, you'd have to build any automatic series yourself.

#### Mailjet pros and cons

Mailjet is a good fit for a company that sends in several languages, or a small team that wants campaigns and receipts in one affordable account.

If you need emails that follow each user's activity in your app, it won't go far enough. Loops is made for that.

**Where Mailjet shines:**
- **Fewer copies to maintain**: Conditional content in one template saves you from correcting the same mistake four times.
- **Generous free plan**: You get 6,000 emails a month, including API access.
- **Contacts are unlimited from $19**: A growing list doesn't raise the price unless you send more.

**What could be improved:**
- **Automation needs the top regular plan**: Premium costs $29 a month.
- **Daily cap on Free**: 200 emails a day is a problem for newsletters, even though the monthly total is high.
- **Prices for larger volumes aren't in the list**: You have to move the slider on the page to see them.

#### Mailjet pricing

These are the smallest sizes of each [plan](https://www.mailjet.com/pricing/), and a year up front is 10% cheaper:

- **Free**: 6,000 emails a month and 1,000 contacts.
- **Starter**: $9/month. 8,000 emails and 2,000 contacts.
- **Essential**: $19/month. 15,000 emails, segments and 500 address checks.
- **Premium**: $29/month. 15,000 emails, automations and up to 20 subaccounts.

### 7. Amazon SES

[![Amazon's SES page](/assets/blog/tools/amazon-ses.webp)](https://aws.amazon.com/ses/)

- **Best for:** engineers who want full control and very low sending costs
- **Pricing:** Pay per email: $0.10 per 1,000 for sending only, $0.16 on Essentials
- **What stands out:** 50,000 emails cost about $8

[Amazon SES](https://aws.amazon.com/ses/) is Amazon's pay-as-you-go email service. It's a plain email API, and it's on this list because the price makes many developers consider building the rest themselves.

You wouldn't start from zero. Once it's set up, SES can [keep a contact list and host an unsubscribe page](https://docs.aws.amazon.com/ses/latest/dg/sending-email-subscription-management.html). The email editor, the automated series and a report your marketer can read would all be your work, and you'd have to maintain them for as long as you use them.

It's worth doing the sums before you begin. At 50,000 emails a month, SES saves you $12 compared with Resend's app plan, or $144 a year. That's less than a day of a developer's time. At several million emails a month, the savings are large enough to pay for the work.

**What you'd still build:** nearly everything in the second half of the table at the top of this guide.

#### Amazon SES pros and cons

SES is for companies that send very large volumes or already have a team working in AWS every day.

If you're choosing it to save money at a small size, reconsider. Loops costs $41 a month more in our example and includes everything you'd otherwise spend weeks building.

**Where Amazon SES shines:**
- **The lowest cost per email**: At 50,000 emails a month, the next cheapest option for app email costs more than twice as much.
- **No commitment**: There's no contract, and you only pay for what you send.
- **It can receive email too**: The same service handles incoming messages, so you don't need another one for replies.

**What could be improved:**
- **No tools for marketers**: Amazon's page doesn't mention a campaign editor or sign-up forms.
- **You're responsible for the whole system**: Any problem with unsubscribes or timing is yours to find and fix.
- **Costs beyond the emails**: Data is billed at $0.12 per GB, and other AWS services are charged separately.

#### Amazon SES pricing

The [rates](https://aws.amazon.com/ses/pricing/) below apply to the first 10 million emails each month:

- **À la carte**: $0.10 per 1,000 emails. You add features one by one.
- **Essentials**: $0.16 per 1,000. This is what new accounts start with.
- **Pro**: $0.22 per 1,000 plus $105/month.
- **Enterprise**: $0.23 per 1,000 plus $500/month.

## What one app would pay

Here's the same app priced on all seven. It helps engineering teams plan who's on call. Each month it sends 34,000 reminders, sign-in codes and receipts, plus a weekly newsletter to 4,000 team leads, which is another 16,000 emails. It also needs one automated series for new trials.

| Tool | How we got there | Monthly bill | Who can change an email? |
|---|---|---|---|
| Amazon SES | 50 × $0.16, plus a little for data | About $8 | Developers |
| Loops | One plan | $49 | Anyone |
| Resend | $20 app, $40 marketing | $60 | Developers, or anyone if it's in the editor |
| SendGrid | $19.95 app, $60 marketing | $79.95 | Anyone, in two products |
| Customer.io | $27.50 emails, $75 active people, $30 storage | $132.50 | Anyone, with some practice |
| [Claritia](/pricing) | Pro, with 50,000 app and 50,000 marketing emails | $199 | Anyone |
| Mailjet | Premium, at a bigger size | See their slider | Anyone |

Loops is the best match for this app. It does everything on the list for $49, which is $150 a month less than Claritia. Claritia would only make sense if the same team also needed social posts and forms, and even then $150 buys quite a lot of other software.

The Customer.io total only counts the 4,000 team leads. If you also stored every engineer who gets a reminder, the bill would be much higher. Ask Loops the same question about people who only receive app emails.

### Check the sending speed

App emails go out a few at a time, but a newsletter is ready for everybody at once. This is how long the queue takes at two common limits:

| Newsletter to | At 10 emails a second | At 1,000 a second |
|---|---|---|
| 4,000 people | About 7 minutes | 4 seconds |
| 50,000 people | About 83 minutes | 50 seconds |

Seven minutes is fine. More than an hour isn't, if your sign-in codes are waiting in the same queue. On Resend, use broadcasts for newsletters and keep the regular API call for app emails. With other tools, ask what happens to requests above the limit. Some place them in a queue, and others return an error and leave the retry to you.

## Which email marketing API should you choose?

- You want marketers to edit app emails and run campaigns themselves: **Claritia**
- You want emails to live in your code: **Resend**
- You run one software product and need everything on one plan: **Loops**
- You need push, texts and email to work together: **Customer.io**
- You have separate teams for product and marketing: **SendGrid**
- You send in several languages on a small budget: **Mailjet**
- You send millions of emails and have engineers to spare: **Amazon SES**

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days. Connect one receipt, then ask a colleague to reword it.

## Four things to test before you choose

Set aside an hour with the two tools you like best:

1. **Unsubscribe, then trigger a receipt.** The newsletter should stop and the receipt should still arrive. If either part fails, move on to the next tool.
2. **Leave out a detail.** Send an email without the first name and a receipt without the total. A missing name should have a fallback, and a missing total should give you an error.
3. **Ask a colleague to change a sentence.** See whether they can do it without your help, and how long it takes to go live.
4. **Look up an email from last week.** That's what your support team will need to do when a customer asks about one.

The first test matters most. The others show you how convenient a tool is, but that one tells you whether it respects people's choices.

## Email marketing API FAQs

### What's the difference between an email API and an email marketing API?

An email API sends the messages your code asks for. An email marketing API also stores the list, handles unsubscribes and runs automated series, so people who don't code can send campaigns.

### Is there a free email marketing API?

Yes. Resend, Loops, Mailjet and Claritia all have free plans that include newsletters. Check the limits before you launch. Resend stops at 100 app emails a day and Mailjet at 200 emails a day.

### Can I send receipts and newsletters through the same API?

Yes. Use a different subdomain for each, such as mail.yourapp.com and news.yourapp.com. Complaints about a newsletter are then less likely to affect your receipts.

### Do I need a developer?

You do for the setup. After that it depends on the tool. In Loops, Customer.io and Claritia, other people can write and send emails without touching the code.

### Which email API is best for app emails only?

Resend is quick to set up, and Amazon SES is the cheapest. Postmark and Mailgun are worth comparing as well.
