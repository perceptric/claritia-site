---
title: "Typeform HubSpot Integration: How to Connect Them (2026)"
description: Set up the Typeform HubSpot integration step by step. See what it sends to HubSpot, which plans you need, how field mapping works, and how to fix problems.
category: Integrations
kind: integration
date: 2026-11-19
---

If you want your sales team to see Typeform answers without waiting for a CSV, you need to connect Typeform to HubSpot. The good news is that Typeform has its own HubSpot app, and it works on every Typeform plan, including Free, and with HubSpot's free CRM.

Once it's set up, each response goes straight into HubSpot as a contact. It can fill in a company and a deal as well.

Without it, answers pile up in Typeform until someone exports them. By then the keen leads have cooled, and sales never sees what each person said.

**By the end of this guide, you'll know:**

- What the integration sends to HubSpot, and what it leaves out
- How to connect the two, map your questions and test it
- How to fix the problems that come up most

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a lead form that starts a follow-up email the moment someone hits send.

## Key takeaways

- [Typeform](https://www.typeform.com/) has a native [HubSpot](https://www.hubspot.com/) integration, built by Typeform and certified by HubSpot.
- It creates or updates HubSpot contacts, companies and deals from each response. You map each question to a HubSpot property.
- It works on all Typeform plans, including Free, and with HubSpot Free. Typeform Free only takes 10 responses a month, though.
- It sends answers. It doesn't book a meeting or follow up, so anything after submit has to be built in HubSpot.
- If you want follow-up email to start right after the form, [Claritia](/) can take Typeform answers or replace the form, then send the contact to HubSpot. Both connections start on its Growth plan.

## What the Typeform HubSpot integration does

It turns each Typeform response into records in HubSpot. Typeform built the app, and HubSpot lists it as certified in its marketplace.

Here's what you can expect, based on Typeform's integration page, its HubSpot listing and its pricing page:

- **It fills up to three records.** One response can create or update a contact, a company and a deal.
- **It puts answers where you choose.** You map each question to a HubSpot property, such as first name, email, company or a custom property you made. (A property is HubSpot's word for a field on a record.)
- **It updates people you already know.** Typeform's product notes say a contact is updated when the email matches one in HubSpot. A company is matched on its domain name, and for deals you pick the property that marks a match.
- **It can send older responses.** Typeform's HubSpot listing says you can send all your data, even answers collected before you set up the integration.

Say you run a small IT support company. (It's made up, but it'll help us through each step.) Priya, an office manager at a 30-person accounting firm, fills in your "Get a quote" typeform.

A moment later HubSpot has Priya as a contact, her firm as a company, and a deal called "Accounting firm, 30 laptops". Your sales rep can read all of it before calling her.

If you need something the app doesn't do, [Zapier](https://zapier.com/) may cover it. Typeform lists Zapier actions such as filling out a HubSpot form, or adding someone to a HubSpot contact list when they finish your typeform.

## What you need for the Typeform HubSpot integration

You need a Typeform account on any plan and a HubSpot account, which can be free. What changes with the Typeform plan is how many responses you can collect:

| Typeform plan | Price yearly | Price monthly | Responses a month | HubSpot integration |
|---|---|---|---|---|
| Free | $0 | $0 | 10 | Yes |
| Basic | $28 a month | $39 a month | 100 | Yes |
| Plus | $56 a month | $79 a month | 1,000 | Yes |
| Business | $91 a month | $129 a month | 10,000 | Yes |

Prices checked November 2026 on [Typeform's pricing page](https://www.typeform.com/pricing/) and HubSpot's marketplace listing.

Watch the response cap most. Ten responses a month will test the connection, but they won't carry a real lead form. Our [Typeform pricing guide](/blog/typeform-pricing) covers each plan.

On the HubSpot side, the marketplace lists every feature of the Typeform app as available with HubSpot Free. Before you start, make sure you have:

- **A HubSpot login** that can connect apps to your account.
- **Your HubSpot properties ready.** Create any custom ones before you map, so they show up in the list.
- **An email question in your typeform.** HubSpot contacts are matched by email, so make it required.
- **A paid HubSpot plan, if you want automatic follow-up.** Assigning owners or creating tasks after submit uses HubSpot workflows, which need a Professional or Enterprise plan.

That last one is easy to miss. The integration itself is free, but the steps that come after it may not be.

![HubSpot workflow Triggers panel with options for manual triggers, AI triggers, events such as a form submission, and filter criteria](/assets/blog/vendor/hubspot-workflow-triggers-01.webp)

*Follow-up after a form starts in HubSpot's workflow triggers, for example when a contact completes a form submission. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/workflows/create-workflows).*

## Step 1: Plan your Typeform and HubSpot fields

Before you connect anything, list each question in your typeform next to the HubSpot property it should fill. It takes a few minutes, and it saves you from stopping halfway through to create a missing property.

Mark which record each answer belongs to as well. For the IT support company, the plan might look like this:

| Typeform question | HubSpot record | HubSpot property |
|---|---|---|
| What's your first name? | Contact | First name |
| What's your work email? | Contact | Email |
| What's your company website? | Company | Company domain name |
| How many laptops do you need help with? | Deal | A custom property, such as "Laptops" |
| Hidden field: UTM source | Contact | A custom property, such as "Lead source tag" |

Then open HubSpot and check that every property exists. Create the missing ones now, and keep the list open for the next steps.

![HubSpot Properties settings page with the Select an object menu open on contact properties](/assets/blog/vendor/hubspot-properties-01.webp)

*HubSpot's Properties settings, where you pick contact, company or deal properties and create the ones you're missing. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/properties/create-and-edit-properties).*

## Step 2: Connect HubSpot to Typeform

You make the connection from inside Typeform. If your typeform is already built, do this:

1. Open your form in Typeform and go to the **Connect** panel.
2. Find HubSpot and select **Connect**.
3. Sign in to HubSpot and pick the account you want to use.
4. Allow Typeform the access it asks for.

You can also connect while you build a new form. In the Create panel, select **+ Add content** and choose **Create with HubSpot**. Typeform checks that the right HubSpot account is connected, then maps each new question to a matching HubSpot field as you add it.

***Pro tip:** If you can see more than one HubSpot account when you sign in, such as a test account and the real one, check the name before you allow access. It's an easy one to miss, and your leads would land where nobody looks.*

## Step 3: Map Typeform questions to HubSpot properties

Mapping tells Typeform which HubSpot property each answer goes into. For each question, pick the property from the **Map to** list. Work through contacts first, then companies and deals if you use them.

A few habits help you avoid cleanup later:

- **Map your email question to HubSpot's Email property.** Contacts then match the ones you have, so you don't end up with doubles.
- **Map hidden fields too.** A UTM source, for example, tells you which ad or post the lead came from.
- **Check grayed-out properties.** Gray means the question type doesn't fit that kind of property. Pick a different property or change the question.

In our example, the laptop question is the one to watch. If "Laptops" is a number property and the question is a long text box, the two may not fit. A number question in Typeform suits it better.

![A HubSpot form with a dropdown field and a radio select field](/assets/blog/vendor/hubspot-property-types-01.webp)

*Dropdown and radio select are two of HubSpot's property field types, and each type takes a different kind of answer. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/properties/property-field-types-in-hubspot).*

## Step 4: Match Typeform answers to HubSpot records

Matching decides if a response updates a record you have or creates a new one. Each kind of record has its own rule:

- **Contacts** match on email.
- **Companies** match on the company domain name.
- **Deals** match on a property you choose, such as the deal name.

If you don't map an email for contacts, choose other properties to match on. Typeform has said that with no match properties, a new contact is created each time someone submits.

Think about what happens when Priya comes back in the spring to ask about more laptops. With email mapped, HubSpot adds the new answers to the Priya it already knows. Without it, sales sees two Priyas, each with half the story.

Deals need a little more thought. If every deal is named "Website lead", they'd all look like the same one, so choose a property that's different for each piece of work.

## Step 5: Test the Typeform HubSpot integration

Finish and save the mapping, then fill in your own typeform with a test email. Open HubSpot and check that:

- A new contact exists with the right email
- Each mapped answer sits in the right property
- The company and deal exist, if you mapped them

Now submit again with the same email and one different answer. You should still have one contact, with the new answer on it.

If both tests work, you're ready to share the form. Test responses sent through a published form count toward your monthly limit, so on the free plan these two leave you with 8.

***Pro tip:** Use a test email you'll recognize, then delete that contact, company and deal when you're done. Otherwise a rep may end up calling your test lead.*

## What the Typeform HubSpot integration can't do

It's good at moving answers from one place to another. Most of what people miss is about what happens next:

- **It can't book a meeting.** Picking a time needs a separate scheduler, such as Typeform's own Calendly connection.
- **It doesn't follow up.** Owner rotation, emails and tasks after submit are built in HubSpot, and workflows need Professional or higher.
- **It only fills contacts, companies and deals.** The HubSpot listing shows no other record types.
- **It can't map every question.** If a question type doesn't fit a HubSpot property, that property is grayed out.
- **It stops when you hit your cap.** At 100% of your monthly responses, Typeform puts your forms in private mode until the next month or an upgrade. No new leads reach HubSpot in that time.

For the IT support company, the second point matters most. Priya's details are in HubSpot within moments, but nobody writes to her until a person opens the record or a workflow does it.

So before you go live, decide who checks new contacts and how often.

## Common problems with the Typeform HubSpot integration

Most problems come down to the response limit, a missing match or a property that doesn't fit. Here's how to fix each one.

### 1. Responses stopped reaching HubSpot

Check your response count first. At your plan's limit, forms go private and stop collecting, so there's nothing to send. Typeform emails you at 90% and 100%, so look for those messages too.

If you're under the limit, open the **Connect** panel and see that HubSpot is still connected.

### 2. Contacts are doubling up

This usually means HubSpot has nothing to match on. Look for one of these:

- Your email question isn't mapped to HubSpot's Email property
- You didn't map an email, and you chose no other properties to match on

Fix the mapping first, so no new doubles come in. Then clean up the ones you have.

![A HubSpot contact record with the Actions menu open and Merge highlighted](/assets/blog/vendor/hubspot-contact-merge-01.webp)

*If doubles already got in, the Merge option in a contact's Actions menu combines two records into one. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/records/merge-records).*

### 3. Contacts arrive with blanks

People skipped those questions. Typeform's HubSpot listing suggests making the key ones required.

It's best to keep that to the few answers sales can't work without. Each required question is one more reason for someone to give up.

### 4. A question won't map

The question and the property are different types. You can change either one, or map the question to a different property. A multiple choice question, for example, suits a dropdown property better than one that expects a date.

### 5. A property isn't in the list

It probably doesn't exist in HubSpot yet. Create it there first, then come back to Typeform and reopen the mapping. If it does exist, see if it belongs to a different record, such as the deal.

### 6. Older responses are missing

Answers from before you connected may not be in HubSpot yet. Typeform's HubSpot listing says you can send those too, so look for that option before you export a CSV.

## Claritia as an alternative to the Typeform HubSpot integration

If follow-up is the part you're missing, [Claritia](/) can do that step. It keeps forms, follow-up emails and social posts in one place, and from Growth it sends each lead to HubSpot or another CRM.

You can describe a form in a sentence or start from one of 1,000 templates. Claritia writes the follow-up emails in your brand's voice, and they wait for your approval.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

There are two ways to use it with Typeform and HubSpot, both on Growth and up.

### Keep your Typeform and add the follow-up

Your form stays as it is. Each answer comes into Claritia by webhook, which is a message one app sends another the moment something happens. Claritia checks it with your Typeform secret, so you know it's real.

From there, each answer can:

- Go on to HubSpot, your sheets, Slack and your email lists
- Start a workflow that sends the follow-up emails

The setup steps are on our [Typeform integration page](/integrations/typeform).

### Rebuild the form in Claritia

This way there's one tool less between the form and the email. With HubSpot connected, you get:

- **One contact for each person.** Claritia creates a contact or finds the one with that email, and you choose if a match gets updated.
- **Mapping for every question.** Each one can fill a HubSpot contact property.
- **A record on the timeline.** Reps see what the lead asked for on the contact in HubSpot.

You can see the full list on our [HubSpot integration page](/integrations/hubspot).

### What Claritia costs, and where it falls short

The 30-day free trial takes 250 submissions, with conditional logic and multi-page forms included. It doesn't connect to HubSpot or Typeform, though. For those you need a paid plan:

- **Growth, $49 a month ($39 yearly):** HubSpot and Typeform answers
- **Pro, $149 a month ($119 yearly):** Follow-up emails from your own domain, plus partial answers

Compare the rest on our [pricing page](/pricing).

There are good reasons to stay with Typeform's own app:

- Claritia's HubSpot connection writes contacts, while Typeform's can also fill companies and deals
- Claritia is newer, with a smaller marketplace, and its Zapier and Make apps aren't listed yet
- It has no built-in meeting booking, so you'd still need a scheduling tool

If your team works from deals, as the IT support company does, Typeform's app is the better fit for that part.

## FAQs about the Typeform HubSpot integration

### Does Typeform integrate with HubSpot?

Yes. There's a native app, built by Typeform and certified by HubSpot. It sends each response over as a contact, and it can create or update a company and a deal too.

### Is the Typeform HubSpot integration free?

Yes, it's included in every Typeform plan and works with HubSpot Free. The limit is responses: Typeform Free takes 10 a month, and Basic, at $28 a month billed yearly, takes 100.

### Does Typeform update existing HubSpot contacts?

Yes, when the email in the response matches a contact you already have. For this to work, your email question has to be mapped to HubSpot's Email property.

### Can Typeform create deals in HubSpot?

Yes. You can map questions to deal properties, and one response can create a contact, a company and a deal at the same time.

### Why aren't my Typeform responses showing in HubSpot?

The most common reason is a full response limit, because Typeform then puts your forms in private mode. If you still have responses left, check that HubSpot is connected in the Connect panel and that your email question is mapped.

### What's the best HubSpot form alternative to Typeform?

It depends on what you need after submit. Our guide to [HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives) compares 8 form builders on how they connect to HubSpot, what they cost and where they fall short.

## Get started with Claritia

The bottom line: map your email question first, test with two responses before you share the form, and keep an eye on your monthly limit once it's live.

After that, the next thing to sort out is who replies. If you'd like an email to go out by itself, you can try that part in Claritia before you connect anything.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form and see its first follow-up email go out, free for 30 days.

Want to read more first? See how Claritia works with [Typeform](/integrations/typeform), or compare the [HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives).
