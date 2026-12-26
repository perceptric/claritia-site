---
title: "HubSpot Forms: How to Create, Embed and Set Up a Form (2026)"
description: "How to create a HubSpot form, embed it on any site and add a pop-up, plus which HubSpot plan you need for steps, styling and conditional logic in 2026."
category: Integrations
kind: integration
date: 2026-11-19
---

If you want every lead from your website to land straight in HubSpot, its own form builder can do that for you, and you can start on the free plan.

Building the form is the easy part. Then the small puzzles start: where the embed code is, why your submissions are landing in spam, and why the logic button is locked for you.

Most of the answers come down to two things: where a setting lives in the form editor, and which HubSpot plan it needs. Once you know both, you'll have a working form in about the time it takes to write its questions.

**By the end of this guide, you'll know:**

- How to create a HubSpot form, embed it on any site and add a pop-up
- Which HubSpot plan you need for steps, styling and conditional logic
- How to fix the problems you're most likely to run into, like submissions marked as spam

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form with conditional logic and a follow-up email for each lead.

## Key takeaways

- You can build HubSpot forms for free on every plan, and each submission creates or updates a contact in your HubSpot CRM.
- Multi-step forms and form styling need a Starter plan. Conditional logic needs Marketing Hub or Content Hub Professional, which starts at $800 a month billed yearly.
- To embed your HubSpot form, you publish it, copy the embed code, and add your site's domain in HubSpot's tracking settings, or your submissions get marked as spam.
- You build pop-up forms with HubSpot's CTA tool, which needs Marketing Hub or Content Hub Starter.
- If you need logic or follow-up emails without a bigger plan, form builders like [Claritia](/) (from Growth) and [Fillout](https://www.fillout.com/) still send your leads to HubSpot.

## What is a HubSpot form?

A HubSpot form is a web form that saves each answer to your HubSpot CRM. You build it in [HubSpot's form builder](https://www.hubspot.com/products/marketing/forms), which is part of Marketing Hub.

What makes it handy is the link between your questions and your records. Each field connects to a contact or company property, so when someone submits, HubSpot creates a record for them or updates the one you have. You'll never have to copy names out of an inbox again.

You can use your HubSpot form in three places:

- On a HubSpot page
- Embedded on any other website
- As a standalone page with its own link

[![HubSpot forms homepage](/assets/blog/tools/hubspot-forms.webp)](https://www.hubspot.com/products/marketing/forms)

The builder is drag and drop, with templates for newsletter signups, downloads, event registration and more. A submission can also trigger a follow-up email or nurture campaign, and you get reports on views, submissions and conversion rate.

:::figure share
You make your form once, and it can live on a HubSpot page, on your own site or behind a link.
:::

To see how the steps fit together, let's say you run an eight-person IT support company that looks after small offices. (It's invented, but it's yours for this guide.) Two of you use HubSpot's free plan, and you want a "Request a call" form on your website.

## What you need to create a HubSpot form

The free plan and access to your website are enough to get you going. It helps to have these ready before you start:

- **A HubSpot account.** You can build and embed a form on the free plan. HubSpot's pricing page lists it as free for up to 2 users.
- **Edit forms permission.** HubSpot requires it before you can create or edit forms.
- **Access to your website.** You'll paste an embed code into a page, or use HubSpot's WordPress plugin.
- **The HubSpot tracking code** on that site, if you want form analytics or pop-ups on pages outside HubSpot.

If someone else looks after your website, it's worth asking them about the last two now. It's the step most likely to hold you up on the day.

### What each HubSpot plan includes for forms

Free gives you a plain form, Starter adds steps and styling, and Professional adds logic. HubSpot doesn't list form features on its pricing page, so this table comes from its knowledge base articles on creating, styling and embedding forms.

You're looking at prices from HubSpot's Marketing Hub pricing page, checked November 2026.

| Plan | Price | What it adds for forms |
|---|---|---|
| Free | $0, for up to 2 users | Forms, fields tied to CRM properties, hidden fields, thank-you message or redirect, embed code and share link |
| Starter | $7 a seat a month billed yearly, or $10 billed monthly, as a new-customer offer (listed at $20) | Multi-step forms with up to 20 steps, a progress bar, form styling, and pop-ups through the CTA tool |
| Professional | $800 a month billed yearly, or $890 monthly on a yearly commitment, with 3 core seats | Conditional logic, CSS through the form developer code, AI form translation, and links to marketing campaigns |
| Enterprise | $3,600 a month, with 5 core seats | Everything in Professional, with more seats, marketing contacts and HubSpot Credits |

You can probably guess what the next picture looks like:

:::chart
title: What each paid Marketing Hub plan costs a month
Starter, one seat at list price: 20
Professional: 890
Enterprise: 3600
note: HubSpot's prices, paid monthly, checked November 2026. Starter is charged for each seat.
:::

That jump from Starter to Professional is a big one. If you'd be upgrading for one feature, the small print deserves a slow read first:

- **Onboarding fees.** Professional has a required one-time onboarding fee of $3,000, and Enterprise has one of $7,000.
- **Hubs matter.** Styling works on Marketing Hub, Content Hub or Service Hub Starter. Conditional logic needs Marketing Hub or Content Hub Professional.
- **Meeting redirects.** If you want conditional logic to send someone to a scheduling page, you need Sales Hub or Service Hub Enterprise.
- **Follow-up emails.** HubSpot's forms FAQ says Professional and Enterprise accounts can use workflows to send an email after a submission.

For your IT company, Free is fine for a first form with four questions.

## Step 1: Create a form in HubSpot

Creating your form takes a few clicks. You're only picking a starting point here, and you can change everything on it later:

1. In HubSpot, go to **Marketing**, then **Forms**. On some accounts, it sits under **More** first.
2. Click **Create form** in the top right.
3. Select the **Form Editor**, then click **Next**.
4. Pick a template and click **Use template**, or choose **Start from blank**.

A template is usually quicker if yours is a common kind of form, like a contact request. Starting from blank makes sense when you already have your questions written down.

If your account has more than one brand, you'll want to pick the brand your form belongs to from your profile menu before you start.

## Step 2: Add fields to a HubSpot form

You click the **+** icon in the top left, open **Fields**, and drag a field type onto the form. In the **Edit field** panel, you connect it to an existing property, or click **Create new property** to make one.

![HubSpot form editor with the Edit field panel open on Connected property, a property search box and a Create new property button](/assets/blog/vendor/hubspot-form-editor-01.webp)

*In the Edit field panel, search for a property to connect the field to, or select Create new property. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/create-and-edit-forms).*

The property decides where your answer is stored. A field tied to the company name property, for example, can create or update a company and link it to the contact.

It's tempting to add everything you're curious about. For your IT company, though, the form could stay this short:

- Name and email
- Company name
- Number of employees
- "What do you need help with?"

That's enough for you to know who's asking and which of you should call back. The rest can wait for the call.

:::form
title: Request a call
text: Tell us a little, and one of us will phone you.
Name | Tom Okafor
Email | tom@example.com
Company name | Riverside Dental
Number of employees | 14
What do you need help with? | *Something is broken* / A new office / Just a question
button: Request a call
note: A sample of your form with Tom's answers in it. He runs a dental practice, and it's not his best morning.
:::

HubSpot also has a few rules about fields that may surprise you:

- **Email is required by default.** HubSpot needs it to create a contact, and it checks the address is valid before the form sends.
- **Hidden fields** pass a value you set without showing the field, which helps you with things like a lead source. A required field can't be hidden.
- **Not every property type works.** You can't use calculation, rollup, rich text, URL and date and time picker properties in forms.
- **Phone fields show a country code** based on your visitor's location. You can't hide it on the default phone property.

***Pro tip:** It's worth searching for an existing property before you create one. Two properties called "Company size" and "Number of employees" will split your answers, and you'll have to check both every time you build a list.*

## Step 3: Add steps and logic to a HubSpot form

You need a Starter plan or higher for steps, and Professional for logic. They solve different problems for you: steps make a long form feel shorter, while logic hides the questions that don't apply.

To split your form into steps, you hover between two steps in the editor and click the **+** icon. You can have up to 20 steps in a form, and Marketing Hub Starter adds an optional progress bar.

![HubSpot Edit step panel with the Progress bar switch on and format options for percentage, number of steps or no text](/assets/blog/vendor/hubspot-form-editor-02.webp)

*The progress bar switch sits in the Edit step panel, where you choose whether it shows a percentage, the step count or no text. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/create-and-edit-forms).*

For logic, you'll need Marketing Hub or Content Hub Professional or Enterprise. You click the logic icon, then **Add logic**, and build a rule. If a field matches a value, your form can:

- Show or hide fields
- Show or hide steps
- Redirect the visitor

You can give each form up to 200 rules with 10 conditions each, which is far more than you'll probably ever need.

![HubSpot Logic panel showing Rule 1 with an If field condition on Event Location set to New York](/assets/blog/vendor/hubspot-form-editor-03.webp)

*A logic rule starts with an If field condition, here an event location that is New York. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/create-and-edit-forms).*

