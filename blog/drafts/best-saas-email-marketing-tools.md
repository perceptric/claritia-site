---
title: 7 Best SaaS Email Marketing Tools (2027)
description: Compare 7 SaaS email marketing tools for 2027, with what each one costs at 1,000, 5,000 and 10,000 users, plus a trial plan and one email to copy.
category: Email
kind: workflow
date: 2027-06-11
---

A lot of people who try a new app get stuck on one step, close the tab and never come back. Your app knows exactly where they stopped. A regular newsletter tool doesn't, so the next thing they hear from you is an announcement about a feature they never got far enough to use.

That's why software companies tend to need a different kind of email tool. A good one listens to your app, sends help to the people who are stuck, and leaves everyone else alone. It should also send receipts and sign-in codes, and let somebody who doesn't code write the product news.

This guide compares seven SaaS email marketing tools on how well they do those jobs. We've also worked out what each one costs at 1,000, 5,000 and 10,000 users, because the cheapest tool today often isn't the cheapest one a year later.

## What is SaaS email marketing?

SaaS email marketing is the email a software company sends to turn sign-ups into paying customers and keep them. It usually includes three kinds:

- **Receipts and codes.** People are waiting for these, so they have to arrive quickly.
- **Trial and product emails.** These depend on what someone has or hasn't done in the app, and they have the biggest effect on how many people start paying.
- **News and launches.** These go to everyone who wants to hear from you, and a marketer has to be able to write them.

Few tools are equally good at all three. The ones made for developers handle the first kind very well and are awkward for the last. Decide which of the three is causing you trouble now, and you'll be able to rule out about half of this list.

## Why does email matter for a SaaS company?

- **People rarely ask for help.** If someone gets stuck in an app they've only just met, leaving is easier than writing to support.
- **In-app messages only reach people who open the app.** Email can reach the ones who've stopped.
- **Customers miss new features.** Most of them have a routine and don't read your changelog, so a short email is often how they find out.

Email can't fix a confusing screen, though. If many people reply to say they were stuck in the same place, change the screen as well.

### What to look for

- **Can it write to someone who did A but not B?** For example, people who signed up but haven't added a project. Any tool can react to something that happened, so ask to see how it handles something that didn't.
- **Does it charge for quiet users?** Tools that charge by contact or user include people on free accounts who never log in. Tools that charge by email don't.
- **How much setup does it need?** Someone has to send events from your app. Ask your developer how long that would take before you choose.

## The 7 best SaaS email marketing tools in 2027

