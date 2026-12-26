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

Before you can work out what SendGrid will cost you, you need to know which SendGrid you're buying. It sells two products, and each has its own bill.

If you want the Email API, for emails your app sends, you'll start at $19.95 a month for 50,000 emails. If you want Marketing Campaigns, for newsletters, you'll start at $15 a month for 5,000 contacts.

It's easy to buy the API plan and expect full newsletter tools to come with it. If you sort that out first, you can save yourself an awkward second bill.

**By the end of this guide, you'll know:**

- Which of the two products you need, and when you'd need both
- What each plan costs you, and what the higher ones add
- How your extra emails are charged, and how you can keep the bill down

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send app emails and newsletters on one plan with no contact limit.

## Key takeaways

- SendGrid is an email service for developers and marketers. It's owned by Twilio, so you'll find its prices on Twilio's site.
- **Email API** is for emails your app sends. You'd pay $19.95 for 50,000 emails on Essentials, and Pro starts at $89.95 for 100,000.
- **Marketing Campaigns** is for your newsletters. Basic starts at $15, and Advanced starts at $60.
- You won't find a lasting free plan. The trial gives you 100 emails a day for 60 days.
- If you want automated emails, you need the Advanced plan. Basic only sends one-time campaigns.

We read the prices on Twilio's [Email API](https://www.twilio.com/en-us/products/email-api/pricing) and [Marketing Campaigns](https://www.twilio.com/en-us/products/marketing-campaigns/pricing) pages on December 22, 2026.

## SendGrid Email API vs Marketing Campaigns

The quickest way for you to tell them apart is to ask who presses send. If it's your software, you want the Email API. If it's a person, you want Marketing Campaigns.

Say you and three friends run online entry for local running races. (It's an invented company, and you'll be pricing SendGrid for it as we go.) Your email falls into two groups:

- **Email API:** entry confirmations, password resets, and the start time and bib number that go out the day before a race
- **Marketing Campaigns:** your newsletter about upcoming races, and a welcome email for new subscribers

An API is a connection your developer sets up once, so your website can send those emails by itself. Marketing Campaigns is a dashboard where one of you writes and sends them.

In the week of a race, you'd be using both:

:::week
title: Your race week, and who presses send
Mon | pen | "Two days left to enter" | You, in Campaigns
Tue | bolt | New entries confirmed | Your website, by API
Thu | bolt | Password resets | Your website, by API
Sat | bolt | Start times and bibs | Your website, by API
Sun | pen | "Look at you all" | You, in Campaigns
:::

If your week looks anything like that, you may need both plans, so remember to add them up.

## How much does the SendGrid Email API cost?

You'll pay between $19.95 and $799 a month for up to 1.5 million emails. The number of emails sets your price, so the size of your list doesn't matter here.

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
- **Teammates.** Essentials lets you add one more person. If all four of you at the race company want a login, you need Pro.
- **Email history.** You can search your last 3 days of emails on Essentials and your last 7 on Pro.

A dedicated IP needs large, regular volume to work well. If you send less than about 100,000 a month, you're usually fine on the shared addresses you get with Essentials.

History sounds like the dull one of the three, until a runner writes to you on a Friday:

:::chat
Marta: Hi, I entered on Monday and never got a confirmation. Am I in?
You: You are, and I'm sorry about the wait. Give me a minute to find that email.
Marta: Thanks. I've already bought the socks.
:::

On Essentials, three days of search won't take you back as far as Monday. On Pro, you'd find it.

***Pro tip:** Your app can save a line each time it sends an email, with the date and the address. That way you can still answer that runner on the cheaper plan.*

