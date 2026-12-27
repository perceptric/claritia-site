---
title: Framer Forms: How to Add One and Send Leads to Your CRM (2027)
description: Framer's own form is great for a contact page. See what it can do, where answers can go, and how to embed a form with steps, logic and follow-up emails.
category: Integrations
kind: integration
date: 2027-07-02
---

Framer is a website builder, and it has its own form. You design the form in the same way as the rest of the page, and it can send each answer to your inbox, to a Google Sheet or to another app through a webhook. For a contact page or a newsletter box, that is usually all you need.

Some forms have a bigger job. A quote request may need to ask a homeowner and a developer different questions. A booking form may need to take a payment. A sales form may need to put each lead in your CRM and send that person an email. Framer's pages don't list these features for its own form, so for a page like this you'd embed a form from another tool.

Many websites end up with both kinds, and the work is in deciding which page gets which. This guide compares the two, explains how to add a Framer form, and shows two ways to get its answers into a CRM. It then follows an example site that uses both kinds, and covers what each part costs.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form for your Framer site and the email that goes out after it.

## Key takeaways

- Framer's form has more than ten input types, and you can design every state, from the empty box to the error message.
- Answers go to email, Google Sheets or a webhook. We found no built-in HubSpot or Salesforce connection on Framer's forms or pricing pages.
- To reach a CRM from a Framer form, you need a tool in the middle that receives the webhook.
- An embedded form takes two lines of code and an Embed component.
- You need a paid Framer plan for your own domain, from $10 a month at the yearly price.

## Framer forms vs embedded forms

A Framer form is part of your page. You draw it, and it follows your design in every detail. An embedded form is made in a separate form tool and placed on the page with a short piece of code. It follows the styles that the tool offers, and it brings that tool's features with it.

The choice is therefore between control over the look and a longer list of features. This table shows what we found for each:

| What you need | Framer's form | An embedded form |
|---|---|---|
| Name, email and message | Yes | Yes, though it's more than you need |
| A design that matches your page exactly | Yes, this is its strength | Close, within the tool's styles |
| Answers by email or in Google Sheets | Yes | Depends on the tool |
| Questions that change with the answers | Not listed on the pages we read | Common |
| Several steps with a progress bar | Not listed | Common |
| Payments inside the form | Not listed | On some tools |
| Contacts sent to a CRM | Through a webhook and another tool | Often built in |
| An email back to the person | Not listed | On some tools |

"Not listed" doesn't mean that Framer can't do it. It means that we read Framer's [forms announcement](https://www.framer.com/updates/forms) and its [pricing page](https://www.framer.com/pricing) on December 22, 2026, and neither one mentions the feature. Framer adds features often, so if one of those rows decides the matter for you, look in your own project before you choose another tool.

If everything you need is in the first three rows, use Framer's form. A second tool would be one more account to manage, and visitors to a simple contact page wouldn't notice the difference.

## What Framer forms can do

The main advantage of Framer's form is control. In many form tools you choose a theme and change its colors. In Framer you place and style each part yourself, so the form can use the same typeface, spacing and buttons as the rest of the site. These are the parts you have to work with:

**Input types.** There are more than ten. You get text, long text, email, number, phone, web address, date and time, plus checkboxes, radio buttons and dropdowns. That covers the usual contact, sign-up and enquiry forms.

**States.** You can design how a box looks when someone clicks into it, ticks it or makes a mistake, and you can write your own error messages. The messages deserve some care. A red outline tells people that something is wrong and leaves them to work out what it is. "Please add the part after the @" tells them how to fix it.

**What happens after sending.** You can take people to another page, open an overlay or change the button itself. Whichever you choose, it should be obvious that the message was sent, or some visitors will send it again.

**Protection.** Spam protection and rate limiting are included. Rate limiting means that one visitor can't send the form hundreds of times in a row. Framer also lists a fallback email.

**Reuse.** A form can be a component. If the same form appears in the footer of every page, you can change it once and every page is updated. Without this, a new question would have to be added page by page, and one of them would probably be missed.

