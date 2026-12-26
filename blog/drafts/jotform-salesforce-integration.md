---
title: Jotform Salesforce Integration: Setup and Field Mapping (2027)
description: Connect Jotform to Salesforce step by step, map each question to the right field, stop duplicate leads, and see what breaks when a staff login goes away.
category: Integrations
kind: integration
date: 2027-04-21
---

Jotform has its own Salesforce integration. Once you turn it on for a form, each submission can create a record in Salesforce, update one that's already there, or look for a match first. You'll find it in the form's settings, under **Integrations**.

Turning it on doesn't take long, and most forms will seem to work after the first test. The problems tend to appear later. A homeowner leaves one box empty, and Salesforce refuses the lead. A returning customer is saved a second time. The employee who set up the connection leaves the company, and new leads stop arriving. In each case the form still looks fine to the visitor, so it can be a while before anyone notices.

You can prevent all of these during the setup if you know about them beforehand. This guide explains what to prepare, how to match each question to a Salesforce field, how to connect the two tools, and how to avoid duplicates. It then covers how to test the connection and what usually breaks. One example form runs through the whole guide, from its first question to its last test.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a lead form and its follow-up emails in one place.

## Key takeaways

- The setup lives in Form Builder: **Settings**, then **Integrations**, then **Salesforce**.
- You choose between your live Salesforce account and a Sandbox, which is a separate copy for testing.
- Turn on **Update an Existing Record** and match on email. Otherwise, repeat visitors will become new records.
- Connect with a shared integration login. If the connection belongs to one employee, it can stop when that person leaves.
- If the form collects photos, look at Jotform's storage limit before you pick a plan.

## What you need for the Jotform Salesforce integration

Four things should be settled before you open the integration. Two of them need your Salesforce admin, so it's best to ask for both in one conversation.

**A Jotform plan.** We read Jotform's pricing page and its [Salesforce guide](https://www.jotform.com/help/1063-how-to-integrate-jotform-with-salesforce/) on December 22, 2026, and neither one names a plan for this connection. The free Starter plan is labeled "All Features Included," which suggests that it's there, but it isn't a clear statement. To be sure, open the Integrations list in a free account and try to connect before you pay for anything.

**A Salesforce account that allows it.** You need a login that may connect outside apps and create records. We couldn't open Salesforce's own pages to confirm which editions allow this, so your admin is the right person to ask.

**A user that isn't tied to one employee.** The connection works through whichever Salesforce user you log in with, and it depends on that user from then on. If it's your colleague's personal login, the connection lasts as long as your colleague's account does. Ask your admin for a separate user that exists only for integrations.

**A list of required fields.** Salesforce can be set up so that a lead isn't saved unless certain fields are filled in. Your form knows nothing about those rules. Ask your admin which fields are required on a lead, and keep the list next to you while you map the questions.

## How to map Jotform fields to Salesforce

Mapping is the step where you tell Jotform which Salesforce field each answer goes into. It deserves the most attention, because this is where a lead can be lost without anyone seeing an error on the form.

Here is the example we'll use, with illustrative details. A roofing company has a form on its website for people who need a repair. It asks for the address, the type of roof and a few photos of the damage, and each request should arrive in Salesforce as a lead. The questions line up like this:

