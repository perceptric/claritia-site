---
title: Typeform Salesforce Integration: Setup and Plan Limits (2027)
description: Typeform lists Salesforce under its $266 a month plan. See when you need it, how to get leads across for $48 or less, which fields to match and what breaks.
category: Integrations
kind: integration
date: 2027-04-30
---

You pay $28 a month for Typeform. The form works, people like it, and now somebody in sales would like the answers in Salesforce. You look it up, and the plan with Salesforce in it costs $266.

It's the same form. It asks the same six questions.

You may not need that plan. If all you want is each new lead in Salesforce, there are much cheaper ways to get it there. This guide starts with what Typeform charges for and which plan you'd be on, because its own pages don't agree. Then it compares four ways to get an answer from Typeform into Salesforce, from free to expensive, with the steps for each. After that comes matching the fields, which you'll have to do whichever way you go.

The Typeform Salesforce integration is Typeform's own app that turns new form answers into Salesforce records, such as leads. Typeform's pricing page lists it under Growth Flow, at $266 a month billed yearly or $379 billed monthly. On a cheaper plan, you can send new leads across with Zapier for about $20 a month, or import a CSV file for nothing.

- Under about 100 leads a month, try Zapier first.
- Ask Typeform in writing which plan you need before you pay for a year.
- Installing Typeform's own app takes Salesforce admin rights.

## Which Typeform Plan Includes Salesforce?

You'd think this would be one sentence. We found three answers, all of them from Typeform:

