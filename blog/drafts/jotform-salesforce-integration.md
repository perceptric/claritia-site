---
title: Jotform Salesforce Integration: Setup and Field Mapping (2027)
description: Connect Jotform to Salesforce step by step, map each question to the right field, stop duplicate leads, and see what breaks when a staff login goes away.
category: Integrations
kind: integration
date: 2027-04-21
---

Jotform has its own Salesforce connection. You'll find it in the form's settings under **Integrations**, and once it's on, each submission can create a record, update one you already have, or look for a match first.

Connecting takes a few minutes. The mapping deserves more of your time, because an empty field or the wrong login is what usually stops leads from arriving. We'll go through both with one example form, from the first question to the test.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a lead form and its follow-up emails in one place.

## Key takeaways

- The setup lives in Form Builder: **Settings**, then **Integrations**, then **Salesforce**.
- You choose between your live Salesforce account and a Sandbox, which is a safe copy for testing.
- Turn on **Update an Existing Record** and match on email, or repeat visitors will become new records.
- Connect with a shared integration login. When the person who set it up leaves, the connection can stop.
- If the form collects photos, look at Jotform's storage limit before you pick a plan.

## What do you need for the Jotform Salesforce integration?

**Your Jotform plan.** We read Jotform's pricing page and its [Salesforce guide](https://www.jotform.com/help/1063-how-to-integrate-jotform-with-salesforce/) on December 22, 2026, and neither one names a plan for this connection. The free Starter plan is labeled "All Features Included," which is encouraging. The easy way to be sure is to open the Integrations list in a free account and try to connect before you pay.

**Your Salesforce account.** You need a login that may connect outside apps and create records. We couldn't open Salesforce's own pages to confirm which editions allow this, so ask your admin.

**Who the connection belongs to.** Ask for a separate Salesforce user that isn't tied to one employee. There's a good reason for this, and we'll get to it under "What breaks."

**Your required fields.** Have your admin list every field that must be filled in before Salesforce will save a new lead. Keep the list beside you while you map.

## How to map Jotform fields to Salesforce

Say you repair roofs. Your form asks for the address, the type of roof and a few photos, and you'd like each request to arrive in Salesforce as a lead.

Here's how the questions line up.

