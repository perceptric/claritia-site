---
title: Jotform HubSpot Integration: How to Connect Them (2027)
description: Connect Jotform to HubSpot step by step. Decide if a form should make a contact, deal, ticket or company, match the fields, and fix leads that don't arrive.
category: Integrations
kind: integration
date: 2027-05-06
---

According to HubSpot, you're about to sign two hundred new customers.

You aren't, sadly. Two hundred people downloaded your buyer's guide. But somebody connected the download form with "create a deal" switched on, so each of them is now sitting in your pipeline as a possible sale, including your competitor and at least one student writing a paper.

Connecting Jotform to HubSpot is easy. It's built into Jotform and you'll be done before your tea is cold. What takes some thought is deciding what each form should *make* in HubSpot, because that's what people will be looking at every morning. So we'll start there, then connect the two, match the fields, and check for doubles. At the end there's a list for when a lead doesn't show up.

To connect Jotform to HubSpot, open your form in Form Builder and go to **Settings**, then **Integrations**. Search for HubSpot, log in, choose what a submission should create and match your questions to HubSpot's fields. Save it and send a test. Every form is connected separately.

- A submission can create a contact, a deal, a ticket or a company.
- With deals switched on, every submission makes a new one, even from the same person.
- Jotform doesn't say which plan you need. Try it on the free one first.

## Contact, Deal, Ticket or Company?

HubSpot keeps different things in different drawers:

- A **contact** is a person.
- A **deal** is a possible sale, with an amount and a stage. Deals are what fills the pipeline.
- A **ticket** is something somebody has to sort out.
- A **company** is a business you deal with.

Which one do you want? Think about what someone on your team would *do* with it on Monday morning. Let's take a small company that sells an app for expense reports. It's an example, and it has four forms on its website:

| The form | What it should create | Because |
|---|---|---|
| Ask for a demo | Contact and deal | Somebody should call today. This might be a sale |
| Download the buyer's guide | Contact | They're looking. Nobody's going to ring them about it |
| Something's wrong with my account | Ticket | It needs an owner and an answer |
| Become a reseller | Company and contact | It's a business you may work with |

It's tempting to tick everything, so nothing gets lost. But if the head of sales opens the pipeline and sees two hundred deals, and knows that maybe nine are real, she'll stop opening it. Then nobody calls the nine.

You also aren't losing the people who took the guide. They're contacts. If one of them asks for a demo in March, *that* form makes the deal, on the day there's something to sell.

## Get HubSpot Ready First

During the setup, you'll pick HubSpot fields from a list. A field that doesn't exist yet won't be on it. So ten minutes in HubSpot now saves you from starting over.

**Make the fields you're missing.** HubSpot calls them properties. Name, email and phone are there already. For the expense app, somebody has to add the plan, the number of people who'd use it, and when they'd like to start.

**Ask in a way that a computer can sort.** The number of people matters a lot, because the price depends on it. If the question is an open text box, you'll get "most of us, but not the contractors". That's no use when you want to list every deal with more than 50 people. Make it a number box. Make dates a date picker.

**Decide what a deal will be called.** Sixty new deals a month with names that all look alike is no fun for anybody. Something like "Hale, 36 people, June" tells you what you're looking at. See during the setup whether you can build that from the answers. If not, whoever opens the deal can rename it.

**Pick a login that'll still be here next year.** You need a HubSpot user who's allowed to connect apps. If it's the account of someone who then leaves, the connection may go when their account does.

## How to Connect Jotform to HubSpot