| Where | What it says |
|---|---|
| [The pricing page](https://www.typeform.com/pricing) | Salesforce is part of Growth Flow |
| [Help page for "Create with Salesforce"](https://help.typeform.com/hc/en-us/articles/41820389393812-Create-with-Salesforce-FAQ) | Needs a Growth Custom plan. Works with US and EU data centers |
| [Help page for "Salesforce Classic"](https://help.typeform.com/hc/en-us/articles/360042732171-Salesforce-Classic-Installation-and-setup) | Needs a Business account. Not available if your data is stored in the EU |

Some of this makes sense once you know there are two apps. Salesforce Classic is the older one and Create with Salesforce is the newer one. That still leaves the newer app needing "Growth Custom" on one page and "Growth Flow" on another.

A word on how we know this. On December 22, 2026, we opened the pricing page ourselves. The two help pages we know from what search results showed of them that day, so look at them again before you pay for anything.

If you're signing up now, assume Growth Flow. But Business costs $91 a month and Growth Flow costs $266, both billed yearly. That's $175 a month hanging on which page is right, so spend five minutes on an email:

:::copy Ask Typeform before you upgrade
**Subject:** Which plan do I need for Salesforce?

Hi,

I'd like each new response from one form to create a lead in Salesforce. Could you help me with four things?

1. Which app would I install today, Create with Salesforce or Salesforce Classic?
2. What's the cheapest plan that includes it for me?
3. Our data is stored in the [US / EU]. Does that change the answer?
4. If the email is already in Salesforce, does the app update that person or add a second one?

Thank you,
[your name]
:::

The fourth question isn't about money. We couldn't find the answer, and it decides how much tidying up somebody will be doing by summer.

## Four Ways to Get Typeform Leads Into Salesforce

Take a company that sells an online phone system to offices. About 80 businesses a month ask for a quote through its Typeform, and two salespeople follow up from Salesforce.

| Route | Total a month, billed yearly | How fast | What you do |
|---|---|---|---|
| CSV file | $28 | Whenever somebody remembers | Download, import |
| Zapier | About $48 | Soon after each answer | Build one automation |
| Typeform's app | $266 | Soon after each answer | Install it and match the fields |
| Claritia Scale | $399 | As answers come in | Build the form in Claritia |

The first two include Typeform Basic at $28. The prices are from December 22, 2026. Claritia's is from December 29. It's also the most expensive, so it gets a short section of its own further down.

### 1. Download a CSV file

Typeform lets you download your responses. Once a week, somebody does that and imports the file into Salesforce as leads. It costs nothing and there's nothing to break.

It's slow, though. A business that asks on Monday turns up in Salesforce on Friday, and by Friday another phone company has given them a demo. This is fine for surveys and event lists. For quotes, it isn't.

### 2. Use Zapier

Zapier waits for a new answer in Typeform and creates a lead in Salesforce. It's the route we'd try first for 80 leads a month.

1. In Zapier, make a new automation that starts with a new Typeform response.
2. Sign in to Typeform and choose the form.
3. Add one action: create a lead in Salesforce. Sign in with a user that's allowed to do that.
4. Match the fields. We'll go through that below.
5. Send a test answer and look for it in Salesforce. Then switch it on.

Zapier counts tasks, and a task is about one action, so 80 leads use 80 tasks. Its free plan has 100 a month, and [Professional](https://zapier.com/pricing) has 750 from $19.99, billed yearly. The catch is that some apps count as premium and need Professional. We couldn't see from the pricing page whether Salesforce is one of them. Try it on the free plan. You'll know in two minutes, and you may never have to pay.

Do keep an eye on Typeform's own limit. Basic takes 100 answers a month, so with 80 leads there's room for 20 more. If you get busier, Plus is $56 for 1,000 answers, and it takes Typeform's logo off as well. With Zapier, that comes to about $76.

### 3. Use Typeform's own app

For a quote form like this one, it does the same basic job as Zapier, for $218 more a month. Over a year that's $2,616.

So buy Growth Flow for the other things in it. You get 10,000 answers a month, five users, extra company details added to 1,500 answers, and Typeform's own email and text follow-ups. If you're paying for a separate follow-up tool now and could cancel it, take that off the $266 and look again.

The order goes like this. Keep Typeform's [installation page](https://help.typeform.com/hc/en-us/articles/40035984025108-Create-with-Salesforce-Installation-and-setup) open next to you, because the Salesforce half has a lot of small settings in it.

1. **Find a Salesforce admin.** Typeform asks for administrator rights in Salesforce, and the admin does the first three steps.
2. **Have them make a user just for this.** Typeform recommends a separate integration user with access to the records it needs and nothing more. It also means the connection won't leave when a colleague does.
3. **Install Typeform's package in Salesforce** and give that user its permissions. At the end, the admin sends you three things: the Salesforce address, a Consumer Key and a Consumer Secret.
4. **In Typeform, open the form and choose the Salesforce icon** next to **Sync to CRM**. Click **Start integration**, enter those three things and click **Connect account**.
5. **Choose the kind of record.** For people you haven't spoken to, that's normally Lead.
6. **Match each question to a field** under **Dynamic Field Mappings**. If every lead from this form should get the same value, such as "Website" for the source, that goes under **Static Field Mappings**.
7. **Publish, and send a real answer.** Use an email address you'll recognize and compare every field in Salesforce.

Typeform says file uploads can't be sent to a Salesforce field yet. So if your form asks for a copy of the current phone bill, sales will have to look at that in Typeform.

Tests on a published form count toward your monthly answers. Looking at the preview doesn't. So fix the wording in the preview, and save the real sends for checking the connection.

[![Typeform home page](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

## Match Typeform Questions to Salesforce Fields

Every automatic route will ask you which answer goes where. Work it out before you start, because it'll probably make you change the form.

The trick is that a field has a *type* as well as a name. Salesforce has fields for text, for numbers, for dates and for fixed lists. A number field won't take "40ish, plus the contractors".

| Question | Type in Typeform | Salesforce field | Type in Salesforce |
|---|---|---|---|
| First name | Short text | First Name | Text |
| Last name | Short text | Last Name | Text |
| Work email | Email | Email | Email |
| Company | Short text | Company | Text |
| How many people need a line? | Number | Seats (custom) | Number |
| When do you want to go live? | Date | Go-live date (custom) | Date |
| What do you need? | Multiple choice | Products (custom) | A list with the same options |
| Anything we should know? | Long text | Description | Long text |
| utm_source | Hidden field | Lead source detail (custom) | Text |

Some of those deserve a second look.

**The name is two questions.** Plenty of forms ask "What's your name?" and leave it there. Salesforce wants first and last in separate places, and somebody will end up splitting them by hand, 80 times a month.

**The seats are a number question.** In a plain text box, people write "it depends if we count the interns". With a number, sales can sort by size and call the 200-seat company before the 6-seat one.

**The date has to be a date.** "Sometime in March, when the old contract runs out" is a real answer, so give it somewhere to go. That's what the last open question is for.

**The hidden field is for you.** Typeform can read a tag from the link, like `utm_source=linkedin`, without showing it to anyone. You won't miss it today. In November, when you want to know which ad brought in the good customers, you'll be glad it's there.

Where it says "custom", your admin has to make that field in Salesforce first. You can't pick something that doesn't exist yet.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see each form answer get a proper reply by email.

## What Can Break Later

A connection that works today can still stop in three months, usually because somebody changed something on one side.

**You move to a smaller plan.** If the new plan doesn't include Salesforce, Typeform shows the app as suspended and answers stop arriving. The form still looks perfect to visitors. Set up Zapier *before* you downgrade, and test it.

**You run out of answers.** Typeform emails you at 90% and at 100%. At 100%, your forms go private until next month or until you upgrade. On Basic that's 100 answers, so a company that normally gets 80 could have a good month and find its quote form closed on the 24th.

**Somebody adds a question.** It'll be in Typeform and nowhere else until it's matched. Whoever adds the question should also match it and send a test. Write that down somewhere people will see it.

**Somebody changes Salesforce.** An admin makes a new field required, for good reasons, and leads without it may no longer be saved. They can't know that a form depends on it. So tell them.

**The same company asks again.** They got a quote in spring and they're back in the fall. Send your own form twice with the same email and see whether you get one lead or two. If it's two, ask your admin about Salesforce's duplicate rules, and decide who merges the leftovers.

## Where Claritia Fits

[Claritia](/) is an AI marketing platform for email, social posts, forms and campaigns. If all you want is form answers in Salesforce, it's the wrong thing to buy. Go with Zapier.

It's worth a look when you're also paying for an email tool and something to schedule social posts. Then it could take over all of it. For that, the form has to be in Claritia. Paste your Typeform's link and the questions come over; logic, scores and payments have to be set up again. Each answer starts an email to the person, and on the Scale plan it carries on to Salesforce as a lead or contact, matched by email. Changes in Salesforce come back every five minutes, so if a rep corrects a phone number, your email list has it.

Scale is $499 a month, or $399 billed yearly, with 200,000 emails and 50 social accounts. Add up what you pay for those tools today. If it's less than $399, keep what you have. If you keep your Typeform, [the connection](/integrations/typeform) saves each person as a contact and stops there. The trial doesn't include [Salesforce](/integrations/salesforce), so use it to judge the form and the emails.

## Conclusion

Count last month's answers before you change any plan. Under a hundred, and nothing else in Growth Flow you want? Spend an evening with Zapier's free plan.

If you do want Typeform's app, send the email first. It takes five minutes, and it's $175 a month you may not have to spend.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, no card, if your form, your emails and your posts are three separate bills.

## FAQ

### Does Typeform integrate with Salesforce?

Yes, with its own app, listed under Growth Flow at $266 a month billed yearly. On smaller plans you can go through Zapier.

### Is Salesforce included in Typeform Business?

Maybe the older app is. Typeform's help center says Salesforce Classic needs Business and isn't available for data stored in the EU, while the pricing page points to Growth Flow. Get it in writing. Our guide to [Typeform's pricing](/blog/typeform-pricing) covers the rest of the plan.

### What's the difference between Create with Salesforce and Salesforce Classic?

One's newer. Create with Salesforce works with US and EU data centers. Classic came first and doesn't work with EU data storage.

### Do I need to be a Salesforce admin?

For installing the app, yes, or you need to borrow one. After that, a user with limited access can keep it running.

### What happens to my leads if I cancel Typeform?

The ones in Salesforce stay in Salesforce. Typeform says it keeps your forms and old answers too, but the free plan only takes 10 new ones a month.

### Is Jotform cheaper for this?

It might be. Its paid plans start at $34 a month billed yearly, and its Salesforce guide doesn't ask for a particular plan. We've written up [how to connect Jotform to Salesforce](/blog/jotform-salesforce-integration).