| Tool | Best for | You pay for | Entry price a month |
|---|---|---|---|
| [Claritia](#1-claritia) | One person who runs all the marketing | Emails | $59, or a free plan |
| [Loops](#2-loops) | Small teams that need trial emails soon | Contacts | $49, or a free plan |
| [Customer.io](#3-customer-io) | Reaching users by push and in-app messages too | Messages and people | Pay as you go |
| [Userlist](#4-userlist) | Apps used by whole companies | Users | $149 |
| [Resend](#5-resend) | Developers with no email budget | App emails and contacts | $20 and $40, or a free plan |
| [Postmark](#6-postmark) | Codes and receipts that can't be late | Emails | $15, or a free plan |
| [Brevo](#7-brevo) | Products with thousands of inactive accounts | Emails | $9, or a free plan |

The prices were read on December 22, 2026, from each company's own page. Claritia's were checked on January 2, 2027.

### 1. Claritia

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

- **Best for:** the only marketer at a software company, covering launches, trial emails and app email together
- **Pricing:** Free; $59/month for 10,000 marketing emails and 10,000 app emails; $199 and $499 for higher volume
- **What stands out:** receipts, trial sequences and launch campaigns use one brand, one editor and one contact list

[Claritia](/) is an AI marketing platform for [software companies](/solutions/saas). It sends the three kinds of email described above: app emails through an API, trial sequences through workflows, and news through campaigns. It adds social posts and forms for launches. Its weak spot is detailed product behavior, because a workflow can start from an app event but can't wait for a second one.

![A receipt designed in Claritia with the API call that sends it, above a log of delivered app emails](/assets/blog/ui/ui-email-transactional.webp)

#### How SaaS email works in Claritia

1. **Connect signups and payments.** New users from Clerk, Auth0 or Supabase Auth can start a workflow, and so can a new [Stripe](/integrations/stripe) customer or payment. Anything else, such as "trial started," is sent as an API event.
2. **Get the app emails.** "Connect your app" drafts seven emails for a software product, in your brand. Your developer gets the code, or a prompt for an AI coding tool, and each template can be edited later without a release.
3. **Set up the trial.** The ready-made Trial to paid workflow has four emails over 11 days and stops on a Stripe payment. You change the wording, the delays and the branches.
4. **Launch features.** Describe the release, and Tia, the AI agent, plans the dates and drafts the emails and a waitlist form, plus posts for connected accounts. Free users and customers can each get their own email.

#### Key features for SaaS

- **Separate counts for app email:** receipts and sign-in codes have their own monthly allowance. A newsletter to every free account can't use up the emails your login page depends on.
- **Event workflows:** up to ten conditions decide who enters, and steps include delays, branches, webhooks and Slack messages. One signup can send a welcome email and tell your team about a new trial.
- **Content by plan:** a block can show only to people on a given plan or with a given tag. One changelog email can offer an upgrade to free users and a setup link to paying ones.
- **Segments for inactive readers:** "Stripe customers who haven't clicked in 90 days" can be typed as a sentence and edited as a rule. Segments don't see page visits, purchases or revenue.
- **Logs for support:** open a sent app email to see its timeline, its content and the data behind it. Resend works for 30 days.
- **Launch tracking:** campaign results count form sign-ups by email and post, so you know if the waitlist grew from LinkedIn or from the newsletter.

![A Claritia workflow for new Stripe customers with three emails and a two-day delay](/assets/blog/ui/ui-email-workflow.webp)

#### Who benefits most

- **A solo marketer** can run a launch without separate tools for forms, posts and email.
- **Founders** start with written trial and app emails, and only correct what doesn't match the product.
- **Developers** send an event or one API call, then stop getting requests to fix wording.
- **Support teams** can check which invoice email a customer received and send it again.

#### Claritia pros and cons

Claritia fits a small SaaS team that launches often, has one marketer, and wants the trial emails good enough without a specialist tool.

If onboarding depends on the exact step where a user stopped, choose Loops. For in-app messages or push, it's Customer.io or Userlist, and Userlist also understands company accounts. A developer with no budget should start on Resend.

**Where Claritia shines:**
- **Launches and lifecycle email share a home**: The person who announces a feature can also add it to the trial sequence the same day.
- **Inactive accounts are free to keep**: 10,000 free users cost nothing until you email them, while Loops and Userlist count them.
- **Trial reminders end on payment**: The ready-made workflow stops on a Stripe payment, which prevents the awkward "your trial is ending" email to a new customer.

**What could be improved:**
- **No check for what a user hasn't done**: The Wait for event step listens for an email click or a form, so "hasn't created a project" isn't a condition you can wait on.
- **Stripe data is basic**: New customers and payments come in. Existing customers, renewals and cancellations don't.
- **No open or click tracking on app emails**: You see that a code was delivered, and nothing after that.
- **Email only inside the product journey**: There are no in-app or push messages. Texts need your own Twilio account.

#### Claritia pricing

The trial gives you 14 days of Pro without a card, limited to 1,000 emails in all. The [plans](/pricing) are:

- **Free**: $0 for one user, with 500 marketing emails and 100 app emails a month.
- **Growth**: $59/month with 10,000 of each kind, 2,000 AI credits and 5 social accounts. Another 10,000 marketing emails cost $15, up to three times.
- **Pro**: $199/month with 50,000 of each kind, 7,500 AI credits and a custom tracking domain.
- **Scale**: $499/month with 200,000 marketing emails, 250,000 app emails and 20,000 AI credits.

### 2. Loops

[![Loops' homepage](/assets/blog/tools/loops.webp)](https://loops.so/)

- **Best for:** most small SaaS teams
- **Pricing:** Free to 1,000 contacts, then $49/month to 5,000
- **What stands out:** it covers receipts, trial emails and news without much setup

[Loops](https://loops.so/) is an email platform made only for software companies. It sends all three kinds of email from one account, and it's the tool we'd suggest to most small teams first.

A workflow can start when someone signs up, when your app reports an event, or when something about a user changes. Say your app forecasts revenue for subscription companies, and new users have to enter their churn rate. Loops can wait two days, check whether they've done it, and send a short explanation only to the ones who haven't.

You can also write newsletters and product updates in it, using themes that keep your emails consistent. Marketers don't need a developer for that once the events are connected.

The pricing is easy to understand. Every plan has every feature, there's no charge for teammates, and the paid plan has no limit on emails. The one gap is that public prices stop at 5,000 contacts, so ask about the next step if you're growing quickly.

#### Loops pros and cons

If you're a small software company and don't have a strong reason to choose something else, choose Loops. It does what most teams need, and you won't outgrow the price for a while.

If you sell to companies where many people share one account, Userlist understands that better. If you need push notifications, look at Customer.io.

**Where Loops shines:**
- **Trial emails are simple to build**: Waiting, checking and branching are the basics of the tool, so you don't have to work around it.
- **One flat price for up to 5,000 contacts**: You never have to think about whether another email is worth sending.
- **People who unsubscribe don't count**: Your bill only reflects the ones you can still email.

**What could be improved:**
- **It only does email**: There's no mention of in-app messages, texts or social posts.
- **Free accounts count towards the price**: A product with a big free plan could reach the 5,000 limit quickly.
- **Branding on the free plan**: Your emails have a Loops footer until you pay.

#### Loops pricing

Approved open-source projects can use Loops for free. For everyone else, the [plans](https://loops.so/pricing) are:

- **Free**: 1,000 contacts, and 4,000 emails in any 30-day period.
- **Growth**: from $49/month for 5,000 contacts, with unlimited emails.
- **Enterprise**: a custom price for 1.5 million contacts or more.

### 3. Customer.io

[![Customer.io's homepage](/assets/blog/tools/customer-io.webp)](https://customer.io/)

- **Best for:** products that need to reach people outside their inbox
- **Pricing:** Flex starts at $0 and charges for use; Premium is $1,000/month and up
- **What stands out:** a workflow can choose between in-app, push, text and email

[Customer.io](https://customer.io/) is a messaging platform for email, push, texts and in-app messages. It's the most capable tool on this list for product messaging, and it asks for the most work.

Its strength is choosing how to reach someone. If a user has your app open, a message on the screen is enough. If they don't, the workflow can try a push notification, and then an email if that gets no response. Your developer sends events and user details from the app, and those decide who gets what.

Planning all that takes time, and it needs regular attention afterwards. If your product changes and nobody updates the workflows, people get messages about screens that no longer exist. It's best if one person on your team is responsible for it.

The bill is also the hardest one here to estimate. You pay for messages, for active people and for stored people, and all three go up as you grow. You add credit in advance, and sending pauses when it's used up.

#### Customer.io pros and cons

Customer.io is worth the effort if you have a mobile app, or if users need to know about something within minutes.

If you have a few hundred users and mostly want to welcome them and remind them about their trial, start with Loops. You can move up later when you know what you're missing.

**Where Customer.io shines:**
- **Several channels in one place**: You don't need a separate tool for in-app messages or push.
- **Everyone can use it**: There's no charge for extra users, so support and product teams can log in.
- **A startup offer**: Companies that have raised under $10 million can apply for 12 free months.

**What could be improved:**
- **Costs are difficult to forecast**: In our example, the same app could pay $183 or $283 a month depending on how many people count as active.
- **Messages pause without credit**: A trial series that stops quietly is easy to miss, so set up a reminder.
- **Limited history on Flex**: It keeps 30 days of data, and a full year costs $20 a month extra.

#### Customer.io pricing

You can start on [Flex](https://customer.io/pricing) without a card. It works like this:

- **Emails**: $0.55 for every 1,000 you send.
- **Active people**: the first 250 are included, then $0.02 each a month.
- **Stored people**: the first 250 are included, then from $30/month for 5,000.

**Premium** starts at $1,000 a month on a yearly contract and has a 14-day trial.

### 4. Userlist

[![Userlist's homepage](/assets/blog/tools/userlist.webp)](https://userlist.com/)

- **Best for:** B2B apps where several people share an account
- **Pricing:** Basic $149/month; Professional $349/month, both for up to 10,000 users
- **What stands out:** it knows which users belong to the same company

[Userlist](https://userlist.com/) is an email automation tool for software companies that sell to other companies. It keeps track of company accounts as well as the individual people in them.

Here's why that's useful. Suppose you send an email that says "You haven't invited your team yet." It should go to the person who opened the account. A tool that treats every user separately will also send it to the colleague who was invited last week, because that person hasn't invited anyone either. Userlist can treat the company as one customer and write to the right person.

It covers the rest of a software company's email as well, with broadcasts, automated workflows, transactional email and in-app messages. New accounts also get a 60-minute planning session, which helps if you're not sure where to start.

The price is its main drawback for a young company. Plans begin at $149 a month, whether you have 200 users or 10,000. We read these as monthly prices, although the page doesn't label them clearly.

#### Userlist pros and cons

Userlist is a very good choice for a B2B product with several thousand users in team accounts. By then the price compares well with the others, and the company-level view prevents a lot of confusing emails.

If you're small, or each customer is a single person, you'd pay three times as much as you would for Loops and hardly use what makes it different.

**Where Userlist shines:**
- **Company accounts**: You can start a campaign for a whole company and choose who inside it should hear from you.
- **In-app messages are included**: Loops, Resend and Postmark don't list them.
- **The price stays the same up to 10,000 users**: You can grow for a long time without the bill changing.

**What could be improved:**
- **There's no small plan**: $149 a month is a lot for a product with a few hundred users.
- **The trial needs a card**: You get 14 days, and you have to give payment details first.
- **A/B tests cost more**: They're only on Professional, at $349 a month.

#### Userlist pricing

Extra users cost $10 or $12 per 1,000, depending on the [plan](https://userlist.com/pricing/):

- **Basic**: $149/month for up to 10,000 users and 500,000 emails, with 5 seats.
- **Professional**: $349/month for up to 10,000 users, with 10 seats, A/B tests and conversion goals.
- **Enterprise**: custom limits and an account manager.

New software companies that have raised less than $500,000 can get half off for the first year.

### 5. Resend

[![Resend's homepage](/assets/blog/tools/resend.webp)](https://resend.com/)

- **Best for:** very young products run by developers
- **Pricing:** Free for small apps; then $20/month for app email and from $40/month for contacts
- **What stands out:** a new product may not have to pay anything for a while

[Resend](https://resend.com/) is an email service for developers. It sends codes and receipts, and it also has newsletters and automations that can start from events in your app.

Its biggest appeal for a new SaaS is the free plan. You get 3,000 app emails a month, plus unlimited newsletters to 1,000 contacts. With 1,000 users who each receive four product emails and one receipt a month, the bill is $0.

Developers can add Resend the way they'd add any other service, and they can keep the emails in the same code as the product. Nobody has to learn a marketing tool.

Watch the daily limit, which is 100 app emails on the free plan. You won't notice it on a normal day, but on launch day a few hundred people might each need a sign-in code. Moving to the $20 plan before the launch avoids that.

#### Resend pros and cons

Resend is ideal while your developers are doing everything, including the email. It's inexpensive, and it's quick to add.

Once you hire a marketer, it gets less comfortable, because it's designed around code. Loops is easier to share between the two.

**Where Resend shines:**
- **Low cost at a small size**: It was the cheapest full option in our comparison at 1,000 users.
- **Unlimited newsletters**: You're charged for contacts, so sending more often doesn't cost more.
- **Lots of room for app email**: The $20 plan covers 50,000 emails, enough for a product with thousands of active users.

**What could be improved:**
- **Two bills to follow**: App emails and marketing contacts are priced separately.
- **100 app emails a day on Free**: It's easy to forget until a launch or a mention in the news.
- **Less for non-developers**: A marketer will need help more often than with Loops or Claritia.

#### Resend pricing

The two parts of [Resend](https://resend.com/pricing) are bought separately:

- **App emails**: free for 3,000 a month, $20/month for 50,000 or $35/month for 100,000.
- **Marketing contacts**: free for 1,000, $40/month for 5,000 or $80/month for 10,000.
- **Automations**: 10,000 runs are included, then $0.0015 each.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** with the last feature you shipped, and see the emails and posts it drafts for the launch.

### 6. Postmark

[![Postmark's homepage](/assets/blog/tools/postmark.webp)](https://postmarkapp.com/)

- **Best for:** apps where a late sign-in code locks a customer out
- **Pricing:** From $15/month for 10,000 emails, with a free plan of 100 emails
- **What stands out:** app email travels separately from newsletters

[Postmark](https://postmarkapp.com/) is an email delivery service for messages that people are waiting for. It's here for the first of the three kinds of email, receipts and codes, and it's especially careful with those.

App emails and bulk emails go through separate streams. If a product announcement gets a lot of complaints, your sign-in codes are less likely to be affected. For an app that people need at a certain time, such as a scheduling or medical tool, that's worth paying for.

It also stores every message in full for 45 days. When a customer says they never got their invoice, your support team can open it and check.

Postmark won't be your only tool, however. The page doesn't show a campaign editor or a workflow builder, so you'd need something else for trial emails and news.

#### Postmark pros and cons

Add Postmark if your current marketing tool is fine and you're worried about codes and receipts. At $15 a month, it's an inexpensive way to keep them safe.

If you want one tool for everything, go with Loops. It sends receipts as well as trial emails and newsletters.

**Where Postmark shines:**
- **Important emails are kept apart**: A mistake in a newsletter doesn't have to become a login problem.
- **Easy to investigate**: Forty-five days of full messages is longer than Resend's 30.
- **Low cost for this one job**: A SaaS with 10,000 users who each get one receipt or code a month stays within the first plan.

**What could be improved:**
- **You'll need a second tool**: There's nothing on the page for building campaigns or onboarding series.
- **Extra emails cost more than on Resend**: You pay $1.20 to $1.80 per 1,000, compared with $0.90.
- **Little free sending**: 100 emails a month is only enough to try it out.

#### Postmark pricing

Prices are for 10,000 emails a month, and all three [plans](https://postmarkapp.com/pricing) have the full 45 days of history:

- **Basic**: $15/month, with 4 users. More emails cost $1.80 per 1,000.
- **Pro**: $16.50/month, with 6 users. More emails cost $1.30 per 1,000.
- **Platform**: $18/month, with unlimited users. More emails cost $1.20 per 1,000.

### 7. Brevo

[![Brevo's homepage](/assets/blog/tools/brevo.webp)](https://www.brevo.com/)

- **Best for:** free products with lots of inactive accounts
- **Pricing:** Free plan; from $9 or $18 a month for 5,000 emails
- **What stands out:** you pay for what you send, and quiet users don't add to it

[Brevo](https://www.brevo.com/) is an email and text marketing tool for all kinds of businesses. It isn't made for SaaS, but the way it charges can suit a software company with a large free plan.

Imagine you have 40,000 free users and most haven't logged in for months. Loops, Userlist, Resend and Customer.io would all charge you for keeping them. Brevo charges for emails, so they cost little until you write to them.

You can build trial emails on the Standard plan, because your app's own events can start an automation. App emails and newsletters also share one allowance. You'd have to work out the setup yourself, though, since Brevo's page doesn't mention trials or onboarding.

Before you import everyone, ask about contacts. The summary of the Starter plan lists 500 and doesn't say what happens above that. With tens of thousands of users, you'll want a written answer.

#### Brevo pros and cons

Brevo is a reasonable choice if you have a big list, a small budget and somebody who doesn't mind setting things up without a SaaS template to follow.

If your list is small and active, you'd be better off with a tool that was designed for software. Loops costs more, but you'd spend much less time adapting it.

**Where Brevo shines:**
- **Inactive accounts are cheap to keep**: You can hold on to old sign-ups and write to them once or twice a year.
- **Low starting price with automation**: Standard costs $18 a month and has unlimited automations.
- **Texts and sales tools**: They're useful if you also sell to customers directly.

**What could be improved:**
- **No SaaS features**: You won't find company accounts, in-app messages or ready-made trial flows.
- **No automation on Starter**: You need at least Standard for any kind of onboarding series.
- **Larger volumes aren't listed openly**: You have to choose your size on the page to see the price.

#### Brevo pricing

The [first two plans](https://www.brevo.com/pricing/) start at 5,000 emails a month:

- **Starter**: $9/month. Newsletters, app email, forms and segments.
- **Standard**: $18/month. Automations, A/B tests and no Brevo logo.
- **Professional**: $499/month from 150,000 emails, with push messages and contact scoring.

Encharge is another tool made for SaaS. It isn't on this list because we couldn't open its site to read the prices.

## What each tool costs as you grow

For this table, we assumed that every user gets four product or news emails and one receipt or code a month, and that about half of them open the app. That's five emails per user, or 5,000, 25,000 and 50,000 a month.

| Tool | You pay for | 1,000 users | 5,000 users | 10,000 users |
|---|---|---|---|---|
| Resend | App emails and contacts | $0 | $60 | $100 |
| Loops | Contacts | $49 | $49 | Ask |
| [Claritia](/pricing) | Emails | $59 | $74 | $104 |
| Customer.io | Emails, active and stored people | $38 to $48 | $89 to $139 | $183 to $283 |
| Userlist | Users | $149 | $149 | $149 |
| Postmark, receipts only | Emails | $15 | $15 | $15 |
| Brevo Standard | Emails | $18 | See their menu | See their menu |

A few notes on these numbers:

- Loops costs $49 at 1,000 users because 5,000 emails is more than the free plan allows.
- Customer.io has a range because the page doesn't make clear whether someone counts as active when you email them or only when they use your app.
- Claritia counts app emails apart from marketing emails, and Growth includes 10,000 of each. $74 is Growth with one extra pack of marketing emails, and $104 is Growth with three.

Userlist changes the most in comparison with the others. At 1,000 users it's about three times the price of Loops, and at 10,000 it costs less than Customer.io. Look at the column you expect to be in next year.

At 1,000 users, though, the differences are small enough that the price shouldn't decide it. Pick the one your team is most likely to use.

## Which SaaS email tool should you choose?

- You do all the marketing yourself, launches and social media included: **Claritia**
- You want trial emails, receipts and news in one simple tool: **Loops**
- You need push or in-app messages: **Customer.io**
- Your customers are teams that share an account: **Userlist**
- You're a developer with a new product and no budget: **Resend**
- You only want to make codes and receipts more reliable: **Postmark**
- You have a big free plan and most accounts are quiet: **Brevo**

A good way to find out what you need is to sign up for your own product with an address your team won't recognize. Stop at the first confusing step and see what arrives over the next two weeks. The email you wished you'd received is the first one to build.

## A 14-day trial plan, email by email

Six emails are enough for a two-week trial, and most people should get fewer than that:

| When | What it says | It stops when |
|---|---|---|
| Right after sign-up | The first thing to do | They've done it |
| Day 2, if they haven't | Help with that one step | They've done it |
| Once they have | The next useful thing | They pay |
| Day 10, if they're using it | What they've made so far, and the price | They pay |
| Day 13 | What happens to their work tomorrow | They pay |
| Day 17, if they left | One question: what was missing? | You've asked once |

The last column is as important as the others. Asking people to do something they did yesterday shows them that nobody is paying attention.

Start with the day 2 email. The person still remembers why they signed up, and you know where they stopped:

:::copy For someone who got stuck
**Subject:** Stuck on [the step]?

Hi [First name],

You made an account on [day] and stopped at [the step]. A lot of people do, because [the usual reason].

Here's the quick way through:

1. [First action]
2. [Second action]
3. [Third action]

If it was something else, just reply and tell me. I'd like to help.

[Your name]
[Product]
:::

Be specific about the reason. In the forecasting example, most people don't know their exact churn rate, so the email could tell them to leave it blank and enter how many customers canceled last month. That's far more useful than asking if they need any help.

For this to work, your app has to report a few events: account created, first useful thing done, teammate invited, payment started and subscription canceled. Agree with your developer on what "first useful thing" means for your product, because most of the plan depends on it. Our [email API guide](/blog/best-email-marketing-apis) covers the technical side, and the guide to [marketing automation for SaaS](/blog/marketing-automation-for-saas) covers what to send after the first payment.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days and draft your own trial emails from one sentence.

## SaaS email marketing FAQs

### What is the best email marketing tool for a SaaS startup?

Loops, for most startups. Resend is a good choice if you're very small and technical, and Claritia if one person does all of the marketing.

### Can I use Mailchimp for a SaaS product?

It's fine for newsletters. Trial emails are harder, because they depend on what someone did inside your app.

### Do I need separate tools for receipts and marketing?

No. Every tool here except Postmark can do both. Some teams still separate them, so that a problem with a newsletter can't delay a sign-in code.

### Should people get receipts after they unsubscribe?

Yes. Receipts, codes and security notices are part of the product, so keep offers out of them. Trial tips and launch news need an unsubscribe link. If you send 5,000 or more emails a day to Gmail addresses, [Google requires a one-click unsubscribe](https://support.google.com/a/answer/14229414) on marketing email.

### How many emails should a free trial have?

Four to six over two weeks is a good range. Each one should stop as soon as the person has done what it asks.