These steps come from [a Jotform support answer](https://www.jotform.com/answers/27404491-integrating-form-to-hubspot) and [Jotform's own announcement](https://www.jotform.com/blog/hubspot-integration/), which we read on December 22, 2026. Screens change, so a button may have moved a little.

1. Open the form in Form Builder and click **Settings** in the orange bar at the top.
2. Choose **Integrations** on the left.
3. Type HubSpot in the search box and click it.
4. Log in to HubSpot and allow the connection.
5. Choose what a submission should create.
6. Match each question to a HubSpot field.
7. If this form should make deals, look for the option to create a new deal and set it up.
8. Save.
9. Send a test, and find it in HubSpot.

You'll repeat this for each form. Do the one that brings in the most money first, and leave the rest until it works. By the second form you'll know your way around.

[![Jotform home page](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

### Match the questions to HubSpot fields

If a form makes both a contact and a deal, each answer has to go to one of them. Here's an easy way to decide: is this about the person, or about the sale? Her phone number will be the same next year. The number of people belongs to this sale.

| Question on the form | Goes to | HubSpot field |
|---|---|---|
| First name | Contact | First name |
| Last name | Contact | Last name |
| Email | Contact | Email |
| Phone | Contact | Phone number |
| Which plan are you thinking of? | Deal | Plan (you add this) |
| How many people would use it? | Deal | Number of users (you add this) |
| When would you like to start? | Deal | Start date (you add this) |
| Anything we should know? | Contact or deal | A notes field you'll read before the demo |

As soon as the list opens, look for the ones you added. When this integration came out in 2019, somebody commented that it only offered about seven ready-made fields. In May 2025, Jotform's support said you'll see what you can match during the setup. Neither promises that all your own fields will be there.

If "Number of users" isn't in the list, you don't have to rebuild the form. Match what you can and send the rest to one long notes field. You'll still read it before the demo. You just can't sort by it.

## How to Avoid Duplicates in HubSpot

There are two kinds, and they need different answers.

**The same person twice.** She downloads the guide in January and asks for a demo in March. You'd like one contact that shows both. Jotform's pages don't explain how it recognizes people who are already in HubSpot, so find out yourself. Send your form twice, same email, different phone number. One contact with the new number is what you're hoping for. If you get two, someone's going to be merging, and it's good to know that before launch day.

**The same sale twice.** This one's certain. Jotform says that with the deal option on, every submission makes a new deal for that contact. So on Sunday night Mr. Hale, who runs finance at a small company, asks for a demo, notices he's typed 26 people when he meant 36, and sends it again. Now there are two deals for one customer, and two of your colleagues may ring him.

You can't stop him, but you can make it rarer. People send a form twice when they're not sure the first one worked, or because they can't see another way to fix a mistake. A good thank-you page handles both: "Got it! We'll call you tomorrow. Spotted a mistake? Just tell us when we ring."

Then have one person look through the new deals each week and close the doubles. With 60 demo requests a month, that's about 15 to look at. It's ten minutes' work.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a request form and draft the reply that goes with it.

## What Does It Cost?

Jotform doesn't list a price or a plan for the HubSpot connection, on these pages or on [its pricing page](https://www.jotform.com/pricing/). We'd love to write "it's free" here, but nobody at Jotform has written that, so test it on a free account.

What you'll need to pay for, sooner or later, is room:

| Jotform plan | Price a month, billed yearly | Submissions a month | Forms |
|---|---|---|---|
| Starter | Free | 100 | 5 |
| Bronze | $34 | 1,000 | 25 |
| Silver | $39 | 2,500 | 50 |
| Gold | $99 | 10,000 | 100 |

The expense app company has four forms, and 60 demo requests a month would fit on the free plan. But the limit is for all the forms together. If guide downloads and support requests bring it to 600, that's Bronze.

HubSpot can cost you as well, in a quieter way. On its paid marketing plans, you pay for *marketing contacts*, the people you email or advertise to. Contacts marked as non-marketing are free. After your test, open the new contact and see which kind it is, because a busy download form can add a few every day.

It's worth checking, since going over by one single contact moves you up a level, and you stay there until your renewal date. You can set [a maximum in your HubSpot account](https://knowledge.hubspot.com/account/understand-marketing-contacts-billing) to help prevent that. We would.

## Jotform Leads Not Showing Up in HubSpot?

A lead goes from the form, through the connection, into HubSpot. Follow it in that order.

1. **Is it in Jotform?** Look at the form's submissions. If it isn't there, HubSpot has nothing to do with it.
2. **Is it in HubSpot, but hiding?** Search by email address. A contact with no first name is easy to miss in a list.
3. **Is the connection still on?** Open the form's **Integrations** page. A changed password or a deleted user can break it, and the form will look exactly the same.
4. **Is this a copy of the form?** If somebody duplicated it for a new page, check that the copy has its own working connection.
5. **Is one field in the way?** Take your own fields out of the matching and send a test. If it arrives, put them back one at a time until it stops. The last one you added is the culprit.

Leave number five for last. It's the only one that takes more than a minute.

## They Still Haven't Heard From You

So Mr. Hale is in HubSpot. He's got a deal, a plan and a number of users. Your side looks great.

On his side, it's still Sunday night and nothing has happened since he pressed the button. He may well have written to two other companies. The integration only moves his details, so the reply is up to you.

You've got three ways to do it. You can write to each person yourself, which is the nicest and works up to about ten a month. You can use HubSpot, where Starter is $20 a seat and includes up to ten automated actions, and anything longer needs Professional, at $890 a month plus a one-time $3,000 for onboarding. Or you can use a form tool that sends the email too.

[Claritia](/), an AI marketing platform with forms and email, is that third kind. Somebody sends the form, a contact appears in HubSpot with the answers on it, and an email you've already approved goes out the same evening:

:::copy The Sunday night email
**Subject:** Your demo, and one number to look up

Hi {first name},

Thanks for asking for a demo. Someone will call you tomorrow to find a day.

Could you do one thing before then? Look up how many people sent in an expense report last month. It decides which plan suits you, and it's easy to guess too low.

If you've got a copy of the expense form you use now, reply with it, and we'll set up the demo with your own categories.

{your name}
:::

If he stays quiet for three days, a second one can follow.

![A form in Claritia with switches to add the lead to HubSpot, post in Slack and send a file by email](/assets/blog/ui/ui-app-forms.webp)

[HubSpot](/integrations/hubspot) is on every paid plan and in the free trial. Growth is $59 a month, or $47 billed yearly, with 2,500 form answers a month, and it's the plan where you can write follow-ups in your own words. Two things it doesn't do: it won't open deals in HubSpot, and it doesn't have a booking calendar. If every submission has to become a deal, stay with Jotform.

## Conclusion

Decide what each form should create by asking what someone would do with it on Monday morning. That's most of the work, and the rest is matching fields.

Start with your best form. Send it twice with the same email address, then go and look. You'll learn how it treats doubles, whether your own fields arrived, and what the new contact will cost you, all in about five minutes.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, no card needed, to see a form, a HubSpot contact and a reply come out of one submission.

## FAQ

### Does Jotform integrate with HubSpot?

Yes, it's built in. You'll find it on the form's **Integrations** page, under **Settings**.

### Is the Jotform HubSpot integration free?

Jotform doesn't mention a fee or a plan for it. A free Starter account takes 100 submissions a month, so you can try it there.

### Can Jotform create deals in HubSpot?

Yes, there's an option for it. It makes a new deal every time the form is sent, so only use it on forms where each answer could be a sale.

### Will my old submissions go to HubSpot?

We found nothing that says so. Plan for new ones only. For the old ones, look for an export in Jotform and import the file to HubSpot.

### Can I use my own HubSpot properties?

Create them in HubSpot first, then look for them while you're matching. Early users reported a short list, so check that yours is there before you build around it.

### Should I just use a HubSpot form?

If you already pay for HubSpot and your forms are short, probably. There's no connection to look after. We've written a [guide to HubSpot forms](/blog/hubspot-forms), and compared [other form tools that work with HubSpot](/blog/best-hubspot-forms-alternatives).
