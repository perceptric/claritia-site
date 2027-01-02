---
title: "HubSpot Forms: How to Create, Embed and Set Up a Form (2027)"
seo_title: HubSpot Forms: How to Create and Embed One (2027)
description: "How to create a HubSpot form, embed it on any site and add a pop-up, plus which HubSpot plan you need for steps, styling and conditional logic in 2027."
category: Integrations
kind: integration
date: 2026-11-19
updated: 2027-01-02
---

You can create a HubSpot form on any plan, including the free one. Go to **Marketing**, then **Forms**, click **Create form**, add your questions and publish. Every submission then creates or updates a contact in your HubSpot CRM.

Two things can hold you up. Steps, styling and conditional logic are paid features, and HubSpot can mark real leads as spam if it doesn't recognize your website's domain.

This guide covers the setup in nine steps, what each plan includes, and how to fix the most common problems.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form with conditional logic and a follow-up email for each lead.

## Key takeaways

- HubSpot forms are included on every plan, and each submission creates or updates a contact.
- Multi-step forms and form styling need a Starter plan. Conditional logic needs Marketing Hub or Content Hub Professional. On Marketing Hub, that plan costs $800 a month billed yearly, plus $3,000 once for onboarding.
- To embed a HubSpot form, publish it, copy the embed code, and add your site's domain to HubSpot's tracking settings so submissions aren't marked as spam.
- New leads usually have no owner, so name the people to notify, and have each of them turn on form alerts in their own settings.
- Pop-up forms are built with HubSpot's CTA tool, which needs Marketing Hub or Content Hub Starter.
- For logic on a smaller budget, form builders such as [Claritia](/) and [Fillout](https://www.fillout.com/) still send your leads to HubSpot.

## What is a HubSpot form?

A HubSpot form is a web form that saves each answer to your HubSpot CRM. You build it in [HubSpot's form builder](https://www.hubspot.com/products/marketing/forms), a drag-and-drop editor with templates and reports on views, submissions and conversion rate.

Each field connects to a property, which is HubSpot's name for a field on a contact or company. When someone submits the form, HubSpot updates their record or creates a new one, so nobody retypes names from an inbox.

You can place the form on a HubSpot page, embed it on any other website, or share it as a standalone page with its own link.

[![HubSpot forms homepage](/assets/blog/tools/hubspot-forms.webp)](https://www.hubspot.com/products/marketing/forms)

This guide follows one illustrative example. You run a payroll software company with eight people. Two of you, Marta and Paul, use HubSpot's free plan, and you want a "Request a demo" form on your website.

## What you need to create a HubSpot form

The free plan and access to your website are enough. Have these ready before you start:

- **A HubSpot account.** The free tools cover up to 2 users.
- **Edit forms permission.** HubSpot requires it before you can create or edit forms.
- **Access to your website.** You'll paste an embed code into a page, or use HubSpot's WordPress plugin.
- **The HubSpot tracking code** on that site, if you want form analytics or pop-ups on pages outside HubSpot.

If someone else manages your website, ask them about the last two today, because that step is the most likely to hold you up.

### What each HubSpot plan includes for forms

Free gives you a plain form, Starter adds steps and styling, and Professional adds logic. The prices below are for Marketing Hub, read on [HubSpot's pricing page](https://www.hubspot.com/pricing/marketing) on December 22, 2026. Most of the form features come from HubSpot's help pages, read again on December 26, 2026.

| Plan | Price | What it adds for forms |
|---|---|---|
| Free | $0, for up to 2 users | Forms, fields tied to CRM properties, hidden fields, thank-you message or redirect, embed code and share link |
| Starter | $20 a seat a month ($7 on a sale for new customers) | Multi-step forms with up to 20 steps, a progress bar, form styling, and pop-ups through the CTA tool |
| Professional | $800 a month billed yearly, or $890 billed monthly on a yearly commitment, with 3 seats | Conditional logic, custom CSS, AI form translation, and links to marketing campaigns |
| Enterprise | $3,600 a month, with 5 seats | Everything in Professional, with more seats, marketing contacts and HubSpot Credits |

The gap between Starter and Professional is the one to plan around:

:::chart
title: Marketing Hub plans, paid by the month
unit: $
Starter, one seat at list price: 20
Professional: 890
Enterprise: 3600
:::

If you'd upgrade for one feature, check these details first:

- **Onboarding fees.** Professional has a required one-time fee of $3,000, and Enterprise has one of $7,000. A first year of Professional billed yearly comes to $12,600.
- **Which Hub you own.** Styling works on Marketing Hub, Content Hub or Service Hub Starter. The progress bar needs Marketing Hub. Conditional logic needs Marketing Hub or Content Hub Professional.
- **Redirects to a scheduling page.** Sending people to one with conditional logic needs Sales Hub or Service Hub Enterprise.

For the payroll company, Free is enough for a first form with five questions. The full setup looks like this:

:::steps
title: The HubSpot form setup, step by step
form | Create it and add fields | Steps 1 and 2
flow | Add steps and logic | Step 3, paid plans
pen | Style it | Step 4, Starter and up
chat | Write the thank-you | Step 5
bell | Set up alerts | Step 6
globe | Publish and embed | Steps 7 and 8
layers | Add a pop-up | Step 9, Starter and up
:::

## Step 1: Create a form in HubSpot

Creating the form takes a few clicks:

1. In HubSpot, go to **Marketing**, then **Forms**. On some accounts, it sits under **More** first.
2. Click **Create form** in the top right.
3. Select the **Form Editor**, then click **Next**.
4. Pick a template and click **Use template**, or choose **Start from blank**.

Start with the closest template, because you can change everything on it later. If your account has more than one brand, choose the right one from your profile menu first.

## Step 2: Add fields to a HubSpot form

Click the **+** icon in the top left, open **Fields**, and drag a field type onto the form. In the **Edit field** panel, connect it to an existing property, or click **Create new property** to make one.

[![HubSpot form editor with the Edit field panel open on Connected property, a property search box and a Create new property button](/assets/blog/vendor/hubspot-form-editor-01.webp)](https://knowledge.hubspot.com/forms/create-and-edit-forms)

The property decides where the answer is stored. A field tied to the company name property can also create or update a company and link it to the contact.

Keep only the questions that change what you do next. The payroll company needs to know who is asking, how many people they pay and what they want help with:

:::form
title: Request a demo
text: We reply by the end of the next working day.
First name | Nadia
Work email | nadia@example.com
Company name | Harbor Lane Software
How big is your team? | Up to 10 people / *11 to 50* / More than 50
What do you need? | A first payroll setup / *A switch from another tool* / Something else
button: Request a demo
:::

Before you build, write the matching property next to each question. Three of these already exist in HubSpot, and two are new:

:::board
title: Where each answer is saved
columns: Question | HubSpot property | Type
First name | First name | Single-line text
Work email | Email | Email
Company name | Company name | Single-line text
How big is your team? | -Team size (new) | Dropdown
What do you need? | -Payroll need (new) | Radio select
pop: list | Two properties to create | The other three are already in HubSpot
:::

Four field rules can catch you out:

- **Email is required by default.** HubSpot needs it to create a contact, and it checks that the address is valid before the form sends.
- **Hidden fields pass a value the visitor doesn't see,** such as a lead source. A required field can't be hidden.
- **Some property types don't work in forms.** These include calculation, rollup, rich text, URL, and date and time picker. For a date, use a date picker property.
- **Phone fields show a country code** based on the visitor's location. You can't hide it on the default phone property, but a custom property can collect the number without one.

***Pro tip:** Search for an existing property before you create one. If one form saves to "Team size" and another to "Number of employees," you'd have to check both every time you build a list.*

## Step 3: Add steps and logic to a HubSpot form

Steps need a Starter plan or higher, and logic needs Professional. Steps make a long form feel shorter, and logic hides the questions that don't apply.

To split a form into steps, hover between two steps in the editor and click the **+** icon. A form can have up to 20 steps. With a Marketing Hub plan, you can also switch on a progress bar that shows a percentage or the number of steps.

[![HubSpot Edit step panel with the Progress bar switch on and format options for percentage, number of steps or no text](/assets/blog/vendor/hubspot-form-editor-02.webp)](https://knowledge.hubspot.com/forms/create-and-edit-forms)

For logic, click the logic icon, then **Add logic**, and build a rule. When an answer matches the rule, the form can:

- Show or hide fields
- Show or hide steps
- Redirect the visitor

Each form can hold up to 200 rules with 10 conditions each. If you see **Skip to step** in the menu, use the show and hide actions in its place, because HubSpot is retiring it.

[![HubSpot Logic panel showing Rule 1 with an If field condition on Event Location set to New York](/assets/blog/vendor/hubspot-form-editor-03.webp)](https://knowledge.hubspot.com/forms/create-and-edit-forms)

With logic, the payroll company could ask each visitor one more useful question without making the form longer for everyone:

:::board
title: Three rules for one form
columns: If they need | Then show | Keep hidden
First payroll setup | +When is your first payday? | Current tool
Switch from another tool | +Which tool do you use now? | First payday
Something else | +Tell us what you need | Both of the above
pop: flow | Logic needs Professional | On Free and Starter, everyone sees every question
:::

Without Professional, keep the form short enough that every question applies to everyone, or use another form tool that sends leads to HubSpot. Two are covered below. If length is the real problem, our guide to [multi-step forms](/blog/multi-step-form) explains when splitting a form helps.

## Step 4: Style a HubSpot form

Styling needs a Starter plan or higher on Marketing Hub, Content Hub or Service Hub. Click the styling icon on the left, then pick a quick style or change the fields, buttons, text, background and progress bar yourself.

[![HubSpot Form styles panel with sections for branding, fields, buttons, paragraph, heading and background](/assets/blog/vendor/hubspot-form-editor-04.webp)](https://knowledge.hubspot.com/forms/create-and-edit-forms)

Begin with the button, because it's the part people look for and it should match the others on your site. For full control with your own CSS, HubSpot offers form developer code on Marketing Hub or Content Hub Professional. The new form editor can't output a form as raw HTML.

## Step 5: Set the HubSpot form thank-you message or redirect

Tell people what happens next as soon as they submit. Click the contents icon, then **On submit**, and choose one of two options:

- **Show a thank-you message**, which you edit in the panel.
- **Redirect** to a HubSpot page, a URL, a meeting link or a payment link.

[![HubSpot form editor with a Form submitted thank-you message selected for editing on the last step](/assets/blog/vendor/hubspot-form-editor-05.webp)](https://knowledge.hubspot.com/forms/create-and-edit-forms)

A good message confirms the request arrived, says when you'll reply, and gives people a way to reach you sooner:

:::compare
left: A message that leaves questions
right: A message that answers them
Thanks for submitting the form. | Thanks, we have your request.
No reply time | Marta or Paul will call you by the end of the next working day.
No other way to reach you | Payday this week? Call us and we'll help today.
:::

To send every lead to a booking page, choose a meeting link here. To send people to different pages based on an answer, you need conditional logic.

## Step 6: Set up HubSpot form notifications

Decide who hears about each submission, or leads will sit in the CRM unseen. Click the settings icon, open the **Submission settings** tab, and choose from these options:

- **Notify contact owner.** Sends an alert to the contact's owner. If the contact has no owner, no alert goes out.
- **Add users to notify.** The people or teams you pick are alerted about every submission.
- **Email domains to block.** You can block a domain, or switch on **Block free email providers** for forms aimed at larger companies.

[![HubSpot form Settings on the Submission settings tab with Notify contact owner and Add users to notify checked](/assets/blog/vendor/hubspot-form-settings-01.webp)](https://knowledge.hubspot.com/forms/set-up-your-form-submission-notifications)

New leads usually don't have an owner yet, so the first option on its own misses the people you most want to hear about. Compare who is alerted when a stranger and an existing customer fill in the same form:

:::board
title: Who gets the alert?
columns: Submission from | Owner only | Owner and users
Nadia, a new lead with no owner | -Nobody | +Marta and Paul
Greg, a customer owned by Paul | +Paul | +Marta and Paul
pop: bell | New leads have no owner | Add people by name
:::

Naming people is half of it. Each person also has to turn on **Form submissions** under **Notifications** in their own HubSpot settings. They must be active users too, so a pending invite won't receive anything.

Use the free-provider block with care, because plenty of small companies still use a Gmail address.

Two settings on the general tab affect your records:

- **Lifecycle stage.** The form sets this stage on new and existing records. HubSpot won't move a record back to an earlier one.
- **Automatically create new contacts from unknown email addresses.** Turn this on if several people fill in the form on the same device. When it's off, HubSpot can match a new email to an earlier visitor's cookie and overwrite that contact.

### How to send a follow-up email after a HubSpot form

Click the automation icon in the form editor, find **Send an email after form submission**, and click **Create this workflow**. You need permission to edit workflows.

The help page doesn't name a plan for this. HubSpot's pricing page lists up to 10 automated actions on Starter, and the full workflows tool needs Professional or Enterprise, so check what your account offers before you count on it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send a first reply to every lead, including the ones who write after hours.

## Step 7: Preview and publish a HubSpot form

Click **Preview** in the top right to see the form on desktop, tablet and phone. You can move through steps and logic, but preview mode doesn't send submissions.

[![HubSpot form preview with the Preview Step menu open to Step 1, Step 2 and Form submitted](/assets/blog/vendor/hubspot-form-editor-06.webp)](https://knowledge.hubspot.com/forms/create-and-edit-forms)

Look for labels that wrap badly on a phone, required fields that some people can't answer, and a thank-you message that still has the default text.

When the form is ready, click **Review and update**, then **Update** at the bottom of the right panel. Do the same after every later edit, including a change to who gets notified, because saved changes don't take effect until you publish them.

## Step 8: Embed a HubSpot form on your website

To put the form on your own site, copy its embed code and paste it into your page. HubSpot shows three choices after you publish:

- **Embed with HubSpot:** place the form on a HubSpot website page, landing page or CTA.
- **Get embed code:** copy the code and paste it into an HTML block on your own site.
- **Copy a share link:** send people to the form on its own page. Anyone with the link can open it.

[![HubSpot Form Published screen with three choices: Embed with HubSpot, Get embed code and Copy a share link](/assets/blog/vendor/hubspot-form-publish-01.webp)](https://knowledge.hubspot.com/forms/create-and-edit-forms)

Put two things in place before you embed on an outside site:

- **Your domain in HubSpot's tracking settings.** HubSpot marks submissions from domains it doesn't know as spam.
- **The HubSpot tracking code on your page.** Without it, you won't see analytics for the form.

On WordPress, HubSpot's plugin handles the tracking code and can insert forms for you. When you publish a change to the form in HubSpot later, the embedded version updates on its own.

Then send one real test from a phone on mobile data, and check every place the lead should appear. The payroll company's first test finds one gap:

:::board
title: One test submission, five checks
columns: Check | Expected | Result
Contact in the CRM | Test name and email | +Created
Team size property | 11 to 50 | +Filled in
Spam submissions | None from your site | +Empty
Alert to Marta | An email in her inbox | +Arrived
Alert to Paul | An email in his inbox | -Missing
pop: bell | Paul's alerts were off | He turns them on in his own settings
:::

## Step 9: Create a pop-up form in HubSpot

Pop-up forms are made with HubSpot's CTA tool. You build the form first, then place it inside a pop-up. This needs Marketing Hub or Content Hub Starter or higher.

1. Go to **Marketing**, then **CTAs**, and click **Create**.
2. Open the **Pop-ups** tab and pick a type: a banner fixed to the top or bottom of the page, a pop-up box, or a slide-in from the corner.
3. Choose a template, then drag in a **Form (New Editor)** module and pick your form. One CTA holds one form, and it can't also hold a meeting module.
4. Turn on **Close after submission** in the form module if the pop-up should close once someone sends it.
5. Set where and when it shows on the **Targeting** tab.
6. Click **Review and publish**, then **Publish now**.

[![HubSpot CTA form module settings with a Choose a form menu and the Close after submission switch turned on](/assets/blog/vendor/hubspot-cta-popup-01.webp)](https://knowledge.hubspot.com/ctas/create-calls-to-action)

For pop-ups on pages outside HubSpot, install the tracking code or the WordPress plugin first.

Timing matters more than the design. HubSpot can show the pop-up on a button click, a page scroll, exit intent (when someone is about to leave), time on the page or a spell of inactivity. If you select several, the first one to happen opens it.

[![HubSpot CTA targeting settings with triggers for button click, page scroll, exit intent, elapsed time and inactivity](/assets/blog/vendor/hubspot-cta-popup-02.webp)](https://knowledge.hubspot.com/ctas/create-calls-to-action)

Match the trigger to what the visitor is doing on each page. For the payroll company, that could mean:

:::board
title: One pop-up form, three pages
columns: Page | Trigger | Why it fits
Prices | #Button click | They asked to see the form
Features | #Page scroll | They've read half the page
Blog posts | #Exit intent | They've finished reading
pop: cal | Show again after 30 days | So regular readers aren't asked every visit
:::

If you're unsure, start with a button click or a scroll. Both wait until someone has shown some interest.

## Common problems with HubSpot forms

Most problems come from a missing setting or a plan limit:

- **Submissions land in spam.** Your site's domain isn't in the tracking settings. Add it and test again.
- **There are no analytics for an embedded form.** The HubSpot tracking code isn't on that page.
- **Logic or styling is locked.** Your plan doesn't include it. Logic needs Professional, and styling needs Starter.
- **Nobody gets an alert.** The contact has no owner, the recipient's own form alerts are off, or the last change wasn't published. HubSpot also skips the alert if the visitor left no email address or has no tracking cookie.

Four more are limits of the tool, so plan around them. We read about the first three in November 2026:

- **You can't cap submissions.** HubSpot has no setting for it. You'd watch the count and take the form down yourself.
- **You can't put a form inside an email.** Link to a page with the form, or use a CTA.
- **You can't edit the built-in error text** in the form tool, such as "Please complete this mandatory field." A developer has to change it with a script.
- **Your own HTML form may not sync.** HubSpot's non-HubSpot forms tool collects plain HTML forms that have an email field and a standard submit button. It skips forms in iframes or single-page apps, ignores hidden fields, and only saves answers to single-line text properties.

You turn on collection for your own HTML forms on the **Non-HubSpot Forms** tab of HubSpot's form settings.

[![HubSpot Forms settings on the Non-HubSpot Forms tab with Collect data from website forms turned on](/assets/blog/vendor/hubspot-non-hubspot-forms-01.webp)](https://knowledge.hubspot.com/forms/use-non-hubspot-forms)

## When to use another form builder with HubSpot

Stay with HubSpot's own forms if they already do what you need. The deciding factor is usually logic:

- **Strong fit for HubSpot forms:** you want a short contact form, you already pay for Marketing Hub Professional, or you prefer to keep everything in one tool.
- **Strong fit for another builder:** you want logic, replies that change with the answer, or more design control on a smaller budget. HubSpot stays your CRM, and the form tool sends each lead there.

This is what a form with logic costs each way:

:::stats
title: A form with logic that sends leads to HubSpot
$0 | on Fillout's free plan, up to 1,000 responses a month
$47 | a month on Claritia Growth, billed yearly
$800 | a month on HubSpot Professional, billed yearly
:::

HubSpot Professional does far more than forms, so this is a fair comparison only if logic is all you need.

### 1. Claritia

[Claritia](/) is an agentic marketing platform, with forms, email, social posts and campaigns. It suits a team that's happy with HubSpot as a CRM and needs logic and a quick reply without paying for Professional. It replaces the form and the first emails, and HubSpot stays the place where contacts, owners and deals live.

[![Claritia homepage](/assets/blog/tools/claritia-home.webp)](/)

**How a Claritia form reaches HubSpot**

1. **Connect HubSpot.** You sign in to HubSpot under **Apps**. This works in the trial and on every paid plan.
2. **Build the form.** You describe it in a sentence, start from one of more than 1,000 templates, or give Tia, the AI agent, a screenshot of your current HubSpot form.
3. **Map the questions.** In the form's settings, you match each question to a HubSpot property, such as company or job title.
4. **Publish and embed it.** You paste two lines of code where the HubSpot embed used to be, or show the form as a popup.
5. **Each submission goes out.** It creates a HubSpot contact, or updates the one with that email. The Claritia workflow starts at the same moment.

The screen below shows a report download form in Claritia. In the chat on the right, Tia confirms that new leads will go to HubSpot and that the team will hear about them in Slack:

![A report download form in Claritia, beside a chat where Tia says each new lead goes to HubSpot and the team hears about it in Slack](/assets/blog/ui/ui-app-forms.webp)

**What it adds to HubSpot's free forms**

- **Logic on every plan:** questions can appear because of an earlier answer, and a choice can skip pages or end the form early. The **Test logic** button shows the path a set of answers takes.
- **Replies that depend on the answer:** the form's workflow can split with if/else branches of up to 10 conditions, wait for days or weeks, and stop to see whether someone clicked.
- **Design from your website:** colors, fonts, buttons and fields are read from your site, and custom CSS works on every plan.
- **More behind the form:** calculations, file uploads up to 20 MB, UTM tags for the first and latest visit, and a bot check.
- **Your HubSpot meeting link:** the thank-you page can show your HubSpot Meetings calendar, so a good lead can book right after the form.

When Nadia picks "A switch from another tool," she gets a different email from someone who is setting up payroll for the first time:

:::email
from: Marta at your payroll company
subject: Moving Harbor Lane Software's payroll
Hi Nadia, thanks for asking about switching your payroll. Paul or I will call you by the end of the next working day to arrange a demo.
To save time on the call, reply with the tool you use now and the date of your next payday.
pop: flow | Chosen by her answer | First-time setups get their own email
:::

**Who benefits most:** marketers on HubSpot Free or Starter who need branching, and salespeople who want to open a contact and find the answers already in the right properties.

**What it costs:** the Free plan has the form, the logic and the follow-up emails, for 100 submissions and 500 emails a month, but it can't connect to HubSpot. Growth adds the [HubSpot integration](/integrations/hubspot) at $59 a month, or $47 billed yearly, with 2,500 submissions and 10,000 emails. Sending follow-ups from your own domain needs Pro, at $199 a month or $159 billed yearly.

**Limits to plan for**

- **The connection goes one way.** Form answers go to HubSpot. If a salesperson corrects a job title there, Claritia doesn't hear about it, and the same goes for lifecycle stages and owners.
- **HubSpot still does the sales work.** Claritia doesn't choose an owner or create a deal from a form. Use HubSpot's own workflows for that, if your plan has them.
- **Two places to unsubscribe.** If you also send marketing email from HubSpot, decide which tool sends what, so people don't get both.

Stay with HubSpot's forms if a short form is enough. Choose Fillout, below, if you want logic and the HubSpot connection for free and don't need the emails.

### 2. Fillout

[Fillout](https://www.fillout.com/) is an online form builder that connects to HubSpot at no cost. Choose it if you want to test logic without paying. The free plan includes the HubSpot integration, logic, payments and 1,000 responses a month. You also get:

- An AI builder that drafts a form from your description
- File uploads and PDF generation on the free plan
- Scheduling forms that sync with Google Calendar or Outlook
- Signatures and login forms, from Starter at $15 a month billed yearly
- A custom domain, on Business at $75 a month billed yearly

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

For six more options, see our list of the [best HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives).

## FAQs about HubSpot forms

### Are HubSpot forms free?

Yes. The free plan lets you create, embed and share forms, and submissions go to your CRM. Steps and styling start on Starter, and conditional logic needs Marketing Hub or Content Hub Professional.

### How do I create a form in HubSpot?

Go to Marketing, then Forms, and click Create form. Pick the Form Editor and a template, add fields tied to properties, then click Review and update to put it live.

### How do I embed a HubSpot form on my website?

Publish it, choose Get embed code, and paste the code into an HTML block on your page. Add your domain to HubSpot's tracking settings first, so real leads aren't marked as spam.

### Can I make a pop-up form in HubSpot?

Yes, with Marketing Hub or Content Hub Starter or higher. Create a banner, pop-up box or slide-in with the CTA tool, then add your form with the Form (New Editor) module.

### Do HubSpot forms have conditional logic?

Yes, on Marketing Hub or Content Hub Professional or Enterprise. Rules can show or hide fields and steps, or send visitors to another page.

### Can I use another form builder with HubSpot?

Yes. Fillout includes HubSpot on its free plan. Claritia has conditional logic on every plan, and on its paid plans it sends each submission to HubSpot as a contact. Changes made in HubSpot don't come back to Claritia.

## Get started with Claritia

A short HubSpot form on the free plan is a good first form. Add your domain to the tracking settings, name the people to notify, and confirm that a test submission reaches your CRM.

Consider a second tool when people leave because the form asks everyone everything, or when leads wait a day or more for a first reply. The [HubSpot integration](/integrations/hubspot) is part of the free trial, so you can try the form, the follow-up email and the HubSpot connection together. Our [form templates](/templates) are ready to edit if you'd like a head start.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that only asks each person what applies to them, and write your first follow-up email today.