| Question on the form | Salesforce lead field | What to watch |
|---|---|---|
| First name, last name | First Name, Last Name | Keep them as two boxes, so each has its own field |
| Business name (write "Home" if it's a house) | Company | A reader on Jotform's guide found that leads weren't created when Company was missing |
| Email | Email | You'll match on this one, so make it required |
| Phone | Phone | Say whether you'd like the country code |
| Property address | Street, City, State, Zip | Map each part to its own field |
| Roof type | A custom field, such as Roof_Type__c | If it's a dropdown in Salesforce, use the same words in both places |
| How did you find us? | Lead Source | The words should match here too |
| Photos of the damage | None | These go through the Attachments switch |

The second row needs an explanation. Most people who call a roofer are homeowners, and they don't have a company. Salesforce, however, often needs a company name before it will save a lead. If the form doesn't ask for one, those homeowners may never reach the sales team. Asking them to write "Home" gives Salesforce a value to save, and the short explanation in the question keeps visitors from wondering why a roofer wants to know where they work.

The sixth and seventh rows are about dropdowns. A dropdown in Salesforce has a fixed list of values. If the form offers "Tiles" and Salesforce expects "Tile," the two don't match, and the answer may not be saved the way you intended. Copy the options from Salesforce into the form word for word.

You'll also notice that some field names end in `__c`. Salesforce adds that ending to fields that a company has created itself, so a name like Roof_Type__c tells you that it's one of your own.

### Storage for Jotform photo uploads

The roofing form asks for photos, and photos affect which Jotform plan you need. Every plan has a limit on storage as well as on submissions, and with photos you'll usually reach the storage limit first.

Suppose the company gets 120 requests a month, each with four photos of about 3 MB. That is 480 photos and 1,440 MB, or roughly 1.4 GB of new files every month. Here is how long each plan would hold them:

| Jotform plan | Price a month, billed yearly | Submissions a month | Space | How long the photos fit |
|---|---|---|---|---|
| Starter | Free | 100 | 100 MB | About two days |
| Bronze | $34 | 1,000 | 1 GB | About three weeks |
| Silver | $39 | 2,500 | 10 GB | About seven months |
| Gold | $99 | 10,000 | 100 GB | More than five years |

These limits are from [Jotform's pricing page](https://www.jotform.com/pricing/). If you only looked at submissions, Bronze would be the obvious choice, since 120 requests are far below its limit of 1,000. With the photos included, it's full before the first month ends. Silver costs $5 more a month and lasts about seven months.

Even on Silver, the files keep adding up, so someone has to clear out the old ones from time to time. Before you delete anything, open a few leads in Salesforce and make sure that their photos are attached.

## How to connect Jotform to Salesforce

With the required fields and the login ready, you can set up the connection. These steps follow Jotform's guide, which was last updated on August 7, 2026.

1. In Form Builder, click **Settings** in the orange bar at the top.
2. Click **Integrations** in the menu on the left, then **Salesforce**.
3. Choose **Sandbox** if you have one, or **Production** for your live account.
4. Click **Continue** and log in with the integration user.
5. Pick a Salesforce action. The next section explains the choice.
6. Click **Next**, then use the arrow to select a Salesforce object. For new requests, that's Lead.
7. Match each Salesforce field to a question. **Add Field** at the bottom gives you more rows.
8. Turn on **Update an Existing Record** and **Attachments** if you want them, then click **Save**.

In step 3, choose the Sandbox if your company has one. You're about to send several made-up leads, and in the live account a salesperson could pick one up and call it.

After you save, you'll see your action in a list. It has a gear to edit it, a trash can to delete it and a link to the **Action Logs**. Remember where that link is. When a lead goes missing, the logs for that action are the first place to look.

[![Jotform home page](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

### Which Jotform Salesforce action should you choose?

Jotform offers two actions, and the difference is what you expect to find in Salesforce when the form is sent.

**Create or Update a Record** is for forms where most people are new, which includes most lead forms. Someone new becomes a lead. If you've turned on the update switch and the person is already there, their record is refreshed with the new answers.

**Find Existing Record** is for forms where you expect the person to be in Salesforce already. A warranty claim is a good example: only past customers have a warranty, so the form should find the customer instead of creating one. If you want a safety net for the ones it can't find, switch on **Create a Record** and map the fields for that case too.

The roofing company's repair form should use the first action.

## How to avoid duplicate Salesforce records from Jotform

With **Update an Existing Record** turned on, Jotform compares the fields you choose with what's in Salesforce. If they match, it updates the record that's there. If they don't, it creates a new one. The choice of field therefore decides how many duplicates you'll have.

Email is the best field to start with. A person usually writes their email address the same way every time, while names are spelled in several ways and phone numbers come with and without spaces or a country code.

You can add more fields to the check, and it may seem that this would make it more accurate. In practice, each extra field is one more thing that can differ. If you match on both email and last name, "Jo Marsh" and "Jo Marsh-Lee" may be treated as two people, even though they share an email address. Add a second field only if you have a specific reason for it.

The comments under Jotform's guide contain two more lessons from people who have already set this up:

- **Use a proper email question.** One person found that matching failed when visitors picked an address from a list.
- **Don't rely on Salesforce's own matching rules alone.** Another reader had those switched on and still got second copies of the same contact.

There is one case that the setting doesn't cover. As we read the guide, the check only looks inside the object you picked. Suppose a customer had their roof replaced three years ago and is saved in Salesforce as a contact. They now fill in the repair form, which creates leads. Jotform looks among the leads, finds nobody with that email address and creates a new lead. Many teams can accept that, because it is a new request. The salesperson should still search for the email before calling, so they don't introduce themselves to someone who has already been a customer.

## How to test the Jotform Salesforce integration

One successful test only shows that the connection works for a person who fills in everything correctly. Real visitors skip questions, come back twice and write long messages. The four tests below cover those situations, and each one looks for a different fault:

:::checklist Four test submissions
- A new person, with every box filled in. Compare each field in Salesforce with your answers, including the photos
- The same email address again, with a new phone number. There should be one record, with the new number
- A new person who skips every optional question. If no lead appears, a field that Salesforce requires is optional in your form
- A name with an accent and a long message. Check that the name is spelled correctly and the message isn't cut off
:::

The third test is the one people tend to leave out, and it finds the fault that costs the most. The roofing company would discover here that a request without a business name never becomes a lead. After launch, it might not discover this at all, because a customer who hears nothing simply calls another roofer.

If you tested in a Sandbox, you'll have to connect again to Production when everything works. Readers have asked Jotform for a way to move the mapping across, so be prepared to enter it a second time. Keep your mapping table in a document, and you can copy from it.

## Common problems with the Jotform Salesforce integration

Most problems show up as something missing in Salesforce, so start from what you see and work back to the cause:

| What you see | Likely reason | What to do |
|---|---|---|
| Leads stopped, and nobody touched the form | The Salesforce user behind the connection was deactivated | Reconnect with the shared integration user |
| No record at all for some people | A required field was empty | Read the Action Logs, then make that question required |
| A second record for the same person | The update switch is off, or it matches on the wrong field | Match on email |
| The lead is there without its photos | Attachments is off | Edit the action and turn it on |
| A copied form still uses the old login | The connection was copied with the form | Remove it and connect again |

The first row is why we suggested a separate integration user at the beginning. When an employee leaves, the admin closes their account, which is the correct thing to do. Nobody remembers that a form on the website was connected through it. The form keeps accepting requests, and none of them reach Salesforce.

It may also take some work to repair. In November 2025, a reader explained that there was no way to change the user on an existing connection, so they had to build it again. That may be different now. With a shared user from the first day, the question doesn't come up.

The submissions themselves should still be in Jotform while the connection is down. After you fix it, compare the dates in both systems and add the leads that Salesforce missed.

## When to use a two-way Salesforce sync instead of Jotform

Jotform's connection sends information in one direction, from the form to Salesforce. If your team works in Salesforce after that and doesn't use the lead's details anywhere else, one direction is enough, and there's no reason to pay for more.

It stops being enough when you also send emails to those leads from another tool. Suppose a homeowner asks for a roof quote. A week later, they accept the offer by phone, and the salesperson updates the lead in Salesforce. The email tool doesn't receive that update. A few days afterward, it sends the next message in its series and asks a customer who has already said yes whether they're still interested.

[Claritia](/), our own marketing platform, is built for this second case. Its form creates a Salesforce lead or contact, matched by email, and changes in Salesforce come back every five minutes. In practice, that means three things:

- **Salesforce stays in charge of the sale.** It decides who owns the lead and what stage it's at, and Claritia doesn't change either one.
- **The history is in one place.** Each form answer and each email shows as a completed task on the record, so a salesperson can see what the lead has received.
- **Forms can feed campaigns.** A form can add each person to a Salesforce campaign.

![Contact details matching between a CRM and Claritia, with Salesforce listed as synced both ways](/assets/blog/ui/ui-email-crm-sync.webp)

The price is the main reason not to choose it. Salesforce sync is on the Scale plan, at $399 a month, or $319 a month billed yearly. You'd also have to rebuild your form, because Claritia doesn't list Jotform among the tools it takes answers from. That can be worth it when Claritia replaces an email tool and a social media tool that you already pay for.

If all you need is form answers in Salesforce, Jotform's Silver plan at $39 a month is much better value. The [Salesforce integration page](/integrations/salesforce) lists everything that Claritia syncs, if you want to compare the two.

## FAQs about the Jotform Salesforce integration

### Does Jotform integrate with Salesforce?

Yes. Its built-in connection can create, update or find Salesforce records from a submission. It can also send the uploaded files and a PDF copy of the answers.

### Is the Jotform Salesforce integration free?

Jotform's pricing page and guide don't name a plan or an extra fee for it. Try to connect from a free account, which allows 100 submissions a month, or ask Jotform's support team.

### Can Jotform update an existing Salesforce contact?

Yes. Choose **Create or Update a Record**, select the contact object, and turn on **Update an Existing Record** with email as the match.

### Can Jotform send answers to a Salesforce custom object?

The guide lets you select a Salesforce object from a list, so look for yours there. If it's missing, ask your admin whether the connected user has access to it.

### Can Jotform add people to a Salesforce campaign?

We couldn't confirm it. In 2023, a reader said that the newer connection had lost this feature. Check the object list in your own account before you plan an event around it.

### Do you need Zapier to connect Jotform to Salesforce?

No, the built-in connection covers the usual cases. Zapier is useful when one submission has to do several things in other apps at the same time.

## Get started with Claritia

Before you open Jotform, talk to your Salesforce admin and write down two things: the fields that a lead requires, and the login that the connection will use. The first prevents leads that never arrive, and the second prevents the connection from stopping when somebody leaves. The rest of the setup is matching questions to fields and running the four tests.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, with no card, to see how a form and its thank-you email work together.

If you're still deciding which form tool to use, our [Jotform pricing guide](/blog/jotform-pricing) explains what each plan includes and where its limits are.
