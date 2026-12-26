---
title: Webflow Forms: How to Add Multi-Step Forms and HubSpot (2026)
description: Learn what a Webflow form can and can't do, then add a multi-step form with logic in one Embed element, or keep your form and send answers to HubSpot.
category: Integrations
kind: integration
date: 2026-11-19
---

If you want your Webflow form to do more than collect a name and a message, you'll need to add something to it. It's usually one app or one snippet of code.

Webflow's own form block is quick to set up. You style it like the rest of your site, and each submission is saved in your site settings and emailed to your team. If all you need is a simple contact form, you can stop right there.

The trouble starts when you give your form a bigger job. Maybe you want to ask ten questions without scaring people off, or you'd like each lead in HubSpot before the day is over.

**By the end of this guide, you'll know:**

- What Webflow's native form gives you on each plan, and where it stops
- How you can add steps, logic and follow-up emails, with your current form or a new one
- Four ways to send your Webflow form answers to HubSpot

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to give your Webflow site a multi-step form that follows up with each lead by email.

## Key takeaways

- [Webflow](https://webflow.com/) forms collect fields on a single page. You get 50 form submissions per site on the free Starter plan, and unlimited submissions on paid site plans.
- You won't find steps, show-if logic or progress bars in the form block's settings. Webflow's own integrations directory points you to apps and embeds for them.
- You can replace your form with a [Claritia](/) form in one Embed element, with pages, logic and follow-up emails on every plan.
- Or you can keep your Webflow form: on Growth, Claritia takes your Webflow form fills by webhook and follows up on each one.
- To get your answers into HubSpot, you can use the [HubSpot](https://www.hubspot.com/products/marketing/forms) app for Webflow, HubSpot's tracking code, or a form tool such as Claritia that connects to HubSpot from Growth.

## What are Webflow forms?

Webflow forms are the forms you build with Webflow's own form block. It holds the fields you'd expect: text, email, dropdowns, checkboxes and a submit button.

[Webflow](https://webflow.com/) itself is a visual website builder. If you work in marketing, design or development, you can use it to lay out pages on a canvas, manage your content in its CMS and publish without filing a ticket for every change. It also hosts your site and has tools for AI, testing and personalization.

[![Webflow homepage](/assets/blog/tools/webflow.webp)](https://webflow.com/)

Webflow's pricing page says each of your sites can:

- Collect form submissions
- Send notification emails, which you can edit
- Export submissions as a CSV file

How many submissions you get depends on your site plan. You pay per site, and these prices were checked November 2026.

| Site plan | Price monthly | Price yearly | Form submissions | File uploads in forms |
|---|---|---|---|---|
| Starter | $0 | $0 | 50 per site | No |
| Basic | $25 a month | $15 a month | Unlimited | No |
| Premium | From $39 a month | From $25 a month | Unlimited | Yes, up to 10 MB a file |

Premium costs you more as you add bandwidth. Here's the part that's easy to miss: Webflow lists custom code from the Basic plan up, and you'll need it to paste in a form from another tool.

## Limits of Webflow forms

Webflow's form block can't split your form into steps, hide questions or follow up with your lead. You'll never notice on a contact form. You'll notice quickly on anything longer.

Let's say you run a five-person video studio with your site on Webflow. (It's made up, but it's yours until the end of this guide.) Your project form asks 12 questions, because you can't quote a job without knowing the budget, the deadline and where the video will run.

Then Marcus comes along. He owns a climbing gym, he's already filmed everything himself, and all he wants from you is the editing.

:::chat
Marcus: Hi, I'm halfway down your project form. I only need editing. Do I have to fill in the part about filming days?
You: Oh, sorry about that. You can leave those blank.
Marcus: It says they're required?
note: A sample chat with Marcus, who met all 12 of your questions at once.
:::

Nobody did anything wrong here. You'd just be running into these limits:

- **No steps.** All 12 of your questions sit on one long page. Webflow's integrations directory lists apps such as Formly and Inputflow that add multi-step flows and progress indicators to the form block.
- **No conditional logic.** Someone who needs editing still sees your questions about filming. You'd need an app or custom code to hide a question or skip a section.
- **A tight free limit.** On Starter, your site gets 50 form submissions. Paid site plans lift the cap.
- **No CRM by default.** Your submissions stay in Webflow and your inbox. Getting them into HubSpot takes an app, a tracking script or a webhook.
- **Nothing after submit.** Your lead sees a thank-you message, then has to wait until one of you replies.

If none of those bother you, you're better off staying with the form block. It's already there, and it's one less tool for you to look after.

## What you need to add a form to Webflow

It helps to have a few things ready before you open the Designer, so you don't get stuck halfway with a half-built page:

- **A Webflow site on a paid site plan,** if you'll be pasting code. Custom code starts on Basic.
- **Access to the Webflow Designer** for the page where your form goes.
- **A [Claritia](https://app.tryclaritia.com/signup) account.** Your trial is free for 30 days and covers the form, the embed and the follow-up emails.
- **A HubSpot account,** if you want your leads to land there. Claritia's HubSpot connection starts on Growth.

If you're on the free Starter plan, you'll want to sort out the site plan first, since you can't paste the code without it. (I know, it's a dull first job.)

:::photo camera-hand
note: form | Marcus wants a gym video | Budget and deadline included
You'd probably rather be out filming, so your form should do the asking for you. (The message is made up.)
:::

## Step 1: Choose between a Webflow form and an embedded form

This choice comes first, because it tells you which of the next steps are yours. Either way, your lead ends up in Claritia, and you have two ways to get there:

- **You replace it** if you want steps, logic or prices inside your form. You build the form in Claritia and paste one snippet into Webflow. That's steps 2 and 3.
- **You keep it** if you like your Webflow form as it is. On Growth, its fills come into Claritia by webhook, so your leads get follow-up emails and reach your CRM the same way. That's step 4.

Your video studio would replace its form, since 12 questions on one page is the very thing you want to fix.

## Step 2: Build a form for Webflow in Claritia

You tell Claritia's AI form builder who your form is for and what you need to learn, and it writes the questions and pages for you.

For the studio, you might type: "a project inquiry form for a video studio that asks about budget and timeline." If you'd rather start from something finished, you have 1,000 [form templates](/templates) to change.

You'll get a draft that's close, and then you can shape it:

- **Pages for your questions.** You get multi-page forms with a progress bar on every plan, your free trial included. Easy questions work well up front, so people have some momentum before you ask about money.
- **Logic, so nobody sees what isn't for them.** You can show a question only when an earlier answer calls for it, and skip pages that don't apply. That's on every plan too.
- **Your campaign data.** Hidden fields catch the page, the referrer and the UTM tags (the bits on the end of a link that name the campaign).
- **Your follow-up.** Each submission can start an email workflow, with waits and branches on the answers.

Here's how the first page of your studio's form might look once the 12 questions are spread over three pages:

:::form
title: Tell us about your video
text: Page 1 of 3. The easy ones first.
Your name | Marcus Bell
Work email | marcus@example.com
What do you need? | Filming and editing / *Only editing* / Not sure yet
Where will people watch it? | *Our website* / Social ads / At an event
button: Next
note: A sample first page. Marcus picks "Only editing", so he'll never meet the filming page.
:::

Marcus gets a shorter form, and you still get everything you need from someone who wants the full package.

:::figure logic
title: One answer opens the next question
You write the rule once. After that, each person only sees the questions meant for them.
:::

***Pro tip:** A few words under the email field can say why you're asking, such as "so we can send your quote". You'll find people share their details more easily when they can see what they'll get for it.*

## Step 3: Embed a form in Webflow

This step sounds technical, and it's really just copy and paste: two lines of code from Claritia go into a Webflow Embed element.

You'll find the embed code in your form's Share tab, and it looks like this:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

The version in your Share tab already has your form's ID where this one says FORM_ID.

Next, in the Webflow Designer, you drag an Embed element to the spot where your form should go, paste the code and save. The script loads after the page, so your visitors see your page first and the form right behind it.

Your form can sit in the page, or open as a popup, a slide-in, a corner button or a side tab.

![Claritia's share panel with the form link, the embed code and display options](/assets/blog/ui/ui-forms-share.webp)

*The Share tab gives you the form link, the embed code, and a choice of in page, popup, slide in, corner button or side tab.*

## Step 4: Connect an existing Webflow form to Claritia

If you'd rather keep the form you have, you can forget about steps 2 and 3. Your Webflow form stays on the page, and your visitors won't notice any change.

Webflow can fire a webhook (an automatic message from one tool to another) each time someone submits. On Growth, Claritia listens for it and treats those fills like its own, so each one:

- Is saved in Claritia
- Syncs to your CRM
- Can start a follow-up email

:::figure connect
title: Your form stays where it is
Nothing changes on your page. The answers just have somewhere to go now.
:::

This route suits you if your form is short and already styled the way you like. It won't add steps or logic to the form itself, though, so your studio's 12-question form would still be one long page.

## Step 5: Connect a Webflow form to HubSpot

On Growth, you connect [HubSpot](/integrations/hubspot) to Claritia by signing in, and each form fill becomes a HubSpot contact. Fills are matched by email, so when someone comes back to you, their old record gets updated.

Back at the studio, that means you can close your laptop on Friday and not worry about who's writing in:

:::steps
title: Marcus writes to you on a Friday night
form | Marcus sends the form | From his phone, after the gym closes
save | His answers are saved | With the page he came from
users | HubSpot has a new contact | Budget and deadline already filled in
mail | He hears back from you | While your laptop's still closed
:::

The same plan also connects you to:

- Google Sheets, Airtable and Notion
- Slack and Microsoft Teams
- Email tools like Mailchimp

You get webhooks and CSV export on every plan, the trial included.

## Step 6: Publish and test a Webflow form

Once you've published your Webflow site, you'll want to fill in the form yourself. It's worth doing on your phone as well as your laptop, since a roomy layout can turn cramped on a small screen.

As you go, you can check that:

- Each page and skip works with different answers
- Your answer shows in Claritia, and in HubSpot if you connected it
- The follow-up email reaches your test inbox

That last one is the bit your lead will remember. For Marcus, it could be this short:

:::email
from: Your video studio
subject: Your climbing gym video, and what happens next
Hi Marcus, thanks for telling us about the gym. Editing footage you've already shot is very doable by your deadline.
One of us will watch your clips and send a quote by Tuesday. If you have a video you love the look of, you can reply with the link.
button: See our editing work
note: A sample follow-up. It uses his answers, so he knows you read them.
:::

For your studio, you'd test twice, once asking for filming and once for editing. If you see the same questions both times, a rule is missing.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to turn your longest Webflow form into a few short pages.

## Ways to send Webflow forms to HubSpot

You have four options. The first three are on Webflow's own HubSpot page, and the fourth uses a separate form tool.

Which one fits you depends on how much you care about field mapping, which means matching each question to the right property in HubSpot.

1. **The HubSpot app for Webflow.** You install it from the Webflow Apps Marketplace and map your Webflow form's fields to HubSpot contact properties, or embed a HubSpot form instead. HubSpot's own style settings start on its Starter plans, and styling the form with your own CSS needs Marketing Hub or Content Hub Professional or higher.
2. **HubSpot's tracking code.** You add it in Webflow's site settings and turn on HubSpot's option to capture forms that aren't HubSpot forms. There's no field mapping: your answers arrive as single-line text properties.
3. **Webflow's API.** A developer sets up a webhook on form submissions and writes each one to HubSpot through its API. You get full control, but someone has to build and maintain it.
4. **A form tool that connects to HubSpot.** Claritia sends each form fill to HubSpot on Growth, and it can start a follow-up email too. You'll find the setup on our [Webflow integration](/integrations/webflow) page.

If you're a small team with a form you like, the HubSpot app is probably your best place to start. The fourth way makes more sense when you also want steps, logic or an email that goes out on its own.

:::window tools
You switch on HubSpot once, and the next person who fills in your form is there waiting for you. This is Claritia with sample data.
:::

A little preparation in HubSpot also saves you a lot of clicking later.

***Pro tip:** It's worth creating the HubSpot properties you'll need, such as "Budget" or "Project type", before you connect anything. Mapping is much quicker when every question already has somewhere to go.*

## Common problems with Webflow forms

If your form isn't behaving, take heart. Most of these come down to your site plan or one setting, so they're quick to fix once you know where to look:

- **The embed doesn't show on your live site.** Embeds run on the published site and may not appear in the Designer. You'll need to publish first, then check the page and that your site plan includes custom code.
- **Submissions stopped on your free site.** The Starter plan allows 50 form submissions per site. You can move to a paid site plan, or send people to a form tool with its own limits.
- **You're not getting notification emails.** It's often the recipient address in the form settings, or your spam folder. Webflow's help center has a full checklist for missing emails.
- **Your HubSpot fields come in as plain text.** That's how HubSpot's capture of outside forms works. You can map fields with the HubSpot app, or use a tool that maps them for you.
- **People's files are too big.** Native form uploads need Premium and cap each file at 10 MB. For anything bigger, you could ask for a link in a text field.
- **You're getting spam fills.** If you use a Claritia form, it has Cloudflare spam protection, a honeypot (a hidden field that only bots fill in) and a rate limit on every plan.

Three numbers explain a good half of that list, so they're handy to keep in mind:

:::stats
title: The Webflow limits you're most likely to meet
50 | form submissions on a free Starter site
$15 | a month, billed yearly, for Basic, where custom code starts
10 MB | the largest file a Premium form can take
note: From Webflow's pricing page, checked November 2026.
:::

After any fix, one more test from the live page is the quickest way for you to be sure the problem is gone.

## Tools for Webflow forms

All four of these work on your Webflow site. They differ in how they get onto your page and what happens after someone submits.

### 1. Claritia

It's only fair to say that this one's ours. [Claritia](/) suits you if you want your form and your follow-up emails to live in the same place. It covers social posts and campaigns too.

You describe your form in a sentence or start from one of 1,000 templates. Claritia then drafts follow-up emails that sound like your brand, and they wait for your approval before they go out.

:::window form
You ask for a form, then ask for changes, the way you'd ask a colleague. This is Claritia with sample data.
:::

On Webflow, you can paste it into one Embed element or run it behind the form you already have:

- **Every plan:** Pages, logic, the progress bar and a follow-up email workflow.
- **Growth, at $49 a month ($39 billed yearly):** HubSpot, and your Webflow form fills by webhook.

It's a newer tool, so you'll find gaps: its Zapier and Make apps aren't listed yet. It also can't book meetings, so you'd use a scheduling tool next to it.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

### 2. HubSpot forms

Is HubSpot already your CRM? Then [HubSpot forms](https://www.hubspot.com/products/marketing/forms) save your visitors there as contacts without a second tool. The form builder is part of Marketing Hub.

Here's what you get with it:

- A drag-and-drop editor, with templates for newsletter signups, downloads, event registration and more
- Forms you can embed, or publish as their own page
- Follow-up emails or nurture campaigns that start from a submission
- Reports on views, submissions and conversion rate

On Webflow, the HubSpot app embeds these forms or maps your Webflow form to HubSpot. The catch is that HubSpot lists conditional logic and multi-step forms as premium features, so Marcus might still see your filming questions. Our guide to [HubSpot forms](/blog/hubspot-forms) shows you which plan each one needs.

[![HubSpot forms homepage](/assets/blog/tools/hubspot-forms.webp)](https://www.hubspot.com/products/marketing/forms)

### 3. Typeform

If you'd love your form or quiz to feel like a chat, [Typeform](https://www.typeform.com/) is a good fit. Each question can depend on the last answer, and it can draft and brand a form from your written prompt.

A Typeform can also:

- Accept video and audio replies
- Take Stripe payments and book Calendly meetings
- Send your answers to tools like HubSpot, Google Sheets and Notion
- Sum up themes and sentiment with AI

Its Webflow app, approved by Webflow, embeds your form without custom code and works on a free Webflow account. For now it supports the standard inline embed only. You get 10 responses a month on Typeform's free plan, and Basic costs $28 a month billed yearly.

[![Typeform homepage](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

### 4. Jotform

Maybe you collect more than contact details, such as payments or signatures. [Jotform](https://www.jotform.com/) works well for that, whether you're a business, a school, a nonprofit or a public agency. You drag fields into place, without code.

There's a lot in the box for you:

- **Smarter questions:** Conditional logic, prefilled fields, translations and answer piping, which repeats an earlier answer in a later question.
- **Payments:** One-time or recurring, through many gateways.
- **After submit:** Answers can become PDFs or go to CRMs and spreadsheets.
- **Related tools:** Tables, approval workflows, e-signatures and reports.

Jotform has no Webflow Marketplace app, so you paste its embed code into a Code Embed element. Its free plan includes 5 forms and 100 submissions a month, and Bronze costs $34 a month billed yearly.

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

You've met three prices along the way, so here they are together:

:::chart
title: First paid plan, a month, billed yearly
pick: Claritia Growth
Typeform Basic: 28
Jotform Bronze: 34
Claritia Growth: 39
note: From each company's pricing page. Growth also covers your email and social posts, so you're comparing different-sized boxes.
:::

If you'd like more tools that give you a form to paste into any site, we have a list of [free HTML form builders](/blog/free-html-form-builder).

## FAQs about Webflow forms

### How do I add a form in Webflow?

You open the Add panel in the Designer and drag a form block onto your page. From there you style it, set where notification emails go, and publish. For steps or logic, you'd paste a form from another tool into an Embed element instead.

### How many form submissions does Webflow allow?

You get 50 form submissions per site on the free Starter plan. Basic, Premium and higher site plans give you unlimited form submissions.

### Can Webflow forms have conditional logic?

They can't on their own, because the native form block has no show-if rules. You can add logic with an app from Webflow's integrations directory, with custom code, or by embedding a form tool that has it, such as Claritia.

### How do I make a multi-step form in Webflow?

You build the pages in a form tool and embed it. In Claritia, you get multi-page forms with a progress bar and page skips on every plan, and your whole form sits in one Embed element.

### How do I send Webflow form submissions to HubSpot?

The HubSpot app for Webflow lets you map your current form's fields. You can also turn on HubSpot's capture of outside forms with its tracking code, or send your form through a tool that connects to HubSpot. Claritia does that on Growth.

### Where do I see Webflow form submissions?

They're in your site settings, under Forms. You can read each submission there and download them as a CSV file.

## Get started with Claritia

The bottom line: Webflow's form block is all you need for a simple contact form, and a form tool earns its place once you want steps, logic or a reply that goes out on its own.

Your longest form makes a good first project. You could rebuild it as two or three short pages, paste it into an Embed element on a test page, and see how it feels on your phone.

:::banner picture
title: Would you like a head start on your project form?
text: This client intake template is already split into pages. You can swap in your own questions.
button: Open the client intake form
link: /templates/agency-client-intake
show: /assets/blog/ui/tpl-agency-client-intake-cover.webp
:::

If you'd rather describe what you want in your own words, that works too.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your new form from one sentence and see its first follow-up, free for 30 days.

You can also read about the [Webflow integration](/integrations/webflow) or look through the [form templates](/templates) for one close to yours. Good luck with the new form.
