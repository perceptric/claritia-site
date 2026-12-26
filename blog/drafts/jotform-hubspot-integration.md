---
title: Jotform HubSpot Integration: How to Connect Them (2027)
description: Connect Jotform to HubSpot in a few steps, decide what each form should create (contact, deal, ticket or company), and avoid double deals and missing fields.
category: Integrations
kind: integration
date: 2027-05-06
---

The Jotform HubSpot integration sends the answers from a Jotform form to HubSpot, so nobody has to copy them across by hand. It's built into Jotform. You open the form's settings, choose **Integrations**, pick HubSpot, log in and match your questions to HubSpot fields. After that, each submission can add a contact, and it can also open a deal, a ticket or a company.

The connection itself has few steps. The harder part is the decision behind it, because those four records mean different things to the people who use HubSpot. If a brochure download opens a deal, the sales team sees a possible sale where there is only a curious reader. If a complaint only creates a contact, nobody is told that there is a problem to solve. The form works in both cases, and the CRM still ends up with records that don't help anyone.

This guide starts with that decision. It then covers what to prepare, how to connect the two tools, how to match the fields, and how to avoid duplicates. The last sections explain what the integration costs, what to check when leads don't arrive, and how to reply to the people who filled in your form.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a lead form and draft the first reply that goes with it.

## Key takeaways

- The path is **Settings**, then **Integrations**, then HubSpot, all inside Jotform's Form Builder.
- Jotform's support team lists four things a submission can create: contacts, deals, tickets and companies.
- With the deal option on, every submission opens a new deal, so use it only on forms where each answer is a possible sale.
- Jotform's pages don't say which plan the connection needs. Try it on the free Starter plan before you pay.
- The integration saves the lead in HubSpot. Replying to that person is a separate step, and you have to plan it.

## What to create in HubSpot from a Jotform form

HubSpot keeps different kinds of information in different records, and a form can fill in any of the four that Jotform's support team mentions. It helps to know what each one is for before you choose:

- **A contact** is a person, with their name, email address and phone number.
- **A deal** is a possible sale. It has an amount and a stage, and it appears in the sales pipeline.
- **A ticket** is a request or a problem that someone on your team has to answer.
- **A company** is a business that you work with or might work with.

The right choice depends on what the person wanted when they filled in the form. Take a wedding venue in a converted barn, which accepts bookings two years ahead. It's an illustrative example, and we'll come back to it in every section. The venue has four forms on its website, and each one means something different to the team:

| The form | Create in HubSpot | Why |
|---|---|---|
| Book a tour | Contact and deal | A tour could become a sale, so it belongs in the pipeline |
| Download the brochure | Contact only | The person is curious, and it's too early to count a sale |
| Question about my booking | Ticket | It's a request to solve, with someone responsible for it |
| Become a supplier | Company and contact | You're saving a business you may work with |

It's tempting to create every record for every form, so that nothing is missed. The trouble appears later, when someone reads the reports. Suppose 200 people download the barn's brochure and each download opens a deal. The pipeline now says that the venue may be about to sell 200 weddings. The owner knows that isn't true, so the owner stops trusting the number, including the part of it that came from real tour requests.

A good test is to ask what somebody on the team would do with the record. A salesperson would call a couple who asked for a tour, so that form deserves a deal. Nobody would call a brochure reader the same day, so a contact is enough. If that reader books a tour in March, the tour form opens the deal at the point when there is something to sell.

## What you need for the Jotform HubSpot integration

Most of the preparation happens in HubSpot, before you open Jotform. During the setup you'll match each question to a field from a list, and a field that doesn't exist yet can't be on that list.

**Create your fields in HubSpot.** HubSpot calls them properties. It already has the common ones, such as name, email and phone. Anything specific to your business has to be added. For the barn, that means the wedding date, the guest count and the name of the partner.

**Use the matching question types in Jotform.** Give the wedding date a date picker, and give the guest count a number box. If the question is an open text box, people will write "80ish, maybe more." A person can understand that answer, but HubSpot can't sort by it or show you every wedding with more than 100 guests.

**Decide how deals will be named.** When 60 couples a month ask for a tour, a pipeline full of deals with similar names is difficult to work with. Choose a rule that tells them apart, such as the surname and the month of the event: "Okafor, June 2029." See during setup whether you can build the name from the form's answers. If you can't, the rule still tells the team how to rename a deal when they open it.

**Choose the login.** You need a HubSpot user that's allowed to connect other apps. Think about who that user is as well. If the connection is made with a colleague's login and that person leaves the company, the link may break when their account is closed. A login that will still exist next year is the safer choice.

## How to connect Jotform to HubSpot