This is where your IT company would get stuck. You'd love to ask "Is anyone unable to work right now?" only when someone picks "Something is broken", and the free plan can't do that.

:::figure logic
title: The question you'd want Tom to see
He says something is broken, so your form asks if anyone's unable to work. Someone planning a new office never sees it.
:::

You have two ways round it. You can keep your form short enough that everyone sees the same questions, or use another form tool that sends leads to HubSpot. You'll find the second one further down, and our guide to [multi-step forms](/blog/multi-step-form) helps if length is your real problem.

## Step 4: Style a HubSpot form

You can restyle your form from Starter up, on Marketing Hub, Content Hub or Service Hub. You click the styling icon on the left, then pick a quick style or change each part yourself:

- Fields and buttons
- Headings and body text
- The background
- The progress bar

![HubSpot Form styles panel with sections for branding, fields, buttons, paragraph, heading and background](/assets/blog/vendor/hubspot-form-editor-04.webp)

*The Form styles panel groups its settings by part of the form, and the defaults apply to every step. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/create-and-edit-forms).*

Your styles apply to all steps at once, so you only have to do this once per form. The button is a good place to begin. It's the part people look for, and it should match the other buttons on your site.

If you need full control with your own CSS, you'll find the form developer code on Marketing Hub or Content Hub Professional. The new editor doesn't offer raw HTML forms.

