---
title: How to Build a Google Form With AI (2027)
description: Use an AI Google Form builder three ways: Gemini in Google Forms, a Forms add-on, or an AI form builder that sends every answer to Google Sheets.
category: Forms
kind: form
date: 2026-11-19
updated: 2027-01-02
---

An AI Google Form builder turns a written description into a draft form, with the questions, field types and answer choices already filled in. There are three ways to get one: Gemini inside Google Forms, a Google Forms add-on, or a separate AI form builder that sends its answers to a Google Sheet.

Gemini needs an eligible Google plan. An add-on works with a free Google account. A separate builder suits forms that customers see.

This guide covers how to choose, how to write a prompt that gives you a usable draft, and how to add logic, connect a sheet and test the form before you share it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe your form in one sentence and have it built while you watch.

## Key takeaways

- Google Forms has its own AI tool, "Help me create a form", powered by Gemini. It needs an eligible Google Workspace or Google AI plan.
- Gemini drafts new forms and quizzes. Google says it can't edit an existing form or build a form with several sections.
- Add-ons such as [Form Builder GPT](https://workspace.google.com/marketplace/app/form_builder_gpt_myquizgpt/290631259928) add AI question writing to Google Forms itself.
- AI form builders such as [Claritia](/), [Fillout](https://www.fillout.com/), [Tally](https://tally.so/) and [Jotform](https://www.jotform.com/) build the form in their own editor and send answers to Google Sheets. In Claritia, the Sheets connection is on every plan.
- Whichever you use, the draft still needs you. Check the answer choices, add the logic yourself and send one test answer before you share the link.

## What you need to build a Google Form with AI

You need a Google account, a short plan for the form and somewhere to keep the answers. Have these ready:

- **A Google account.** It gives you Google Forms, Google Sheets and access to add-ons.
- **An eligible plan, if you want Gemini.** Without one, use an add-on or a separate AI form builder.
- **A list of what you need to know.** Decide who fills in the form and what you'll do with each answer.
- **A Google Sheet.** All three methods can send answers to one.

Spend five minutes on the list. AI writes questions well, but it can't tell which answers you'll use, so it may add more than you need.

Here is an example that runs through this guide, with illustrative details. You do the marketing for a product roadmap app, the company runs half-day workshops for product teams, and you need a sign-up form with three sessions to choose from. Before you open any tool, write down each question and what its answer is for:

:::board
title: Plan for the workshop sign-up form
columns: Question | What you'll use it for | Decision
Name and work email | Confirm the seat | +Keep
Company and job title | Fit the examples to the group | +Keep
Session | Set up the room | +Keep
Dietary needs | Order lunch | +Keep
Phone number | No use yet | -Leave out
How did you hear about us? | No use yet | -Leave out
pop: list | Six details to ask for | Each one has a job
:::

If you can't say what an answer is for, leave the question out.

## Step 1: Choose a way to build a Google Form with AI

Your Google plan and your audience decide this:

| Way | Best for | What it costs | Answers in Google Sheets |
|---|---|---|---|
| Gemini in Google Forms | Teams already on an eligible Google plan | Included in eligible Google Workspace and Google AI plans | Yes, through a linked sheet |
| A Google Forms add-on | Free Google accounts that want AI in Forms | Varies by add-on | Yes, the form stays a Google Form |
| An AI form builder | Lead forms, payments and branded forms | Free plans on Fillout, Tally, Jotform and Claritia | Yes, through each tool's integration |

For internal surveys, class quizzes and team polls, Gemini or an add-on is enough. For forms that customers see, an AI form builder gives you more control over how the form looks, who sees which question and what happens after someone submits.

The roadmap company needs both. The sign-up form is often a customer's first contact, so it goes in an AI form builder. The feedback survey after each workshop can stay in Google Forms.

## Step 2: Write a prompt for an AI form builder

Tell the AI everything you already know. It fills every gap with a guess, and each wrong guess is something you fix by hand.

A useful prompt covers four things:

- Who will fill in the form
- What you need to collect
- Any answer choices you already know
- How long the form should be

The workshop plan above turns into this prompt:

> "Create a registration form for a half-day product workshop. Ask for name, work email, company, job title, which of three sessions they want (morning, midday with lunch, afternoon), and any dietary needs. Keep it under 8 questions."

A good draft from that prompt has six questions and your real sessions in it:

:::form
title: Save your seat at the product workshop
text: Half a day. The midday session includes lunch.
Name | Ines Duarte
Work email | ines@example.com
Company | Harbor Labs
Job title | Product manager
Which session would you like? | Morning / *Midday, with lunch* / Afternoon
Any dietary needs? | No nuts
button: Save my seat
:::

A vague prompt leaves that work to you. Google's help page gives the same advice, that more detail gets you a better form. Compare the two drafts:

:::compare
left: "Make an event form"
right: The full workshop prompt
Questions that could fit any event | Questions for a half-day workshop
You type in the sessions yourself | Your three sessions are already there
As many questions as the AI likes | Fewer than 8 questions
:::

***Pro tip:** End the prompt with what you'll do with the answers, such as "we'll use this to order lunch and print name badges." It gives the AI a reason to leave out questions you would never use.*

## Step 3: Create a Google Form with Gemini

If your plan includes Gemini, this is the shortest route, because you never leave Google Forms. The steps come from [Google's help page](https://support.google.com/docs/answer/16346789?hl=en), read in November 2026:

1. On your computer, open a new form in [Google Forms](https://www.google.com/forms/about/).
2. In the window that opens, or from the toolbar, click **Help me create a form**.
3. Type your prompt and click **Create**.
4. Read the draft. To try again, edit the prompt or click **Recreate**. Google warns that you can't return to an earlier version after you recreate.
5. When the draft looks right, click **Create form**.

[![Gemini window in Google Forms with three sample prompts and a prompt box with a Create button](/assets/blog/vendor/google-forms-gemini-create-01.webp)](https://support.google.com/docs/answer/16346789?hl=en)

The same tool makes quizzes. Gemini marks the correct answers and sets the points. Click **Show answer key** and check every answer before you publish, because a wrong key marks correct students down.

[![Gemini quiz draft in Google Forms with a point value, a marked correct answer, Show answer key, Recreate and Create quiz](/assets/blog/vendor/google-forms-gemini-quiz-01.webp)](https://workspaceupdates.googleblog.com/2026/07/use-gemini-in-google-forms-to-quickly-create-a-new-quiz.html)

To add questions once the form exists, use **Help me write a question** or **Suggest questions**. Google says they work only when the form:

- Has a title
- Has at least 2 questions
- Is in English
- Has a single section

[![Suggested questions panel in Google Forms with two questions checked and an Insert 2 suggestions button](/assets/blog/vendor/google-forms-gemini-suggest-01.webp)](https://workspaceupdates.googleblog.com/2025/08/gemini-google-forms-suggest-questions.html)

The last condition affects the order of your work. Add every question you want from Gemini first, then split the form into sections in step 6.

## Step 4: Create a Google Form with an AI add-on

Without Gemini, an add-on from the [Google Workspace Marketplace](https://workspace.google.com/marketplace) does a similar job. You install it, open it from your form, and it adds the questions it writes to that form.

Two to look at:

- **[Form Builder GPT](https://workspace.google.com/marketplace/app/form_builder_gpt_myquizgpt/290631259928)** by MyQuizGPT writes quizzes, surveys and registration forms from a prompt, a file or Google Drive content. You choose which questions to keep before they're added.
- **[Form Builder](https://workspace.google.com/marketplace/app/form_builder/133781775166)** imports questions from Sheets, Docs, Slides, PDFs, Word files and images. Its listing says it can also write questions with AI.

The second saves retyping when the questions already exist, such as on a scan of last year's feedback form.

Add-ons are made by other companies, so check three things on the listing before you install one:

- **Permissions:** what it can open in your account, such as your Drive files.
- **Privacy policy:** what happens to the content you give it.
- **Cost:** what you pay once any free use runs out.

## Step 5: Create a form with an AI form builder

An AI form builder drafts the whole form in its own editor and sends each answer to a sheet you connect. In [Claritia](/), it works like this:

1. Start the free trial, go to **Forms** and choose **New form**, then **Create with Tia**. Tia is the AI agent.
2. Describe the form in one sentence, with the audience and what you need to know.
3. Ask for changes, or click a question and edit it yourself.
4. Add rules in the **Logic** tab and write the thank-you message.
5. Open the form's **Settings**, then **Integrations**, add Google Sheets and pick a sheet. This works on every plan.

Here is the path for the workshop form, from the sentence to the first sign-up:

:::steps
title: From one sentence to the first sign-up
pen | Type the prompt | Audience, questions and length
form | Correct the draft | Set the real session times
link | Share the link | In an email to past customers
grid | Get the answer | Ines becomes a row in the sheet
:::

If you already have a Google Form, you don't need to start again. You can [import a Google Form into Claritia](/integrations/google-forms) by pasting its edit link. The questions come over, and the original form isn't changed.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to bring over a Google Form you already have and send a reply to everyone who fills it in.

## Step 6: Add logic and sections to a Google Form

Logic shows a question only to the people it applies to. Plan to set it up yourself, because AI drafts often miss it.

Read the draft and look for questions that depend on an earlier answer. On the workshop form, dietary needs matter only for the session with lunch. Suppose you also add billing details, for bookings a company pays for, and a team name, for groups. This is who should see each one:

:::board
title: Extra questions by answer
columns: Person | One of their answers | Extra question
Ines | Midday, with lunch | #Dietary needs
Omar | Morning | None
Priya | My company is paying | #Billing details
Jon | Booking for a group | #Team name
pop: flow | Omar goes straight to the end | Nothing extra applies to him
:::

How you build this depends on the tool:

- **In Google Forms,** logic works through sections. You put the extra question in its own section and send people there based on their answer. Gemini can't build forms with several sections, so add them after the draft.
- **In most AI form builders,** you ask the AI for the change or add a show-if rule in the editor. Claritia includes conditional logic and page skips on every plan.

## Step 7: Send Google Form answers to Google Sheets

Connect the sheet before the first real answer arrives. You can then see from a test answer whether the columns make sense.

- **In Google Forms:** open **Responses**, click **More** and choose **Select destination for responses**. Create a new spreadsheet or pick one you have.
- **In Claritia:** on every plan, each answer adds a row to the sheet you pick, and a new question gets its own column. The [Google Sheets integration](/integrations/google-sheets) page has the details.
- **In Fillout, Tally and Jotform:** open the Google Sheets integration, connect your Google account and pick the sheet.

In Google Forms, the sheet link appears at the top of the **Responses** tab:

[![Google Forms Responses tab with a response count, a Link to Sheets button and the Accepting responses toggle](/assets/blog/vendor/google-forms-link-to-sheets-01.webp)](https://workspaceupdates.googleblog.com/2026/11/get-actionable-insights-with-gemini-in-Google-Forms.html)

Once people sign up, the sheet becomes your working list. The roadmap company reads its lunch order straight from the last column:

:::board
title: Workshop sign-ups in Google Sheets
columns: Name | Session | Dietary needs
Ines Duarte | Midday | No nuts
Omar Haddad | Morning | Not asked
Priya Nair | Midday | Vegetarian
Jon Berg | Midday | None
pop: grid | Three lunches to order | One vegetarian, one without nuts
:::

Our guide to [Google Sheets form builders](/blog/best-google-sheets-form-builders) compares more tools that fill a sheet for you.

## Step 8: Test and share a Google Form

Fill in the form yourself before anyone else sees it, once on a phone and once on a computer. Check that:

- Each answer lands in the right column of the sheet
- The logic sends you down the right path
- The answer choices match what you offer, because AI may have invented some
- The thank-you message says what happens next

Then ask one other person to fill it in. You already know what every question means, so you may miss wording that can be read two ways. One tester found two problems in an early draft of the workshop form:

:::board
title: Notes from one tester
columns: AI's wording | How it was read | Clearer wording
Which time works for you? | -A time for a call | +Which session would you like?
Any restrictions? | -Dates to avoid | +Any dietary needs?
Job title | +As intended | No change
pop: pen | Two questions to rewrite | Both looked fine on screen
:::

***Pro tip:** Ask the tester to read each question aloud and say what they think it's asking. That exposes a double meaning faster than asking whether the form is clear.*

When everything works, share the link, embed the form on your site or send it by email. In Claritia, the link and the embed code sit in one panel:

![Claritia share panel with the form link, one-line embed code and display options](/assets/blog/ui/ui-forms-share.webp)

Start with a small group. Send the link to five past customers, read their answers, then email everyone else.

## Common problems with AI in Google Forms

Most problems come from a plan limit or a rule about which forms Gemini can work on:

- **You can't find "Help me create a form".** Your account may not be on an eligible plan, or you may be on a phone. Google says the tool works on desktop.
- **Gemini replaced your form.** Google says that using it on a form with content replaces that form with the new draft. Always start from a new, blank form.
- **You don't see "Suggest questions".** Add a title and at least 2 questions, and keep the form to one section.
- **The draft has too many questions.** Ask for a set number in the prompt, or delete the extras.
- **Answers aren't showing in the sheet.** Check that the sheet is still linked, or reconnect the integration in your form tool.

The second problem is the costly one, because the old version is gone. To try Gemini on a form you rely on, use a copy.

## Tools that can build a Google Form with AI

Google Forms with Gemini makes a true Google Form. The other four make their own forms and send the answers to Google Sheets.

We read the prices for Fillout, Tally and Jotform on December 22, 2026, and Claritia's on January 2, 2027:

| Tool | Free plan | Paid plans start at, billed yearly | Google Sheets |
|---|---|---|---|
| Google Forms with Gemini | Not for Gemini | Depends on your Google plan | Built in |
| Claritia | 100 submissions a month, unlimited forms | $47 a month | On the free plan |
| [Fillout](https://www.fillout.com/pricing) | 1,000 responses a month | $15 a month | On the free plan |
| [Tally](https://tally.so/pricing) | Unlimited forms and responses, within fair use | $24 a month | On the free plan |
| [Jotform](https://www.jotform.com/pricing/) | 5 forms, 100 submissions a month | $34 a month | Yes |

### 1. Google Forms with Gemini

[Google Forms](https://www.google.com/forms/about/) is Google's own tool for forms, surveys and quizzes, and Gemini is the AI built into it. It's the easiest choice if your team already works in Google Workspace on an eligible plan.

[![Google Forms home page](/assets/blog/tools/google-forms.webp)](https://www.google.com/forms/about/)

Beyond the AI draft, you can show questions based on earlier answers, share the form by email, link or embed, see answers as live charts and export them to Google Sheets.

**Strong fit:** surveys, quizzes and internal sign-ups. **Look elsewhere if** each answer is a possible customer, because Google Forms does little after someone submits.

### 2. Claritia

[Claritia](/) is an agentic marketing platform that covers email, social posts, forms and campaigns. It doesn't create a file in Google Forms. It builds the form in its own editor, in your brand's look, and keeps Google Sheets filled with the answers.

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

**How the AI works:** Claritia first reads your website and saves its colors, fonts and button style. You then give Tia a sentence, a screenshot, a PDF or the link to a Google Form. She writes the questions, splits them into pages and answers follow-up requests in the same chat. Here, one sentence made the form and a second one added a phone number:

![Claritia building a workshop sign-up form from a one-sentence request, with a follow-up request to add a phone number](/assets/blog/ui/ui-forms-build.webp)

**What it adds to a Google Form:**

- **Question-level logic:** a question can appear because of one earlier answer, so a dietary question only shows to people who are staying for lunch. In Google Forms, an answer can move someone to a different section and nothing finer.
- **A reply by email:** every new form has a workflow with a confirmation to the person and a notice to your team. You can add a reminder that goes out a few days before the workshop.
- **More ways to share it:** the form can be a link, a QR code, a popup or part of your page. It can also close itself on a date or after a set number of sign-ups.
- **More question types:** there are 77, including ranking, signatures, repeating groups and calculations.

**Who gets the most from it:** marketers and event teams whose form goes to customers, and who would otherwise copy addresses from a sheet into an email tool.

**What each part costs:** the 14-day trial includes 100 AI credits in total, and the Free plan has 100 a month. A whole new form uses about 10 and a small change uses 1, so the workshop form with three fixes would use 13. The Google Forms import and the Sheets connection are on every plan. Free covers 100 submissions and 500 emails a month for one person, with a Claritia badge. Growth costs $59 a month, or $47 billed yearly, for 2,500 submissions and 10,000 emails.

**Limits to know first:** past answers stay in Google when you import a form. Results are a table and a count for each page, with no chart for each question like the ones Google Forms draws. Edits you make in the sheet don't change anything in Claritia.

**Strong fit:** sign-up and lead forms where people should hear back from you. **Look elsewhere if** you need more than 100 free submissions a month, or only want a form and a sheet. Fillout and Tally are better for that.

### 3. Fillout

[Fillout](https://www.fillout.com/) is an online form builder for branded forms that connect to the tools you already use. You describe the form to its AI or drag it together. Logic, payments and the Google Sheets connection are on the free plan.

[![Fillout home page](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

It also covers:

- Scheduling forms that sync with Google Calendar or Outlook
- PDF generation and workflows
- Signatures and login forms that let people edit past answers, from the Starter plan
- Custom domains, on the Business plan

**Strong fit:** a free form that takes payments, uses logic and fills a sheet. **Look elsewhere if** you want Fillout's badge gone at no cost.

### 4. Tally

[Tally](https://tally.so/) is a form builder that works like a text document, which suits people who would rather type than drag. Tally AI builds a form from your prompt, and the Google Sheets integration is free for everyone.

[![Tally home page](/assets/blog/tools/tally.webp)](https://tally.so/)

You build by adding blocks for contact details, file uploads, ratings, signatures and Stripe payments. Conditional logic, calculations, hidden fields and answer piping, which repeats an earlier answer in a later question, are all there too.

You can embed the form or show it as a popup, and answers can also go to Notion, Slack or Airtable. Tally is hosted in Europe, without cookie tracking.

**Strong fit:** small teams that want unlimited forms for free. **Look elsewhere if** you need Tally's branding removed without paying, since that starts on Pro.

### 5. Jotform

[Jotform](https://www.jotform.com/) is a drag and drop form builder used by businesses, schools, nonprofits and public agencies. Its AI Form Generator builds a form from your prompt, and you can change it without code.

[![Jotform home page](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

It's strongest at the paperwork around a form:

- One-time or recurring payments through many gateways
- Conditional logic, answer piping, prefilled fields and translations
- Submissions turned into PDFs, or sent to CRMs and spreadsheets
- Its own tables, approval workflows, e-signatures and reports
- A Google Sheets integration that adds new rows or updates existing ones

**Strong fit:** forms that end in a signed document or an approval. **Look elsewhere if** several people need to build forms, because every plan below Enterprise has one user.

For a full comparison, read our list of the [best AI form builders](/blog/best-ai-form-builder). If Google Forms itself is too limited for you, see the [best Google Forms alternatives](/blog/best-google-forms-alternatives).

## FAQs about building a Google Form with AI

### Does Google Forms have AI?

Yes. The tool is called "Help me create a form", it runs on Gemini, and it drafts forms and quizzes. It appears only on eligible Google Workspace and Google AI plans.

### Can I use Gemini in Google Forms for free?

Not on a basic personal account. Google lists it as part of its eligible Workspace and Google AI plans, and also offers it through the Workspace Experiments tester program.

### Can Gemini edit a Google Form I already made?

No. Running "Help me create a form" on an existing form replaces its content. To add to a form you like, use "Help me write a question" or "Suggest questions".

### What is the best AI form builder for Google Forms?

Gemini, if you're on an eligible plan, because it's built in. On a free account, try an add-on. For customer-facing forms that also start a follow-up email, build the form in Claritia and send the answers to Google Sheets.

### Can an AI form builder send answers to Google Sheets?

Yes. Fillout, Tally and Jotform all connect to Google Sheets, and so does Claritia. You pick the sheet once, and new answers arrive on their own.

### Can I move my Google Form to another tool?

Yes. Claritia imports a Google Form from its edit link on every plan, the free one included. Only the questions move. Past answers stay in Google, so keep the old form if you still need them.

## Get started with Claritia

AI gives you a first draft in seconds. The plan before it and the test after it are what make the form work, so start with the list: each question you want to ask, and what you'll do with the answer.

Then decide what people receive after they submit. A thank-you screen can carry a button to your booking page, and a follow-up email can confirm the details. For Ines, that email could read like this:

:::email
from: Your roadmap app
subject: Your seat at the midday workshop is saved
Hi Ines, your seat at the midday session is confirmed, and your lunch will be free of nuts.
Bring a laptop and one roadmap question you'd like to work on. We'll send the room and directions two days before.
button: See the agenda
pop: form | Written from her answers | Midday session, no nuts
:::

You write it once, and each person gets the details that match their answers. Follow-up emails, with your own wording and timing, are on every plan and in the trial.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days to build your sign-up form and see a follow-up email go out, with no card needed.

You can also read how the [Google Forms import](/integrations/google-forms) works, or browse 1,000 [form templates](/templates) for questions to reuse.
