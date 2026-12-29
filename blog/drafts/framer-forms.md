---
title: Framer Forms: How to Add One and Send Leads to Your CRM (2027)
description: Add a form in Framer, choose where the answers go, and get them into a CRM. See what Framer's own form can do, when to embed another one, and what it costs.
category: Integrations
kind: integration
date: 2027-07-02
---

You can spend a very pleasant hour on a Framer form. How the box looks when somebody clicks into it. How the tick appears. Whether the error message should be red, or more of a brick.

Then you publish the site, and a week later you wonder where the answers are going.

Framer's own form is lovely to design with, and for a contact page it's probably all you'll ever need. It starts to feel small when the form has more to do: ask different people different questions, put each lead in a CRM, write back to them. Then you'd either add a tool behind it or embed a form from somewhere else.

This guide shows you how to add Framer's own form, how to get its answers into a CRM, and how to embed a form from another tool. It'll also help you work out which of your pages needs which.

To add a form in Framer, insert one from the Insert menu, choose your fields, style them, and pick where the answers go: an email address, a Google Sheet or a webhook. To send them to a CRM, point the webhook at a tool like Zapier that creates the contact. If you need steps, conditional questions or an automatic reply, build the form in another tool and paste its code into an Embed component.

- For a simple contact form, use Framer's.
- We found no built-in HubSpot or Salesforce connection on Framer's pages.
- Your own domain needs a paid plan, from $10 a month at the yearly price.

## What a Framer Form Can Do

Most form tools give you a theme and let you change the colors. In Framer you draw the form, like everything else on the page. It has the same typeface, the same spacing and the same buttons, because they *are* the same buttons.

