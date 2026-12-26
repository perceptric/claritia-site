---
title: Typeform Salesforce Integration: Setup and Plan Limits (2027)
description: Typeform lists Salesforce under Growth Flow, from $266 a month billed yearly. See what each plan allows, cheaper routes, field mapping and what can break.
category: Integrations
kind: integration
date: 2027-04-30
---

Typeform can send answers straight to Salesforce, but you'll need one of its higher plans. Its pricing page lists the Salesforce integration under Growth Flow, which costs $266 a month billed yearly or $379 billed monthly.

That's a big step up from the $28 or $56 many teams pay today. So before we get to the setup, let's make sure you need that plan, because there are cheaper ways to get the same lead into Salesforce.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see a lead form, its follow-up emails and your contact list working together.

## Key takeaways

- On December 22, 2026, Typeform's pricing page showed Salesforce as a Growth Flow feature.
- Typeform's help center describes two versions of the app, and each one names a different plan. Ask Typeform which applies to you before you pay.
- You'll need Salesforce admin rights to install it.
- If you only move a few leads a week, a Zapier connection or a weekly CSV file costs much less.
- When a plan drops below the one with Salesforce, the app shows as suspended and leads stop flowing.

## Which Typeform plan includes Salesforce?

Here's where people get confused, and it's fair enough. We found three statements that don't quite match.

