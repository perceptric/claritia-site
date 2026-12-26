---
title: "Typeform HubSpot Integration: How to Connect Them (2026)"
description: Set up the Typeform HubSpot integration step by step. See what it sends to HubSpot, which plans you need, how field mapping works, and how to fix problems.
category: Integrations
kind: integration
date: 2026-11-19
---

If you're tired of exporting a CSV every time someone asks what came in from Typeform, you'll want to connect Typeform to HubSpot. The good news is that Typeform has its own HubSpot app, and you can use it on every Typeform plan, including Free, and with HubSpot's free CRM.

Once you've set it up, each response goes straight into HubSpot as a contact. It can fill in a company and a deal for you as well.

Without it, your answers pile up in Typeform until one of you remembers to export them. By then your keen leads have cooled, and whoever calls them never sees what they said.

**By the end of this guide, you'll know:**

- What the integration sends to HubSpot, and what it leaves out
- How to connect the two, map your questions and test it
- How to fix the problems you're most likely to meet

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a lead form that sends a follow-up email the moment someone hits send.

## Key takeaways

- [Typeform](https://www.typeform.com/) has a native [HubSpot](https://www.hubspot.com/) integration, built by Typeform and certified by HubSpot.
- It creates or updates your HubSpot contacts, companies and deals from each response. You map each question to a HubSpot property.
- You can use it on all Typeform plans, including Free, and with HubSpot Free. Typeform Free only takes 10 responses a month, though.
- It sends answers. It doesn't book a meeting or follow up, so you'll need to build anything after submit in HubSpot.
- If you want a follow-up email to start right after your form, [Claritia](/) can take your Typeform answers or replace the form, then send the contact to HubSpot. Both connections start on its Growth plan.

## What the Typeform HubSpot integration does

It turns each of your Typeform responses into records in HubSpot. Typeform built the app, and HubSpot lists it as certified in its marketplace.

Here's what you can expect, based on Typeform's integration page, its HubSpot listing and its pricing page:

- **It fills up to three records.** One response can create or update a contact, a company and a deal.
- **It puts answers where you choose.** You map each question to a HubSpot property, such as first name, email, company or a custom property you made. (A property is HubSpot's word for a field on a record.)
- **It updates people you already know.** Typeform's product notes say a contact is updated when the email matches one in HubSpot. A company is matched on its domain name, and for deals you pick the property that marks a match.
- **It can send your older responses.** Typeform's HubSpot listing says you can send all your data, even answers collected before you set up the integration.

That's a lot of words for something you'll see in one glance once it's running. So let's say you run a small IT support company. (It's made up, but you'll be running it until the end of the page.) Priya, an office manager at a 30-person accounting firm, fills in your "Get a quote" typeform.

:::form
title: Get a quote for IT support
text: Five quick questions, and then we'll call you.
First name | Priya
Work email | priya@example.com
Your company website | accountingfirm.example.com
How many laptops do you need help with? | 30
What's bothering you most? | *Slow laptops* / Security / Someone new is starting
button: Get my quote
note: A sample of the typeform Priya fills in on your site, laid out on one page here.
:::

A moment later, HubSpot has Priya as a contact, her firm as a company, and a deal called "Accounting firm, 30 laptops". You can read all of it before you call her, so you won't have to ask her anything twice.

:::figure contact
title: One response, three records
You get the person, the company and the deal from the same handful of answers.
:::

If you need something the app doesn't do, [Zapier](https://zapier.com/) may cover it for you. Typeform lists Zapier actions such as filling out a HubSpot form, or adding someone to a HubSpot contact list when they finish your typeform.

## What you need for the Typeform HubSpot integration

You need a Typeform account on any plan and a HubSpot account, which can be free. What changes with your Typeform plan is how many responses you can collect:

| Typeform plan | Price yearly | Price monthly | Responses a month | HubSpot integration |
|---|---|---|---|---|
| Free | $0 | $0 | 10 | Yes |
| Basic | $28 a month | $39 a month | 100 | Yes |
| Plus | $56 a month | $79 a month | 1,000 | Yes |
| Business | $91 a month | $129 a month | 10,000 | Yes |

Prices checked November 2026 on [Typeform's pricing page](https://www.typeform.com/pricing/) and HubSpot's marketplace listing.

The response cap is the number to keep an eye on. Ten responses a month will let you test the connection, but they won't carry a real lead form. You can read about each plan in our [Typeform pricing guide](/blog/typeform-pricing).

On the HubSpot side, you're in luck: the marketplace lists every feature of the Typeform app as available with HubSpot Free. Before you start, it helps to have:

- **A HubSpot login** that can connect apps to your account.
- **Your HubSpot properties ready.** If you create any custom ones before you map, they'll show up in the list.
- **An email question in your typeform.** HubSpot contacts are matched by email, so you'll want to make it required.
- **A paid HubSpot plan, if you want automatic follow-up.** Assigning owners or creating tasks after submit uses HubSpot workflows, which need a Professional or Enterprise plan.

That last one is easy to miss, and it stings a little when you find out late. The integration itself is free for you, but the steps that come after it may not be.

![HubSpot workflow Triggers panel with options for manual triggers, AI triggers, events such as a form submission, and filter criteria](/assets/blog/vendor/hubspot-workflow-triggers-01.webp)

*Follow-up after a form starts in HubSpot's workflow triggers, for example when a contact completes a form submission. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/workflows/create-workflows).*

## Step 1: Plan your Typeform and HubSpot fields

You'll be glad you did this one with a cup of coffee before you connected anything. You list each question in your typeform next to the HubSpot property it should fill. It takes a few minutes, and it saves you from stopping halfway through to create a missing property.

You'll also want to note which record each answer belongs to. For your IT support company, the plan might look like this:

| Typeform question | HubSpot record | HubSpot property |
|---|---|---|
| What's your first name? | Contact | First name |
| What's your work email? | Contact | Email |
| What's your company website? | Company | Company domain name |
| How many laptops do you need help with? | Deal | A custom property, such as "Laptops" |
| Hidden field: UTM source | Contact | A custom property, such as "Lead source tag" |

Then you can open HubSpot and check that every property exists. It's easiest to create the missing ones now, while your list is still open in front of you.

![HubSpot Properties settings page with the Select an object menu open on contact properties](/assets/blog/vendor/hubspot-properties-01.webp)

*HubSpot's Properties settings, where you pick contact, company or deal properties and create the ones you're missing. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/properties/create-and-edit-properties).*

## Step 2: Connect HubSpot to Typeform

You make the connection from inside Typeform. If your typeform is already built, it's four small steps:

1. Open your form in Typeform and go to the **Connect** panel.
2. Find HubSpot and select **Connect**.
3. Sign in to HubSpot and pick the account you want to use.
4. Allow Typeform the access it asks for.

You can also connect while you build a new form. In the Create panel, you select **+ Add content** and choose **Create with HubSpot**. Typeform checks that you've connected the right HubSpot account, then maps each new question to a matching HubSpot field as you add it.

***Pro tip:** If you can see more than one HubSpot account when you sign in, such as a test account and the real one, it's worth checking the name before you allow access. It's an easy one to miss, and your leads would land where nobody looks.*

## Step 3: Map Typeform questions to HubSpot properties

Mapping tells Typeform which HubSpot property each answer goes into. For each question, you pick the property from the **Map to** list. Contacts are a good place to begin, and then you can do companies and deals if you use them.

A few habits will save you some cleanup later:

- **Your email question goes to HubSpot's Email property.** New answers then match the contacts you have, so you don't end up with doubles.
- **Your hidden fields can be mapped too.** A UTM source, for example, tells you which ad or post the lead came from.
- **Gray properties are telling you something.** Gray means the question type doesn't fit that kind of property, so you'd pick a different property or change the question.

In your own form, the laptop question is the one to watch. If "Laptops" is a number property and your question is a long text box, the two may not fit. (People will write "about 30, maybe 32 with the new starters".) A number question in Typeform suits it better.

![A HubSpot form with a dropdown field and a radio select field](/assets/blog/vendor/hubspot-property-types-01.webp)

*Dropdown and radio select are two of HubSpot's property field types, and each type takes a different kind of answer. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/properties/property-field-types-in-hubspot).*

## Step 4: Match Typeform answers to HubSpot records

Matching decides if a response updates a record you have or creates a new one. Each kind of record has its own rule:

- **Contacts** match on email.
- **Companies** match on the company domain name.
- **Deals** match on a property you choose, such as the deal name.

If you don't map an email for contacts, you'll need to choose other properties to match on. Typeform has said that with no match properties, you get a new contact each time someone submits.

It sounds like a detail, so think about what happens when Priya comes back to you in the spring to ask about more laptops:

:::compare
left: You didn't map her email
right: You mapped her email
You have two Priyas in HubSpot | You have one Priya
Each one holds half her story | Her new answers sit on top of the old ones
You call and ask what she needed last time | You call and ask how those 30 laptops are doing
:::

Deals need a little more thought from you. If you name every deal "Website lead", they'd all look like the same one, so it helps to choose a property that's different for each piece of work.

## Step 5: Test the Typeform HubSpot integration

Once you've finished and saved the mapping, you can fill in your own typeform with a test email. Then you'd open HubSpot and check that:

- You have a new contact with the right email
- Each mapped answer sits in the right property
- The company and deal exist, if you mapped them

Now you submit again with the same email and one different answer. You should still have one contact, with the new answer on it.

If both tests work, you're ready to share your form. There's one small catch: test responses sent through a published form count toward your monthly limit. On the free plan, that leaves you here:

:::stats
title: Your free Typeform month after testing
10 | responses to start with
2 | used by your tests
8 | left for real people
note: The free plan's monthly limit, from Typeform's pricing page, checked November 2026.
:::

You'll also want to tidy up after yourself, which is easier if you plan for it.

***Pro tip:** A test email you'll recognize makes it easy to find and delete that contact, company and deal when you're done. Otherwise you may end up calling your own test lead.*

## What the Typeform HubSpot integration can't do

It's good at moving your answers from one place to another. Most of what you might miss is about what happens next:

- **It can't book a meeting.** If you want people to pick a time, you'll need a separate scheduler, such as Typeform's own Calendly connection.
- **It doesn't follow up.** You build owner rotation, emails and tasks after submit in HubSpot, and workflows need Professional or higher.
- **It only fills contacts, companies and deals.** The HubSpot listing shows no other record types.
- **It can't map every question.** If a question type doesn't fit a HubSpot property, you'll see that property grayed out.
- **It stops when you hit your cap.** At 100% of your monthly responses, Typeform puts your forms in private mode until the next month or an upgrade. No new leads reach HubSpot in that time.

For your IT support company, the second point matters most. Priya's details are in HubSpot within moments, but nobody writes to her until you open the record or a workflow does it.

:::photo office-evening
note: users | Priya is in HubSpot | Nobody has opened her record yet
Your lead arrives at any hour, and your office keeps its own. (Priya is made up. The feeling probably isn't.)
:::

So before you go live, it's worth agreeing who checks your new contacts and how often.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to write the reply your next lead gets, and see it go out by itself.

## Common problems with the Typeform HubSpot integration

If something's gone wrong, it's most likely the response limit, a missing match or a property that doesn't fit. You can fix each of these without starting over.

### 1. Responses stopped reaching HubSpot

Your response count is the first thing to look at. At your plan's limit, your forms go private and stop collecting, so there's nothing to send. Typeform emails you at 90% and 100%, so you may find those messages waiting in your inbox too.

If you're under the limit, you can open the **Connect** panel and see that HubSpot is still connected.

### 2. Contacts are doubling up

This usually means HubSpot has nothing to match on. You'll probably find one of these:

- Your email question isn't mapped to HubSpot's Email property
- You didn't map an email, and you chose no other properties to match on

It's best to fix the mapping first, so no new doubles come in while you clean up the ones you have.

![A HubSpot contact record with the Actions menu open and Merge highlighted](/assets/blog/vendor/hubspot-contact-merge-01.webp)

*If doubles already got in, the Merge option in a contact's Actions menu combines two records into one. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/records/merge-records).*

### 3. Contacts arrive with blanks

People skipped those questions, and you've surely done the same on someone else's form. Typeform's HubSpot listing suggests making the key ones required.

It's kindest to keep that to the few answers you can't work without. Each required question gives someone one more reason to give up on you.

### 4. A question won't map

Your question and the property are different types. You can change either one, or map the question to a different property. A multiple choice question, for example, suits a dropdown property better than one that expects a date.

### 5. A property isn't in the list

It probably doesn't exist in HubSpot yet. You'd create it there first, then come back to Typeform and reopen the mapping. If it does exist, you may find it belongs to a different record, such as the deal.

### 6. Older responses are missing

Answers from before you connected may not be in HubSpot yet. Typeform's HubSpot listing says you can send those too, so it's worth looking for that option before you export a CSV.

## Claritia as an alternative to the Typeform HubSpot integration

If follow-up is the part you're missing, [Claritia](/) can do that step for you. (It's ours, so we'll be plain about where it falls short as well.) It keeps your forms, follow-up emails and social posts in one place, and from Growth it sends each lead to HubSpot or another CRM.

You can describe your form in a sentence or start from one of 1,000 templates. Claritia writes the follow-up emails in your brand's voice, and they wait for your approval.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

If you're nervous about software writing to your customers, that approval step is for you:

:::window confirm
You see who an email goes to and when, and it waits for your yes. This is Claritia with sample data.
:::

You have two ways to use it with Typeform and HubSpot, both on Growth and up.

### Keep your Typeform and add the follow-up

Your form stays as it is. Each answer comes into Claritia by webhook, which is a message one app sends another the moment something happens. Claritia checks it with your Typeform secret, so you know it's real.

From there, each of your answers can:

- Go on to HubSpot, your sheets, Slack and your email lists
- Start a workflow that sends your follow-up emails

For Priya, the evening now goes a little differently:

:::steps
title: Priya gets an answer while you're at dinner
form | Priya finishes your typeform | Nothing looks different to her
lock | Claritia checks it's real | With your Typeform secret
users | HubSpot gets the contact | Ready for you in the morning
mail | Priya gets your email | The one you approved last week
:::

You'll find the setup steps on our [Typeform integration page](/integrations/typeform).

### Rebuild the form in Claritia

This way, you have one tool less between your form and your email. With HubSpot connected, you get:

- **One contact for each person.** Claritia creates a contact or finds the one with that email, and you choose if a match gets updated.
- **Mapping for every question.** Each one can fill a HubSpot contact property.
- **A record on the timeline.** You see what the lead asked for on the contact in HubSpot.

:::figure build
Five questions don't take long to rebuild, and you'd only be doing it once.
:::

You can see the full list on our [HubSpot integration page](/integrations/hubspot).

### What Claritia costs, and where it falls short

Your 30-day free trial takes 250 submissions, with conditional logic and multi-page forms included. It doesn't connect to HubSpot or Typeform, though. For those you need a paid plan:

- **Growth, $49 a month ($39 yearly):** HubSpot and Typeform answers
- **Pro, $149 a month ($119 yearly):** Follow-up emails from your own domain, plus partial answers

You can compare the rest on our [pricing page](/pricing).

There are good reasons for you to stay with Typeform's own app:

- Claritia's HubSpot connection writes contacts, while Typeform's can also fill companies and deals
- Claritia is newer, with a smaller marketplace, and its Zapier and Make apps aren't listed yet
- It has no built-in meeting booking, so you'd still need a scheduling tool

If you work from deals, as your IT support company does, Typeform's app is the better fit for that part.

## FAQs about the Typeform HubSpot integration

### Does Typeform integrate with HubSpot?

Yes. There's a native app, built by Typeform and certified by HubSpot. It sends each of your responses over as a contact, and it can create or update a company and a deal too.

### Is the Typeform HubSpot integration free?

Yes, it's included in every Typeform plan and works with HubSpot Free. Your limit is responses: Typeform Free takes 10 a month, and Basic, at $28 a month billed yearly, takes 100.

### Does Typeform update existing HubSpot contacts?

Yes, when the email in the response matches a contact you already have. For this to work, you need to map your email question to HubSpot's Email property.

### Can Typeform create deals in HubSpot?

Yes. You can map questions to deal properties, and one response can create a contact, a company and a deal at the same time.

### Why aren't my Typeform responses showing in HubSpot?

The most common reason is a full response limit, because Typeform then puts your forms in private mode. If you still have responses left, you'll want to check that HubSpot is connected in the Connect panel and that your email question is mapped.

### What's the best HubSpot form alternative to Typeform?

It depends on what you need after submit. Our guide to [HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives) compares 8 form builders on how they connect to HubSpot, what they cost and where they fall short for you.

## Get started with Claritia

The bottom line: you'll save yourself the most trouble by mapping your email question first and testing with two responses before you share the form. Once it's live, your monthly limit is the thing to glance at now and then.

After that, you're left with the question of who replies. It doesn't have to be long. Yours could be as plain as this:

:::email
from: Your IT support company
subject: 30 slow laptops, and when we'll call you
Hi Priya, thanks for writing. Thirty slow laptops is no fun for anybody, and it's usually fixable.
One of us will call you tomorrow before noon. If you know roughly how old the laptops are, a quick reply here would help us a lot.
note: A sample follow-up you could write once and send every new lead.
:::

If you'd like an email like that to go out by itself, you can try that part in Claritia before you connect anything.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your quote form and its first email together, free for 30 days.

Would you like to read more first? You can see how Claritia works with [Typeform](/integrations/typeform), or compare the [HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives). Either way, we hope your Priya hears back tonight.
