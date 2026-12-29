---
title: Mailgun vs Mailchimp: Pricing, Features and Limits (2027)
description: Mailgun sends the emails your app triggers. Mailchimp sends the ones you write. See when you need both, what the pair costs, and when one tool is enough.
category: Email API
kind: versus
logos: /assets/logos/mailgun.png, /assets/logos/mailchimp.svg
date: 2027-04-02
---

Mailgun and Mailchimp both send email, but they send different kinds. Mailgun is a service that developers connect to an app or a website, so that it can send booking confirmations, receipts and password resets by itself. Mailchimp is a marketing tool where a person writes a newsletter and sends it to a list.

The names are similar, so it's easy to compare them as if you had to pick a winner. For most businesses, the more useful question is which of the two jobs they have. If only your app sends email, choose Mailgun. If only a person does, choose Mailchimp. You need both jobs covered when your own software sends email and someone on your team also writes newsletters.

Even then, you don't necessarily need both tools. A few products do the two jobs on one plan, and for small lists they often cost less than the pair. This guide helps you work out which case is yours, shows what each option costs, and explains how to run the two tools together if you decide to.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see your booking emails and your newsletter in one place.

## Key takeaways

- [Mailgun](https://www.mailgun.com/pricing/) is for developers and [Mailchimp](https://mailchimp.com/pricing/marketing/) is for marketers. They hardly compete with each other.
- Together they cost about $75 a month for 10,000 app emails and 2,500 contacts.
- Mailchimp can send app emails through a paid add-on, on its Standard and Premium plans only.
- Mailgun can send to a list, but it doesn't give you campaign tools or automations around it.
- The hidden work with two tools is keeping the design and the opt-outs consistent.

All prices are for monthly billing, without sales, and were read on December 22, 2026, except Claritia's, which are from December 29.

## Do you need Mailgun, Mailchimp or both?

Three questions settle it. Answer them in order, and stop at the first one where the answer is no.

**1. Does code that you control send any email?** A booking app that you built counts, because you decide how its emails are sent. An online store builder that sends its own receipts doesn't count, because it already takes care of them. If the answer is no, you only need Mailchimp or a similar tool.

**2. Does someone write to a list at least a few times a year?** This means news or offers that a person writes and sends to many people at once. If nobody does this, you only need Mailgun or another email API.

**3. Do different people look after those two jobs?** If a developer owns the app's emails and a marketer owns the newsletter, each of them can work in their own tool without getting in the other's way. If the same one or two people do both, a single tool saves them from switching between two accounts and keeping two sets of templates.

Here is how a bike rental shop with its own booking app would answer. The shop is an example, and we'll use it again for the prices:

:::board
title: The bike rental shop's answers
columns: Question | Answer | What it means
Does your own code send email? | +Yes, booking emails | It needs an email API
Does someone write to a list? | +Yes, a weekly newsletter | It needs a newsletter tool
Do different people do the two jobs? | -No, the owner does both | One tool may be enough
:::

The shop needs both jobs done, but not necessarily two products. That's why it should compare the price of the pair with the price of a single tool, which we do below.

## Mailgun vs Mailchimp comparison

The differences between the two tools all come from who starts an email. In Mailgun, code starts it, so the product is made of things that code needs: an API, logs and sending domains. In Mailchimp, a person starts it, so the product is made of things that people need, such as an editor, templates and reports.

| | Mailgun | Mailchimp |
|---|---|---|
| What starts an email | Your code | A person, or an automation you set up |
| You pay for | Emails sent | Contacts stored |
| Free plan | 3,000 emails, 100 a day | 250 contacts, 500 emails |
| First paid plan | $15 for 10,000 emails | $13 for 500 contacts |
| Making an email | Template builder from $35 | Editor and templates on every plan |
| Automated series | Not shown on its pricing page | From Essentials, up to 4 steps |
| Receiving email | Yes, on every plan | Not what it's for |
| Looking up one email | Logs for 1 to 30 days | Campaign reports |
| Who can use it | Developers | Anyone |

The second row has the largest effect on your bill. Mailgun doesn't care how many customers you have, only how many emails you send them. Mailchimp works the other way around, so a customer who hears from you once a year costs as much as one who hears from you every week.

The row about looking up an email matters when something goes wrong. If a customer says that a booking confirmation never arrived, a developer can find that one message in Mailgun's logs and see what happened to it. Mailchimp's reports describe a whole campaign: how many people opened it and what they clicked.

[![Mailgun's homepage for developers](/assets/blog/tools/mailgun.webp)](https://www.mailgun.com/)

## Can you use Mailchimp for transactional emails?

Yes, but not with a normal Mailchimp plan. A transactional email is one that a customer's own action triggers, such as a receipt or a password reset. To send these from Mailchimp, you add a product called Transactional Email to a Standard or Premium plan.

Two things are worth knowing before you choose this route. The first is that the add-on doesn't remove the need for a developer. Mailchimp describes it as a tool that takes HTML and API knowledge, so the work is similar to setting up Mailgun. The second is the cost. We didn't find the add-on's price in the pages we read, so ask for a quote at your real volume. The plan underneath it starts at $20 a month.

You may be tempted to avoid the add-on by storing every customer as a contact and letting a regular automation send their receipts. This causes two problems. Your contact count goes up with every sale, and because Mailchimp charges by contact, your bill goes up with it. And a regular automation usually isn't built to list what someone bought in an order from your own code, so the receipt would be missing the part that the customer needs.

[![The Mailchimp homepage](/assets/blog/tools/mailchimp.webp)](https://mailchimp.com/)

## Can you send newsletters with Mailgun?

You can, and the price makes it attractive. Suppose you send four newsletters a month to 5,000 people. That's 20,000 emails, which fits inside Mailgun's $35 plan and leaves 30,000 for your app. Mailchimp Standard costs $100 a month for the same list.

What you save in money, you spend in work. Mailgun delivers the message, and almost everything before and after that is up to you. You write the email in a template builder or in code. You build the sign-up form yourself. A welcome email or a follow-up, which takes a few clicks in a marketing tool, becomes a small programming job.

Whether that is a good trade depends on who writes the newsletter. If a developer writes one update a month and enjoys it, the $65 difference is a real saving. If a marketer writes it and has to ask a developer for help with each send, the saving disappears, because the developer's time can easily cost more than the plan would have.

## Cost of Mailgun and Mailchimp together

To see what the pair costs, we'll follow the bike rental shop for three years. In year one it has 2,500 people on its list and sends 10,000 booking emails a month. By year three it has 5,000 people and sends 50,000 booking emails. The newsletter goes out once a week the whole time.

The chart compares the pair with two single tools, using the same prices:

- **Mailgun and Mailchimp:** Mailgun Basic ($15) and then Foundation ($35), plus Mailchimp Standard ($60 and then $100).
- **Loops:** its paid plan for up to 5,000 contacts.
- **Claritia:** the Growth plan plus one pack of extra emails in year one, for 20,000 emails a month, and the Pro plan plus two packs in year three, for 70,000.

:::chart
title: Monthly cost for booking emails and a weekly newsletter
unit: $
series: Mailgun and Mailchimp | Loops | Claritia
Year one: 75 | 49 | 74
Year three: 135 | 49 | 219
:::

Mailchimp is the larger part of the pair both times, so that's where the shop can save if it wants to keep two tools. With Mailchimp's Essentials plan instead of Standard, the totals fall to $60 and $110. The limit is that an automated series on Essentials stops at four steps, which is enough for a short welcome series.

[Loops](https://loops.so/pricing) costs the least because it charges by contact and doesn't count emails. The booking emails can grow from 10,000 to 50,000 without changing the price. However, it's made for software companies, so a rental shop may find that it doesn't fit how it works. We cover its limits in our [Loops pricing guide](/blog/loops-pricing).

Claritia costs about the same as the pair in year one, and by year three it's the most expensive of the three, at $84 a month more than the pair. It charges by emails sent, so both the newsletter and the booking emails add to the total, but the number of people on the list doesn't. For an app that sends this many booking emails, it only makes sense if you'd use the rest of it.

## How to use Mailgun and Mailchimp together

Many businesses use both, and it works well as long as the two tools don't drift apart. Your customers don't know that you use two products. To them, a booking confirmation on Monday and a newsletter on Tuesday come from the same shop, and they should look and behave that way.

Set these up at the start:

1. **Give each tool its own subdomain.** Bookings could come from mail.yourshop.com and the newsletter from news.yourshop.com. Mail providers judge a sender by its past behavior, so if people report a newsletter as spam, the booking emails have some distance from the problem. Mailgun Basic covers one domain, and this setup only needs one.
2. **Choose one place for opt-outs.** Mailchimp is the natural choice, because that's where people unsubscribe from the newsletter. If your app ever sends something promotional, it should check there first. Otherwise, someone who opted out last month could get an offer from the app this month.
3. **Write a one-page style note.** List your colors, logo, sender name and sign-off, and give it to both the developer and the person who writes the newsletter.
4. **Keep your own record of booking emails.** On Mailgun's $15 plan, logs disappear after one day. If a customer asks on Friday about an email from Tuesday, there's nothing left to look up. Ask your developer to save what was sent and when.
5. **Compare the emails once a quarter.** Open one from each tool side by side. A new logo or a changed address often reaches one tool and not the other.

None of this is difficult, but someone has to be responsible for it. If you can't say who that would be, that's a good reason to consider a single tool.

## Claritia as an alternative to Mailgun and Mailchimp

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

[Claritia](/) is our own product, and it's made for the third question in this guide: the same person looks after the app's emails and the newsletter. For the owner of the bike rental shop, two tools mean two logins, two sets of templates and two places to change a phone number.

In Claritia, the booking confirmation, the welcome email and the spring offer share one design library, so a change to the design reaches all of them. The app sends its part through an API, as it would with Mailgun. A person writes the rest, or describes it and lets Claritia make the first draft.

![Three emails and a two-day wait, set up as a welcome series in Claritia](/assets/blog/ui/ui-email-workflow.webp)

It also covers the work around the emails: the sign-up form on your website, the social posts that lead people to it, and the plan that connects them. An owner approves each campaign and newsletter before it leaves.

Paid plans start at $59 a month with no limit on contacts, so a growing list doesn't cost more until you write to it. You can see a [side-by-side with Mailchimp](/compare/mailchimp) for the details.

We'd recommend something else in two cases. If your app has to receive and sort incoming email, Mailgun does that well, and it isn't something we list. If you need connections to a long list of stores and apps, Mailchimp has more of them than we do.

## FAQs about Mailgun vs Mailchimp

### Is Mailgun the same kind of tool as Mailchimp?

No. Mailgun is a service that developers connect to an app so that it can send email. Mailchimp is a marketing tool with a visual editor, lists and reports.

### Can Mailgun replace Mailchimp?

Only if a developer is happy to run your newsletter. Mailgun can send to a list at a low price, but you'd have to build the sign-up forms and automations yourself.

### Can Mailchimp send password resets?

Yes, with the Transactional Email add-on and a developer to set it up. The add-on isn't available on the Free or Essentials plans.

### Which is cheaper, Mailgun or Mailchimp?

For app emails, Mailgun is cheaper. For a newsletter, it depends on who does the work, because Mailgun's price is lower and the effort is higher. Mailchimp starts at $13 a month for 500 contacts.

### Should newsletters and receipts come from the same email address?

It's better to send them from separate subdomains. Customers still see your name on both, and a problem with one is less likely to affect the other.

### Is SendGrid an alternative to Mailgun and Mailchimp?

Yes, in a way. SendGrid sells an email API and a newsletter tool under one name, with a separate price for each. We compare it with both in [SendGrid vs Mailgun](/blog/sendgrid-vs-mailgun) and [Mailchimp vs SendGrid](/blog/mailchimp-vs-sendgrid).

## Get started with Claritia

Go back to the three questions and write down your answers. If you stopped at the first or the second, you only need one kind of tool, and you can choose Mailchimp or Mailgun and set it up today. If you answered yes to both and different people do the two jobs, use the pair and follow the five steps above.

If one person does both, compare the pair with a single tool at your own numbers. You'll need two of them: how many emails your app sends in a month, and how many people are on your list.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, and set up one booking email and one newsletter to see how they look together.