[![Twilio SendGrid's homepage](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

That's your app taken care of, so now for the newsletter side.

## How much does SendGrid Marketing Campaigns cost?

You'll start at $15 a month on Basic and $60 on Advanced. Here your price depends on contacts and emails together, so a plan can be big enough for your list and still too small for how often you write.

| Contacts | Basic | Advanced |
|---|---|---|
| 5,000 | $15 (15,000 emails) | Starts at 10,000 |
| 10,000 | $25 | $60 (50,000 emails) |
| 20,000 | $50 | $100 |
| 50,000 | $120 | $250 |
| 100,000 | $200 | $450 |

Take the first row. With 5,000 contacts and 15,000 emails, you can write to everyone three times a month. If you send a weekly newsletter, you'd go over.

:::stats
title: The $15 plan, if you fill it up
5,000 | people on your list
15,000 | emails you can send in a month
3 | newsletters for each person
:::

The two plans differ in more than size:

- **Basic** lets you design emails, split your list into groups and run A/B tests, where two versions compete and you keep the better one. You get five sign-up forms.
- **Advanced** adds automation, such as a welcome email that goes out when someone joins. You get fifteen forms.

You'd pay at least twice as much for Advanced at every size they share, as you can see here:

:::chart
title: SendGrid Marketing Campaigns, monthly price by list size
unit: $
series: Basic (no automation) | Advanced
10,000 contacts: 25 | 60
20,000 contacts: 50 | 100
50,000 contacts: 120 | 250
100,000 contacts: 200 | 450
:::

If you run a small business, a welcome email is usually the first automation worth having. For your race company, it might say something like this:

:::email
from: Your race company
subject: You're on the list. Here's what's coming up
Hi Marta, thanks for joining us. You'll hear from us about once a week, with new races near you before the places go.
If you're new to all this, our 5K in the park is a friendly first one. Someone always brings a dog.
button: See this season's races
:::

If you'd like one of those, you'll want to plan on Advanced from the start.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have a welcome email drafted for you, ready to read before anyone gets it.

## What happens if you go over your SendGrid email limit

SendGrid keeps sending for you and charges for each extra email. That's reassuring on a busy day.

Two details are easy to miss:

- **The charge comes later.** You'll see it on [next month's SendGrid invoice](https://support.sendgrid.com/hc/en-us/articles/40779261694875-Twilio-SendGrid-Overage-Rates), so a spike in March appears in April.
- **Upgrading doesn't erase it.** If you move up halfway through the month, you'll still owe the extra charges you've already run up.

For your race company, spring is when this bites. Entries open, confirmations pour out, and the bill lands a month after you've all stopped thinking about it.

:::steps
title: How a good March turns into a bigger April
flag | Entries open | Early March
mail | You pass your limit | Every email still goes out
up | You move up a plan | Your extras stay on the bill
page | April's invoice arrives | With March's extra emails on it
:::

Twilio's own advice is that moving up a tier usually costs you less than paying for extras each month. If you've gone over twice in a row, that's a good sign it's time.

The free trial is stricter with you. You can't go past 100 emails a day, and it ends after 60 days.

## Examples of SendGrid costs per month

Tables only get you so far, so here are three setups you can hold up against your own:

- **A small app.** If you send 30,000 receipts and sign-in codes a month, you fit Essentials at **$19.95**.
- **A newsletter alone.** If you have 20,000 people and no automation, you'd pay **$50** on Basic, which is a fair price for that size.
- **An app with a newsletter.** This is your race company, and it takes a little adding up.

In season you send 60,000 app emails a month, so you need the 100,000 tier at $34.95. Your newsletter goes to 10,000 runners with a welcome email, and that means Advanced at $60. Together that's **$94.95 a month**.

If all four of you wanted to log in to the API side, you'd swap Essentials for Pro, and your total would rise to $149.95.

:::photo man-smiling-office
note: flag | See you on the start line | Bib and start time, sent on Saturday
:::

It's a real jump for two more logins, so you might agree on who needs one before you pay for it.

## How to pay less for SendGrid

Your bill follows two things you control: the emails you send and the contacts you keep. That gives you a few places to start:

- **People who never open.** Marketing Campaigns charges you for stored contacts, so a yearly cleanup can drop you a tier.
- **Small alerts you could combine.** One daily summary in place of ten separate alerts uses a tenth of the emails, and it's kinder to people's inboxes.
- **Essentials for as long as it fits.** You can stay there until you need more teammates or your own IP address.
- **Fake sign-ups on your forms.** Every one of them can cost you an email and hurt your reputation.

At your race company, you could begin with the race organizers. If they get an alert for every single entry, they've probably stopped reading them anyway.

:::compare
left: An alert for every entry
right: One summary each evening
Ten entries, ten emails | Ten entries, one email
A phone that buzzes through dinner | One look before bed
Easy to stop reading | Easy to spot a sold-out race
:::

The fake sign-ups deserve a look as well, because bots like an open form even more than runners do.

:::figure guard
title: Fewer strangers on your bill
When your form turns bots away, you never store them, never email them and never pay for them.
:::

***Pro tip:** If you only go over in one season, you can compare a month or two of extra charges with the price of a bigger plan all year. You won't see the rate for extra emails on Twilio's pricing page, so you'd need to ask for it first.*

## When to use SendGrid

SendGrid is a sound choice for you when a developer looks after your email and you expect to send a lot of it. It's been around for a long time, and the price at 50,000 emails is hard to argue with.

It fits you best when:

- You want solid developer tools that can handle very large volumes
- You need your own IP address, since Pro includes one
- Your company already uses Twilio for texts

You may want to look elsewhere if you need a free plan that lasts, or if the person sending your newsletters also runs your social media and sign-up forms. In that case you'd be adding two or three more tools around it.

## Claritia vs SendGrid pricing

[Claritia](/) is an agentic marketing platform that covers your email, social posts, forms and whole campaigns, and it's made by us. It suits you if you want both kinds of email on one plan, with more of the marketing around them included. When email is all you need, SendGrid costs you less, and we'd rather you know that now.

You'd pay $49 a month for 10,000 emails on Growth, and you add more in packs: 10,000 for $10, 50,000 for $40 or 100,000 for $70.

| What you send | SendGrid | Claritia |
|---|---|---|
| 50,000 app emails | $19.95 | $89 |
| 10,000 people, 4 newsletters, a welcome email | $60 | $89 |
| Both of the above | $79.95 | $119 |

What you'd be paying extra for in Claritia is the rest of the work:

- It writes your emails in your brand and plans [the whole campaign](/platform/campaigns)
- It schedules your posts to LinkedIn, Instagram, X and Facebook
- It builds your sign-up form
- Your whole team can log in at no added cost

So the same request that gets you a newsletter about the river race could also get you a post like this one, ready for you to check:

:::post facebook
from: Your race company
when: Thursday at 6:00
The river 10K is two weeks away, and it's as flat as they come.
If you've been saying "maybe next year" since 2023, this could be the year. Bring a friend who runs at your pace.
:::

You can have that welcome email here too. You pick what starts it, and Claritia sends the rest in order:

![A welcome email workflow in Claritia, starting when a new customer orders](/assets/blog/ui/ui-email-workflow.webp)

You can also see which piece of a campaign brought people in, so you know if it was the email or the post that filled your race:

:::window results
:::

If filling races is your job, that list matters to you. If you only need your confirmations to arrive, SendGrid is the sensible buy.

## FAQs about SendGrid pricing

### Is SendGrid free?

Only as a trial. You get 60 days without entering a card, at up to 100 emails a day, and then you'll need a paid plan.

### How much does SendGrid cost for 100,000 emails?

You'd pay $34.95 a month on Essentials, or $89.95 on Pro with a dedicated IP address.

### What's the difference between SendGrid Essentials and Pro?

With Pro you also get a dedicated IP, single sign-on (one company login for all your tools), email testing, separate sub-accounts and up to 1,000 teammates. Essentials is the lighter plan if you send less.

### Do you need both SendGrid Email API and Marketing Campaigns?

Only if you send app emails and newsletters in real volume. They're separate products, so you'd pay a monthly price for each.

### Does SendGrid have a yearly discount?

You'll see monthly prices on its pricing pages, and no mention of a yearly one. If you need custom volume, Twilio's sales team can talk you through a contract.

### What's a good SendGrid alternative with a free plan?

You could look at [Resend](https://resend.com/pricing), which is free for 3,000 emails a month. It has a daily cap and a few rules of its own, and you'll find them in our [Resend pricing guide](/blog/resend-pricing).

## Get started with Claritia

If you choose your SendGrid product first and your tier second, the pricing pages get much easier to read.

To do that, you can write down how many app emails and how many newsletters you sent last month, as two separate numbers. Each one points you to a row above, and it's fine to start small because moving up is easy.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days with no card, and send both kinds from one place.

Email billing can feel fiddly at first, so you're allowed to take your time with it. Once you know your two numbers, the rest is quick.
