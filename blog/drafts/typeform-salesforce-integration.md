---
title: Typeform Salesforce Integration: Setup and Plan Limits (2027)
description: Typeform lists Salesforce under Growth Flow, from $266 a month billed yearly. See what each plan allows, cheaper routes, field mapping and what can break.
category: Integrations
kind: integration
date: 2027-04-30
---

The Typeform Salesforce integration sends the answers from a typeform straight into Salesforce, where they become records such as leads. It's Typeform's own app, and it isn't part of the cheaper plans. The pricing page lists it under Growth Flow, which costs $266 a month billed yearly, or $379 billed monthly.

For many teams, that is a large increase. Typeform's Basic plan costs $28 a month and Plus costs $56, both billed yearly. A small team that moves up only to connect Salesforce pays several times more for the same form with the same questions. There are cheaper ways to get a lead from Typeform into Salesforce, and for a modest number of leads they do the job.

So this guide begins with the plans, and with the question of whether you need Typeform's app at all. It compares four routes by price, using one example company. After that, it explains how to match your questions to Salesforce fields, how to set up the connection, and what can interrupt it later.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see a lead form, its follow-up emails and your contact list working together.

## Key takeaways

- On December 22, 2026, Typeform's pricing page showed Salesforce as a Growth Flow feature.
- Typeform's help center describes two versions of the app, and each one names a different plan. Ask Typeform which applies to you before you pay.
- You'll need Salesforce admin rights to install it.
- If you only move a few leads a week, a Zapier connection or a weekly CSV file costs much less.
- When an account drops below the plan with Salesforce, the app shows as suspended and leads stop arriving.

## Typeform plans that include Salesforce

It should be simple to find out which plan you need, but Typeform's own pages give three different answers:

