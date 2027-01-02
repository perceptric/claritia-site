---
title: Webflow Forms: How to Add Multi-Step Forms and HubSpot (2027)
seo_title: Webflow Forms With Multi-Step and HubSpot (2027)
description: Learn what a Webflow form can and can't do, then add a multi-step form with logic in one Embed element, or keep your form and send answers to HubSpot.
category: Integrations
kind: integration
date: 2026-11-19
updated: 2027-01-02
---

A Webflow form collects answers on one page, saves each submission in your site settings and emails your team. That is enough for a contact form. Steps, conditional logic, HubSpot and follow-up emails each need an app, a script or another form tool.

The gap shows when a form gets a bigger job. A project inquiry with 12 questions is hard to finish on one long page, and a lead that stays in an inbox may never reach your CRM.

This guide explains what Webflow's form block includes on each plan, shows how to add steps, logic and follow-up emails in six steps, and compares four ways to send answers to HubSpot.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to give your Webflow site a multi-step form that follows up with each lead by email.

## Key takeaways

- [Webflow](https://webflow.com/) forms sit on a single page. The free Starter plan includes 50 form submissions per site, and paid site plans have no limit.
- The form block has no settings for steps, show-if logic or progress bars. Webflow's integrations directory points to apps and embeds for them.
- You can replace the form with a [Claritia](/) form in one Embed element. Pages, logic and follow-up emails are on every plan.
- You can also keep your Webflow form. Claritia receives its submissions by webhook and saves each person as a contact, but automatic follow-ups need a Claritia form.
- To reach HubSpot, use the [HubSpot](https://www.hubspot.com/products/marketing/forms) app for Webflow, HubSpot's tracking code, Webflow's API or a form tool that connects to HubSpot.

## What are Webflow forms?

Webflow forms are forms you build with Webflow's own form block. The block holds the usual fields: text, email, dropdowns, checkboxes and a submit button. You style it like the rest of your page.

[Webflow](https://webflow.com/) itself is a visual website builder with hosting and a CMS. Marketers and designers use it to lay out pages on a canvas and publish without asking a developer for each change.

[![Webflow homepage](/assets/blog/tools/webflow.webp)](https://webflow.com/)

Each site can:

- Collect form submissions
- Send notification emails, which you can edit
- Export submissions as a CSV file

Your site plan sets the limits. You pay for each site separately, and we read these prices on [Webflow's pricing page](https://webflow.com/pricing) on December 26, 2026:

| Site plan | Billed monthly | Billed yearly | Form submissions | File uploads in forms |
|---|---|---|---|---|
| Starter | $0 | $0 | 50 per site | No |
| Basic | $25 a month | $15 a month | Unlimited | No |
| Premium | From $39 a month | From $25 a month | Unlimited | Yes |

Two details aren't on that page today, so we give them as we read them in November 2026. Uploaded files can be up to 10 MB each. Custom code starts on the Basic plan, and you need it to paste in a form from another tool.

## Limits of Webflow forms

Webflow's form block can't split a form into steps, hide questions or follow up with the person who wrote to you. None of that matters on a contact form with three fields. It matters on a longer one.

Here is an example we'll use through the guide. The details are illustrative. A five-person company makes an analytics tool, sets it up for new customers, and has its site on Webflow. Its project form asks 12 questions, because a quote depends on the budget, the deadline and how much old data has to be moved.

Marcus runs operations at an HR software company. His data is already in one database, and he only needs dashboards. This is part of what he finds on the analytics company's form:

:::board
title: The project form, all on one page
columns: Question | Does it apply to Marcus?
What do you need from us? | +Yes, only dashboards
How many tools are you moving from? | -None, but it's required
How much old data is there? | -None, but it's required
When do you need it live? | +Yes
What is your budget? | +Yes
pop: flag | Four of 12 don't apply | He has to guess, or leave
:::

He is running into two of these five limits:

- **No steps.** All 12 questions sit on one page. Apps in Webflow's directory, such as Formly and Inputflow, add multi-step flows and progress indicators to the form block.
- **No conditional logic.** Someone who only needs dashboards still sees questions about moving data. Hiding them takes an app or custom code.
- **A small free limit.** Starter stops at 50 submissions per site.
- **No CRM by default.** Submissions stay in Webflow and your inbox. HubSpot needs an app, a tracking script or a webhook.
- **Nothing after submit.** The lead sees a thank-you message, then waits until someone replies.

If none of these affects you, stay with the form block. It's already part of your site, and it's one less tool to look after.

## What you need to add a form to Webflow

Have these ready before you open the Designer, so you don't stop with a half-built page:

- **A paid site plan,** if you'll paste code. Custom code starts on Basic.
- **Access to the Webflow Designer** for the page where the form goes.
- **A [Claritia](https://app.tryclaritia.com/signup) account.** The trial is free for 14 days and covers the form, the embed and the follow-up emails. After it, the Free plan takes 100 submissions a month.
- **A HubSpot account,** if you want leads to land there. Claritia's HubSpot connection works during the free trial, and then it needs a paid plan.

On the free Starter plan, you can still add a button that links to your Claritia form. To show the form inside the page, upgrade first.

## Step 1: Choose between a Webflow form and an embedded form

Decide this first, because it tells you which steps to follow. Each person is saved in Claritia either way, but only an embedded Claritia form can start a follow-up or send the answers to HubSpot:

| | Replace the form | Keep the form |
|---|---|---|
| Choose it when | You want steps, logic or automatic replies | You like the form as it is |
| What changes on your page | One Embed element | Nothing visitors can see |
| Claritia plan | Any, Free included | Any, Free included |
| Your next step | Steps 2 and 3 | Step 4 |

The analytics company replaces its form, because 12 questions on one page is the problem it wants to fix.

## Step 2: Build a form for Webflow in Claritia

Tell Claritia who the form is for and what you need to learn, and it drafts the questions and pages. The analytics company could type:

> A project inquiry form for an analytics setup that asks about budget and timeline.

You can also start from one of 1,000 [form templates](/templates) and change the questions. Then shape the draft in this order:

1. **Split it into pages.** Put easy questions first, so people have already started when you ask about money. Multi-page forms with a progress bar are on every plan.
2. **Add the logic.** Show a question only when an earlier answer calls for it, and skip pages that don't apply.
3. **Record where people came from.** Hidden fields save the page, the referrer and the UTM tags, which are the parts of a link that name the campaign.
4. **Turn on the follow-up.** Each submission can start an email workflow, with waits and different paths for different answers.

This is the first of the form's three pages:

:::form
title: Tell us about your project
text: Page 1 of 3
Your name | Marcus Bell
Work email | marcus@example.com
What do you need? | Data move and dashboards / *Only dashboards* / Not sure yet
Who will use the dashboards? | *Our whole team* / Managers / Our customers
button: Next
pop: flow | One answer sets the path | "Only dashboards" skips the data page
:::

The third question does the work. It decides whether page 2 appears, so two visitors see two different forms:

:::board
title: What each person is asked
columns: Page | Data move and dashboards | Only dashboards
1. You and your project | 4 questions | 4 questions
2. Tools and old data | 4 questions | -Skipped
3. Budget and deadline | 4 questions | 4 questions
Total | #12 questions | +8 questions
:::

Marcus answers eight questions, and the company still learns everything it needs from someone who wants the full setup.

***Pro tip:** Say why you're asking for an email address, right under the field. "So we can send your quote" is enough, and people share details more easily when they know what they get.*

## Step 3: Embed a form in Webflow

Paste two lines of code from Claritia into a Webflow Embed element. It's a copy and paste job, with no coding.

Open your form's **Share** tab and copy the embed code. It looks like this, with your form's own ID in place of FORM_ID:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

The same tab lets you choose how the form appears: in the page, or as a popup, a slide-in, a corner button or a side tab.

![Claritia's share panel with the form link, the embed code and display options](/assets/blog/ui/ui-forms-share.webp)

Then add it to your site:

1. In the Webflow Designer, drag an **Embed** element to the spot where the form should go.
2. Paste the code and save.
3. Remove the old form block, so visitors don't find two forms.

The script loads after the page, so your content appears first and the form follows.

## Step 4: Connect an existing Webflow form to Claritia

If you kept your form in step 1, skip steps 2 and 3 and start here. Your visitors won't notice a change.

Webflow can send a webhook, an automatic message from one tool to another, each time someone submits a form. Claritia receives it and saves the person as a contact:

:::steps
title: From your Webflow form to a contact
form | Someone submits | On your own Webflow form
link | Webflow sends a webhook | To the address you copied from Claritia
users | The person is saved | With the answers that match a contact field
mail | You can write to them | In your next email campaign
:::

A submission that arrives this way doesn't start a workflow by itself and isn't passed on to your CRM. You can add the person to a list, and a workflow can start from that. If every lead should get a reply within minutes, replace the form instead.

This route suits a short form that already looks the way you want. It adds nothing to the form itself, so the analytics company's 12 questions would still sit on one long page.

## Step 5: Connect a Webflow form to HubSpot

From Growth, or in the free trial, connect [HubSpot](/integrations/hubspot) to Claritia by signing in. Each submission of your embedded form then becomes a HubSpot contact. If you kept your own Webflow form, use one of the other [ways to send it to HubSpot](#ways-to-send-webflow-forms-to-hubspot).

Contacts are matched by email. When someone writes to you again, HubSpot updates the existing record. This is what the analytics company sees after Marcus sends his form on a Friday night:

:::board
title: Marcus Bell in HubSpot
columns: Property | Value
Email | marcus@example.com
Project type | #Only dashboards
Budget | $4,000
Deadline | March 12
Page | /dashboards
pop: users | One record per person | His next request updates this contact
:::

Google Sheets, Airtable, Notion, Slack, Microsoft Teams and email tools such as Mailchimp connect on every plan, the Free one included. So do webhooks, and you can export a CSV.

## Step 6: Publish and test a Webflow form

Publish your Webflow site, then fill in the form yourself on the live page. Use your phone as well as your laptop, because a layout that looks roomy on a big screen can be cramped on a small one.

Send one test for each path through the form. The analytics company sends two, one asking for the full setup and one for dashboards only:

:::board
title: Two test entries
columns: Check | Full setup test | Dashboards test
Questions shown | +12 | +8
Answers in Claritia | +Saved | +Saved
Contact in HubSpot | +Created | +Created
Follow-up email | +Arrived | -Not yet
pop: search | One thing to fix | The dashboards path has no email
:::

If both tests show the same questions, a rule is missing. If an email doesn't arrive, check the spam folder and then that path in the workflow.

The follow-up is the part your lead remembers, so read it as they would. This is the one for people who only need dashboards:

:::email
from: Your analytics team
subject: Your dashboard request, and what happens next
Hi Marcus, thanks for telling us about your project. Since your data is already in one place, the next thing we need is a look at the reports you use today.
Reply with a few screenshots of them, and one of us will send you a quote by Tuesday.
button: See example dashboards
:::

Once both tests come back clean, share the page with real visitors.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to turn your longest Webflow form into a few short pages.

## Ways to send Webflow forms to HubSpot

There are four ways. The first three are on Webflow's own HubSpot page, and the fourth uses a separate form tool. Choose by how much control you need over field mapping, which means matching each question to the right HubSpot property.

1. **The HubSpot app for Webflow.** Install it from the Webflow Apps Marketplace and map your form's fields to HubSpot contact properties, or embed a HubSpot form instead. HubSpot's own style settings start on its Starter plans. Your own CSS needs Marketing Hub or Content Hub Professional.
2. **HubSpot's tracking code.** Add it in Webflow's site settings, then turn on HubSpot's option to collect data from website forms. It's quick to set up, and HubSpot does the matching.
3. **Webflow's API.** A developer sets up a webhook for form submissions and writes each one to HubSpot through its API. You get full control, and someone has to maintain it.
4. **A form tool that connects to HubSpot.** Claritia does this on every paid plan and can start a follow-up email too. The setup is on our [Webflow integration](/integrations/webflow) page.

If you're happy with your form, start with the HubSpot app. Choose the fourth way when you also want steps, logic or an automatic reply.

Be careful with the tracking code, because it can lose answers without telling you. [HubSpot's help page](https://knowledge.hubspot.com/forms/use-non-hubspot-forms), read on December 26, 2026, says you can't map these fields by hand. HubSpot matches them by name or label, and only to properties of the single-line text type. Anything else stays in the form submission and never reaches the contact:

:::board
title: What the tracking code saves
columns: Webflow field | HubSpot property | On the contact?
Company | Single-line text | +Saved
Budget | Dropdown | -Missing
Tools to move | None with that name | -Missing
pop: flag | Two answers left behind | Both need a matching text property
:::

***Pro tip:** Create the HubSpot properties you need, such as "Budget" or "Project type", before you connect anything. For the tracking code, make them single-line text and give them the same names as your form fields.*

## Common problems with Webflow forms

Most problems come down to your site plan or one setting. Find yours here:

- **The embed doesn't show.** Embeds run on the published site and may not appear in the Designer. Publish first, then check that your site plan includes custom code.
- **Submissions stopped on a free site.** Starter allows 50 per site. Move to a paid site plan, or link to a form tool with its own limits.
- **Notification emails don't arrive.** Check the recipient address in the form settings, then your spam folder. Webflow's help center has a full checklist.
- **Answers are missing in HubSpot.** The tracking code only fills single-line text properties with a matching name. Map the fields with the HubSpot app, or use a tool that maps them for you.
- **HubSpot shows incomplete submissions.** The tracking code records every click on the submit button, even when a required field is empty.
- **Files are too big.** Uploads need Premium, with a limit of 10 MB a file. For larger files, ask for a link in a text field.
- **You get spam.** Claritia forms have Cloudflare spam protection, a rate limit and a honeypot, a hidden field that only bots fill in. All three are on every plan.

After any fix, send one more test from the live page.

## Tools for Webflow forms

All four of these tools work on a Webflow site. They differ in how they get onto your page and in what happens after someone submits. Their prices were read on December 22, 2026, except Claritia's, which were checked on January 2, 2027.

### 1. Claritia

[Claritia](/) is an agentic marketing platform with a form builder whose forms embed in a Webflow page. It also covers email, social posts and campaigns. It suits you if the form and its follow-up emails should live in one place, and if you need steps or logic that Webflow's form block doesn't have.

[![Claritia homepage](/assets/blog/tools/claritia-home.webp)](/)

**How it fits a Webflow site:** you give Claritia your website's address, and it reads the home page and one more page for your colors, fonts, buttons and fields. Every form starts with that style, so an embedded form doesn't look borrowed. You can adjust it with custom CSS:

![The colors, font, buttons and field style Claritia picked up from a website before making a form](/assets/blog/ui/ui-forms-read-from-acme-com.webp)

**What you get on your Webflow pages:**

- **Steps and logic:** pages with a progress bar, questions that depend on an earlier answer, and skips to a later page or an early ending.
- **Prices worked out on the page:** a calculation can turn the number of dashboards into an estimate. From Growth, the form can take a one-time deposit through Stripe, PayPal or Square.
- **Popups without a second tool:** the same form can open as a popup, a slider, a side tab or a sticky bar. It opens on a click, after 10 or 30 seconds, or on exit intent.
- **A reply for each kind of request:** the form's workflow confirms the request and tells your team. Longer waits, branches by answer and Slack alerts can go under that.
- **Larger files:** uploads can be up to 20 MB, and people can save a form with several pages and return within 30 days.

**Who benefits most:** agencies and freelancers who build in Webflow and want one form setup for each client, and marketers who can edit a page but don't want to write code. Each client brand needs its own workspace and plan.

**What it costs:** the Free plan has everything above except payments, for 100 submissions and 500 emails a month, with a Claritia badge. Growth removes the badge and adds HubSpot and other CRMs, with 2,500 submissions and 10,000 emails, for $59 a month, or $47 billed yearly. The 14-day trial takes 250 submissions.

**Limits:** you edit and style the form in Claritia, so it's a second place to update when your site's design changes. Popups can't be limited to certain pages from Claritia's settings, and there's no scroll trigger. Answers go to HubSpot one way, and changes there don't come back.

**Look elsewhere if** a contact form with three fields is all you need. Webflow's form block does that already. Choose HubSpot forms if you'd rather have the form inside your CRM, or Jotform if you want a large template library.

### 2. HubSpot forms

[HubSpot forms](https://www.hubspot.com/products/marketing/forms) is the form builder in HubSpot's Marketing Hub. If HubSpot is already your CRM, it saves visitors as contacts without a second tool.

[![HubSpot forms homepage](/assets/blog/tools/hubspot-forms.webp)](https://www.hubspot.com/products/marketing/forms)

It includes:

- A drag-and-drop editor, with templates for newsletter sign-ups, downloads and event registration
- Forms you can embed, or publish as their own page
- Follow-up emails that start from a submission
- Reports on views, submissions and conversion rate

On Webflow, the HubSpot app embeds these forms or maps your Webflow form to HubSpot.

**Look elsewhere if** you need logic on a small budget. HubSpot's multi-step forms need a Starter plan, and conditional logic needs Marketing Hub or Content Hub Professional. Marketing Hub Professional is $800 a month billed yearly, plus $3,000 for onboarding. Our guide to [HubSpot forms](/blog/hubspot-forms) lists what each plan includes.

### 3. Typeform

[Typeform](https://www.typeform.com/) is an online form builder for forms and quizzes that ask one question at a time, like a chat. Each question can depend on the last answer, and it can draft a form from a written prompt.

[![Typeform homepage](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

A Typeform can also:

- Accept video and audio replies
- Take Stripe payments and book Calendly meetings
- Send answers to tools such as HubSpot, Google Sheets and Notion
- Sum up themes and sentiment with AI

Its Webflow app adds the form without custom code and works on a free Webflow account, which makes it the easiest embed for a Starter site.

**Look elsewhere if** you expect many replies or want a popup. The free plan stops at 10 responses a month, and Basic costs $28 a month billed yearly for 100. The app supports the standard inline embed only.

### 4. Jotform

[Jotform](https://www.jotform.com/) is a form builder for collecting more than contact details, such as payments, signatures and documents. It suits teams that run many kinds of form.

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

- **Smarter questions:** conditional logic, prefilled fields, translations and answer piping, which repeats an earlier answer in a later question.
- **Payments:** one-time or recurring, through many gateways.
- **After submit:** PDFs made from answers, and connections to CRMs and spreadsheets.
- **Related tools:** tables, approval workflows, e-signatures and reports.

The free plan includes 5 forms and 100 submissions a month. Bronze costs $34 a month billed yearly, for 25 forms and 1,000 submissions.

**Look elsewhere if** you want an app. Jotform has none in the Webflow Marketplace, so you paste its code into a Code Embed element, which needs a paid site plan.

This chart compares the first paid plan of the three standalone tools. Claritia costs the most of the three and also covers email campaigns and social posts, so it's better value only if you'll use those too:

:::chart
title: First paid plan, a month, billed yearly
unit: $
pick: Claritia Growth
Typeform Basic: 28
Jotform Bronze: 34
Claritia Growth: 47
:::

For more tools that work on any site, see our list of [free HTML form builders](/blog/best-free-html-form-builders).

## FAQs about Webflow forms

### How do I add a form in Webflow?

Open the Add panel in the Designer and drag a form block onto your page. Style it, set where notification emails go, and publish. For steps or logic, paste a form from another tool into an Embed element instead.

### How many form submissions does Webflow allow?

The free Starter plan allows 50 form submissions per site. Basic and Premium site plans include unlimited submissions.

### Can Webflow forms have conditional logic?

The form block has no show-if rules of its own. You can add logic with an app from Webflow's integrations directory, with custom code, or by embedding a form tool that has it, such as Claritia.

### How do I make a multi-step form in Webflow?

Build the pages in a form tool and embed the finished form in one Embed element. Claritia has multi-page forms, a progress bar and page skips on every plan. Apps in Webflow's directory can add steps to the native form block.

### How do I send Webflow form submissions to HubSpot?

Install the HubSpot app for Webflow and map your form's fields. You can also use HubSpot's tracking code, which matches fields by name, or a form tool that connects to HubSpot. Claritia connects on every paid plan.

### Where do I see Webflow form submissions?

They're in your site settings, under Forms. You can read each submission there and download them all as a CSV file.

## Get started with Claritia

Keep Webflow's form block for simple contact forms. Use a form tool once you need steps, logic or an automatic reply.

Your longest form is the best one to start with. Rebuild it as two or three short pages, paste it into an Embed element on a test page, and fill it in on your phone before it goes on the live page.

:::banner picture
title: Start from a finished project form
text: This client intake template is already split into pages. Remove the questions you don't need and add your own.
button: Open the client intake form
link: /templates/agency-client-intake
show: /assets/blog/ui/tpl-agency-client-intake-cover.webp
:::

You can also describe the form in your own words and let Claritia draft it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your new form from one sentence and see its first follow-up, free for 14 days.

The [Webflow integration](/integrations/webflow) page has the setup in short, and there are more [form templates](/templates) for other kinds of project.