The steps below come from a [Jotform support answer](https://www.jotform.com/answers/27404491-integrating-form-to-hubspot) and from [Jotform's announcement](https://www.jotform.com/blog/hubspot-integration/) of the integration, both read on December 22, 2026. The setup window may have changed since they were written, so a button could have a slightly different name in your account.

1. Open your form in Form Builder and click **Settings** in the orange bar at the top.
2. Choose **Integrations** in the left sidebar.
3. Type HubSpot into the search box and click its icon.
4. Log in to HubSpot and allow the connection.
5. Pick what a submission should create.
6. Match each Jotform question to a HubSpot field.
7. If the form should open a deal, look for the option to create a new one, and choose the settings you want for it.
8. Save, then send a test submission.

Each form has its own Integrations page, and each form needs its own decision in step 5. The barn would therefore go through these steps once for each of its four forms. Start with the one that brings in the most business and leave the others until it works. You'll have learned which fields are available by then, so the remaining forms need less thought.

[![Jotform home page](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

### How to map Jotform questions to HubSpot fields

Mapping means telling Jotform which HubSpot field each answer belongs in. When a form creates both a contact and a deal, you also have to decide which of the two records should hold the answer.

The simplest way to decide is to ask whether the answer describes the person or the sale. A phone number belongs to the person, and it will still be true if they contact you about something else. A guest count belongs to one wedding. Here is the barn's tour form, sorted that way:

| Jotform question | Goes to | HubSpot field |
|---|---|---|
| Your first name | Contact | First name |
| Your last name | Contact | Last name |
| Email | Contact | Email |
| Phone | Contact | Phone number |
| Your partner's name | Contact | Partner name (custom) |
| Wedding date, or best guess | Deal | Event date (custom) |
| How many guests? | Deal | Guest count (custom) |
| Anything you'd like us to know? | Contact or deal | A notes field you'll read before the tour |

Look for your custom fields as soon as the list opens. When the integration launched in 2019, a reader commented that only about seven ready-made fields were on offer. That was a long time ago, and a Jotform support reply from May 2025 says that you'll see the fields you can map during setup. Neither page promises that every custom field appears, so check that "Guest count" is there before you change your questions to match it.

If a field is missing, you can still go ahead. Map the essential answers, and put the rest in one long notes field for now. The team can read the guest count there before the tour. The only thing you lose is the ability to sort and filter by it.

## How to avoid duplicate HubSpot contacts from Jotform

Duplicates come in two kinds, and they need different answers. One is the same person saved twice as a contact. The other is one sale saved twice as a deal.

**Duplicate contacts.** Someone downloads the brochure in January and books a tour in March. You want one contact that shows both, so that whoever leads the tour knows what the couple has already read. The Jotform pages we read don't explain how it recognizes a person who is already in HubSpot, so find out with a test. Submit your own form twice, with the same email address and a different phone number. The result you're hoping for is one contact with the newer number. If you see two, someone will have to merge them by hand, and it's better to know that before the form is live.

**Duplicate deals.** Here the behavior is documented. Jotform says that with the deal option on, every new submission creates a new deal for that contact. Suppose a couple requests a tour, notices that they entered the wrong date, and fills in the form again. This is what the sales team would find:

:::board
title: One wedding, two deals
columns: Submission | What the couple did | Deal in HubSpot
Sunday, 7:10 pm | Asked for a tour with the wrong date | +Okafor, June 2028
Sunday, 7:14 pm | Sent the form again with the right date | -Okafor, June 2029
pop: users | Same couple, same wedding | Only one of these is real
:::

The pipeline now counts that wedding twice, and two members of the team may both reply. You can't stop people from submitting a form twice, but you can make it less common. A clear thank-you page helps, because some people send a form again when they aren't sure that it worked the first time. You can also use that page to say what to do about a mistake, such as calling the venue instead of sending the form again.

For the duplicates that still get through, make one person responsible for looking through the new deals once a week. With 60 tour requests a month, that is about 15 deals to check each time.

## How much does the Jotform HubSpot integration cost?

Neither of the Jotform pages names a plan for the HubSpot connection, and [Jotform's pricing page](https://www.jotform.com/pricing/) doesn't either. This means we can't tell you that it's free. What we can say is that you can open a free account and try to connect it, and that will give you the answer for your own account before you spend anything.

What the pricing page does show is how many forms and submissions each plan allows, and those limits are what decide your plan if the connection works on all of them:

| Jotform plan | Price a month, billed yearly | Submissions a month | Forms |
|---|---|---|---|
| Starter | Free | 100 | 5 |
| Bronze | $34 | 1,000 | 25 |
| Silver | $39 | 2,500 | 50 |
| Gold | $99 | 10,000 | 100 |

The barn has four forms and 60 tour requests a month, so the tour form alone fits on Starter. The limit covers all the forms together, though. If brochure downloads and booking questions bring the total to 600 a month, the venue needs Bronze.

There is also a cost to consider on the HubSpot side. Its free tools cover two users. Its paid marketing plans charge by **marketing contacts**, which are the people you email or advertise to. Contacts that are marked as non-marketing are free. If you're on one of those plans, look at a new lead after your test and see which kind it is, because a busy form can add marketing contacts every day.

The reason to check early is how HubSpot handles the limit. One contact over your level moves you up to the next one, and you stay there until your renewal date. You can set a [ceiling on marketing contacts](https://knowledge.hubspot.com/account/understand-marketing-contacts-billing) in your account to help prevent this, and it's a sensible setting for any business whose forms feed the CRM.

## Why are Jotform leads not showing up in HubSpot?

A lead passes through three places on its way: the form, the connection and HubSpot. When one goes missing, check them in order, so that you don't spend time in HubSpot on a problem that began in the form.

1. **Is the submission in Jotform?** If it isn't there, the form didn't save it. The problem is in the form, and HubSpot has nothing to do with it.
2. **Is it in HubSpot under another name?** Search by email address. A contact without a first name is easy to overlook in a list, even though the record is there.
3. **Is the connection still active?** Open the form's Integrations page. A changed password or a removed user can break the link without any change to the form.
4. **Did it come from a copy of the form?** If you duplicated a form for a new page, make sure that the copy has its own working connection.
5. **Is one field causing trouble?** Remove the custom fields from the mapping and send a test. If it arrives, add the fields back one at a time until you find the one that stops it.

The fifth check takes the longest, because it needs a new test for each field. Leave it until you've ruled out the other four.

## How to follow up with Jotform leads in HubSpot

Once the connection works, the couple who asked for a tour is in HubSpot with a name, a date and a guest count. They don't know that, however. From their side, they filled in a form on Sunday evening and nothing has happened since. They've probably written to other venues as well, and the first one that replies has the best chance of arranging a visit.

The integration only moves the information, so you need to decide how the reply gets written and sent. There are three common ways:

- **Reply by hand.** This gives each couple a personal answer, and it works well for 10 requests a month. At 60, there will be weeks when nobody finds the time.
- **Use HubSpot's automation.** The Starter plan costs $20 a seat each month and includes up to 10 automated actions for forms and email. Unlimited automation comes with Professional, at $890 a month plus a one-time $3,000 for onboarding.
- **Use a form tool that also sends the email.** The form and the reply are then set up in the same place.

[Claritia](/) is our own product, and it belongs to the third group. In Claritia, the tour form can start an email workflow. This is what would happen after a couple sends the form:

:::steps
title: A tour request, from the form to the reply
form | The couple asks for a tour | Sunday evening
users | The contact goes to HubSpot | With the request on their timeline
mail | The couple gets a reply | Photos and directions to the barn
bell | A reminder goes out | If they've been silent for three days
:::

You write and approve the emails once, before the workflow starts. The couple then hears from the venue on Sunday, and the team sees the request in HubSpot when they come in on Monday.

![A form in Claritia with switches to add the lead to HubSpot, post in Slack and send a file by email](/assets/blog/ui/ui-app-forms.webp)

The two systems also stay in agreement afterward. If a salesperson corrects a phone number in HubSpot, it changes in Claritia too, and a change in Claritia reaches HubSpot. Otherwise the next email could go out with details that the team has already fixed. The HubSpot connection is part of the Growth plan, which costs $49 a month, or $39 a month if you pay for the year, and takes 2,000 form answers a month. It isn't included in the free trial.

There are two limits to know about. Claritia sends contacts to HubSpot and doesn't open deals there, so if you need every submission to become a deal, stay with Jotform's connection. Claritia also has no booking calendar for tours, so your email would link to the calendar you already use. The [HubSpot integration page](/integrations/hubspot) lists everything that syncs.

## FAQs about the Jotform HubSpot integration

### Does Jotform integrate with HubSpot?

Yes. Jotform has a built-in connection that you set up from the form's Integrations page. A submission can add contacts and deals, and a Jotform support answer also lists tickets and companies.

### Is the Jotform HubSpot integration free?

The pages we read don't mention a separate fee or a required plan. You can test it with a Starter account, which costs nothing and takes 100 submissions a month.

### Can Jotform create a deal in HubSpot?

Yes. There's an option for it in the integration settings. Every submission then creates a new deal, so turn it on only for forms where each answer is a real sales request.

### Will old Jotform submissions go to HubSpot?

We found nothing that says they will, so plan for new submissions only. For the older ones, look for an export in Jotform and import the file into HubSpot.

### Can I map Jotform to custom HubSpot properties?

Create the property in HubSpot first, then look for it in the list while you're mapping. Early users reported a short list of fields, so confirm that yours appears before you build the form around it.

### Is it better to use HubSpot forms or Jotform with HubSpot?

If you already pay for HubSpot and your forms are short, a HubSpot form is simpler, because there's no connection to look after. Our [guide to HubSpot forms](/blog/hubspot-forms) explains what they can do, and we also compare [other form tools for HubSpot](/blog/best-hubspot-forms-alternatives).

## Get started with Claritia

Begin with the form that brings in the most business, and decide which of the four records it should create. Connect only that form, send two test submissions with the same email address, and look at what HubSpot made of them. You'll then know how duplicates are handled and whether your custom fields arrive, and you can use the answers for every other form.

When the leads arrive as they should, write the reply that each person will receive. It's the only part of this process that your customers will see.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, with no card, to build your form and see how a follow-up email works after each answer.