| Question on the form | Salesforce lead field | What to watch |
|---|---|---|
| First name, last name | First Name, Last Name | Keep them as two boxes, so each has its own field |
| Business name (write "Home" if it's a house) | Company | A reader on Jotform's guide found that leads weren't created when Company was missing |
| Email | Email | You'll match on this one, so make it required |
| Phone | Phone | Say whether you'd like the country code |
| Property address | Street, City, State, Zip | Map each part to its own field |
| Roof type | A custom field, such as Roof_Type__c | Use the same words in both places if it's a dropdown in Salesforce |
| How did you find us? | Lead Source | Same advice about matching words |
| Photos of the damage | None | These go through the Attachments switch |

The second row solves a real puzzle. Homeowners don't have a company, yet Salesforce often wants one for a lead. Asking people to write "Home" keeps the box filled without confusing them.

You'll notice that custom fields end in `__c` in Salesforce. If your admin sends you a name like that, it's a field your company added.

### How much storage do Jotform photo uploads use?

Photos fill up space faster than you'd think. Suppose you get 120 requests a month with four photos each, at about 3 MB a photo. That's 1,440 MB, or roughly 1.4 GB every month.

| Jotform plan | Price a month, billed yearly | Submissions a month | Space | How long the photos fit |
|---|---|---|---|---|
| Starter | Free | 100 | 100 MB | About two days |
| Bronze | $34 | 1,000 | 1 GB | About three weeks |
| Silver | $39 | 2,500 | 10 GB | About seven months |
| Gold | $99 | 10,000 | 100 GB | More than five years |

These are from [Jotform's pricing page](https://www.jotform.com/pricing/). Going by submissions alone, Bronze looks perfect. With photos, Silver is the better buy for $5 more, and it still helps to clear out old files once they're safely in Salesforce.

## How to connect Jotform to Salesforce

These steps follow Jotform's guide, last updated on August 7, 2026.

1. In Form Builder, click **Settings** in the orange bar at the top.
2. Click **Integrations** in the menu on the left, then **Salesforce**.
3. Choose **Sandbox** if you have one, or **Production** for your live account. Starting in a Sandbox means your test leads won't reach the sales team.
4. Click **Continue** and log in with the integration user.
5. Pick a Salesforce action. There's more on this choice below.
6. Click **Next**, then use the arrow to select a Salesforce object. For new requests, that's Lead.
7. Match each Salesforce field to a question. **Add Field** at the bottom gives you more rows.
8. Turn on **Update an Existing Record** and **Attachments** if you want them, then click **Save**.

Afterward you'll see your action in a list, with a gear to edit it, a trash can to delete it and a link to the **Action Logs**. Keep those logs in mind for later. They're the first place to look when a lead goes missing.

[![Jotform home page](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

### Which Jotform Salesforce action should you choose?

**Create or Update a Record** suits most lead forms. New people become leads, and people you know get their record refreshed.

**Find Existing Record** is for forms where you expect the person to be in Salesforce already, such as a warranty claim from a past customer. It can also create a record when nothing matches, if you switch on **Create a Record** and map the fields.

## How to avoid duplicate Salesforce records from Jotform

With **Update an Existing Record** on, Jotform compares the fields you choose with what's in Salesforce. Email is the best one to start with, because names are spelled in many ways and phone numbers change format.

You can add more fields to the check. Be a little careful with that, though. If you match on email and last name together, "Jo Marsh" and "Jo Marsh-Lee" may count as two people.

Two more things we learned from the comments under Jotform's guide:

- **Use a proper email question.** One person found that matching failed when visitors picked an address from a list.
- **Don't lean on Salesforce's own matching rules alone.** Another reader had those switched on and still got second copies of the same contact.

There's also a case that no setting fixes. As we read the guide, the check looks inside the object you picked. If a past customer is saved as a contact and your form creates leads, you may still get a new lead for them. For most teams that's fine, and even useful, as long as the sales team knows to look.

## How to test the Jotform Salesforce integration

A single test proves very little. These four cover the situations you'll meet in real life:

1. **A new person** with every box filled in. Check each field in Salesforce, including the photos.
2. **The same email again** with a new phone number. You should see one record with the new number.
3. **A new person who skips everything optional.** This tells you whether a required Salesforce field is missing from your form.
4. **A name with an accent and a long message.** Odd characters and long text are where mappings tend to trip.

If you tested in a Sandbox, you'll connect again to Production when you're happy. Readers have asked Jotform for a way to move the mapping across, so write yours down in case you need to do it twice.

## What are common problems with the Jotform Salesforce integration?

| What you see | Likely reason | What to do |
|---|---|---|
| Leads stopped, and nobody touched the form | The Salesforce user behind the connection was deactivated | Reconnect with the shared integration user |
| No record at all for some people | A required field was empty | Read the Action Logs, then make that question required |
| A second record for the same person | The update switch is off, or it matches on the wrong field | Match on email |
| The lead is there without its photos | Attachments is off | Edit the action and turn it on |
| A copied form still uses the old login | The connection was copied with the form | Remove it and connect again |

The first row catches a lot of teams. In November 2025 a reader explained that there was no way to swap the user on an existing connection, so they had to rebuild it. That may have changed since, but a shared login from day one means you won't need to find out.

## When should you use a two-way Salesforce sync instead of Jotform?

Jotform's connection sends answers from the form to Salesforce. For many teams, that's the whole job, and we'd leave it there.

You may want more if you also email those leads. Picture a roofing lead who asks for a quote, then changes their phone number with your sales rep. Your email tool still has the old one, and it doesn't know the job was sold.

[Claritia](/) keeps both sides in step. Its form creates a Salesforce lead or contact, matched by email, and changes in Salesforce come back every five minutes. Salesforce stays in charge of who owns the lead and what stage it's at. Each form answer and email shows as a completed task on the record, and a form can add people to a Salesforce campaign.

![Contact details matching between a CRM and Claritia, with Salesforce listed as synced both ways](/assets/blog/ui/ui-email-crm-sync.webp)

*A job title changed in one place shows up in the other. Everything here is sample data.*

The catch is the price. Salesforce sync is on Scale, at $399 a month or $319 billed yearly, and Claritia doesn't list Jotform among the tools it takes answers from, so you'd rebuild the form. That makes sense when Claritia also replaces your email and social tools.

If you only need form answers in Salesforce, Silver at $39 is far better value. The [Salesforce integration page](/integrations/salesforce) has the full list of what syncs.

## FAQs about the Jotform Salesforce integration

### Does Jotform integrate with Salesforce?

Yes. Jotform has a built-in connection that can create, update or find Salesforce records from a submission. It can also send uploaded files and a PDF copy.

### Is the Jotform Salesforce integration free?

Jotform's pricing page and guide don't name a plan or an extra fee. Try connecting from a free account, which allows 100 submissions a month, or ask Jotform's support team.

### Can Jotform update an existing Salesforce contact?

Yes. Choose **Create or Update a Record**, select the contact object, and turn on **Update an Existing Record** with email as the match.

### Can Jotform send answers to a Salesforce custom object?

The guide lets you select a Salesforce object from a list, so it's worth looking for yours there. If it's missing, ask your admin whether the connected user has access to it.

### Can Jotform add people to a Salesforce campaign?

We couldn't confirm it. In 2023 a reader said the newer connection had lost this feature. Check the object list in your own account before you plan an event around it.

### Do you need Zapier to connect Jotform to Salesforce?

No, the built-in connection covers the usual cases. Zapier helps when one submission has to do several things in other apps at once.

## How do you get started with Claritia?

Before you open Jotform, spend ten minutes with your Salesforce admin and write down two things: the required lead fields and the login you'll use. With those in hand, the rest of the setup goes smoothly.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days if you'd like the thank-you email to go out along with the new lead.

It's a satisfying moment when the first real lead shows up without anyone typing it in. If you're still choosing a form tool, our [Jotform pricing guide](/blog/jotform-pricing) explains each plan's limits.
