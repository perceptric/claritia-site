---
title: Mailgun vs Mailchimp: Pricing, Features and Limits (2027)
description: Mailgun sends the emails your app triggers. Mailchimp sends the ones you write. See when you need both, what the pair costs, and when one tool is enough.
category: Email API
kind: versus
logos: /assets/logos/mailgun.png, /assets/logos/mailchimp.svg
date: 2027-04-02
---

You need both only if two things are true: your own app or website sends email through code, and a person on your team also writes newsletters. If just one of those sounds like you, one tool is enough. Pick Mailgun for the first and Mailchimp for the second.

And if both are true, you still have a choice. A few tools do the two jobs on one plan, and for small lists they often cost less than the pair. We'll price it both ways.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see your booking emails and your newsletter in one place.

## Key takeaways

- [Mailgun](https://www.mailgun.com/pricing/) is plumbing for developers. [Mailchimp](https://mailchimp.com/pricing/marketing/) is a writing desk for marketers. They hardly compete.
- Together they cost about $75 a month for 10,000 app emails and 2,500 contacts.
- Mailchimp can send app email through a paid add-on, on its Standard and Premium plans only.
- Mailgun can send to a list, but you'd have no campaign tools or automations around it.
- The hidden work with two tools is keeping the look and the opt-outs in step.

All prices are for monthly billing, without sales, and were read on December 22, 2026.

## Do you need Mailgun, Mailchimp or both?

Take these in order and stop at the first "no."

1. **Does code that you control send any email?** A booking app you built counts. An online store builder that sends its own receipts doesn't. If the answer is no, you only need Mailchimp or something like it.
2. **Does someone write to a list at least a few times a year?** If not, you only need Mailgun or another email API.
3. **Do different people look after those two jobs?** If a developer owns one and a marketer owns the other, two tools can live happily apart. If it's the same one or two people, a single tool will save them a lot of switching.

## How do Mailgun and Mailchimp compare?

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

[![Mailgun's homepage for developers](/assets/blog/tools/mailgun.webp)](https://www.mailgun.com/)

## Can you use Mailchimp for transactional emails?

For the newsletter side, nothing changes. For app emails, you'd add Transactional Email to a Standard or Premium plan. Mailchimp describes it as a tool for developers that takes HTML and API knowledge, so you'd still need someone technical.

We didn't find its price in the pages we read. Ask for a quote at your real volume before deciding, and keep in mind that the plan underneath starts at $20 a month.

There's one shortcut to avoid. It's easy to think you could store every customer as a contact and let a regular automation send their receipts. Your contact count would climb with each sale, and your bill would follow. An automation also isn't usually built to list what someone bought in an order from your own code.

[![The Mailchimp homepage](/assets/blog/tools/mailchimp.webp)](https://mailchimp.com/)

## Can you send newsletters with Mailgun?

You can send a newsletter this way, and some developers like it. Four emails a month to 5,000 people is 20,000 sends, which fits inside the $35 plan with 30,000 left over. Mailchimp Standard would be $100 for that list.

The savings come with chores. You'd write the email in a template builder or in code. You'd handle sign-up forms yourself. Welcome emails and follow-ups would be small programming jobs. If a developer writes your monthly update and enjoys it, that's a fine trade. If a marketer has to ask for each send, it soon stops being cheap.

## How much do Mailgun and Mailchimp cost together?

Picture a bike rental shop with its own booking app. In year one it has 2,500 people on its list and sends 10,000 booking emails a month. By year three it has 5,000 people and 50,000 booking emails. The newsletter goes out weekly.

:::chart
title: Monthly cost for booking emails and a weekly newsletter
unit: $
series: Mailgun and Mailchimp | Loops | Claritia
Year one: 75 | 49 | 59
Year three: 135 | 49 | 99
note: Read on December 22, 2026. The pair is Mailgun Basic ($15) or Foundation ($35) plus Mailchimp Standard ($60 or $100). Claritia is Growth plus extra emails, for 20,000 and 70,000 a month.
:::

Mailchimp is the bigger half of the pair both times. Dropping to its Essentials plan brings the totals down to $60 and $110, if four-step automations are enough.

[Loops](https://loops.so/pricing) comes out lowest because it charges by contact and doesn't count emails. It's made for software companies, so a rental shop may find it a slightly odd fit. We cover its limits in our [Loops pricing guide](/blog/loops-pricing).

## How to use Mailgun and Mailchimp together

Lots of businesses do, and it works well with a bit of care up front.

- **Give each its own subdomain.** Bookings could come from mail.yourshop.com and news from news.yourshop.com. If a newsletter gets spam reports, your booking emails have some distance from it. Mailgun Basic covers one domain, so that's all you'd need.
- **Choose one home for opt-outs.** Mailchimp is the natural place. If your app ever sends something promotional, have it check there first.
- **Write a one-page style note.** List your colors, logo, sender name and sign-off. Then a customer who books today and gets your news tomorrow can tell they're from the same shop.
- **Save your booking emails somewhere else too.** On Mailgun's $15 plan, logs disappear after one day. Ask your developer to keep a record of what was sent and when.
- **Put a date in the calendar.** Once a quarter, read one email from each tool side by side. They drift apart faster than you'd think.

## Is Claritia an alternative to Mailgun and Mailchimp?

If the same person fixes the booking email and writes the news, that person is doing double work in two tools. [Claritia](/) gives them one. The booking confirmation, the welcome email and the spring offer share a design library, and the app sends its part through an API.

![Three emails and a two-day wait, set up as a welcome series in Claritia](/assets/blog/ui/ui-email-workflow.webp)

*A welcome series that starts with a new Shopify customer. The coffee brand is sample data.*

It also covers what sits around the emails: the sign-up form on your site, the posts that point to it and the plan that ties them together. No campaign or newsletter leaves until an owner approves it.

Plans start at $49 a month with no limit on contacts, so a growing list doesn't raise the price until you write to it. There's a [side-by-side with Mailchimp](/compare/mailchimp) if you'd like the details.

We'd steer you elsewhere in two cases. If your app has to receive and sort incoming email, Mailgun does that well and it isn't something we list. If you need a very long list of store and app connections, Mailchimp's is longer than ours.

## FAQs about Mailgun vs Mailchimp

### Is Mailgun the same kind of tool as Mailchimp?

No. Mailgun is a service that developers connect to an app so it can send email. Mailchimp is a marketing tool with a visual editor, lists and reports.

### Can Mailgun replace Mailchimp?

Only if a developer is happy to run your newsletter. It can send to lists at a low price, and you'd build the sign-up forms and automations yourself.

### Can Mailchimp send password resets?

Yes, with the Transactional Email add-on and a developer to set it up. It isn't part of the Free or Essentials plans.

### Which is cheaper, Mailgun or Mailchimp?

For app email, Mailgun. For a newsletter, it depends on who does the work, since Mailgun's price is lower and the effort is higher. At 500 contacts, Mailchimp starts at $13 a month.

### Should newsletters and receipts come from the same email address?

It's better to keep them on separate subdomains. Customers will still see your name, and a problem with one is less likely to spread to the other.

### Is SendGrid an alternative to Mailgun and Mailchimp?

In a way. It sells an API and a newsletter tool under one name, with a price for each. We compare it with both of these in [SendGrid vs Mailgun](/blog/sendgrid-vs-mailgun) and [Mailchimp vs SendGrid](/blog/mailchimp-vs-sendgrid).

## How do you get started with Claritia?

Go back to the three questions and write your answers down. If you stopped at the first or second, you're done, and you've saved yourself a subscription.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if you answered yes to all three and one person wears both hats.

Running a small business already comes with enough logins. Whichever way you go, we hope this saves you at least one.