[![Framer home page](/assets/blog/tools/framer.webp)](https://www.framer.com/)

## How to add a form in Framer

The pages we read explain what the form does and don't list every click, so these steps are in general terms. The labels in your version may be a little different.

1. **Insert a form.** Framer keeps its input components in the Insert menu.
2. **Choose the fields.** For a contact page, start with name, email and one open question.
3. **Style the inputs,** including how they look when they're selected and when there's an error.
4. **Choose where the answers go:** an email address, a Google Sheet or a webhook. For email, you can set the recipient, the name, the subject and the text.
5. **Decide what people see next,** such as a thank-you page.
6. **Publish the site and test the form there,** on your phone as well as on your laptop.

Two of these steps are worth more time than they seem to need. The first is choosing the fields. Every extra question is a small reason to leave, and a contact form rarely needs many. If you want to know someone's budget or phone number, you can ask in your reply, when they already have a reason to answer.

The second is step 4. If you send answers by email, put the name of the page in the subject line, such as "Contact form, pricing page." When three forms write to the same inbox with the same subject, you can't see where each person came from. Someone who writes from the pricing page is probably closer to a decision than someone who writes from the blog, and you may want to answer that person first.

## How to get Framer leads into a CRM

An inbox works as long as one person reads it and there are only a few messages. When more people share the work, it becomes difficult to see who has answered whom, and that is usually when a business wants its leads in a CRM.

There are two ways to get them there from a Framer site. You can keep the form you've designed and add a tool that passes its answers on, or you can embed a form that connects to the CRM by itself.

### 1. Send Framer form leads with a webhook

A webhook is a message that one app sends to another when something happens. Framer can send one each time somebody fills in the form. The CRM can't usually read that message as it is, because it expects the information in its own format. A tool like Zapier therefore sits between the two. It receives the message, picks out the name and the email address, and creates the contact.

You'd set it up in three parts:

1. Create a webhook address in the tool in the middle.
2. Enter that address in your Framer form as the place to send answers.
3. Add a step in the middle tool that creates a contact in your CRM, and match the fields.

[Zapier's](https://zapier.com/pricing) webhooks start on its Professional plan, from $19.99 a month billed yearly.

The advantage is that your form stays exactly as you designed it. The disadvantage is that you now have three systems that depend on each other. If you rename a field in Framer, for example, the middle tool may no longer find it, and the contact may arrive without an email address. Send a test through the whole chain every time you change the form.

### 2. Embed a form in Framer

With an embedded form, the form tool sends the contact to the CRM, so nothing is needed in between. In return you give up some control over the design, because the form comes with the tool's own styles.

[Claritia](/) is our own product, and one of the tools you can use for this. Here is how it works with Framer:

1. Describe the form in a sentence, or start from a template.
2. Open the form's Share options, choose how it should show, and copy the snippet.
3. In Framer, add an **Embed** component where the form should go, and paste the snippet into it.
4. Publish your site and send yourself a test.

The snippet has two parts, and yours will already contain the right form ID:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

The first line loads the form tool, and the second marks the place where the form appears. The script loads after the page, so visitors see your design first. The form can sit in the page, open as a popup, slide in or wait behind a tab at the side.

![The share panel for a Claritia form, with a link, the embed code and a row of display choices](/assets/blog/ui/ui-forms-share.webp)

After that, you connect your CRM once in Claritia, and every form can use it. The plan you need depends on which CRM that is. HubSpot and ten other CRMs are on every plan, from $49 a month or $39 billed yearly. Salesforce is on Scale, at $399 or $319 billed yearly. You can connect any of them except Salesforce during the free trial.

The other features depend less on the plan. Embeds, conditional questions and multiple pages are on every plan, including the trial. So are follow-up emails, although you need Growth to write them in your own words and choose when they go out.

If the CRM contact is the only thing you're missing, and you already have a Framer form you like, the webhook costs less. An embedded form is worth its higher price when you also need the questions to change or an email to go out.

## Example of forms on a Framer site

Most sites don't have to choose one kind of form for every page. An illustrative architecture studio shows how the two can work together. Its Framer site has two very different kinds of visitor: people with a general question, and people with a building to plan.

**The footer form** is for the general questions. It says "Ask us anything," has three boxes and sends an email to the studio. This is Framer's own form, in the same typeface as the rest of the site. The studio gets a few messages a week and answers them by hand, so there is no reason to use anything else.

**The project form** is for people who want to build something, and it has to deal with a problem. A family that wants an extra bedroom and a developer who plans 40 apartments both start on this page. If the form asks both of them everything, the family has to skip questions about building sites, and the developer has to skip questions about the house they live in. So the studio embeds a form that changes with the first answer:

| Page | Question | What happens |
|---|---|---|
| 1 | What are you planning? (an addition, a new house, several homes, something else) | Decides which questions come next |
| 2, for homes | Do you own the property? Any drawings or photos? | Files are attached to the lead |
| 2, for developers | How many homes, and where's the site? | The studio gets a Slack message right away |
| 3 | When would you like to start? What's the rough budget? | Saved to the contact |
| 4 | Name, email and phone | The contact goes to HubSpot |

The contact details come last on purpose. On the first page, a request for a phone number asks for something personal before the visitor has received anything. By the fourth page, they've described a project that matters to them, and it makes sense that the studio needs a way to reply. Our guide to [multi-step forms](/blog/multi-step-form) explains page order in more detail.

What happens next is different for the two visitors as well. The developer gets a phone call, because the Slack message told the studio right away. The family gets an email that explains how a first visit works.

### Example of a follow-up email after a Framer form

The family's email has a simple purpose. They've just told a stranger about their home, and they don't know whether anyone has read it or what will happen now. The email answers both questions:

:::copy Follow-up email for a project request
**Subject:** Your home addition, and what happens next

Hi [First name],

Thank you for telling us about your home. We've received your answers and photos, and this is what happens next.

First, we look at the photos and check the location. Then we write to you with a time to visit. The visit takes about [length], and it doesn't commit you to anything.

Before we meet, it helps to walk through the house and write down what bothers you on a normal day. We can use those notes when we plan the new room.

[Your name]
[Studio name]
:::

The last paragraph gives the family something useful to do while they wait, and the studio arrives at a better first meeting. The studio writes and approves this email once. After that, it goes out by itself soon after each request.

## How much do Framer forms cost?

Framer's pricing page doesn't give forms or embeds a price of their own, and it doesn't mention a cap on submissions. What you pay for is the website, so the plan you choose depends on the size of the site and on whether it needs its own domain:

| Framer plan | Price a month, yearly billing | Pages | Bandwidth |
|---|---|---|---|
| Free | $0 | 1,000 | 5 GB |
| Basic | $10 | 30 | 50 GB |
| Pro | $30 | 150 | 100 GB |

The free plan allows more pages than the paid ones, which can make it look like the best deal. But Framer describes it as ideal for non-commercial use, and the site runs on a Framer address. A business will want its own domain, and that means Basic or Pro. Each extra person who edits the site costs $20 a month.

To see the full cost of a form that reaches a CRM, add the two parts together. The studio needs Basic at $10. With Framer's own form and Zapier in the middle, it would pay about $30 a month, which is $10 for Framer and $19.99 for Zapier. With an embedded Claritia form on Growth, it would pay $49 a month, which is $10 for Framer and $39 for Claritia. Both totals use the yearly prices, and the second one includes the follow-up emails.

Framer also sells an add-on that tests two versions of a page and follows visitors from the first view to the submission. It costs $50 for each 500,000 events and is listed for Pro. A submission through a tracked form counts as one event. A small site can leave it out until it has enough visitors to compare two versions.

## What to check before you publish a Framer form

You design a form on a large screen, with a mouse, and you already know what every question means. Your visitors may have none of these. This list covers what is easy to miss, whichever kind of form you use:

:::checklist Before the form goes live
- The form fits on a phone without sideways scrolling, and the keyboard doesn't cover the button
- You can move through every box with the Tab key
- Error messages say what to fix
- The thank-you message says when you'll reply
- Your privacy page is linked near the button
- A test answer arrived everywhere it should: inbox, sheet and CRM
- An embedded form looks right on your smallest and widest page layouts
:::

Do the test on the published site, because that is what your visitors use. If only one item on the list gets done, it should be the test answer. A form with an awkward layout still brings in some messages, while a form that sends its answers to the wrong address brings in none, and it looks perfectly normal.

## FAQs about Framer forms

### Does Framer have forms?

Yes. Framer has its own form with more than ten input types, custom styling, spam protection and a choice of where the answers go.

### Can Framer forms send to HubSpot?

We found no direct connection on Framer's forms or pricing pages. You can send the answers through a webhook and a tool like Zapier, or embed a form that connects to HubSpot by itself.

### Are Framer forms free?

The pricing page doesn't list forms as an extra or say which plan they need. You can start a free project and try one, then pay for a plan when you want your own domain.

### Can I make a multi-step form in Framer?

The forms page doesn't list steps as a feature. If you know Framer well, you could design your own with variants. For most people, it's quicker to embed a form that already has steps.

### Will an embedded form slow down my Framer site?

Any added script does a little work. Claritia's loads after the page, so your content shows first. After you embed any form, open the live page on a phone connection and check that you're satisfied with it.

### Can I embed Typeform or Tally in Framer?

If the tool gives you an embed code, an Embed component is the place for it. Our list of [free form builders](/blog/best-free-form-builder) compares several, and the steps are close to those in our [Webflow forms guide](/blog/webflow-forms).

## Get started with Claritia

Open your site and look at each form on it. Ask two questions about every one: does the answer need to reach a CRM, and does the person need to hear back quickly? If both answers are no, Framer's own form is the right choice, and you can leave it as it is. If either answer is yes, that is the page where an embedded form is worth trying.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, and follow the [Framer setup page](/integrations/framer) to put your first form on the site.
