---
title: SendGrid Pricing 2027: API and Marketing Plan Costs
seo_title: SendGrid Pricing 2027: API and Marketing Plans
description: SendGrid sells two separate plans. See what the Email API and Marketing Campaigns cost in 2027, what extra emails do to your bill, and which one you need.
category: Email API
kind: price
logos: /assets/logos/twilio.svg
logo: /assets/logos/twilio.svg
name: SendGrid
date: 2027-01-14
---

SendGrid sells two products with separate prices. The Email API, for emails your app sends, starts at $19.95 a month for 50,000 emails. Marketing Campaigns, for newsletters, starts at $15 a month for 5,000 contacts.

Decide which one you need before you compare tiers. The API plan doesn't include full newsletter tools, and buyers who assume it does end up with a second bill.

This guide explains the difference between the two, what each plan costs, how extra emails are charged, and how to keep the total down.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send app emails and newsletters on one plan with no contact limit.

## Key takeaways

- SendGrid is an email service for developers and marketers. Twilio owns it, so its prices are on Twilio's site.
- **Email API** is for emails your app sends. Essentials costs $19.95 for 50,000 emails, and Pro starts at $89.95 for 100,000.
- **Marketing Campaigns** is for newsletters. Basic starts at $15, and Advanced starts at $60.
- There is no lasting free plan. The trial allows 100 emails a day for 60 days.
- Automated emails need the Advanced plan. Basic only sends one-time campaigns.

We read the prices on Twilio's [Email API](https://www.twilio.com/en-us/products/email-api/pricing) and [Marketing Campaigns](https://www.twilio.com/en-us/products/marketing-campaigns/pricing) pages on December 22, 2026.

## SendGrid Email API vs Marketing Campaigns

To tell the two apart, ask who presses send. If your software sends the email, you need the Email API. If a person does, you need Marketing Campaigns.

An API is a connection that a developer sets up once, so your website can send emails by itself. Marketing Campaigns is a dashboard where someone writes an email and sends it to a list.

We'll price SendGrid for one example throughout. The company is illustrative: four people run online entry for local running races. Their email falls into two groups:

- **Email API:** entry confirmations, password resets, and the start time and bib number that go out the day before a race
- **Marketing Campaigns:** a newsletter about upcoming races, and a welcome email for new subscribers

A race week uses both products:

:::week
title: Race week, by SendGrid product
Mon | pen | "Two days left to enter" | Campaigns
Tue | bolt | Entry confirmations | Email API
Thu | bolt | Password resets | Email API
Sat | bolt | Start times and bibs | Email API
Sun | pen | Race photos and results | Campaigns
:::

If your week looks similar, you may need both plans, so add the two prices together.

## How much does the SendGrid Email API cost?

The Email API costs between $19.95 and $799 a month for up to 1.5 million emails. The price depends on how many emails you send. The size of your list makes no difference.

| Plan | Emails a month | Price | What it adds |
|---|---|---|---|
| Free trial | 100 a day for 60 days | $0 | A way to test |
| Essentials | 50,000 | $19.95 | Templates and basic reports |
| Essentials | 100,000 | $34.95 | The same, with more email |
| Pro | 100,000 | $89.95 | Dedicated IP, single sign-on, up to 1,000 teammates |
| Pro | 300,000 | $249 | The same, with more email |
| Pro | 700,000 | $499 | The same, with more email |
| Pro | 1,500,000 | $799 | The same, with more email |
| Premier | Custom | Ask sales | Help from an account team |

At 100,000 emails, you can choose Essentials at $34.95 or Pro at $89.95. Three differences explain most of the gap:

- **A dedicated IP.** This is an internet address that only you send from, so your sending reputation depends on you alone. Essentials customers share addresses with other senders.
- **Teammates.** Essentials allows one more person besides you. If all four people at the race company want a login, they need Pro.
- **Email history.** You can search the last 3 days of emails on Essentials and the last 7 on Pro.

A dedicated IP needs large, regular volume to work well. Below about 100,000 emails a month, the shared addresses on Essentials are usually fine.

History matters most when a customer reports a missing email. Suppose Marta entered a race on Monday, and on Friday she writes that her confirmation never came. This is what each plan can show:

:::board
title: Friday's search for Marta's confirmation
columns: Plan | How far you can search | Monday's email
Essentials | Back to Tuesday | -Out of reach
Pro | Back to last Friday | +Found
pop: search | One day too late | Essentials keeps three days of history
:::