## Step 5: Set the HubSpot form thank-you message or redirect

You've felt this yourself: you press the button, and for a second you wonder whether it worked. So it's worth deciding what people see right after they submit. You click the contents icon, then **On submit**, and you have two options:

- **Show a thank-you message**, which you can edit in the panel.
- **Redirect** to a HubSpot page, a URL, a meeting link or a payment link.

![HubSpot form editor with a Form submitted thank-you message selected for editing on the last step](/assets/blog/vendor/hubspot-form-editor-05.webp)

*The thank-you message is a text block on the form's last step, and you edit it in place. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/create-and-edit-forms).*

A thank-you message works best when it says what happens next. For your IT company, you might write: "Thanks, we've got it. One of us will call you before the end of the next working day. If your office is down right now, please phone us instead."

To send a new lead to a booking page, you'd pick a meeting link here. Choosing a different page for each answer needs conditional logic, and a redirect to a scheduling page by answer needs Sales Hub or Service Hub Enterprise.

## Step 6: Set up HubSpot form notifications

You'll want somebody to hear about each submission, or your leads will sit in the CRM unseen. You click the settings icon to open the form's settings, and these are the ones you're most likely to change:

- **Notify contact owner.** Sends an alert to the contact's owner. If the contact has no owner, no alert goes out.
- **Add users to notify.** You pick people or teams who get every submission.
- **Email domains to block.** You can block a domain, or switch on **Block free email providers** for B2B forms.
- **Lifecycle stage.** You set the stage for new and existing records. HubSpot won't move a record's stage backwards.
- **Create new contacts from unknown email addresses.** Stops HubSpot from matching a submission to a returning visitor's cookie.

