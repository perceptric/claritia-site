---
title: Framer Forms: How to Add One and Send Leads to Your CRM (2027)
description: Framer's own form is great for a contact page. See what it can do, where answers can go, and how to embed a form with steps, logic and follow-up emails.
category: Integrations
kind: integration
date: 2027-07-02
---

Framer has its own form, and for a contact page or a newsletter box it's usually all you need. It looks exactly how you want, and it can send answers to your inbox, a Google Sheet or a webhook.

You'll want to embed a form from another tool when the questions should change from person to person, when you'd like to take a payment, or when each lead should land in your CRM and get an email back. Many sites end up with one of each, and that works nicely.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form for your Framer site that answers people while you're designing.

## Key takeaways

- Framer's form has more than ten input types, and you can design every state, from the empty box to the error message.
- Answers go to email, Google Sheets or a webhook. We found no built-in HubSpot or Salesforce connection on Framer's forms or pricing pages.
- To reach a CRM from a Framer form, you'll need a tool in the middle that catches the webhook.
- An embedded form takes two lines of code and an Embed component.
- You need a paid Framer plan for your own domain, from $10 a month at the yearly price.

## Should you use a Framer form or an embedded form?

| What you need | Framer's form | An embedded form |
|---|---|---|
| Name, email and message | Yes | Yes, though it's more than you need |
| A design that matches to the pixel | Yes, this is its strength | Close, within the tool's styles |
| Answers by email or in Google Sheets | Yes | Depends on the tool |
| Questions that change with the answers | Not listed on the pages we read | Common |
| Several steps with a progress bar | Not listed | Common |
| Payments inside the form | Not listed | On some tools |
| Contacts sent to a CRM | Through a webhook and another tool | Often built in |
| An email back to the person | Not listed | On some tools |

"Not listed" means exactly that. We read Framer's [forms announcement](https://www.framer.com/updates/forms) and its [pricing page](https://www.framer.com/pricing) on December 22, 2026, and Framer adds features often. If one of those rows decides it for you, take a quick look in your own project first.

## What can Framer forms do?

The best part is control. In many form tools you choose a theme and change the colors. In Framer you draw the form the same way you draw the rest of the page.

**Input types.** You get text, long text, email, number, phone, web address, date and time, plus checkboxes, radio buttons and dropdowns.

**States.** You can design how a box looks when someone clicks into it, ticks it or makes a mistake, and write your own error messages. A friendly "That email looks a bit short" is much kinder than a red outline.

**After they submit.** You can send people to another page, open an overlay or change the button itself.

**Safety.** Spam protection and rate limiting are included. Rate limiting means one visitor can't send the form hundreds of times in a row. There's also a fallback email.

**Reuse.** Forms can be components, so the footer form on every page can be the same one. Change it once and it updates everywhere.

