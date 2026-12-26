---
title: SendGrid Pricing 2027: API and Marketing Plan Costs
description: SendGrid sells two separate plans. See what the Email API and Marketing Campaigns cost in 2027, what extra emails do to your bill, and which one you need.
category: Email API
kind: price
logos: /assets/logos/twilio.svg
logo: /assets/logos/twilio.svg
name: SendGrid
date: 2027-01-14
---

Before you can work out what SendGrid will cost, you need to know which SendGrid you're buying. It sells two products, and each has its own bill.

The Email API, for emails your app sends, starts at $19.95 a month for 50,000 emails. Marketing Campaigns, for newsletters, starts at $15 a month for 5,000 contacts.

It's a common mix-up to buy the API plan and expect full newsletter tools to come with it. Sorting that out first can save you an awkward second bill.

**By the end of this guide, you'll know:**

- Which of the two products you need, and when you'd need both
- What each plan costs, and what the higher ones add
- How extra emails are charged, and how to keep the bill down

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send app emails and newsletters on one plan with no contact limit.

## Key takeaways

- SendGrid is owned by Twilio, and its prices now live on Twilio's site.
- **Email API** is for emails your app sends. Essentials is $19.95 for 50,000 emails, and Pro starts at $89.95 for 100,000.
- **Marketing Campaigns** is for newsletters. Basic starts at $15, and Advanced starts at $60.
- There's no lasting free plan. The trial gives you 100 emails a day for 60 days.
- Automated emails need the Advanced plan. Basic only sends one-time campaigns.

Prices come from Twilio's [Email API](https://www.twilio.com/en-us/products/email-api/pricing) and [Marketing Campaigns](https://www.twilio.com/en-us/products/marketing-campaigns/pricing) pages, read on December 22, 2026.

## SendGrid Email API vs Marketing Campaigns

The quickest way to tell them apart is to ask who presses send. If it's your software, you want the Email API. If it's a person, you want Marketing Campaigns.

Say four of you run online entry for local running races. (It's an invented company, and we'll price SendGrid for it as we go.) Your email falls into two groups:

- **Email API:** entry confirmations, password resets, and the start time and bib number that go out the day before a race
- **Marketing Campaigns:** a newsletter about upcoming races, and a welcome email for new subscribers

An API is a connection your developer sets up once, so your website can send those emails by itself. Marketing Campaigns is a dashboard where someone writes and sends them.

If you do both, like the race company, you may need both plans, so remember to add them up.

## How much does the SendGrid Email API cost?

Between $19.95 and $799 a month for up to 1.5 million emails. The number of emails sets the price, so the size of your list doesn't matter here.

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

At 100,000 emails you have a choice: Essentials at $34.95 or Pro at $89.95. Three things explain most of the gap:

- **A dedicated IP.** This is an internet address only you send from, so your sending reputation is yours alone. On Essentials you share addresses with other senders.
- **Teammates.** Essentials lets you add one more person. If all four people at the race company want a login, they need Pro.
- **Email history.** You can search the last 3 days of emails on Essentials and the last 7 on Pro.

The dedicated IP needs large, regular volume to work well. If you send less than about 100,000 a month, the shared addresses on Essentials are usually fine.

History matters when people write in. If a runner emails on Friday to say Monday's confirmation never came, three days of search won't reach back far enough.

***Pro tip:** Have your app save a line each time it sends an email, with the date and the address. That way you can still answer that runner on the cheaper plan.*

## How much does SendGrid Marketing Campaigns cost?

It starts at $15 a month on Basic and $60 on Advanced. Here the price depends on contacts and emails together, so a plan can be big enough for your list and still too small for how often you write.

| Contacts | Basic | Advanced |
|---|---|---|
| 5,000 | $15 (15,000 emails) | Starts at 10,000 |
| 10,000 | $25 | $60 (50,000 emails) |
| 20,000 | $50 | $100 |
| 50,000 | $120 | $250 |
| 100,000 | $200 | $450 |

Take the first row. With 5,000 contacts and 15,000 emails, you can write to everyone three times a month. A weekly newsletter would go over.

The two plans differ in more than size:

- **Basic** lets you design emails, split your list into groups and run A/B tests, where two versions compete and you keep the better one. It includes five sign-up forms.
- **Advanced** adds automation, such as a welcome email that goes out when someone joins. It includes fifteen forms.

:::chart
title: SendGrid Marketing Campaigns, monthly price by list size
unit: $
series: Basic (no automation) | Advanced
10,000 contacts: 25 | 60
20,000 contacts: 50 | 100
50,000 contacts: 120 | 250
100,000 contacts: 200 | 450
note: Read on twilio.com on December 22, 2026.
:::

For most small businesses, a welcome email is the first automation worth having. If you'd like one, plan on Advanced from the start.