![HubSpot form Settings on the Submission settings tab with Notify contact owner and Add users to notify checked](/assets/blog/vendor/hubspot-form-settings-01.webp)

*Notify contact owner and Add users to notify sit on the Submission settings tab of the form's settings. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/set-up-your-form-submission-notifications).*

Here's the part people often miss. New leads usually don't have an owner yet, so the first setting on its own can miss exactly the people you want to hear about. At your IT company, you'd add both of your HubSpot users under **Add users to notify**.

With that in place, Tom's bad morning goes like this:

:::steps
title: Tom asks for a call at 8:10
form | Tom sends your form | "Something is broken"
users | HubSpot makes a contact | Tom, linked to Riverside Dental
bell | You both get an alert | Even though he has no owner yet
chat | One of you calls him | With his answers on your screen
:::

You'll want to be careful with blocking free email providers, too. Plenty of small offices still use a Gmail address, and you'd be turning them away.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to write a first reply that reaches your lead even when everyone's on the phone.

## Step 7: Preview and publish a HubSpot form

When you click **Preview** in the top right, you see your form on desktop, tablet and phone. You can step through pages and logic, but preview mode doesn't send submissions.

![HubSpot form preview with the Preview Step menu open to Step 1, Step 2 and Form submitted](/assets/blog/vendor/hubspot-form-editor-06.webp)

*In preview, the step menu lets you jump to any step, including the Form submitted screen. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/create-and-edit-forms).*

It's a good moment to look for the small things you can easily miss in the editor:

- Labels that wrap badly on your phone
- A required field that some people can't answer
- A thank-you screen that still has the default text

When it looks right to you, you click **Review and update**, then **Update** at the bottom of the right panel. Your form is now live, and it's ready to go on your site.

## Step 8: Embed a HubSpot form on your website

To put the form on your own site, you copy its embed code and paste it into your page. That's one of three choices HubSpot gives you after you publish:

- **Embed with HubSpot:** You pick a HubSpot website page, landing page or CTA to place the form on.
- **Get embed code:** You copy the code and paste it into an HTML block on your own site.
- **Copy a share link:** You send people to the form on its own page. The link can't be edited, and anyone with it can open the form.

![HubSpot Form Published screen with three choices: Embed with HubSpot, Get embed code and Copy a share link](/assets/blog/vendor/hubspot-form-publish-01.webp)

*The Form Published screen shows each way to share the form once it's live. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/create-and-edit-forms).*

You need two things in place before you embed on an outside site:

- **Your domain in HubSpot's tracking settings.** HubSpot marks submissions from domains it doesn't know as spam.
- **The HubSpot tracking code on your page.** Without it, you won't see analytics for the form.

If you're on WordPress, HubSpot's plugin handles the tracking code and can insert forms for you. When you change the form in HubSpot later, your site picks that up on its own.

***Pro tip:** Once you're live, you can send one real test from your phone on mobile data, then find that contact in HubSpot. It checks the domain setting, the embed and the notification in one go.*

You could be on the sofa for this one, honestly.

:::photo woman-scarf-phone
note: check | Your test came through | Contact made, alert sent
Two minutes on your phone can spare you a week of wondering why nobody's writing. (The message is a made-up example.)
:::

## Step 9: Create a pop-up form in HubSpot

In HubSpot, you make a pop-up form with the CTA tool, and you put a form you've already built inside it. You need Marketing Hub or Content Hub Starter or higher.

1. Go to **Marketing**, then **CTAs**, and click **Create**.
2. Open the **Pop-ups** tab and pick a type: a banner fixed to the page, a pop-up box on a schedule, or a slide-in from the corner.
3. Choose a template, then drag in a **Form (New Editor)** module and pick your form. One CTA holds one form, and it can't hold a meeting module too.
4. Turn on **Close after submission** in the form module if the pop-up should close once someone sends it.
5. Set where and when it shows, then publish.