[![Framer home page](/assets/blog/tools/framer.webp)](https://www.framer.com/)

## How to add a form in Framer

We're describing these in general terms, because the pages we read explain what the form does and don't list each click. Labels in your version may be a little different.

1. **Insert a form.** Framer keeps its input components in the Insert menu.
2. **Keep the fields few.** For a contact page, start with name, email and one open question. You can always ask for more in your reply.
3. **Style the inputs,** including what they look like when selected and when there's an error.
4. **Choose where answers go:** an email address, a Google Sheet or a webhook. For email, you can set the recipient, the name, the subject and the text.
5. **Decide what people see next.** A thank-you page is worth the extra minute, because you can use it to say when you'll reply.
6. **Publish and test on the live site,** from your phone as well as your laptop.

A small tip for step 4: put the page name in the subject line, such as "Contact form, pricing page." When three forms email the same inbox, you'll know where each one came from.

## How to get Framer leads into a CRM

There are two roads, and the right one depends on how attached you are to the form you've drawn.

### 1. Send Framer form leads with a webhook

A webhook is a message one app sends to another the moment something happens. Framer can send one for each answer. Your CRM needs that message in its own format, though, so a tool like Zapier usually sits in between and does the translating.

You'd set up three things: a webhook address in the middle tool, that address in your Framer form, and a step that creates the contact in your CRM. Webhooks start on [Zapier's](https://zapier.com/pricing) Professional plan, which begins at $19.99 a month billed yearly.

It works well once it's running. Keep in mind that it's one more service to look after. If you rename a field in Framer, check the middle step too.

### 2. Embed a form in Framer

Here the form tool sends the contact itself, so there's nothing in the middle. You give up a little design freedom in return.

This is how it goes with [Claritia](/):

1. Describe the form in a sentence, or start from a template.
2. Open the form's Share options, pick how it should show, and copy the snippet.
3. In Framer, add an **Embed** component where the form should sit and paste the snippet in.
4. Publish your site and send yourself a test.

The snippet has two parts, and yours will already have the right form ID:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

The script loads after the page does, so your visitors see your design first. It can sit in the page, open as a popup, slide in or wait behind a tab at the side.

![The share panel for a Claritia form, with a link, the embed code and a row of display choices](/assets/blog/ui/ui-forms-share.webp)

*Pick how the form shows, then copy the code. The web address and form name are sample data.*

Then connect your CRM once. HubSpot and ten other CRMs are included from Growth, at $49 a month or $39 billed yearly. Salesforce is on Scale, at $399 or $319 billed yearly. Logic, multiple pages and embeds are on every plan. Follow-up emails are too, and writing them in your own words starts on Growth.

## What is an example of forms on a Framer site?

Picture a small architecture studio with a beautiful Framer site and two very different kinds of visitor.

**The footer form** says "Ask us anything." It has three boxes and sends an email to the studio. That's Framer's own form, styled to match the typeface they spent a week choosing.

**The project page** needs more. A family adding a bedroom and a developer planning 40 apartments shouldn't get the same questions. So this one is embedded, and it goes like this:

| Page | Question | What happens |
|---|---|---|
| 1 | What are you planning? (an addition, a new house, several homes, something else) | Decides which questions come next |
| 2, for homes | Do you own the property? Any drawings or photos? | Files are attached to the lead |
| 2, for developers | How many homes, and where's the site? | The studio gets a Slack message right away |
| 3 | When would you like to start? What's the rough budget? | Saved to the contact |
| 4 | Name, email and phone | The contact goes to HubSpot |

Asking for contact details last is deliberate. By page four, people have described something they care about, and they're more willing to say who they are.

The family then gets an email that explains how a first visit works. The developer gets a call. If you'd like to plan your own version, our guide to [multi-step forms](/blog/multi-step-form) goes deeper into page order.

### What is an example of a follow-up email after a Framer form?

> **Subject:** Your home addition, and what happens next
>
> Hi {first name},
>
> Thank you for telling us about your home. We've read what you sent, and here's how it usually goes from here.
>
> First we'll look at your photos and check the location. Then we'll suggest a time to visit, which takes about an hour and doesn't commit you to anything.
>
> While you wait, walk through the house and note what annoys you each day. Those notes are often more useful than a floor plan.
>
> Warmly,
> {your name}

You write it once and approve it, and then it goes out within moments of each request.

## How much do Framer forms cost?

Embeds and forms don't have their own line on Framer's pricing page, and it doesn't mention a cap on submissions. These are the parts that will affect you:

| Framer plan | Price a month, yearly billing | Pages | Bandwidth |
|---|---|---|---|
| Free | $0 | 1,000 | 5 GB |
| Basic | $10 | 30 | 50 GB |
| Pro | $30 | 150 | 100 GB |

Framer describes the free plan as ideal for non-commercial use, and it runs on a Framer address. For a business, that points to Basic or Pro. Each extra person who edits the site costs $20 a month.

There's also an add-on for testing two versions of a page and following visitors from view to submit. It's $50 for each 500,000 events, and it's listed for Pro. A submission through a tracked form counts as one event.

## What should you check before you publish a Framer form?

Whichever form you choose, run through this list. Each line is something that's easy to miss on a big screen.

- The form fits on a phone without sideways scrolling, and the keyboard doesn't cover the button.
- You can move through every box with the Tab key.
- Error messages say what to fix.
- The thank-you message says when you'll reply.
- Your privacy page is linked near the button.
- A test answer arrived everywhere it should: inbox, sheet, CRM.
- If the form is embedded, it still looks right on your smallest and widest page layouts.

## FAQs about Framer forms

### Does Framer have forms?

Yes. Framer has its own form with more than ten input types, custom styling, spam protection and a choice of where answers go.

### Can Framer forms send to HubSpot?

We found no direct connection on Framer's forms or pricing pages. You can send answers through a webhook and a tool like Zapier, or embed a form that connects to HubSpot by itself.

### Are Framer forms free?

The pricing page doesn't list forms as an extra or say which plan they need. You can start a free project and try one, then pay for a plan when you want your own domain.

### Can I make a multi-step form in Framer?

The forms page doesn't list steps as a feature. You could design your own with variants if you know Framer well. For most people, embedding a multi-step form is quicker.

### Will an embedded form slow down my Framer site?

Any added script does a little work. Claritia's loads after the page, so your content shows first. After you embed something, test the live page on a phone connection to be sure you're happy.

### Can I embed Typeform or Tally in Framer?

If the tool gives you an embed code, an Embed component is the place for it. Our list of [free form builders](/blog/best-free-form-builder) compares several, and the steps are close to those in our [Webflow forms guide](/blog/webflow-forms).

## How do you get started with Claritia?

Open your site and count the forms on it. For each one, ask if a person needs to hear back within the hour. Leave the others as Framer forms, and embed one for the page where a quick reply wins you work.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, then paste your first form in from the [Framer setup page](/integrations/framer).

You've already done the hard part by making a site people enjoy. Now it can start a few conversations for you.