Here's what you get to work with, from [Framer's forms announcement](https://www.framer.com/updates/forms):

- **More than ten kinds of input.** Text, long text, email, number, phone, web address, date and time, plus checkboxes, radio buttons and dropdowns.
- **Every state.** How a box looks when it's empty, clicked, ticked or wrong. You write the error messages yourself.
- **What happens after sending.** Go to another page, open an overlay, or change the button.
- **Protection.** Spam protection, and a limit on how often one visitor can send.
- **Reuse.** Make the form a component, put it in every footer, and change it once when you need to.

Spend a minute on the error messages. A red outline only tells people that something's wrong. "Please add the part after the @" tells them how to fix it.

And here's what we didn't find on that page or on [the pricing page](https://www.framer.com/pricing) when we read them on December 22, 2026: questions that change with the answers, several steps with a progress bar, payments, an email back to the person, and direct connections to a CRM. That doesn't prove Framer can't do them. It adds things often. If one of those would settle the matter for you, look in your own project first.

[![Framer home page](/assets/blog/tools/framer.webp)](https://www.framer.com/)

## How to Add a Form in Framer

Framer's pages explain what the form does but don't spell out every click, so a label may read a little differently on your screen.

1. **Insert a form.** The input components are in the **Insert** menu.
2. **Choose the fields.** For a contact page: name, email, and one open question. That's enough.
3. **Style them**, including the clicked state and the error state.
4. **Choose where answers go.** An email address, a Google Sheet or a webhook. For email, you can set the recipient, the name, the subject and the text.
5. **Decide what people see afterwards.** A thank-you page or a message. Whatever it is, make it obvious, or they'll press the button again.
6. **Publish, and test it on the live site.** On your phone as well.

Step 2 is where forms get worse. Somebody says "could we also ask for their budget?" and somebody else says "and how they heard about us", and you end up with nine boxes on a contact page. You can ask all that in your reply. By then they've got a reason to answer.

And in step 4, put the page in the subject line: "Contact form, prices page". If you've got three forms sending email to the same inbox, you'll want to know that this person was reading your prices when they wrote.

## When You Need More Than Framer's Form

Take a company that hosts databases, invented for this article. Two kinds of people write to it.

The first kind has a question. Do you have a server in Europe? Which versions do you support? For them there's a small form in the footer, three boxes, straight to the support inbox. It's Framer's own form, it matches the site to the pixel, and it should stay exactly as it is.

The second kind has a project. And here it gets complicated, because it might be two founders who need a first database for a new app, or it might be a company with twelve old databases to move, one of which fails every other night. If one form asks both of them everything, the founders get asked about downtime and migration dates. The bigger company gets asked what it's planning to build. Both close the tab.

So the project page needs a form that listens to the first answer:

| Step | Question | What happens |
|---|---|---|
| 1 | What are you planning? Something new, or a move? | Decides what comes next |
| 2, for something new | What are you building, and roughly how much data will it hold? Do you have a diagram? | The file stays with the request |
| 2, for a move | How many databases? How big? How long can they be offline? | The team gets a Slack message right away |
| 3 | When do you need it, and what's the budget? | Saved with the contact |
| 4 | Name, email and phone | The contact goes to the CRM |

The name and phone number come last on purpose. By then people have described their project, and of course you'll need a way to reach them. On the first page, the same question feels nosy. We've written more about page order in our guide to [multi-step forms](/blog/multi-step-form).

That's the test for each of your own pages. Does everyone get the same few questions, and does one person read the answers? Use Framer's form. If not, one of the next two sections is for you.

## Option 1: Keep Your Framer Form and Add a Webhook

If the form is fine and the only thing missing is the CRM, you don't have to replace anything.

A webhook is a message one app sends another when something happens. Framer can send one every time the form is filled in. Your CRM can't usually read it as it comes, so you put a tool like Zapier in the middle to catch the message, pick out the name and email, and make a contact.

1. In the middle tool, create a webhook address and copy it.
2. In Framer, set your form to send its answers to that address.
3. Back in the middle tool, add a step that creates a contact in your CRM, and match the fields.
4. Send a test from the live page and look for the person in your CRM.

[Zapier's](https://zapier.com/pricing) webhooks are on its Professional plan, from $19.99 a month billed yearly.

Your form stays exactly as you drew it, which is the reason to do it this way. But three systems now depend on each other. Rename "Email" to "Your email" in Framer, because it looks friendlier, and the tool in the middle may go on looking for "Email". Contacts then arrive without an address. So every time you touch the form, send one test all the way through.

## Option 2: Embed a Form in Framer

This time the form comes from another tool, and that tool does the talking to your CRM. You give up some control of the design, because you're choosing from the tool's styles.

Any tool that gives you an embed code should work with Framer's **Embed** component. These are the steps with [Claritia](/), an AI marketing platform that includes forms.

1. Describe the form in a sentence, or start from a template.
2. Open the form's **Share** options, choose how it should show, and copy the snippet.
3. In Framer, add an **Embed** component where the form should go and paste the snippet in.
4. Publish, and send yourself a test.

The snippet is two lines, and yours will already have the right ID in it:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

The first line fetches the form and the second marks the spot. The script loads after your page does, so visitors see your design first. The form can sit in the page, pop up, slide in, or wait behind a tab at the side.

![The share panel for a Claritia form, with a link, the embed code and a row of display choices](/assets/blog/ui/ui-forms-share.webp)

Steps, conditional questions and follow-up emails are on every plan. HubSpot and ten other CRMs are on every paid plan and in the trial, and Salesforce is only on Scale. To write the follow-up emails in your own words and choose when they go, you need Growth, at $59 a month or $47 billed yearly. The trial is 14 days, and after that you move to the Free plan, which takes 100 answers a month, shows Claritia's badge and doesn't send leads to a CRM.

There's also a middle way. If you love the form you've made in Framer, Claritia can receive its answers and send the follow-up, and you keep your design. There's more about that on Claritia's [Framer page](/integrations/framer).

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form for your Framer site, with steps and a reply that goes out after it.

## Write Back to Them

The two founders have sent a diagram and told a company they don't know what they can spend. It's Sunday, and they can't tell whether it arrived or whether anyone reads these.

An email that goes out by itself answers that. This is one the hosting company could use:

:::copy After a project request
**Subject:** Your new database, and what happens next

Hi {first name},

Thank you, your message and your diagram are here, and we'll look at them properly this week.

You'll get an email from me by Thursday with a rough price and one or two questions. If it feels right, we'll have a call. That takes about half an hour and you don't have to decide anything while we're on it.

One thing you could do before then: write down when your app will be busiest, and how many people might use it at that moment. That number matters more than the total amount of data, and it helps us choose the right size.

{your name}
:::

You write that once. The question about the busiest moment is the most useful part, because it gives them something to do while they wait, and the first call goes better for it. Find the version of that for your own work.

The company with twelve databases shouldn't get this one. It should get a phone call, and that's what the Slack message is for.

## What Framer Forms Cost

Framer doesn't list a price for forms or embeds, or a limit on submissions. You pay for the website:

| Framer plan | Price a month, billed yearly | Pages | Bandwidth |
|---|---|---|---|
| Free | $0 | 1,000 | 5 GB |
| Basic | $10 | 30 | 50 GB |
| Pro | $30 | 150 | 100 GB |

The free plan allows the most pages, which looks like a mistake until you read that it's meant for non-commercial sites and stays on a Framer address. A business wants its own domain, so that's Basic or Pro. Every extra person who edits the site is $20 a month.

For the hosting company, with yearly prices all round:

- **Framer's form, sending email:** $10
- **Framer's form and Zapier, into a CRM:** about $30
- **Framer and an embedded Claritia form, with follow-up emails:** $57

If the CRM is all you're missing, the second one is the better deal. The third earns its extra $27 when you also want the questions to change and the email to go out.

## Before You Publish

You designed this on a big screen, with a mouse, knowing what every question means. Nobody else will see it that way.

:::checklist Check it on the live site
- It fits on a phone, and the keyboard doesn't cover the button
- You can get through it with the Tab key
- Every error message says what to fix
- The thank-you message says when you'll reply
- There's a link to your privacy page near the button
- An embedded form looks right on your narrowest and your widest layout
- A test answer arrived everywhere it should
:::

If you only do one, do the last. You can live with an awkward layout for a week. If the answers are going to an old email address, you're losing people and nothing on the page will tell you.

## Conclusion

Go through your site and look at each form. Does anyone need this answer in a CRM? Does this person need to hear back today? Two times no, and Framer's own form is right. Leave it alone and enjoy how nice it looks.

If one of them got a yes, that's the page to work on. Start with a webhook if you like the form, or an embed if you've outgrown it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, with no card, and put your first form on the site this afternoon.

## FAQ

### Does Framer have forms?

Yes. It has its own form with more than ten input types, full control of the design, spam protection, and answers sent to email, Google Sheets or a webhook.

### Can a Framer form send to HubSpot?

Not directly, as far as we could find. Use a webhook with a tool like Zapier, or embed a form that connects to HubSpot.

### Are Framer forms free?

Framer doesn't list them as an extra or say which plan they need. Start a free project and try one. You'll need a paid plan when you want your own domain.

### Can I make a multi-step form in Framer?

Framer's forms page doesn't mention steps. If you know Framer well, you could build something with variants. For everybody else, embedding a form that already has them is quicker.

### Will an embedded form slow my site down?

Any script adds a little. Claritia's loads after the page, so your content comes first. Whatever you embed, open the live page on your phone, off the wifi, and see how it feels.

### Can I embed Typeform or Tally in Framer?

If it gives you an embed code, yes, in an Embed component. We've compared a few in our list of [free form builders](/blog/best-free-form-builder), and the steps are close to the ones in our [Webflow forms guide](/blog/webflow-forms).
