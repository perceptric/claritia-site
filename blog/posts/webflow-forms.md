---
title: Webflow Forms: How to Add Multi-Step Forms and HubSpot (2026)
description: Learn what a Webflow form can and can't do, then add a multi-step form with logic in one Embed element, or keep your form and send answers to HubSpot.
category: Integrations
kind: integration
date: 2026-11-19
---

If you want your Webflow form to do more than collect a name and a message, you'll need to add something to it. It's usually one app or one snippet of code.

Webflow's own form block is quick to set up. You style it like the rest of your site, and each submission is saved in your site settings and emailed to your team. For a simple contact form, that's all you need.

The trouble starts when the form has a bigger job, like asking ten questions without scaring people off, or getting each lead into HubSpot before the day is over.

**By the end of this guide, you'll know:**

- What Webflow's native form does on each plan, and where it stops
- How to add steps, logic and follow-up emails, with your current form or a new one
- Four ways to send Webflow form answers to HubSpot

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to put a multi-step form with logic on your Webflow site in one Embed element, and send each lead a follow-up email.

## Key takeaways

- [Webflow](https://webflow.com/) forms collect fields on a single page. The free Starter plan allows 50 form submissions per site, and paid site plans allow unlimited submissions.
- Steps, show-if logic and progress bars aren't settings on the form block. Webflow's own integrations directory points to apps and embeds for them.
- You can replace the form with a [Claritia](/) form in one Embed element, with pages, logic and follow-up emails on every plan.
- Or keep your Webflow form: on Growth, Claritia takes Webflow form fills by webhook and follows up on each one.
- To send a Webflow form to HubSpot, use the [HubSpot](https://www.hubspot.com/products/marketing/forms) app for Webflow, HubSpot's tracking code, or a form tool such as Claritia that connects to HubSpot from Growth.

## What are Webflow forms?

Webflow forms are the forms you build with Webflow's own form block. It holds the usual fields: text, email, dropdowns, checkboxes and a submit button.

[Webflow](https://webflow.com/) itself is a visual website builder. Marketing, design and development teams use it to lay out pages on a canvas, manage content in its CMS and publish without filing a ticket for every change. It also hosts the site and has tools for AI, testing and personalization.

[![Webflow homepage](/assets/blog/tools/webflow.webp)](https://webflow.com/)

Webflow's pricing page says each site can:

- Collect form submissions
- Send notification emails, which you can edit
- Export submissions as a CSV file

How many submissions you get depends on the site plan. Prices are per site, checked November 2026.

| Site plan | Price monthly | Price yearly | Form submissions | File uploads in forms |
|---|---|---|---|---|
| Starter | $0 | $0 | 50 per site | No |
| Basic | $25 a month | $15 a month | Unlimited | No |
| Premium | From $39 a month | From $25 a month | Unlimited | Yes, up to 10 MB a file |

Premium costs more as you add bandwidth. Webflow also lists custom code from the Basic plan up, which is easy to miss, and you'll need it to paste in a form from another tool.

## Limits of Webflow forms

Webflow's form block can't split a form into steps, hide questions or follow up with the lead. That's fine for a contact form, and a problem for anything longer.

Picture a five-person video studio with its site on Webflow. (It's made up, but we'll follow it through this guide.) Its project form asks 12 questions, because the team can't quote a job without knowing the budget, the deadline and where the video will run.

Here's what the studio would run into:

- **No steps.** All 12 questions sit on one long page. Webflow's integrations directory lists apps such as Formly and Inputflow that add multi-step flows and progress indicators to the form block.
- **No conditional logic.** Someone who needs editing still sees the questions about filming. Hiding a question or skipping a section takes an app or custom code.
- **A tight free limit.** On Starter, a site gets 50 form submissions. Paid site plans lift the cap.
- **No CRM by default.** Submissions stay in Webflow and your inbox. Getting them into HubSpot takes an app, a tracking script or a webhook.
- **Nothing after submit.** The lead sees a thank-you message, then has to wait for someone to reply.

If none of those bother you, stay with the form block. It's already there, and it's one less tool to look after.

## What you need to add a form to Webflow

Before you open the Designer, it helps to have these ready:

- **A Webflow site on a paid site plan,** if you'll paste code. Custom code starts on Basic.
- **Access to the Webflow Designer** for the page where the form goes.
- **A [Claritia](https://app.tryclaritia.com/signup) account.** The trial is free for 30 days and covers the form, the embed and the follow-up emails.
- **A HubSpot account,** if you want leads to land there. Claritia's HubSpot connection starts on Growth.

If you're on the free Starter plan, sort out the site plan first, since you can't paste the code without it.

## Step 1: Choose between a Webflow form and an embedded form

Decide this first, because it tells you which of the next steps to follow. Either way, the lead ends up in Claritia. You have two choices:

- **Replace it** if you want steps, logic or prices inside the form. You build the form in Claritia and paste one snippet into Webflow. Go to steps 2 and 3.
- **Keep it** if you like your Webflow form as it is. On Growth, its fills come into Claritia by webhook, so they get follow-up emails and reach your CRM the same way. Go to step 4.

The video studio would replace its form, since 12 questions on one page is the thing it wants to fix.

## Step 2: Build a form for Webflow in Claritia

Tell Claritia's AI form builder who the form is for and what you need to learn, and it writes the questions and pages.

The studio might type: "a project inquiry form for a video studio that asks about budget and timeline." If you'd rather start from something finished, there are 1,000 [form templates](/templates) to change.

Then shape the draft:

- **Split it into pages.** Multi-page forms with a progress bar are on every plan, the free trial included. Put the easy questions first, so people have some momentum before you ask about money.
- **Add logic.** Show a question only when an earlier answer calls for it, and skip pages that don't apply. That's on every plan too.
- **Keep the campaign data.** Hidden fields catch the page, the referrer and the UTM tags (the bits on the end of a link that name the campaign).
- **Set up the follow-up.** Each submission can start an email workflow, with waits and branches on the answers.

***Pro tip:** Add a few words under the email field that say why you're asking, such as "so we can send your quote". People share details more easily when they can see what they'll get for it.*

## Step 3: Embed a form in Webflow

You'll copy two lines of code from Claritia and paste them into a Webflow Embed element.

Open the form's Share tab and copy the embed code. It looks like this:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

The version in your Share tab already has your form's ID where this one says FORM_ID.

Next, in the Webflow Designer, drag an Embed element to the spot where the form should go. Paste the code and save. The script loads after the page, so your visitors see your page first and the form right behind it.

The form can sit in the page, or open as a popup, a slide-in, a corner button or a side tab.

![Claritia's share panel with the form link, the embed code and display options](/assets/blog/ui/ui-forms-share.webp)

*The Share tab gives you the form link, the embed code, and a choice of in page, popup, slide in, corner button or side tab.*

## Step 4: Connect an existing Webflow form to Claritia

If you'd rather keep the form you have, skip steps 2 and 3. Your Webflow form stays on the page, and visitors won't notice any change.

Webflow can fire a webhook (an automatic message from one tool to another) each time someone submits. On Growth, Claritia listens for it and treats those fills like its own, so each one:

- Is saved in Claritia
- Syncs to your CRM
- Can start a follow-up email

This route suits a form that's short and already styled the way you like. It won't add steps or logic to the form itself, though, so the video studio's 12-question form would still be one long page.

## Step 5: Connect a Webflow form to HubSpot

On Growth, you connect [HubSpot](/integrations/hubspot) to Claritia by signing in, and each form fill becomes a HubSpot contact. Fills are matched by email, so a repeat visitor updates their old record.

For the studio, that means an inquiry sent on Friday night is in HubSpot with the budget and deadline filled in before anyone opens a laptop.

The same plan also connects to:

- Google Sheets, Airtable and Notion
- Slack and Microsoft Teams
- Email tools like Mailchimp

Webhooks and CSV export work on every plan, the trial included.

## Step 6: Publish and test a Webflow form

Publish your Webflow site, then fill in the form yourself. Use a phone as well as a laptop, since a roomy layout can turn cramped on a small screen.

As you go, check that:

- Each page and skip works with different answers
- The answer shows in Claritia, and in HubSpot if you connected it
- The follow-up email reaches your test inbox

The studio would test twice, once asking for filming and once for editing. If both show the same questions, a rule is missing.

## Ways to send Webflow forms to HubSpot

You have four options. The first three are on Webflow's own HubSpot page, and the fourth uses a separate form tool.

Which one fits depends on how much you care about field mapping, which means matching each question to the right property in HubSpot.

1. **The HubSpot app for Webflow.** Install it from the Webflow Apps Marketplace and map your Webflow form's fields to HubSpot contact properties, or embed a HubSpot form instead. HubSpot's own style settings start on its Starter plans, and styling the form with your own CSS needs Marketing Hub or Content Hub Professional or higher.
2. **HubSpot's tracking code.** Add it in Webflow's site settings and turn on HubSpot's option to capture forms that aren't HubSpot forms. There's no field mapping: answers arrive as single-line text properties.
3. **Webflow's API.** A developer sets up a webhook on form submissions and writes each one to HubSpot through its API. You get full control, but someone has to build and maintain it.
4. **A form tool that connects to HubSpot.** Claritia sends each form fill to HubSpot on Growth, and it can start a follow-up email too. See the [Webflow integration](/integrations/webflow) for the setup.

For most small teams with a form they like, the HubSpot app is the place to start. The fourth way makes more sense when you also want steps, logic or an email that goes out on its own.

***Pro tip:** Before you connect anything, create the HubSpot properties you'll need, such as "Budget" or "Project type". Mapping is much quicker when every question already has somewhere to go.*

## Common problems with Webflow forms

Most of these come down to the site plan or one setting, so they're quick to fix once you know where to look:

- **The embed doesn't show on the live site.** Embeds run on the published site and may not appear in the Designer. Publish first, then check the page and that your site plan includes custom code.
- **Submissions stopped on a free site.** The Starter plan allows 50 form submissions per site. Move to a paid site plan, or send people to a form tool with its own limits.
- **No notification emails.** Check the recipient address in the form settings and your spam folder. Webflow's help center has a full checklist for missing emails.
- **HubSpot fields come in as plain text.** That's how HubSpot's capture of outside forms works. Map fields with the HubSpot app, or use a tool that maps them for you.
- **Files are too big.** Native form uploads need Premium and cap each file at 10 MB. For anything bigger, ask for a link in a text field.
- **Spam fills.** If you use a Claritia form, it has Cloudflare spam protection, a honeypot (a hidden field that only bots fill in) and a rate limit on every plan.

After any fix, send one more test from the live page. It's the quickest way to be sure the problem is gone.

## Tools for Webflow forms

All four work on a Webflow site. They differ in how they get onto your page and what happens after someone submits.

### 1. Claritia

[Claritia](/) suits teams that want the form and the follow-up emails to live in the same place. It covers social posts and campaigns too.

You describe the form in a sentence or start from one of 1,000 templates. Claritia then drafts the follow-up emails to sound like your brand, and they wait for your approval before they go out.

On Webflow, you can paste it into one Embed element or run it behind the form you already have:

- **Every plan:** Pages, logic, the progress bar and a follow-up email workflow.
- **Growth, at $49 a month ($39 billed yearly):** HubSpot, and Webflow form fills by webhook.

It's a newer tool, so there are gaps: its Zapier and Make apps aren't listed yet. It also can't book meetings, so you'd use a scheduling tool next to it.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

### 2. HubSpot forms

[HubSpot forms](https://www.hubspot.com/products/marketing/forms) make sense if HubSpot is already your CRM and you want visitors saved there as contacts without a second tool. The form builder is part of Marketing Hub.

Here's what you get with it:

- A drag-and-drop editor, with templates for newsletter signups, downloads, event registration and more
- Forms you can embed, or publish as their own page
- Follow-up emails or nurture campaigns that start from a submission
- Reports on views, submissions and conversion rate

On Webflow, the HubSpot app embeds these forms or maps your Webflow form to HubSpot. The catch is that HubSpot lists conditional logic and multi-step forms as premium features. Our guide to [HubSpot forms](/blog/hubspot-forms) shows which plan each one needs.

[![HubSpot forms homepage](/assets/blog/tools/hubspot-forms.webp)](https://www.hubspot.com/products/marketing/forms)

### 3. Typeform

[Typeform](https://www.typeform.com/) is a good fit when you want a form or quiz that feels like a chat. Each question can depend on the last answer, and it can draft and brand a form from a written prompt.

A Typeform can also:

- Accept video and audio replies
- Take Stripe payments and book Calendly meetings
- Send answers to tools like HubSpot, Google Sheets and Notion
- Sum up themes and sentiment with AI

Its Webflow app, approved by Webflow, embeds a form without custom code and works on a free Webflow account. For now it supports the standard inline embed only. Typeform's free plan takes 10 responses a month, and Basic costs $28 a month billed yearly.

[![Typeform homepage](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

### 4. Jotform

[Jotform](https://www.jotform.com/) works well for businesses, schools, nonprofits and public agencies that collect more than contact details, such as payments or signatures. You drag fields into place, without code.

There's a lot in the box:

- **Smarter questions:** Conditional logic, prefilled fields, translations and answer piping, which repeats an earlier answer in a later question.
- **Payments:** One-time or recurring, through many gateways.
- **After submit:** Answers can become PDFs or go to CRMs and spreadsheets.
- **Related tools:** Tables, approval workflows, e-signatures and reports.

Jotform has no Webflow Marketplace app, so you paste its embed code into a Code Embed element. Its free plan includes 5 forms and 100 submissions a month, and Bronze costs $34 a month billed yearly.

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

For more tools that give you a form to paste into any site, see our list of [free HTML form builders](/blog/free-html-form-builder).

## FAQs about Webflow forms

### How do I add a form in Webflow?

Open the Add panel in the Designer and drag a form block onto the page. Style it, set where notification emails go, and publish. For steps or logic, paste a form from another tool into an Embed element instead.

### How many form submissions does Webflow allow?

The free Starter plan allows 50 form submissions per site. Basic, Premium and higher site plans allow unlimited form submissions.

### Can Webflow forms have conditional logic?

Not on their own, because the native form block has no show-if rules. You can add logic with an app from Webflow's integrations directory, with custom code, or by embedding a form tool that has it, such as Claritia.

### How do I make a multi-step form in Webflow?

Build the pages in a form tool and embed it. In Claritia, multi-page forms with a progress bar and page skips are on every plan, and the whole form sits in one Embed element.

### How do I send Webflow form submissions to HubSpot?

Use the HubSpot app for Webflow if you want to map your current form's fields. You can also turn on HubSpot's capture of outside forms with its tracking code, or send the form through a tool that connects to HubSpot. Claritia does that on Growth.

### Where do I see Webflow form submissions?

In your site settings, under Forms. You can read each submission there and download them as a CSV file.

## Get started with Claritia

The bottom line: keep Webflow's form block for simple contact forms, and add a form tool once you need steps, logic or a reply that goes out on its own.

A good first project is your longest form. Rebuild it as two or three short pages, paste it into an Embed element on a test page, and see how it feels on your phone.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a multi-step form for your Webflow site that follows up with each lead, free for 30 days.

You can also read about the [Webflow integration](/integrations/webflow) or look through the [form templates](/templates) for one close to yours. Good luck with the new form.