***Pro tip:** Have your app record the date and address each time it sends an email. You can then answer that question on the cheaper plan.*

[![Twilio SendGrid's homepage](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

## How much does SendGrid Marketing Campaigns cost?

Marketing Campaigns starts at $15 a month on Basic and $60 on Advanced. Each plan limits both contacts and emails, so it can fit your list and still be too small for how often you write.

| Contacts | Basic | Advanced |
|---|---|---|
| 5,000 | $15 (15,000 emails) | Starts at 10,000 |
| 10,000 | $25 | $60 (50,000 emails) |
| 20,000 | $50 | $100 |
| 50,000 | $120 | $250 |
| 100,000 | $200 | $450 |

The first row shows how this works. With 5,000 contacts and 15,000 emails, you can write to everyone three times a month. A weekly newsletter would go over the limit.

The two plans also differ in what they do:

- **Basic** lets you design emails, split your list into groups and run A/B tests, where two versions compete and you keep the better one. It includes five sign-up forms.
- **Advanced** adds automation, such as a welcome email that goes out when someone joins. It includes fifteen forms.

Advanced costs at least twice as much at every size the plans share:

:::chart
title: SendGrid Marketing Campaigns, monthly price by list size
unit: $
series: Basic (no automation) | Advanced
10,000 contacts: 25 | 60
20,000 contacts: 50 | 100
50,000 contacts: 120 | 250
100,000 contacts: 200 | 450
:::

For most small businesses, a welcome email is the first automation worth having. The race company's version tells new subscribers how often to expect email and gives them somewhere to start:

:::email
from: Your race company
subject: Welcome, and the next three races near you
Hi Marta, thanks for joining. We write about once a week, and you'll hear about new races before the places fill up.
If this is your first race, start with our 5K in the park. It's flat, friendly and open to walkers.
button: See this season's races
pop: bolt | Sent when someone joins | This needs the Advanced plan
:::

If you want an email like this one, budget for Advanced from the start.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have a welcome email drafted for you, ready to read before anyone gets it.

## What happens if you go over your SendGrid email limit

On a paid plan, SendGrid keeps sending and charges you for each extra email. Your customers still get their messages on a busy day, but the cost can surprise you for two reasons:

- **The charge comes later.** It appears on [next month's SendGrid invoice](https://support.sendgrid.com/hc/en-us/articles/40779261694875-Twilio-SendGrid-Overage-Rates), so a spike in March shows up in April.
- **Upgrading doesn't cancel it.** If you move up halfway through the month, you still owe the extra charges you have already run up.

The race company meets both in spring, when entries open and confirmations go out in large numbers:

:::steps
title: From a busy March to the April invoice
flag | Entries open | Early March
mail | The plan's limit is passed | Every email still goes out
up | The company upgrades | The extra charges stay
page | April's invoice arrives | With March's extra emails on it
:::

Twilio's own advice is that moving up a tier usually costs less than paying for extras each month. If you go over two months in a row, upgrade.

The free trial has no such flexibility. It stops at 100 emails a day and ends after 60 days.

## Examples of SendGrid costs per month

Compare your own numbers with these three setups:

- **A small app.** Sending 30,000 receipts and sign-in codes a month fits Essentials at **$19.95**.
- **A newsletter alone.** A list of 20,000 people with no automation costs **$50** on Basic. Check the plan's email limit against how often you write.
- **An app with a newsletter.** The race company is in this group, and its total depends on how many people need a login.

In season, the company sends 60,000 app emails a month, so it needs the 100,000 tier. Its newsletter goes to 10,000 runners and includes a welcome email, so it also needs Advanced:

:::board
title: The race company's monthly SendGrid bill
columns: Product | Two API logins | Four API logins
Email API, 100,000 emails | $34.95 on Essentials | $89.95 on Pro
Marketing Campaigns, 10,000 contacts | $60 on Advanced | $60 on Advanced
Total | $94.95 for two logins | $149.95 for four
pop: users | $55 more a month | Two extra logins move the API plan to Pro
:::

Decide who really needs access to the API side before you pay for Pro.

## How to pay less for SendGrid

Your bill follows two things you control: the emails you send and the contacts you store. Start with these four:

- **Remove people who never open.** Marketing Campaigns charges for stored contacts, so a yearly cleanup can drop you a tier.
- **Combine small alerts.** One daily summary in place of ten separate alerts uses a tenth of the emails.
- **Stay on Essentials for as long as it fits.** You can wait until you need more teammates or your own IP address.
- **Block fake sign-ups.** Each one can cost you an email and hurt your sending reputation, so protect your forms from bots.

The race company would begin with its organizers, who receive an alert for every entry. A single evening summary gives them the same information:

:::compare
left: An alert for every entry
right: One summary each evening
Ten entries use ten emails | Ten entries use one email
Organizers stop reading them | Organizers read one email a day
A sold-out race is hard to notice | A sold-out race is in the first line
:::

***Pro tip:** If you only go over in one season, compare a month or two of extra charges with the price of a bigger plan all year. Twilio's pricing page doesn't list the rate for extra emails, so ask for it first.*

## When to use SendGrid

SendGrid is a sound choice when a developer looks after your email and you expect to send a lot of it. It has been around for a long time, and $19.95 for 50,000 emails is a low price.

- **Strong fit:** teams that need developer tools for very large volumes, senders who need their own IP address, which Pro includes, and companies that already use Twilio for texts.
- **Consider another tool:** anyone who needs a lasting free plan, and teams where the person sending newsletters also runs social media and sign-up forms. They would have to add two or three more tools around SendGrid.

## Claritia vs SendGrid pricing

[Claritia](/) is an agentic marketing platform that covers email, social posts, forms and whole campaigns, and it's made by us. It suits teams that want both kinds of email on one plan, along with the marketing around them. If you only need email, SendGrid costs less.

Growth costs $49 a month with 10,000 emails. You add more in packs: 10,000 for $10, 50,000 for $40 or 100,000 for $70.

| What you send | SendGrid | Claritia |
|---|---|---|
| 50,000 app emails | $19.95 | $89 |
| 10,000 people, 4 newsletters, a welcome email | $60 | $89 |
| Both of the above | $79.95 | $119 |

The higher price covers more of the work:

- It writes your emails in your brand and plans [the whole campaign](/platform/campaigns)
- It schedules your posts to LinkedIn, Instagram, X and Facebook
- It builds your sign-up form
- Your whole team can log in at no added cost

Automated emails come with every plan, and Shopify connects from Growth up. In this sample workflow, a new Shopify customer sets off a welcome email, a two-day delay and two follow-ups:

![A welcome email workflow in Claritia that starts with a new Shopify customer](/assets/blog/ui/ui-email-workflow.webp)

A campaign can also cover several channels. If the race company asked for one to fill its river race, the drafts would include posts such as this one, ready to check:

:::post facebook
from: Your race company
when: Thursday at 6:00
The River 10K is two weeks away, and it's the flattest course of our season.
If you've been waiting for a race to try your first 10K, this is a good one. Bring a friend who runs at your pace.
:::

Afterward, results are shown for each piece, so you know which one to repeat. These numbers are illustrative:

:::board
title: Sign-ups from the River 10K campaign
columns: Piece | Sign-ups
Email: Two weeks to the River 10K | 71 sign-ups
facebook: The flattest course of our season | 34 sign-ups
instagram: The river path at sunrise | 15 sign-ups
pop: chart | 120 sign-ups in total | More than half came from the email
:::

If filling races is your job, that view is useful every month. If you only need confirmations to arrive, buy SendGrid.

## FAQs about SendGrid pricing

### Is SendGrid free?

Only as a trial. You get 60 days without entering a card, at up to 100 emails a day. After that, you need a paid plan.

### How much does SendGrid cost for 100,000 emails?

It costs $34.95 a month on Essentials, or $89.95 on Pro with a dedicated IP address.

### What's the difference between SendGrid Essentials and Pro?

Pro adds a dedicated IP, single sign-on (one company login for all your tools), email testing, separate sub-accounts and up to 1,000 teammates. Essentials is the lighter plan for smaller volumes.

### Do you need both SendGrid Email API and Marketing Campaigns?

Only if you send app emails and newsletters in real volume. They are separate products, each with its own monthly price.

### Does SendGrid have a yearly discount?

Its pricing pages show monthly prices and don't mention a yearly one. For custom volume, Twilio's sales team can discuss a contract.

### What's a good SendGrid alternative with a free plan?

[Resend](https://resend.com/pricing) is free for 3,000 emails a month. It has a daily cap and some rules of its own, which our [Resend pricing guide](/blog/resend-pricing) explains.

## Get started with Claritia

SendGrid's pricing is easier to read once you choose the product first and the tier second.

Write down how many app emails and how many newsletters you sent last month, as two separate numbers. Each one points to a row in the tables above. Start with the smallest plan that fits, because you can move up at any time.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days with no card, and send both kinds from one place.