| Where it says so | What it says |
|---|---|
| [Pricing page](https://www.typeform.com/pricing) | The Salesforce integration is a feature of Growth Flow |
| [Help center, "Create with Salesforce"](https://help.typeform.com/hc/en-us/articles/41820389393812-Create-with-Salesforce-FAQ) | The newer app needs a Growth Custom plan, and works with US and EU data centers |
| [Help center, "Salesforce Classic"](https://help.typeform.com/hc/en-us/articles/360042732171-Salesforce-Classic-Installation-and-setup) | The older app needs a Business account, and isn't available if your data is stored in the EU |

Part of the difference comes from there being two apps. **Create with Salesforce** is the newer one, and **Salesforce Classic** is the older one. Each has its own help page and its own plan. That doesn't explain everything, though, because the newer app's page names Growth Custom while the pricing page names Growth Flow.

You should also know how we read these pages. We opened the pricing page ourselves. The help center didn't let us in, so the second and third rows come from search results on the same day. If you're opening a new account, plan around Growth Flow, because that is what Typeform tells new customers on the page where it sells the plans. Our [Typeform pricing guide](/blog/typeform-pricing) covers what else each plan includes.

### How to ask Typeform which plan includes Salesforce

Since the pages disagree, it's worth getting an answer in writing before you pay for a year. The difference between Business and Growth Flow is $175 a month on yearly billing, so a short message could save you a lot. You can send this one to Typeform's support or sales team:

:::copy Question about the Salesforce plan
**Subject:** Which plan do I need for Salesforce?

Hi,

I'd like new responses from one typeform to create leads in Salesforce. Could you tell me:

1. Which app would I install today, Create with Salesforce or Salesforce Classic?
2. What's the lowest plan that includes it for a new customer?
3. My data is stored in the [US / EU]. Does that change anything?
4. If the email already exists in Salesforce, does the app update that lead or add a second one?

Thanks,
[Your name]
:::

The third question matters because the older app isn't available for accounts with EU data storage. If yours is one of them, the Business plan may not help you, whatever the first two answers are.

The fourth question isn't about the price. We couldn't confirm how the app treats a person who is already in Salesforce, and it affects how much cleaning up your team will have to do. It's easier to plan for that now than after the first few hundred leads have arrived.

## How much does the Typeform Salesforce integration cost?

The integration has no price of its own. What you pay is the price of the plan that includes it, so the useful comparison is between that plan and the other ways of getting the same lead into Salesforce.

Take a translation agency as an example, with illustrative numbers. About 80 companies a month ask for a quote through its typeform, and two people follow up in Salesforce. It has four ways to connect the two:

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
:::

We read these prices on December 22, 2026. Zapier Professional starts at $19.99 a month for 750 tasks. The Claritia row is our own product, and it's the most expensive of the four. We explain further down when it makes sense.

**The CSV file** costs nothing beyond the form. Someone downloads the week's responses and imports them into Salesforce. The weakness is the delay. A company that asks for a quote on Monday may not appear in Salesforce until Friday, and by then it may have a quote from another agency.

**Zapier** removes the delay. It waits for a new response and creates the lead in Salesforce. It charges by tasks, and a task is roughly one action in another app, so 80 leads use about 80 of the 750 tasks that [Zapier Professional](https://zapier.com/pricing) includes. Zapier also has a free plan with 100 tasks a month. Some apps count as premium and need a paid plan, and we couldn't see whether Salesforce is one of them. Try it on the free plan first, because you may not have to pay for Zapier at all.

**Typeform's app** does the same basic job for this agency, at $218 more a month than the Zapier route. Over a year, that is $2,616.

For 80 leads a month, we'd therefore start with Zapier. There is one limit to watch. Typeform Basic allows 100 responses a month, so the agency has room for only 20 more requests in a busy month. If it expects to grow, the Plus plan allows 1,000 responses and also removes Typeform's branding from the form. It adds $28 a month, which brings the Zapier route to about $76.

Growth Flow becomes a reasonable choice when you'd use the rest of what it includes. The plan has 10,000 responses a month, five users, extra company details added to 1,500 responses a month, and Typeform's own email and text follow-ups. If the agency already paid for a separate tool to send those follow-ups, it could cancel that tool and count the saving against the $266.

## How to map Typeform questions to Salesforce fields

Whichever automatic route you choose, you'll have to say which Salesforce field each answer belongs in. This is called mapping. It's best done on paper first, because it often shows that a question should be asked in a different way.

The name of the field is only half of the match. The kind of field matters as well. Salesforce has fields for text, numbers, dates and fixed lists, and a date field can't hold a sentence such as "sometime in March." For the translation agency, the plan could look like this:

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

Three of these rows need a decision before you build anything:

- **The name.** The form asks for one name, and Salesforce keeps the first and last names in two fields. Someone would have to split every name by hand. If you ask two questions instead, each answer has its own field. It adds one step for the visitor and removes a task that your team would repeat for every lead.
- **The word count.** If people can type "around 5k," Salesforce may refuse the answer, because it isn't a number. A number question in Typeform prevents that. The agency can then sort its leads by size and start with the largest projects.
- **The hidden field.** Typeform can record a tag from the link that brought the visitor to the form, such as `utm_source=linkedin`. The visitor doesn't see it. The agency will need it months later, when it wants to know which campaigns brought in its best clients.

Several of these fields are marked as custom, which means that Salesforce doesn't have them until your admin creates them. Do that first. They need to exist before you can choose them in the mapping.

## How to connect Typeform to Salesforce

This section is about Typeform's own app. We couldn't open the help pages with the exact clicks, so we describe the order of the work, and Typeform's [installation page](https://help.typeform.com/hc/en-us/articles/40035984025108-Create-with-Salesforce-Installation-and-setup) has the current names of the menus and buttons.

1. **Ask a Salesforce admin to help.** Installing the app takes admin rights. If you don't have them, arrange a time with the person who does.
2. **Create an integration user.** Typeform suggests a dedicated Salesforce user that has only the access it needs.
3. **Install the app and sign in** from your Typeform account with that user.
4. **Choose the form and the record type.** For people you haven't spoken to yet, that is usually Lead.
5. **Map each question,** using the table you made.
6. **Publish the form and send a real test.** Use an email address that you'll recognize, then find the lead in Salesforce and compare every field.

The second step is easy to skip, because you could sign in with your own account and be finished sooner. A dedicated user is better for two reasons. It limits what the app can see and change in Salesforce, which protects your data. It also means that the connection doesn't depend on one person, so it keeps working when that person changes jobs.

Be careful with the number of tests in the last step. Typeform counts answers sent through a published form toward your monthly limit, and your test answers are no exception. Looking at the preview doesn't count. Check the wording and the order of the questions in the preview, and save the real submissions for the connection itself.

[![Typeform home page](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

## Common problems with the Typeform Salesforce integration

A connection that works on the first day can still stop months later, usually because something changed on one of the two sides. These are the changes to look out for.

**You move to a smaller plan.** If your new plan doesn't include Salesforce, Typeform shows the app as suspended and new answers no longer arrive. The people filling in your form can't see this, so nobody will tell you about it. Set up another route, such as Zapier, before you downgrade.

**You reach the response limit.** Typeform sends an email at 90% of the limit and another at 100%. At 100%, it switches your forms to private, and nobody can answer until the next month begins or you upgrade. On Growth Flow the limit is 10,000 responses, which few small teams will reach. On Basic it's 100. If the translation agency received its 100th request in the third week of a busy month, its quote form would be closed for the rest of that month.

**Someone changes the form.** A new question isn't connected to anything until you map it. The answers will be in Typeform and missing from Salesforce. A simple rule prevents this: whoever adds a question also checks the mapping and sends a test.

**Someone changes Salesforce.** If an admin makes a new field required on leads, a lead that arrives without it may not be saved. The admin has no way of knowing that this affects a form, so ask them to tell you before they add one.

**The same person writes twice.** A company that asked for a quote in spring may ask for another in autumn. Send your own form two times with the same email and see whether a second lead appears. If it does, ask your admin about Salesforce's duplicate rules, and decide who will merge the extra records.

## Claritia as an alternative to the Typeform Salesforce integration

[Claritia](/) is our agentic marketing platform for email, social posts, forms and campaigns. As the price table shows, it's a poor choice if a form connection is all you want. To sync with Salesforce, you need our Scale plan, which costs $399 a month, or $319 a month if you pay for the year.

The calculation changes if you also pay for an email tool and a social media scheduler. Scale includes 200,000 emails a month, 50 social accounts, unlimited form answers and unlimited teammates, so it can take the place of all three tools. Add up those bills and compare the total with $319. If the total is lower, keep what you have.

The way it connects to Salesforce is different as well, because the sync goes in both directions. A new answer becomes a lead or a contact, linked by email if that person is already there. Later, when a salesperson updates the phone number in Salesforce, Claritia has the new number within about five minutes. The people who write your emails and the people who make the calls are then working from the same details.

![Three connections in Claritia marked as in sync, with one contact shown on both sides](/assets/blog/ui/ui-email-crm-sync.webp)

You don't have to give up your typeform to use it. From the Growth plan, Typeform answers can come into Claritia the moment they're sent, and on Scale they continue to Salesforce. The pages for [Typeform](/integrations/typeform) and [Salesforce](/integrations/salesforce) explain how each side connects. Neither connection is available during the free trial, so use the trial to judge the forms and emails.

## FAQs about the Typeform Salesforce integration

### Does Typeform integrate with Salesforce?

Yes, with its own app. The pricing page lists it under Growth Flow, at $266 a month billed yearly. On cheaper plans, you can reach Salesforce through Zapier.

### Is Salesforce included in Typeform Business?

Possibly, for the older app. Typeform's help center says that Salesforce Classic needs a Business account and isn't available with EU data storage. The pricing page now points to Growth Flow, so ask Typeform before you buy Business for this.

### What is the difference between Create with Salesforce and Salesforce Classic?

They're two versions of the same connection. Create with Salesforce is newer and works with both US and EU data centers. Classic is older and isn't available if your data is stored in the EU.

### Do you need to be a Salesforce admin to connect Typeform?

Someone with admin rights has to do the installation. After that, a user with limited access can keep the connection running.

### What happens to your Salesforce leads if you cancel Typeform?

The leads already in Salesforce stay there, since they're records in your own account. Typeform says it keeps your forms and collected responses too, though the free plan only takes 10 new responses a month.

### Is Jotform cheaper than Typeform for Salesforce?

It may be. Jotform's paid plans start at $34 a month billed yearly, and its guide describes a built-in Salesforce connection without naming a plan. Our [Jotform and Salesforce guide](/blog/jotform-salesforce-integration) covers the setup.

## Get started with Claritia

Count last month's leads from your typeform before you change any plan. If there were fewer than a hundred and you don't need anything else from Growth Flow, use the Zapier route for a month and see whether it's enough. If there were more, or if you want Typeform's own app, send the message above first. The answer tells you which plan to buy, and you'll only have to upgrade once.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if your form, emails and social posts are spread across three bills.