| Where it says so | What it says |
|---|---|
| [Pricing page](https://www.typeform.com/pricing) | The Salesforce integration is a feature of Growth Flow |
| [Help center, "Create with Salesforce"](https://help.typeform.com/hc/en-us/articles/41820389393812-Create-with-Salesforce-FAQ) | The newer app needs a Growth Custom plan, and works with US and EU data centers |
| [Help center, "Salesforce Classic"](https://help.typeform.com/hc/en-us/articles/360042732171-Salesforce-Classic-Installation-and-setup) | The older app needs a Business account, and isn't available if your data is stored in the EU |

We read the pricing page ourselves. The help center refused our visit, so those two rows come from search results on the same day. Our own [Typeform pricing guide](/blog/typeform-pricing) from November 2026 has Salesforce under Business, which fits the older app. For a new account, we'd plan around Growth Flow and treat anything cheaper as a nice surprise.

### How to ask Typeform which plan includes Salesforce

A two-minute message can save you a year on the wrong plan. Copy this one to Typeform's support or sales team:

> **Subject:** Which plan do I need for Salesforce?
>
> Hi,
>
> I'd like new responses from one typeform to create leads in Salesforce. Could you tell me:
>
> 1. Which app would I install today, Create with Salesforce or Salesforce Classic?
> 2. What's the lowest plan that includes it for a new customer?
> 3. My data is stored in the {US / EU}. Does that change anything?
> 4. If the email already exists in Salesforce, does the app update that lead or add a second one?
>
> Thanks,
> {your name}

The fourth question has nothing to do with price. We couldn't confirm how the app handles duplicates, and it's much nicer to know before 300 leads arrive.

## How much does the Typeform Salesforce integration cost?

Say you run a translation agency. About 80 companies a month ask for a quote through your typeform, and two people follow up in Salesforce. You have four ways to connect them.

| Route | Price a month, billed yearly | What you do | Fits when |
|---|---|---|---|
| CSV file | $28 (Typeform Basic) | Download responses weekly, import them into Salesforce | Speed doesn't matter |
| Zapier | About $48 (Basic and Zapier Professional) | Build one automation | You need new leads only |
| Typeform's app | $266 (Growth Flow) | Install and map | You want Typeform's other growth tools too |
| Claritia Scale | $319 | Build the form in Claritia | You also want email and social in one plan |

:::chart
title: Monthly cost of getting form leads into Salesforce, billed yearly
unit: $
pick: Claritia Scale
Typeform Basic and a CSV file: 28
Typeform Basic and Zapier: 48
Typeform Growth Flow: 266
Claritia Scale: 319
note: Prices read on December 22, 2026. Zapier Professional starts at $19.99 for 750 tasks a month.
:::

Basic allows 100 responses a month, so 80 requests just fit. If you'd like Typeform's name off the form, Plus adds $28 to the first two rows.

For this agency, we'd start with Zapier. Each new lead uses about one task, a task being one action in another app, so 80 leads sit well inside the 750 that [Zapier Professional](https://zapier.com/pricing) includes. Typeform says its Zapier connection reaches more than 500 apps.

Zapier also has a free plan with 100 tasks, though premium apps need a paid one and we couldn't see whether Salesforce counts as premium. Try it there first and you may pay nothing extra.

Growth Flow makes more sense when you'd use the rest of it. The plan includes 10,000 responses a month, five users, extra company details added to 1,500 responses a month, and Typeform's own email and text follow-ups. If those would replace another tool you pay for, the sum looks quite different.

## How to map Typeform questions to Salesforce fields

Mapping means telling each answer which Salesforce field it belongs in. The kind of field matters as much as its name, since a sentence can't go into a date box.

For the translation agency, the plan could look like this:

| Typeform question | Kind of answer | Salesforce field | Kind of field |
|---|---|---|---|
| Your name | Short text | First Name and Last Name | Text |
| Work email | Email | Email | Email |
| Company | Short text | Company | Text |
| Which languages? | Multiple choice | Languages (custom) | Picklist, with the same options |
| How many words? | Number | Word count (custom) | Number |
| When do you need it? | Date | Deadline (custom) | Date |
| Anything else? | Long text | Description | Long text |
| Hidden: utm_source | Hidden field | Lead source detail (custom) | Text |

Three of these need a decision from you:

- **The name.** Ask for first and last names in separate questions. It's one more tap, and it saves your team from fixing records by hand.
- **The word count.** If you let people type "around 5k," Salesforce may refuse it. A number question keeps the answer clean.
- **The hidden field.** Typeform can pass along a tag from your link, such as `utm_source=linkedin`. Months from now, that tag tells you which campaign brought in your best clients.

Create the custom fields in Salesforce first. That way they'll be there to choose when you map.

## How to connect Typeform to Salesforce

Typeform's help pages weren't open to us, so we'll describe the order of work and leave the exact clicks to them. Menu names may differ from what you read elsewhere, and the [installation page](https://help.typeform.com/hc/en-us/articles/40035984025108-Create-with-Salesforce-Installation-and-setup) will have the current ones.

1. **Ask an admin to help.** Installing the app takes Salesforce admin rights. If that isn't you, book 30 minutes with the person who has them.
2. **Create an integration user.** Typeform suggests a dedicated Salesforce user with only the access it needs. This protects your data, and the connection won't depend on one person's login.
3. **Install the app and sign in** from your Typeform account with that user.
4. **Choose the form and the record type,** usually Lead for people you haven't spoken to yet.
5. **Map each question** using your table.
6. **Publish and send a real test.** Use an email address you can recognize later, then find the lead in Salesforce and compare every field.

Typeform counts test answers sent through a published form toward your monthly limit. Looking at the preview doesn't count, so do your proofreading there and save the real submissions for the connection itself.

[![Typeform home page](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

## What are common problems with the Typeform Salesforce integration?

**You change plans.** If you move below the plan that includes Salesforce, Typeform shows the app as suspended. Put a note in your calendar before any downgrade, and set up another route first.

**You reach the response limit.** Typeform emails you at 90% and again at 100%. At 100% it switches your forms to private, so no one can answer and nothing reaches Salesforce until the month ends or you upgrade. On Growth Flow that's 10,000 responses, which few small teams will hit. On Basic it's 100, so a busy month could close your form.

**Someone edits the form.** A new question isn't mapped until you map it. It helps to agree on one rule: whoever adds a question also checks the mapping and sends a test.

**Someone edits Salesforce.** A new required field on leads can stop records from saving. Ask your admin to tell you before adding one.

**The same person writes twice.** Submit your own form two times with the same email and see what you get. If a second lead appears, ask your admin about Salesforce's duplicate rules, and decide who'll merge the extras.

## Is Claritia an alternative to the Typeform Salesforce integration?

Look at the price table again and you'll see we're the most expensive row. Salesforce sync in [Claritia](/) is on Scale, at $399 a month or $319 billed yearly, so it's a poor choice if a form connection is all you want.

It starts to add up when you're also paying for an email tool and a social scheduler. Scale includes 200,000 emails a month, 50 social accounts, unlimited form answers and unlimited teammates.

The sync goes both ways. A new answer becomes a lead or contact in Salesforce, linked by email if that person is already there. When your rep updates the phone number, Claritia has it within about five minutes, so the next email goes to the right details.

![Three connections in Claritia marked as in sync, with one contact shown on both sides](/assets/blog/ui/ui-email-crm-sync.webp)

*The same person in a CRM and in Claritia, using sample data.*

You could also keep your typeform. From Growth, its answers can come into Claritia the moment they're sent, and on Scale they carry on to Salesforce. See the pages for [Typeform](/integrations/typeform) and [Salesforce](/integrations/salesforce) for how each side connects.

## FAQs about the Typeform Salesforce integration

### Does Typeform integrate with Salesforce?

Yes, with its own app. The pricing page lists it under Growth Flow, at $266 a month billed yearly. Cheaper plans can reach Salesforce through Zapier.

### Is Salesforce included in Typeform Business?

Possibly, for the older app. Typeform's help center says Salesforce Classic needs a Business account and isn't available with EU data storage. Since the pricing page now points to Growth Flow, ask Typeform before you buy Business for this.

### What is the difference between Create with Salesforce and Salesforce Classic?

They're two versions of the connection. Create with Salesforce is newer and covers both US and EU data centers. Classic is older and covers US accounts only.

### Do you need to be a Salesforce admin to connect Typeform?

Someone does, at least for the installation. After that, a user with limited access can keep the connection running.

### What happens to your Salesforce leads if you cancel Typeform?

The leads already in Salesforce stay there, since they're records in your own account. Typeform says it keeps your forms and collected responses too, though the free plan only takes 10 new responses a month.

### Is Jotform cheaper than Typeform for Salesforce?

It may be. Jotform's paid plans start at $34 a month billed yearly, and its guide describes a built-in Salesforce connection without naming a plan. Our [Jotform and Salesforce guide](/blog/jotform-salesforce-integration) covers the setup.

## How do you get started with Claritia?

Count last month's leads from your typeform. If it's under a hundred and you don't need anything else from Growth Flow, try the Zapier route for a month. If it's more, send the email above first, so you upgrade once and to the right plan.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if your form, emails and posts are spread across three bills.

Getting two systems to agree takes some patience the first time. After that, it's one less thing for you to type.
