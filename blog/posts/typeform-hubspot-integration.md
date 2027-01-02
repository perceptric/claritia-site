---
title: "Typeform HubSpot Integration: How to Connect Them (2027)"
description: Set up the Typeform HubSpot integration step by step. See what it sends to HubSpot, which plans you need, how field mapping works, and how to fix problems.
category: Integrations
kind: integration
date: 2026-11-19
updated: 2027-01-02
---

Typeform has its own HubSpot integration. You connect it from your form's **Connect** panel, match each question to a HubSpot property, and every response then creates or updates a contact in your CRM. It can fill in a company and a deal too.

The connection works with every Typeform plan, including Free, and with HubSpot's free CRM. Two things need more care than the setup: matching on email, so one person doesn't become two contacts, and deciding who replies, because the integration moves answers and stops there.

This guide covers what the integration sends, the plans you need, the setup in five steps, and fixes for the most common problems.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a lead form that sends a follow-up email as soon as someone submits it.

## Key takeaways

- [Typeform](https://www.typeform.com/) built the [HubSpot](https://www.hubspot.com/) integration itself, and HubSpot lists it as certified.
- One response can create or update a contact, a company and a deal. You choose which HubSpot property each question fills.
- It's included on all Typeform plans and works with HubSpot Free. Typeform Free takes only 10 responses a month, so a real lead form needs Basic or higher.
- Map your email question first. Without it, returning people can become duplicate contacts.
- The integration doesn't reply to leads, assign owners or book meetings. HubSpot workflows can handle owners and replies, on Professional or Enterprise.
- [Claritia](/) can replace the form, send a follow-up email and pass each contact to HubSpot. It can also save the people who answer your Typeform as contacts, on every plan. HubSpot is on every paid plan and in the free trial.

## What the Typeform HubSpot integration does

It turns each Typeform response into records in HubSpot. A record is one contact, company or deal, and a property is HubSpot's word for a field on that record.

According to Typeform's integration page and its HubSpot listing, the app can:

- **Fill up to three records.** One response can create or update a contact, a company and a deal.
- **Put answers where you choose.** You map each question to a property, such as first name, email or a custom property you made.
- **Update records you already have.** Contacts match on email and companies on their domain name. For deals, you pick the property that marks a match.
- **Send older responses.** The listing says you can send all your data, including answers collected before you connected.

The rest of this guide uses one illustrative example. Your company sells a support chatbot priced by the number of messages it answers, and Elena, who runs customer support at a payroll app, fills in your quote form:

:::form
title: Get a chatbot quote
text: Five questions, and we'll reply with a price.
First name | Elena
Work email | elena@example.com
Your company website | payroll.example.com
What should we call this project? | Help center chat
How many messages do you get a month? | 12000
button: Get my quote
:::

Her five answers fill three records in HubSpot:

:::board
title: One response from Elena, three records
columns: HubSpot property | Value
group: Contact
First name | Elena
Email | elena@example.com
group: Company
Company domain name | payroll.example.com
group: Deal
Deal name | Help center chat
Monthly messages | 12,000
pop: chat | Ready before you call | You know the project and its size
:::

If you need something the app doesn't do, [Zapier](https://zapier.com/) may cover it. Typeform lists Zapier actions such as filling out a HubSpot form or adding someone to a HubSpot contact list.

## What you need for the Typeform HubSpot integration

You need a Typeform account on any plan and a HubSpot account, which can be free. Your Typeform plan decides how many responses you can collect:

| Typeform plan | Price yearly | Price monthly | Responses a month | HubSpot integration |
|---|---|---|---|---|
| Free | $0 | $0 | 10 | Yes |
| Basic | $28 a month | $39 a month | 100 | Yes |
| Plus | $56 a month | $79 a month | 1,000 | Yes |
| Business | $91 a month | $129 a month | 10,000 | Yes |

We read the prices and response limits on [Typeform's pricing page](https://www.typeform.com/pricing/) on December 22, 2026. The last column comes from Typeform's pricing page and its HubSpot listing, read in November 2026.

Choose your plan by responses. Ten a month is enough to test the connection. If the chatbot company gets 60 quote requests a month, it needs Basic, which costs $336 a year at $28 a month. Our [Typeform pricing guide](/blog/typeform-pricing) covers each plan in detail.

On the HubSpot side, the listing shows every feature of the Typeform app as available with HubSpot Free. Have these ready before you start:

- **A HubSpot login** that can connect apps to your account.
- **Your HubSpot properties.** Create any custom ones first, so they appear in the list when you map.
- **A required email question in your typeform,** because HubSpot contacts are matched by email.
- **A paid HubSpot plan, if you want HubSpot to follow up.** Assigning owners, creating tasks and sending emails after a response uses workflows, which need Professional or Enterprise.

Budget for the last item before you commit. The integration is free, but Marketing Hub Professional costs $800 a month billed yearly, plus $3,000 once for onboarding (read December 22, 2026). These are the triggers you'd choose from in a HubSpot workflow:

[![HubSpot workflow Triggers panel with options for manual triggers, AI triggers, events such as a form submission, and filter criteria](/assets/blog/vendor/hubspot-workflow-triggers-01.webp)](https://knowledge.hubspot.com/workflows/create-workflows)

## Step 1: Plan your Typeform and HubSpot fields

List each question next to the HubSpot property it should fill, and note which record the property belongs to. This takes a few minutes and saves you from stopping halfway through the mapping to create a missing property.

The plan for the chatbot quote form looks like this:

| Typeform question | HubSpot record | HubSpot property |
|---|---|---|
| First name | Contact | First name |
| Work email | Contact | Email |
| Your company website | Company | Company domain name |
| What should we call this project? | Deal | Deal name |
| How many messages do you get a month? | Deal | Monthly messages (custom, a number) |
| Hidden field: UTM source | Contact | Lead source tag (custom, single-line text) |

Two of these are custom, so create them now:

1. In HubSpot, click the settings icon and go to **Properties**.
2. Under **Select an object**, choose the record the property belongs to, such as deals.
3. Click **Create property**.
4. Enter a label, choose the field type, and click **Create property** again.

[![HubSpot Properties settings page with the Select an object menu open on contact properties](/assets/blog/vendor/hubspot-properties-01.webp)](https://knowledge.hubspot.com/properties/create-and-edit-properties)

Choose the field type carefully. Changing it later can invalidate the values already stored in the property.

## Step 2: Connect HubSpot to Typeform

Make the connection from inside Typeform:

1. Open your form in Typeform and go to the **Connect** panel.
2. Find HubSpot and select **Connect**.
3. Sign in to HubSpot and pick the account you want to use.
4. Allow Typeform the access it asks for.

You can also connect while you build a new form. In the Create panel, select **+ Add content** and choose **Create with HubSpot**. Typeform then maps each new question to a matching HubSpot field as you add it.

***Pro tip:** If you see more than one HubSpot account when you sign in, such as a test account and the real one, check the name before you allow access. Otherwise your leads land in an account nobody opens.*

## Step 3: Map Typeform questions to HubSpot properties

Mapping tells Typeform which HubSpot property each answer goes into. For each question, pick a property from the **Map to** list. Start with contacts, then do companies and deals if you use them.

Three rules keep the data clean:

- **Map your email question to HubSpot's Email property.** New answers then match the contacts you already have.
- **Map hidden fields too.** A UTM source shows which ad or post brought the lead.
- **Treat gray properties as a warning.** Gray means the question type doesn't fit that kind of property, so choose another property or change the question.

The type of question matters as much as the property. If the quote form asks for the number of messages in a long text box, people write "about 12,000, maybe more," which HubSpot can't store as a number. These pairs work, based on [HubSpot's list of field types](https://knowledge.hubspot.com/properties/property-field-types-in-hubspot):

:::board
title: Question types and the properties that suit them
columns: The answer is | HubSpot field type | Avoid
A name or website | +Single-line text | Dropdown
An amount | +Number | Multi-line text
One choice from a list | +Dropdown select | Date picker
Several choices | +Multiple checkboxes | Radio select
A deadline | +Date picker | Single-line text
pop: list | Monthly messages is a number | So you can sort deals by size
:::

## Step 4: Match Typeform answers to HubSpot records

Matching decides whether a response updates a record or creates a new one. Each kind of record has its own rule:

- **Contacts** match on email.
- **Companies** match on the company domain name.
- **Deals** match on a property you choose, such as the deal name.

If you don't map an email for contacts, choose other properties to match on. Typeform has said that with no match properties, each response creates a new contact. This is what happens when Elena returns in the fall with a second project:

:::compare
left: Email isn't mapped
right: Email is mapped
HubSpot has two Elenas | HubSpot has one Elena
Each contact holds half the history | Her new answers join the old ones
You ask what she needed last time | You ask how the help center chat is going
:::

Deals need a value that's different for each piece of work. The example form asks for a project name and matches on it, so "Help center chat" and "In-app chat" become two deals. If every deal were named "Website lead," each new response would match the same one.

## Step 5: Test the Typeform HubSpot integration

Finish and save the mapping, then fill in your own typeform twice with the same test email and project name. Change one answer the second time. The first response proves the mapping works, and the second proves the matching does:

:::board
title: Two test responses, checked in HubSpot
columns: Check | Test 1 | Test 2
Contacts with the test email | 1 | +Still 1
Deals with the test name | 1 | +Still 1
Monthly messages on the deal | 1,000 | +2,000
Company record | +Created | +Not doubled
pop: search | Two contacts here? | Go back and map the email question
:::

If both tests pass, the form is ready to share. Test responses sent through a published form count toward your monthly limit, which matters on the free plan:

:::stats
title: A free Typeform month after testing
10 | responses to start with
2 | used by your tests
8 | left for real people
:::

***Pro tip:** Use a test email you'll recognize, such as one with "test" in it. You can then find and delete the contact, company and deal without touching a real lead.*

## What the Typeform HubSpot integration can't do

The integration is reliable at moving answers. Its limits are about what happens afterward:

- **It can't book a meeting.** If people should pick a time, add a separate scheduler, such as Typeform's own Calendly connection.
- **It doesn't follow up.** You build owner assignment, emails and tasks in HubSpot, and workflows need Professional or higher.
- **It only fills contacts, companies and deals.** The HubSpot listing shows no other record types.
- **It can't map every question.** Properties that don't fit a question type are grayed out.
- **It stops at your response limit.** At 100%, Typeform makes your forms private until the next month or an upgrade, so no new leads reach HubSpot.

For a sales team, the second point costs the most. Elena's details reach HubSpot right away, and then nothing happens until a person acts:

:::board
title: After Elena submits the form
columns: Job | Typeform app | Who does it
Create the contact, company and deal | +Done | The integration
Tell the team | -Not included | A HubSpot workflow
Reply to Elena | -Not included | You or a workflow
Assign an owner | -Not included | You or a workflow
pop: users | Three jobs left | Name one person before you go live
:::

Before you go live, agree who checks new contacts and how often.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to write the reply your next lead gets, and have it go out on its own.

## Common problems with the Typeform HubSpot integration

Most problems come down to the response limit, a missing match or a property that doesn't fit. You can fix each one without starting over.

### 1. Responses stopped reaching HubSpot

Check your response count first. At your plan's limit, your forms go private and stop collecting, so there's nothing to send. Typeform emails you at 90% and at 100%, so look for those messages in your inbox.

If you're under the limit, open the **Connect** panel and confirm that HubSpot is still connected.

### 2. Contacts are doubling up

This usually means HubSpot has nothing to match on. Either your email question isn't mapped to HubSpot's Email property, or you mapped no email and chose no other match properties.

Fix the mapping first, so no new duplicates arrive while you clean up. Then open the contact you want to keep, click **Actions**, choose **Merge**, and select the duplicate. A merge can't be undone, so check both records before you confirm.

[![A HubSpot contact record with the Actions menu open and Merge highlighted](/assets/blog/vendor/hubspot-contact-merge-01.webp)](https://knowledge.hubspot.com/records/merge-records)

### 3. Contacts arrive with blanks

People skipped those questions. Typeform's HubSpot listing suggests making the key ones required.

Limit that to the answers you can't work without, because each required question gives someone another reason to leave. On the chatbot quote form, those are the email and the number of messages.

### 4. A question won't map

The question and the property are different types. Change either one, or map the question to a different property. A multiple choice question suits a dropdown property and won't fit one that expects a date.

### 5. A property isn't in the list

It probably doesn't exist in HubSpot yet. Create it there, then return to Typeform and reopen the mapping. If it does exist, check which record it belongs to, because a deal property won't appear among the contact properties.

### 6. Older responses are missing

Answers from before you connected may not be in HubSpot yet. Typeform's HubSpot listing says you can send those too, so look for that option before you export a CSV.

## Claritia as an alternative to the Typeform HubSpot integration

[Claritia](/) is an AI marketing platform for forms, follow-up emails, social posts and campaigns. It suits you if the reply is the missing step, because a form answer can start an email workflow and create the HubSpot contact at the same time. If you need deals or companies filled in from the form, keep Typeform's own integration.

[![Claritia homepage](/assets/blog/tools/claritia-home.webp)](/)

There are two ways to use it with Typeform and HubSpot, and you can try both during the free trial.

### Keep your Typeform and add Claritia

Your form stays as it is, and Typeform's own app can go on writing to HubSpot. Each new response also reaches Claritia by webhook, which is a message one app sends another when something happens. You copy the webhook address from Claritia and paste it in Typeform under **Connect**, then **Webhooks**. Claritia checks each response against your Typeform secret, so you know it's real.

The person becomes a contact in Claritia, with the answers that match a contact field. You can then include them in your email campaigns, or add them to a list that starts a workflow. The response doesn't start a workflow by itself, so this route won't give Elena a reply the same evening.

The setup steps are on our [Typeform integration page](/integrations/typeform).

### Rebuild the form in Claritia

This removes one tool between the form and the email, and it's the better route if your Typeform plan is running out of responses. It takes four steps:

1. **Import the questions.** You choose **New form** and paste the Typeform link. Logic, scores and payments don't come over, so you add those again.
2. **Connect HubSpot.** You sign in to HubSpot under **Apps**.
3. **Map the fields.** Each question can fill a HubSpot contact property. Claritia creates a contact or finds the one with that email, and you choose whether a match is updated.
4. **Edit the workflow.** It already has a confirmation to the person and a notice to your team.

For Elena, that looks like this:

:::steps
title: Elena's request, answered the same evening
form | Elena submits your form | One question at a time, if you like
users | HubSpot gets the contact | Ready for the morning
mail | Elena gets your email | The one you wrote last week
:::

The email can be short. This one sets a deadline and asks one useful question:

:::email
from: Your chatbot company
subject: Your quote for Help center chat
Hi Elena, thanks for telling us about your project. We'll send a price for 12,000 messages a month by noon tomorrow.
Which languages do your customers write in? Reply with a list and we'll include each one in the quote.
pop: pen | Filled in from her answers | Name, project and message count
:::

One answer goes to every tool you've switched on. This is the screen where you do it, with a lead that has just gone to three of them:

![Claritia's Integrations screen with HubSpot, Slack and Sheets on, and a lead added to HubSpot and posted in the leads channel](/assets/blog/ui/ui-forms-integrations.webp)

The connection runs from Claritia to HubSpot only. When someone edits a job title in HubSpot, the contact in Claritia stays as it was. The full list of what's sent is on our [HubSpot integration page](/integrations/hubspot).

### What the follow-up workflow can do

- **Branch on an answer:** an if/else step takes up to 10 conditions. Requests above 10,000 messages a month could go to a Slack channel, while smaller ones get a link to the price list.
- **Wait for a reaction:** the workflow can hold for up to 90 days until someone clicks or sends another form, and then choose the next email.
- **Keep office hours:** a delay can end on chosen weekdays at a set time, so the second email doesn't land on Sunday.
- **Show its work:** the run history lists where each person is, and a step that failed has a **Try again** button.
- **Test without sending:** you pick a real contact and see the path they'd take.

Tia, the AI agent, writes the emails from a short description, in the voice she picked up from your website.

### Who should use it

- **Small sales teams on HubSpot Free or Starter** get automatic replies without moving to HubSpot Professional.
- **Marketers** can change the email and the form without asking whoever looks after the CRM.
- **Founders** hear about large requests in Slack and let the workflow answer the rest.

### What Claritia costs, and where it falls short

The 14-day free trial takes 250 submissions and connects to both HubSpot and Typeform. After it, the plans differ like this:

- **Free costs $0.** It takes 100 submissions and 500 emails a month and still works with Typeform, but not with HubSpot.
- **Growth costs $59 a month ($47 a month if you pay yearly).** It adds HubSpot, with 2,500 submissions and 10,000 emails.
- **Pro costs $199 a month, or $159 billed yearly.** It adds follow-up emails from your own domain, with 10,000 submissions.

You can compare the rest on our [pricing page](/pricing).

Typeform's own app is the better choice in some cases:

- **You work from deals.** Claritia's HubSpot connection writes contacts, while Typeform's can also fill companies and deals. In the chatbot example, that's a reason to keep Typeform's app if every request should open a deal.
- **You want HubSpot to control the emails.** Claritia can't start an email from a change in HubSpot, such as a new lifecycle stage. That takes a HubSpot workflow.
- **You rely on Zapier or Make.** Claritia has no app for either yet, only webhooks and an API.

## FAQs about the Typeform HubSpot integration

### Does Typeform integrate with HubSpot?

Yes. There's a native app, built by Typeform and certified by HubSpot. It sends each response as a contact, and it can create or update a company and a deal.

### Is the Typeform HubSpot integration free?

Yes, it's included in every Typeform plan and works with HubSpot Free. The limit is responses: Typeform Free takes 10 a month, and Basic, at $28 a month billed yearly, takes 100.

### Does Typeform update existing HubSpot contacts?

Yes, when the email in the response matches a contact you already have. Map your email question to HubSpot's Email property for this to work.

### Can Typeform create deals in HubSpot?

Yes. You can map questions to deal properties, and one response can create a contact, a company and a deal at the same time.

### Why aren't my Typeform responses showing in HubSpot?

The most common reason is a full response limit, because Typeform then makes your forms private. If you still have responses left, check that HubSpot is connected in the Connect panel and that your email question is mapped.

### What's the best HubSpot form alternative to Typeform?

It depends on what you need after someone submits. Our guide to [HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives) compares 8 form builders on how they connect to HubSpot, what they cost and where they fall short.

## Get started with Claritia

Map your email question first, test with two responses, and check your monthly limit against the leads you expect. Then decide who replies, because that's the part the integration leaves to you.

If you'd like the first reply to send itself, build the form and that email in Claritia before you connect anything. You can also see what the [Typeform connection](/integrations/typeform) does, or compare the other [HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives).

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your quote form and its first email together, free for 14 days.
