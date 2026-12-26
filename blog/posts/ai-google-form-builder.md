---
title: How to Build a Google Form With AI (2026)
description: Use an AI Google Form builder three ways: Gemini in Google Forms, a Forms add-on, or an AI form builder that sends every answer to Google Sheets.
category: Forms
kind: form
date: 2026-11-19
---

To build a Google Form with AI, you need a clear prompt and one of three tools: Gemini inside Google Forms, an add-on, or a separate AI form builder that fills a Google Sheet for you.

If you've ever typed out a long form by hand, you know how slow it is. You think up the questions, pick each field type, write the answer choices and fix the order. For a long survey or a quiz, that can take you an hour before anyone sees it, while AI can write you a first draft in seconds.

You'll still have to check that draft, though, and some of these tools need a paid plan.

**By the end of this guide, you'll know:**

- Which of the three ways fits your account and your form
- How to write a prompt that gets you a usable draft
- How to add logic, connect a sheet and test your form before you share it

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe your form in one sentence and have it built while you watch.

## Key takeaways

- Google Forms has its own AI tool, "Help me create a form", powered by Gemini. You need an eligible Google Workspace or Google AI plan to use it.
- Gemini drafts new forms and quizzes for you, but Google says it can't edit an existing form or build forms with several sections.
- Add-ons such as [Form Builder GPT](https://workspace.google.com/marketplace/app/form_builder_gpt_myquizgpt/290631259928) add AI question writing to Google Forms itself.
- AI form builders like [Claritia](/), [Fillout](https://www.fillout.com/), [Tally](https://tally.so/) and [Jotform](https://www.jotform.com/) build your form from a prompt and send the answers to Google Sheets. In Claritia, the Sheets connection starts on Growth.
- You might pick [Claritia](/) if each answer should also start a follow-up email. It can import a Google Form you already have, on every plan.

## What you need to build a Google Form with AI

You need a Google account, a rough plan for your form and somewhere to put the answers. If you want to use Gemini, you also need the right Google plan, and that's the one that catches people out.

Here's what you'll want ready before you start:

- **A Google account.** It covers you for Google Forms, Google Sheets and most add-ons.
- **An eligible plan for Gemini.** Google says "Help me create a form" needs an eligible Google Workspace or Google AI plan. If you don't have one, you can use an add-on or another AI form builder.
- **A clear idea of your form.** It helps to know who'll fill it in, what you need to learn and what happens next.
- **A Google Sheet, or a place for one.** With each method below, your answers can go into a sheet.

The third one is worth five minutes of your time. AI is good at writing questions, and it has no way of knowing which answers you'll use.

:::figure plan
title: Five minutes with a pen first
Who's it for, what do you need to know, and what will you do with the answers? Your prompt is mostly written once you've ticked those off.
:::

## Step 1: Choose a way to build a Google Form with AI

Your Google plan and your audience make this choice for you, more or less. The table shows how the three ways compare:

| Way | Best for | What it costs | Answers in Google Sheets |
|---|---|---|---|
| Gemini in Google Forms | Teams already on an eligible Google plan | Needs an eligible Google Workspace or Google AI plan | Yes, through a linked sheet |
| A Google Forms add-on | Free Google accounts that want AI in Forms | Varies by add-on | Yes, the form stays a Google Form |
| An AI form builder | Lead forms, payments, booking and branding | Free plans on most tools | Yes, through each tool's Google Sheets integration |

For an internal survey or a class quiz, you'll be happy with Gemini or an add-on. If your form faces customers, it has a different job, and an AI form builder gives you more control over:

- How your form looks, so it matches your brand
- Who sees which question
- What happens after someone submits

Let's try that on a real-looking case. Say you and a friend run a training company, just the two of you, with half-day workshops for product teams. (We made it up, but you're in charge of it until the end.)

:::photo training-room
note: users | Half-day product workshop | Three sessions to pick from
You've booked the room. Now you need to know who's sitting in it, and who can't eat nuts.
:::

Your sign-up form is often a customer's first look at your company, so you'd lean toward the third row of that table. For the feedback survey after each workshop, plain Google Forms is plenty.

## Step 2: Write a prompt for an AI form builder

Your draft can only be as good as your prompt. AI fills any gap with a guess, so the more you tell it, the less you'll have to fix later.

A useful prompt covers:

- Who will fill in your form
- What you need to collect
- Any answer choices you already know
- How long it should be

If your first try is something like "Make an event form", don't feel bad, because that's how most of us start. It leaves AI guessing whether you're running a workshop or a wedding, though. For your training company, you'd get further with this:

> "Create a registration form for a half-day product workshop. Ask for name, work email, company, job title, which of three sessions they want, and any dietary needs. Keep it under 8 questions."

And you'd get back something close to this:

:::form
title: Save your seat at the product workshop
text: Half a day, lunch included with the midday session.
Name | Ines Duarte
Work email | ines@example.com
Job title | Product manager
Which session would you like? | Morning / *Midday, with lunch* / Afternoon
Anything you can't eat? | Nuts
button: Save my seat
note: A sample of the form that prompt could give you, filled in by Ines.
:::

So what made the difference? You answered AI's questions before it had to guess:

:::compare
left: "Make an event form"
right: The longer prompt
You get questions for any event at all | You get questions for a half-day workshop
You type in the sessions yourself | Your three sessions are already there
It runs to as many questions as it likes | You said under 8, so it stays short
:::

Google's own help page has the same tip: include more detail to get a better form.

***Pro tip:** You can finish your prompt with what you'll do with the answers, such as "we'll use this to order lunch and print name badges". It gives the AI a reason to leave out questions you'd never use.*

## Step 3: Create a Google Form with Gemini

If your plan includes Gemini, this is your shortest route, because you never leave Google Forms. Google's help page describes it like this:

1. On your computer, open a new form in [Google Forms](https://www.google.com/forms/about/).
2. In the window that opens, or from the toolbar, click **Help me create a form**.
3. Type your prompt and click **Create**.
4. Read the draft. To try again, edit the prompt or click **Recreate**. Google warns that you can't go back to an earlier version after you recreate.
5. When the draft looks right, click **Create form**.

![Gemini window in Google Forms with three sample prompts and a prompt box with a Create button](/assets/blog/vendor/google-forms-gemini-create-01.webp)

*You type your prompt in the box at the bottom, and can point Gemini at a Drive file, then click Create. Image: [Google Docs Editors Help](https://support.google.com/docs/answer/16346789?hl=en).*

You can use the same tool to make quizzes. Gemini marks the correct answers and sets the points, and "Show answer key" lets you check them. (Please do. It'd be a shame to mark someone wrong for being right.)

![Gemini quiz draft in Google Forms with a point value, a marked correct answer, Show answer key, Recreate and Create quiz](/assets/blog/vendor/google-forms-gemini-quiz-01.webp)

*The draft shows the prompt at the top with Recreate, and each question has its points and the correct answer checked. Image: [Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/use-gemini-in-google-forms-to-quickly-create-a-new-quiz.html).*

You'll often think of another question once your form exists. That's what **Help me write a question** and **Suggest questions** are for. Google says they only work when:

- Your form has a title
- It has at least 2 questions
- It's in English
- It has a single section

![Suggested questions panel in Google Forms with two questions checked and an Insert 2 suggestions button](/assets/blog/vendor/google-forms-gemini-suggest-01.webp)

*Suggested questions shows up below your form, and you tick the ones to keep before you insert them. Image: [Google Workspace Updates](https://workspaceupdates.googleblog.com/2025/08/gemini-google-forms-suggest-questions.html).*

## Step 4: Create a Google Form with an AI add-on

If you don't have Gemini in Forms, an add-on from the [Google Workspace Marketplace](https://workspace.google.com/marketplace) can do a similar job for you. You install one, open it from your form, and it adds the questions it writes to that form.

Here are two you could look at:

- **[Form Builder GPT](https://workspace.google.com/marketplace/app/form_builder_gpt_myquizgpt/290631259928)** by MyQuizGPT writes quizzes, surveys and registration forms from a prompt, a file or Google Drive content. You pick the questions to keep before they're added.
- **[Form Builder](https://workspace.google.com/marketplace/app/form_builder/133781775166)** imports questions from Sheets, Docs, Slides, PDFs, Word files and images, and its listing says it can write questions with AI as well.

The second one is handy when your questions already exist somewhere. You could feed it a scan of last year's paper feedback form and skip the retyping.

Add-ons are made by other companies, so it's worth a minute of your time before you install one to look at:

- Which permissions it asks you for, such as access to your Drive files
- What its privacy policy says about the content you give it
- What it costs you once any free use runs out

## Step 5: Create a form with an AI form builder

An AI form builder drafts your whole form in its own editor. You then share it by link or put it on your site, and connect Google Sheets so your answers land in a sheet.

In [Claritia](/), it works like this:

1. Start the free trial and go to **Forms**.
2. Describe the form to Claritia's AI form builder in one sentence.
3. Ask Claritia to add or fix questions, or edit them yourself.
4. Add logic and a thank-you screen at the end.
5. On Growth, open the form's **Sync** tab, add Google Sheets and pick a sheet.

For your workshop, the whole trip from an idea to a full room could look like this:

:::steps
title: From one sentence to a seat for Ines
pen | You type one sentence | Who it's for and what you need to know
form | You get a draft | You fix the session times it guessed
link | You share the link | In an email to past customers
grid | Ines gets a row in your sheet | With "nuts" in the lunch column
:::

You don't have to start over if you've already built a Google Form with Gemini. You can [import a Google Form into Claritia](/integrations/google-forms) by pasting its edit link. Your questions come over, and your Google Form isn't changed.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to bring over a Google Form you already have and send a reply to everyone who fills it in.

## Step 6: Add logic and sections to a Google Form

This is the part you'll probably be doing yourself, because AI drafts rarely get the logic right the first time. Logic means showing a question only to the people it applies to.

As you read your draft, you're looking for questions that depend on an earlier answer. On your workshop form, that might be:

- Dietary needs, only for the session that includes lunch
- Company billing details, only when someone else is paying
- "Which team are you on?", only for people booking as a group

How you hide those questions depends on your tool. In Google Forms, logic works through sections: you send people to a section based on their answer. Gemini can't build forms with several sections, so you'd add them after the draft.

:::figure pages
title: In Google Forms, a section is a page
Your answer decides which page you see next. Someone in the morning session goes straight past the lunch question.
:::

In most AI form builders, you can ask the AI for the change or add show-if rules in the editor. With Claritia, you get conditional logic and page skips on every plan.

## Step 7: Send Google Form answers to Google Sheets

It's best to connect your sheet before the first answer comes in, so you can see right away whether the columns make sense. Here's where you'll find it:

- **In Google Forms:** You open **Responses**, click **More** and choose **Select destination for responses**. Then you create a new spreadsheet or pick one you have.
- **In Claritia:** On Growth, each fill adds a row to the sheet you pick, and a new question gets its own column. The details are on our [Google Sheets integration](/integrations/google-sheets) page.
- **In other tools:** Fillout, Tally and Jotform each have a Google Sheets integration. You connect your Google account and pick the sheet.

In Google Forms, you'll see the sheet link at the top of the **Responses** tab.

![Google Forms Responses tab with a response count, a Link to Sheets button and the Accepting responses toggle](/assets/blog/vendor/google-forms-link-to-sheets-01.webp)

*Link to Sheets and the More menu next to it are where you pick the sheet for your answers. Image: [Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/11/get-actionable-insights-with-gemini-in-Google-Forms.html).*

If the sheet is the main reason you're building your form, our guide to [Google Sheets form builders](/blog/google-sheets-form-builder) compares more tools for you.

## Step 8: Test and share a Google Form

Before anyone else sees your form, you'll want to fill it in yourself, once on a phone and once on a computer.

While you're in there, you can check that:

- Each answer lands in the right column of your sheet
- Any logic sends you down the right path
- The answer choices match what you really offer, since AI may have made some up
- Your thank-you message says what happens next

Then it helps to borrow someone else's eyes, because you already know what every question means. Even one tester can surprise you:

:::chat
You: Could you try our workshop form before we send it out?
Ines: Sure. Quick one, though. "Which time works for you?" Is that the time of the session, or a time for a call?
You: The session. Oh no. I'd never have spotted that.
note: A sample chat with a tester. You'd find this out sooner or later, and sooner is nicer.
:::

When it all works, you can share the link, embed the form on your site or send it by email.

![Claritia share panel with the form link, one-line embed code and display options](/assets/blog/ui/ui-forms-share.webp)

*In Claritia, the share panel gives you the form link, a one-line embed code and display options such as a popup or side tab.*

It helps to start small and watch the first few answers arrive. You could send your link to five past customers and read what they say before you email everyone else.

***Pro tip:** You could ask one tester to read each question out loud and say what they think it's asking. AI wording often looks fine on screen and still means two things at once.*

## Common problems with AI in Google Forms

If something isn't working, please don't blame yourself. The cause is often a plan limit or a rule about which forms Gemini can touch:

- **You can't find the "Help me create a form" button.** Your account may not be on an eligible plan, or you may be on a phone. Google says it works on desktop.
- **Gemini replaced your form.** Google says using it on a form with content replaces that form with the new draft. You'll want to start from a new, blank form.
- **You don't see "Suggest questions".** It needs a title and at least 2 questions first. Google says it needs both.
- **Your draft has too many questions.** You can ask for a set number in your prompt, or delete the extras.
- **Your answers aren't showing in the sheet.** You can check that the sheet is still linked, or reconnect the integration in your form tool.

The second one hurts most, because your old version is gone. If you'd like to try Gemini on a form you care about, a copy of the form is the one to practice on.

## Tools that can build a Google Form with AI

The first tool here makes a true Google Form. The other four make their own forms and send your answers to Google Sheets, which may be the only part you mind about.

### 1. Google Forms with Gemini

If you already work in Google Workspace and want answers with little setup, [Google Forms](https://www.google.com/forms/about/) is your easy choice. With an eligible Google Workspace or Google AI plan, Gemini drafts new forms and quizzes from your prompt.

[![Google Forms home page](/assets/blog/tools/google-forms.webp)](https://www.google.com/forms/about/)

The rest of the tool is just as plain. You can:

- Pick question types and drag them into order
- Show questions based on earlier answers, or build a quiz
- Share by email, link or embed
- See answers as live charts, and export them to Google Sheets

It does little for you after someone submits, so it suits surveys and quizzes better than sales forms.

### 2. Claritia

Full disclosure: we build this one. [Claritia](/) fits you when the form is only the first step and someone should hear back from you afterwards. It builds your form from a sentence, or from one of 1,000 templates, and each answer can start a follow-up email workflow.

:::window form
You ask for a sign-up form, it appears, and then you ask for changes in plain words. This is Claritia with sample data.
:::

Your emails are drafted in your brand's voice, and nothing is sent until you approve it. The same workspace handles your email campaigns and social posts.

Here's what each part costs you:

- **Building with AI:** Your 30-day free trial comes with 100 AI credits, and a whole new form uses 10.
- **Google Forms import:** Included on every plan, the trial too.
- **Google Sheets:** Starts on Growth, at $39 a month billed yearly.

If you're wondering how far those credits go, it's a quick sum:

:::stats
title: What your trial's AI credits can build
100 | credits when you start
10 | credits for a whole new form
10 | new forms, if you spend them all that way
note: From Claritia's pricing page. Small changes to a form cost less than a new one.
:::

### 3. Fillout

Would you like a branded form that's tied closely to the tools you already use? That's what [Fillout](https://www.fillout.com/) is for. You can describe your form to its AI or drag it together, then add logic, file uploads, payments and signatures.

[![Fillout home page](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

It goes further than plain forms, too:

- Scheduling forms that sync with Google Calendar or Outlook
- PDF generation and workflows
- Login forms that let people edit past answers
- Custom domains and native integrations

You get Google Sheets among the integrations on its free plan.

### 4. Tally

If you'd rather type than drag, you'll feel at home in [Tally](https://tally.so/), because building a form there feels like writing a document. Tally AI builds a form from your prompt, and the Google Sheets integration is free for all users.

[![Tally home page](/assets/blog/tools/tally.webp)](https://tally.so/)

You build by adding blocks, and there's plenty for you to add:

- Contact details, file uploads, ratings and signatures
- Stripe payments
- Conditional logic, calculations and hidden fields
- Answer piping, which repeats an earlier answer in a later question

You can embed your form or show it as a popup, and your answers can go to Notion, Slack, Airtable or Google Sheets. It's hosted in Europe, without cookie tracking.

### 5. Jotform

Some forms come with paperwork attached. If yours do, [Jotform](https://www.jotform.com/) suits businesses, schools, nonprofits and public agencies like that. Its AI Form Generator builds a form from your prompt, and you can change it by drag and drop, with no code.

[![Jotform home page](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

It's strongest at what comes with your answers:

- One-time or recurring payments through many gateways
- Conditional logic, answer piping, prefilled fields and translations
- Submissions turned into PDFs, or sent to CRMs and spreadsheets
- Its own tools for tables, approval workflows, e-signatures and reports

Its Google Sheets integration can add new rows or update the ones you have.

For a full comparison with prices, you can read our list of the [best AI form builders](/blog/best-ai-form-builder). And if Google Forms itself feels too limited for you, there's a list of the [best Google Forms alternatives](/blog/best-google-forms-alternatives) too.

## FAQs about building a Google Form with AI

### Does Google Forms have AI?

Yes. Its AI tool is called "Help me create a form", it runs on Gemini, and it can draft you a form or a quiz. You'll only see it on an eligible Google Workspace or Google AI plan.

### Can I use Gemini in Google Forms for free?

You can't on a basic personal account, because Google lists it as part of its eligible Workspace and Google AI plans. It's also offered through Google's Workspace Experiments tester program.

### Can Gemini edit a Google Form I already made?

No, and if you run "Help me create a form" on it, you'd replace what's there. To add to a form you like, you can use "Help me write a question" or "Suggest questions" instead.

### What is the best AI form builder for Google Forms?

It's Gemini, if you're on an eligible plan, because it's built in. On a free account, you could try an add-on. For customer-facing forms that also start a follow-up email, you can build in Claritia and send your answers to Google Sheets from Growth.

### Can an AI form builder send answers to Google Sheets?

Yes. Fillout, Tally and Jotform all connect to Google Sheets, and Claritia does from Growth. You pick your sheet once, and new answers show up there on their own.

### Can I move my Google Form to another tool?

Yes. Claritia imports a Google Form from its edit link on every plan, your free trial included. Only the questions move, so you'll want to keep the old form if you still need its answers, which stay in Google.

## Get started with Claritia

The bottom line: AI can write your first draft from a clear prompt, and then you add the logic and connect the sheet yourself.

If your form is for leads or sign-ups, it's kind to give people something to expect after they submit. In Claritia, that could be:

- A follow-up email that goes out on its own
- A thank-you screen with a button to your booking page

For Ines, that email could be as friendly as this:

:::email
from: Your workshop company
subject: You're in, Ines. Here's what to bring
Hi Ines, your seat at the midday session is saved, and lunch will be nut-free.
You only need a laptop and one product question that's been bugging you. We'll send you the room and the bus stop two days before.
button: See the agenda
note: A sample email that goes out after she signs up. It uses two of her answers.
:::

You'd write it once, and everyone who signs up gets their own version.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your sign-up form and write its first email today, free for 30 days.

You can also see how the [Google Forms import](/integrations/google-forms) works, or browse 1,000 [form templates](/templates) for questions to borrow. We hope your first draft surprises you.