[![Twilio SendGrid's homepage](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

## What happens if you go over your SendGrid email limit

SendGrid keeps sending and charges you for each extra email. That's reassuring on a busy day.

Two details are easy to miss:

- **The charge comes later.** It shows up on [next month's SendGrid invoice](https://support.sendgrid.com/hc/en-us/articles/40779261694875-Twilio-SendGrid-Overage-Rates), so a spike in March appears in April.
- **Upgrading doesn't erase it.** Moving up halfway through the month won't cancel extra charges you've already run up.

For the race company, spring is when this bites. Entries open, confirmations pour out, and the bill lands a month after everyone has stopped thinking about it.

Twilio's own advice is that moving up a tier usually costs less than paying for extras each month. If you've gone over twice in a row, that's a good sign it's time.

The free trial is stricter. You can't go past 100 emails a day, and it ends after 60 days.

## Examples of SendGrid costs per month

Hold these three setups up against your own:

- **A small app.** 30,000 receipts and sign-in codes a month fits Essentials at **$19.95**.
- **A newsletter alone.** 20,000 people and no automation is **$50** on Basic, which is a fair price for that size.
- **An app with a newsletter.** This is our race company, and it takes a little adding up.

In season it sends 60,000 app emails a month, so it needs the 100,000 tier at $34.95. Its newsletter goes to 10,000 runners with a welcome email, and that means Advanced at $60. Together that's **$94.95 a month**.

If all four people wanted to log in to the API side, Pro would replace Essentials, and the total would rise to $149.95.

## How to pay less for SendGrid

The bill follows two things you control: the emails you send and the contacts you keep. A few places to start:

- **Remove people who never open.** Marketing Campaigns charges for stored contacts, so a yearly cleanup can drop you a tier.
- **Combine small alerts.** One daily summary in place of ten separate alerts uses a tenth of the emails, and it's kinder to people's inboxes.
- **Stay on Essentials** until you need more teammates or your own IP address.
- **Check your forms for fake sign-ups.** Every one of them can cost you an email and hurt your reputation.

The race company could begin with its organizers, who might get an alert for every single entry. One evening summary would do the same job.

***Pro tip:** If you only go over in one season, compare a month or two of extra charges with the price of a bigger plan all year. Twilio's pricing page doesn't show the rate for extra emails, so ask for it first.*

## When to use SendGrid

SendGrid is a sound choice when a developer looks after your email and you expect to send a lot of it. It's been around for a long time, and the price at 50,000 emails is hard to argue with.

It fits best when:

- You want solid developer tools that can handle very large volumes
- You need your own IP address, since Pro includes one
- Your company already uses Twilio for texts

You may want to look elsewhere if you need a free plan that lasts, or if the person sending newsletters also runs your social media and sign-up forms. In that case you'd be adding two or three more tools around it.

## Claritia vs SendGrid pricing

SendGrid costs less when email is all you need, and we'd rather you know that now. [Claritia](/) puts both kinds of email on one plan, and the price covers more of the marketing around them.

Growth is $49 a month for 10,000 emails, and you add more in packs: 10,000 for $10, 50,000 for $40 or 100,000 for $70.

| What you send | SendGrid | Claritia |
|---|---|---|
| 50,000 app emails | $19.95 | $89 |
| 10,000 people, 4 newsletters, a welcome email | $60 | $89 |
| Both of the above | $79.95 | $119 |

What the extra pays for in Claritia is the rest of the work:

- It writes the emails in your brand and plans [the whole campaign](/platform/campaigns)
- It schedules posts to LinkedIn, Instagram, X and Facebook
- It builds the sign-up form
- Your whole team can log in at no added cost

![A welcome email workflow in Claritia, starting when a new customer orders](/assets/blog/ui/ui-email-workflow.webp)

*An automation in Claritia that starts with a new order, shown with sample data. Every email in it waits for your approval before the workflow goes live.*

If someone at the race company has the job of filling races, that list matters. If they only need confirmations to arrive, SendGrid is the sensible buy.

## FAQs about SendGrid pricing

### Is SendGrid free?

Only as a trial. You get 60 days without entering a card, at up to 100 emails a day, and then you'll need a paid plan.

### How much does SendGrid cost for 100,000 emails?

$34.95 a month on Essentials, or $89.95 on Pro with a dedicated IP address.

### What's the difference between SendGrid Essentials and Pro?

Pro adds a dedicated IP, single sign-on (one company login for all your tools), email testing, separate sub-accounts and up to 1,000 teammates. Essentials is the lighter plan for smaller senders.

### Do you need both SendGrid Email API and Marketing Campaigns?

Only if you send app emails and newsletters in real volume. They're separate products, so each has its own monthly price.

### Does SendGrid have a yearly discount?

The pricing pages list monthly prices and don't mention one. For custom volume, Twilio's sales team can talk through a contract.

### What's a good SendGrid alternative with a free plan?

[Resend](https://resend.com/pricing) is free for 3,000 emails a month. It has a daily cap and a few rules of its own, which we cover in our [Resend pricing guide](/blog/resend-pricing).

## Get started with Claritia

Choose the SendGrid product first and the tier second, and the pricing pages get much easier to read.

To do that, write down how many app emails and how many newsletters you sent last month, as two separate numbers. Each one points to a row above, and it's fine to start small because moving up is easy.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days with no card, and send both kinds from one place.

Email billing can feel fiddly at first, so take your time with it. Once you know your two numbers, the rest is quick.