![HubSpot CTA form module settings with a Choose a form menu and the Close after submission switch turned on](/assets/blog/vendor/hubspot-cta-popup-01.webp)

*In the CTA's form module, pick your form and turn on Close after submission. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/ctas/create-calls-to-action).*

For pop-ups on your pages outside HubSpot, you must have the tracking code or the WordPress plugin installed.

Timing matters more than the design here. You've closed enough badly timed pop-ups to know why. HubSpot lets you show yours on:

- A button click
- A page scroll
- Exit intent, when someone is about to leave
- Time on the page, or a spell of inactivity

![HubSpot CTA targeting settings with triggers for button click, page scroll, exit intent, elapsed time and inactivity](/assets/blog/vendor/hubspot-cta-popup-02.webp)

*The CTA's targeting settings decide when the pop-up shows, such as after a page scroll or a set time on the page. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/ctas/create-calls-to-action).*

If you're not sure, a button click or a scroll is a gentle way to begin. Both wait until someone has shown a bit of interest in you.

## Common problems with HubSpot forms

When your HubSpot form misbehaves, it's usually a missing setting or a plan limit, so you can stop suspecting yourself. The first four each have a clear cause:

- **Your submissions land in spam.** Your site's domain isn't in your tracking settings. You add it and test again.
- **You see no analytics on an embedded form.** The HubSpot tracking code isn't on your page.
- **Your logic or styling options are locked.** Logic needs Marketing Hub or Content Hub Professional, and styling needs a Starter plan.
- **Owners get no alert.** Notify contact owner only works when the contact already has an owner.

The next four are limits of the tool itself, so you'll need a way around them:

- **You want a submission cap.** HubSpot can't limit how many times a form is sent. You'd have to watch the count and unpublish it.
- **You want the form inside an email.** HubSpot doesn't support forms in emails. You can link to a page with the form, or use a CTA.
- **Your own HTML form isn't syncing.** HubSpot's non-HubSpot forms tool only collects plain HTML forms with an email field. It skips forms in iframes or single-page apps, and it ignores hidden fields.
- **The validation text is wrong.** HubSpot doesn't let you edit messages like "Please complete this mandatory field" in the form tool. A developer has to change it for you with a script.

You'll find the switch for collecting your own HTML forms on the Non-HubSpot Forms tab of HubSpot's form settings.

![HubSpot Forms settings on the Non-HubSpot Forms tab with Collect data from website forms turned on](/assets/blog/vendor/hubspot-non-hubspot-forms-01.webp)

*Turn Collect data from website forms on or off here, and choose who gets an email for each collected submission. Image: [HubSpot Knowledge Base](https://knowledge.hubspot.com/forms/use-non-hubspot-forms).*

## When to use another form builder with HubSpot

If HubSpot's own forms already do what you need, you're better off staying with them. They're your simplest choice when:

- A short contact form is all you want
- You already pay for Marketing Hub Professional
- You'd rather keep everything in one tool

Another form builder makes sense when you want logic, follow-up emails or more design on a smaller plan. You keep HubSpot as your CRM, and the form tool sends each lead there. If logic is the part you're missing, here's what it costs you each way:

:::stats
title: A form with logic that sends leads to HubSpot
$0 | on Fillout's free plan, up to 1,000 responses a month
$39 | a month on Claritia Growth, billed yearly
$800 | a month on HubSpot Professional, billed yearly
note: Prices checked November 2026. HubSpot's plan does a great deal more than forms, so it's only a fair match if logic is all you're after.
:::

Two of those are other form builders, and you might like either one.

### 1. Claritia

[Claritia](/) is our own tool, and it suits a team like your IT company: happy with HubSpot as a CRM, and in need of logic and a quick reply without paying for Professional. You build your form there, and each lead goes on to HubSpot.

Your form starts from one sentence or from one of 1,000 templates. Claritia also drafts the follow-up emails in your brand's voice, with waits and branches based on the answers, and they wait for your approval.

So when Tom picks "Something is broken", he can get a different email from someone who's planning a new office:

:::email
from: Your IT support company
subject: We've got your message, Tom
Hi Tom, sorry about your morning. One of us will call you today about the thing that's broken.
If nobody at the practice can work right now, please don't wait for us. You can ring the office and we'll pick up.
note: A sample email for people who say something is broken. You'd write another for everyone else.
:::

You get conditional logic, multi-page forms with a progress bar, hidden fields for UTM tags, and popup embeds on every plan, the free trial included. The [HubSpot integration](/integrations/hubspot) starts on Growth at $49 a month ($39 billed yearly), and it gives you:

- **Contacts without duplicates:** Each fill creates a HubSpot contact or updates the one with that email.
- **Field mapping:** You match each question to a HubSpot property, like company or job title.
- **Timeline:** You see each fill on the contact's timeline in HubSpot.
- **Two-way sync:** Changes flow both ways between Claritia and HubSpot.

:::window sync
You change a job title on one side, and the other side catches up. This is Claritia with sample data.
:::

Pro, at $149 a month ($119 billed yearly), sends those follow-up emails from your own domain. Who gets each lead stays with HubSpot, so its own rules can decide the owner for you.

It's a newer tool with a smaller marketplace, and its Zapier and Make apps aren't listed yet. It doesn't book meetings either, so you'd use HubSpot's meeting links or another scheduling tool next to it.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

### 2. Fillout

If you want HubSpot connected at no cost, [Fillout](https://www.fillout.com/) is a strong pick. Its pricing page lists HubSpot among the integrations on the free plan, which gives you 1,000 responses a month. Paid plans start at $15 a month billed yearly.

You can describe your form for its AI to build, or drag it together yourself. You also get:

- Logic, file uploads, payments and signatures
- Scheduling forms that sync with Google Calendar or Outlook
- PDF generation and workflows
- Login forms, so people can come back and edit past answers
- Custom domains and native integrations

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

If you'd like six more options with prices and how each one connects, we have a list of the [best HubSpot Forms alternatives](/blog/best-hubspot-forms-alternatives).

## FAQs about HubSpot forms

### Are HubSpot forms free?

Yes. The free plan lets you create, embed and share forms, and your submissions go to your CRM. You'd pay for extras: steps and styling start on Starter, and conditional logic on Marketing Hub or Content Hub Professional.

### How do I create a form in HubSpot?

You go to Marketing, then Forms, and click Create form. From there you pick the Form Editor, choose a template or a blank form, and add fields tied to properties. Clicking Review and update puts it live.

### How do I embed a HubSpot form on my website?

You publish it, choose Get embed code, and paste the code into an HTML block on your page. You'll want to add your domain to HubSpot's tracking settings first, so your real leads aren't marked as spam.

### Can I make a pop-up form in HubSpot?

Yes, if you have Marketing Hub or Content Hub Starter or higher. You create a banner, pop-up box or slide-in with the CTA tool, then add your form to it with the Form (New Editor) module.

### Do HubSpot forms have conditional logic?

Yes, on Marketing Hub or Content Hub Professional or Enterprise. Your rules can show or hide fields and steps, or send visitors to another page, and one form can have up to 200 of them.

### Can I use another form builder with HubSpot?

Yes. Fillout includes HubSpot on its free plan. With Claritia, you get conditional logic on every plan, and it sends each fill to HubSpot as a contact from Growth.

## Get started with Claritia

The bottom line: a short HubSpot form on the free plan is a fine way to begin, as long as you add your domain to the tracking settings and check that a test entry reaches your CRM.

You may find that's all you need. It's time for you to look at a second tool when:

- People leave because your form asks everyone everything
- Your leads wait a day or more for a first reply
- The feature you want is locked behind Professional

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that only asks each person what fits them, and send your first follow-up today.

The [HubSpot integration](/integrations/hubspot) starts on Growth, so you can see how the form feels before you connect anything. If you'd like ideas, you're welcome to browse our [form templates](/templates). We hope your next lead gets a quick reply.
