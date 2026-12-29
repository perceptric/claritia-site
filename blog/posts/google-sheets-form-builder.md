---
title: 8 Best Form Builders for Google Sheets in 2027
description: Compare 8 form builders for Google Sheets that add every answer as a new row. See which plan includes the sync, what it can do and how to set it up.
category: Integrations
kind: integration
date: 2026-11-19
updated: 2026-12-26
---

A form builder for Google Sheets adds each form answer to your spreadsheet as a new row, so nobody has to type it in. For internal forms, [Google Forms](https://www.google.com/forms/about/) is free and already connected. For forms your customers see, [Tally](https://tally.so/) and [Fillout](https://www.fillout.com/) both include the sync on their free plans.

Most tools look alike on the first day. The differences appear later, when you add a question, a send fails or the same row arrives twice.

This guide compares eight form builders by what the sync does, which plan includes it and what it costs, then walks through the setup.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your form and send a follow-up email after each answer, free for 14 days.

## Key takeaways

- Every tool below adds each form answer to your Google Sheet as a new row, through a linked sheet or a built-in integration.
- All eight include Google Sheets for free. How many answers you get ranges from 10 a month on Typeform to no set number on Google Forms and Tally.
- Before you choose, find out what happens when you add a question, whether old answers can be sent too, and whether the tool retries when a send fails.
- Top picks: [Claritia](/), [Google Forms](https://www.google.com/forms/about/), [Fillout](https://www.fillout.com/), [Tally](https://tally.so/), [Jotform](https://www.jotform.com/), [Paperform](https://paperform.co/), [Typeform](https://www.typeform.com/) and [Zoho Forms](https://www.zoho.com/forms/).
- [Claritia](/) fits when the form should also start follow-up emails and send the lead to your CRM. Its Google Sheets sync is on every plan, the free one included, and CRMs start on Growth.

## What is a form builder for Google Sheets?

A form builder for Google Sheets is a form tool that sends every answer to a Google Sheet on its own. You connect your Google account once and pick a sheet. From then on, each submission adds a row, with one column for each question.

This guide follows an illustrative farm. You pack vegetable boxes for 160 households, and each one orders about twice a month. Customers order and change their boxes by text, by email and at the market stall, and you copy everything into one sheet before packing day. A form replaces the copying:

:::form
title: Order your vegetable box
text: Orders for this week close on Tuesday at noon.
Name | Noor Haddad
Email | noor@example.com
Which box? | Small / *Large*
Pickup day | *Wednesday* / Friday
button: Order my box
:::

Seconds later, Noor's order is the newest row in the sheet you pack from:

:::board
title: Box orders
columns: Sent | Name | Box | Pickup
Mon 18:40 | Ben Carver | Small | #Friday
Mon 19:05 | Rosa Lim | Large | #Wednesday
Mon 19:22 | Noor Haddad | Large | #Wednesday
pop: grid | A new row, already filled in | One column for each question
:::

The same setup works for event sign-ups, stock requests, job applications, lead lists and anything else you track in a spreadsheet. Beyond the row itself, many tools can add a time stamp, send older answers when you first connect, save files to Google Drive, and retry when a send fails.

## How to choose a form builder for Google Sheets

Nearly any form tool can add a row. Compare them on how they behave when something changes or goes wrong.

### 1. Check which plan includes the Google Sheets sync

Look at two numbers together: the price of the first plan with the sync, and the number of answers that plan allows each month. A free sync with a cap of 10 answers a month can't carry a farm with 160 customers.

The farm expects about 320 answers a month. That number decides which free plans are large enough.

### 2. Find out what a new question does to your sheet

Your form will change. In some tools, a new question gets its own column automatically. In others, you match it to a column by hand, and until you do, those answers may not reach the sheet.

Suppose the farm adds "Anything to leave out?" halfway through the season. With automatic columns, the sheet looks like this the next day:

:::board
title: Box orders, after adding a question
columns: Name | Box | Leave out
Rosa Lim | Large | ~Not asked yet
Ben Carver | Small | ~Not asked yet
Ivy Chen | Small | +No beets
Omar Said | Large | +No kale
pop: plus | The column added itself | Older rows stay as they were
:::

### 3. Make sure the same answer can't land twice

A good tool won't add an answer again when a send runs a second time. Duplicates matter most in a sheet you count from. One repeated row means the farm packs a box nobody ordered.

### 4. Look for a safe copy when a send fails

Choose a tool that saves answers itself first and then sends them to the sheet. You then lose nothing if Google is busy or your connection has expired.

You also need to know when it happens. Look for automatic retries, an email when a sync starts to fail, and a log like this one, where you can see each send:

:::board
title: Sync log for the box order form
columns: Answer from | Sent to sheet | Status
Rosa Lim | Mon 19:05 | +Added
Noor Haddad | Mon 19:22 | -Failed, Google was busy
Noor Haddad | Mon 19:27 | +Added on retry
Ivy Chen | Tue 08:14 | +Added
pop: shield | One retry, one row | Noor's order wasn't lost or doubled
:::

### 5. Think about what else the form has to do

The row may be the smallest part of the job. Depending on your form, you might need:

- Logic that hides questions some people don't need
- A payment or a deposit
- A design that matches your brand
- An email back to the person who filled it in

If customers should pay when they order, that narrows your choice faster than anything to do with spreadsheets.

***Pro tip:** Before you sign up, search the tool's help pages for "Google Sheets." If a page explains what to do when a sync fails, the company has planned for it.*

## The 8 best form builders for Google Sheets in 2027

Read the "Google Sheets on" column next to the free plan column. Together they show what you can do before you pay.

| Tool | Best for | Free plan | Google Sheets on | Paid from |
|---|---|---|---|---|
| [Claritia](/) | Lead forms with follow-up emails | Yes, 100 submissions a month | Free plan | $47 a month, billed yearly |
| [Google Forms](https://www.google.com/forms/about/) | Quick internal forms | Free with a Google account | Every account | $7 a user a month, with Google Workspace |
| [Fillout](https://www.fillout.com/) | A big free plan | Yes, 1,000 responses a month | Free plan | $15 a month, billed yearly |
| [Tally](https://tally.so/) | Free forms with no submission cap | Yes, unlimited within fair use | Free plan | $24 a month, billed yearly |
| [Jotform](https://www.jotform.com/) | Updating rows that already exist | Yes, 5 forms and 100 submissions | Free plan | $34 a month, billed yearly |
| [Paperform](https://paperform.co/) | Building a form from your sheet | Yes, 30 submissions a month | Every plan | $49 a month, billed yearly |
| [Typeform](https://www.typeform.com/) | Branded, one-question forms | Yes, 10 responses a month | Free plan | $28 a month, billed yearly |
| [Zoho Forms](https://www.zoho.com/forms/) | High volume at a low price | Yes, 3 forms and 500 submissions | Free plan | $10 a month, billed yearly |

We read these prices and limits on December 22, 2026, on each company's own page, and Claritia's on December 29. Zoho Forms is the exception: its prices and form count were read in November 2026, and its submission limits on December 26, 2026. What each Google Sheets integration does comes from the tools' pages, read in November 2026.

For most forms, the monthly limit decides it. Google Forms and Tally don't set a monthly number. These are the rows you'd get for free from the other six:

:::chart
title: New rows you can add to your sheet each month for free
unit:
Fillout: 1,000
Zoho Forms: 500
Claritia: 100
Jotform: 100
Paperform: 30
Typeform: 10
:::

Match that to how busy your form will be:

- **A handful of answers:** any of them will do.
- **A few hundred a month:** Zoho Forms, Fillout or Tally.
- **More than 1,000 a month for free:** Tally or Google Forms.

## 1. Claritia

[Claritia](/) is an agentic marketing platform that keeps your form, emails, social posts and campaigns in one workspace. It's our own product, and it fits when each new row is a person you need to write back to.

You describe your form in a sentence or start from one of 1,000 templates. Claritia drafts the follow-up emails in your brand's voice, and you approve them before any are sent. For the farm, Noor's order adds a row to the sheet and sends her this:

:::email
from: Your farm
subject: Your large box is set for Wednesday
Hi Noor, your order is in. Your large box will be ready at the farm gate on Wednesday from 3 pm to 7 pm.
Need to change it? Reply before Tuesday at noon and we'll update your order.
button: See what's in this week's box
:::

The [Google Sheets integration](/integrations/google-sheets) adds the row, and the same answer can also create a lead in your CRM and post an alert in Slack:

![Claritia's list of integrations with HubSpot, Slack and Google Sheets switched on](/assets/blog/ui/ui-forms-integrations.webp)

The free trial includes the sync, so you can test the form, the emails and the rows in your own sheet. After 14 days, the sync keeps working on the Free plan, for up to 100 submissions a month.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

### Key features

- **New questions, new columns:** a question you add gets its column on the next answer.
- **No duplicates:** when a send runs again, it looks for its row first.
- **A safe copy:** every answer is saved in Claritia before it's sent, and the send retries if Google Sheets is busy.
- **Clear rows:** each one starts with the time, the submission's ID and the form.
- **Follow-ups:** an answer can start an email workflow that waits or branches on what the person said.

### Pros

- **More than a sheet:** one answer can go to HubSpot, Slack and your sheet at once.
- **Free teammates:** you can add your whole team on every paid plan.

### Cons

- **Small free plan:** 100 submissions a month for one person, with a Claritia badge on the form. After that, plans start at $59 a month.
- **Newer tool:** it has a smaller marketplace than the others here, and no Zapier or Make apps yet.
- **No built-in meeting booking:** you'd use a separate scheduling tool.

### Pricing

You pay for the emails you send, with no charge per form, or per person on a paid plan.

- **Free trial:** $0 for 14 days, with 1,000 emails, 250 form submissions and 100 AI credits. No card needed.
- **Free:** $0, for one login. The monthly limits are 100 submissions, 500 emails and 100 AI credits. Google Sheets is included.
- **Growth:** $59 a month ($47 billed yearly). It includes 10,000 emails, 2,500 submissions and 2,000 AI credits a month, along with HubSpot and other CRMs, e-signatures and Stripe payments.
- **Pro:** $199 a month ($159 billed yearly) for 50,000 emails, 10,000 submissions and 7,500 AI credits. Partial answers, inbox health and follow-ups from your own domain start here.
- **Scale:** $499 a month ($399 billed yearly) for 200,000 emails, 20,000 AI credits and unlimited submissions, plus Salesforce and your own domain for forms.
- **Enterprise:** custom volume and a named account manager.

Another 10,000 emails cost $15 on Growth, $10 on Pro and $7 on Scale.

## 2. Google Forms

[Google Forms](https://www.google.com/forms/about/) is Google's free form tool, and it links to Google Sheets without any setup. Start here if the form is for your own team or a class, and its appearance doesn't matter much.

From the **Responses** tab, you link the form to a new spreadsheet or one you already have. Google Sheets lays the answers out as a table, and anyone who can edit the form gets access to a new response sheet automatically.

[![Google Forms Responses tab with a response count, a Link to Sheets button and the Accepting responses toggle](/assets/blog/vendor/google-forms-link-to-sheets-01.webp)](https://workspaceupdates.googleblog.com/2026/11/get-actionable-insights-with-gemini-in-Google-Forms.html)

The farm could use it to ask regular customers which vegetables to plant next year. For orders from the public, the lack of payments and the plain design would hold it back.

[![Google Forms homepage](/assets/blog/tools/google-forms.webp)](https://www.google.com/forms/about/)

### Key features

- **Linked sheet:** create a new spreadsheet or choose an existing one.
- **Unlink any time:** old rows stay, and new answers stop arriving.
- **Question logic and quizzes:** show questions based on earlier answers, or score a test.
- **Shared editing:** several people can work on one form and watch responses come in as charts.

### Pros

- **Free and built in:** there's no other account or integration to set up.
- **Fits Google Workspace:** the sheet sits in your Drive like any other file.

### Cons

- **Basic design:** you get few ways to match your brand.
- **No payments or booking:** neither is built in.
- **Limits on size:** since September 2026, each form can hold 500,000 responses, with 1 GB of total storage.

### Pricing

- **Personal:** free with your Google account.
- **Business:** part of [Google Workspace](https://workspace.google.com/pricing), which starts at $7 a month for each user on a one-year commitment.

## 3. Fillout

[Fillout](https://www.fillout.com/) is an online form builder with Google Sheets included on every plan. It's the best match for a growing team that wants to start for free, because that plan gives you 1,000 responses a month and unlimited seats.

You build by dragging fields, or describe the form and let AI set it up. The farm's 320 answers a month would fit with room to spare, and it could take payment in the same form. This is what a sheet filled by Fillout looks like:

[![Google Sheet filled by a Fillout form, with Submission ID, Submission time and a column for each form field](/assets/blog/vendor/fillout-google-sheets-01.webp)](https://www.fillout.com/help/google-sheets)

Fillout also offers scheduling forms that sync with Google Calendar or Outlook, which helps if your sheet is really a list of appointments.

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

### Key features

- **Integrations on the free plan:** Google Sheets, Airtable, Notion, HubSpot and webhooks.
- **Logic, calculations and payments:** all three are free.
- **PDFs:** generate one from each submission.
- **Login forms:** people return to edit past answers, from the Starter plan.

### Pros

- **Large free plan:** 1,000 responses a month is the highest set number among these free plans.
- **No charge per person:** everyone can build forms on every plan.

### Cons

- **Free plan branding:** free forms carry a Fillout badge.
- **Partial answers cost more:** you need Business to see partial submissions, and to use your own domain.

### Pricing

- **Free:** $0, with 1,000 responses a month.
- **Starter:** $15 a month billed yearly, with 2,000 responses.
- **Pro:** $40 a month billed yearly, with 5,000 responses.
- **Business:** $75 a month billed yearly, with unlimited responses.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build the form and its follow-up email before you choose a plan.

## 4. Tally

[Tally](https://tally.so/) is a form builder that works like a text document, with a Google Sheets integration that's free for everyone. Choose it if you expect a lot of answers and don't want to watch a limit, because submissions are unlimited within fair use.

You type your questions and add blocks for file uploads, ratings, signatures and Stripe payments. Conditional logic, calculations and hidden fields work the same way, all on the free plan.

The sheet connection is one of the most careful in this list. When you connect, one switch sends your existing submissions too:

[![Tally Connect with Google Sheets window with spreadsheet and sheet pickers and an Export existing submissions toggle](/assets/blog/vendor/tally-google-sheets-01.webp)](https://tally.so/help/google-sheets-integration)

Tally is hosted in Europe and uses no cookie tracking, which helps if your customers ask where their data goes.

[![Tally homepage](/assets/blog/tools/tally.webp)](https://tally.so/)

### Key features

- **Column changes are safe:** you can move or delete columns, and the sync keeps working.
- **Sync log:** see each send, and resend any that failed.
- **Failure alerts:** you get an email the first time a sync starts to fail.
- **Several sheets:** connect one form to more than one spreadsheet.

### Pros

- **No submission cap:** forms and submissions are unlimited within fair use.
- **Free payments:** Tally adds no fee of its own to Stripe's.

### Cons

- **Partial answers skip the sheet:** partial submissions don't trigger the integration.
- **Times in UTC:** you add a formula to show your local time.
- **Emails to respondents need Pro:** the free plan won't write back to the person who filled in the form.

### Pricing

- **Free:** $0, with no set number of forms or submissions.
- **Pro:** $29 a month, or $24 if you pay yearly. It removes Tally's branding and adds emails to respondents.
- **Business:** $89 a month, or $74 if you pay yearly.

## 5. Jotform

[Jotform](https://www.jotform.com/) is an online form builder that can change a row as well as add one. That suits a sheet where each person should have a single line, such as a stock count, a membership record or an order list.

Its Google Sheets integration sends new answers across right away. Jotform also lists ways to update existing rows from a form. At the farm, Noor could move her own pickup day without anyone editing the sheet:

:::board
title: Noor's row, before and after her change
columns: Column | Monday | Tuesday
Name | Noor Haddad | Noor Haddad
Box | Large | Large
Pickup | Wednesday | +Friday
Rows for Noor | 1 | +Still 1
pop: form | Changed from a form | Nobody edited the sheet by hand
:::

The free plan stops at 100 submissions a month, so the farm would need Bronze.

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

### Key features

- **Row updates:** change existing data in a sheet from a form.
- **Logic and prefill:** conditional logic, answer piping and prefilled fields.
- **Payments:** one-time and recurring, through many gateways.
- **Translations:** offer one form in several languages.
- **Related tools:** tables, approvals, e-signatures, PDFs and reports.

### Pros

- **More than adding rows:** it suits lists you keep up to date.
- **Large template library:** you'll find ready-made forms and widgets for most uses.

### Cons

- **Small free plan:** 5 forms and 100 submissions a month.
- **One user:** every plan is for a single user until Enterprise.

### Pricing

- **Starter:** free, for 5 forms and up to 100 submissions a month.
- **Bronze:** $34 a month billed yearly, with 1,000 submissions.
- **Silver:** $39 a month billed yearly, with 2,500 submissions.
- **Gold:** $99 a month billed yearly, with 10,000 submissions.

## 6. Paperform

[Paperform](https://paperform.co/) is a form builder that can turn a spreadsheet you already have into a form. It saves the most time when the sheet came first.

Type /google in a blank form, pick your spreadsheet, and check the questions it creates. Each column heading becomes one, and Paperform sets up a row for each submission. The farm's sheet would turn into this:

:::board
title: From sheet headings to form questions
columns: Heading in the sheet | Question in the form | Check it
Name | Name | +Ready
Email | Email | +Ready
Box | Box | -Add Small and Large
Pickup | Pickup | -Add the two days
pop: pen | A quick edit | Then the form is ready to share
:::

You start that import from Paperform's slash menu:

[![Paperform slash menu showing Import questions from Google Sheets under Quick integrations](/assets/blog/vendor/paperform-google-sheets-01.webp)](https://paperform.co/help/articles/quick-integrations/)

The editor feels like a document, and a form can show one question at a time. Paperform is aimed at small businesses that want one form to take the details, the booking and the payment.

[![Paperform homepage](/assets/blog/tools/paperform.webp)](https://paperform.co/)

### Key features

- **Stepper workflows:** look up, update and format rows, on every plan.
- **Bookings and payments:** take both in the form, with Stripe, PayPal, Square or Braintree.
- **Contracts:** send them for signature through Papersign.
- **Calculations and scoring:** spreadsheet-style formulas, from the Pro plan.

### Pros

- **Fastest setup from an existing sheet:** you don't retype the questions.
- **Updates rows too:** a returning customer can update their row through Stepper.

### Cons

- **Small free plan:** you get 30 submissions a month.
- **Sheet changes need care:** Paperform says changing a connected sheet later can push answers into the wrong columns.

### Pricing

- **Free:** $0, with 30 submissions a month.
- **Pro:** $49 a month billed yearly. Submissions are unlimited, under a fair use policy.
- **Business:** $124 a month billed yearly.

## 7. Typeform

[Typeform](https://www.typeform.com/) is a form builder that asks one question at a time and adapts to each answer. Choose it when the form is part of how customers see your brand and you're willing to pay for that.

Its native Google Sheets integration sends results as they come in, and it's on the free plan, along with logic and calculations. The limit is volume: 10 answers a month for free and 100 on Basic. The farm's 320 orders would need Plus, at $56 a month.

It's a better fit for a customer survey, where presentation matters more than volume.

[![Typeform homepage](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

### Key features

- **AI form creation:** draft and brand a form from a written prompt.
- **Video and audio replies:** people can answer by speaking.
- **AI summaries:** see the themes and mood in your answers.
- **Bookings and payments in the form:** Calendly and Stripe, with payments on paid plans.

### Pros

- **Polished forms:** you get strong design control.
- **Many integrations:** Excel Online, Notion and HubSpot are among them.

### Cons

- **Low response limits:** at 100% of your limit, forms go private until the next month or an upgrade.
- **Paid extras:** payment and file upload questions need a paid plan.

### Pricing

- **Free:** $0, with 10 responses a month.
- **Basic:** $28 a month billed yearly ($39 monthly), with 100 responses.
- **Plus:** $56 a month billed yearly ($79 monthly), with 1,000 responses.
- **Business:** $91 a month billed yearly ($129 monthly), with 10,000 responses.

## 8. Zoho Forms

[Zoho Forms](https://www.zoho.com/forms/) is an online form builder that gives you a lot of answers for a low price. The Basic plan costs $10 a month billed yearly and takes 10,000 submissions a month, which suits a sheet that grows by hundreds of rows a week.

It sends entries to a new or existing Google Sheet, and can save file uploads and signatures to Google Drive. Both are on the free plan. You choose what to include on one screen:

[![Zoho Forms Integrate with Google Sheets screen with new or existing spreadsheet options and a Google Drive section for attachments](/assets/blog/vendor/zoho-forms-google-sheets-01.webp)](https://help.zoho.com/portal/en/kb/forms/integrations/google-sheets/articles/google-sheets-integration)

Zoho Forms also leans toward office work, where someone checks a form before anyone acts on it.

[![Zoho Forms homepage](/assets/blog/tools/zoho-forms.webp)](https://www.zoho.com/forms/)

### Key features

- **Forms from paper:** build one from a prompt, a PDF or a photo of a paper form.
- **Approvals:** send an entry through several levels, from the Standard plan.
- **Offline app:** collect entries with no signal, such as at a market stall.
- **Scanning:** read business cards or IDs to fill in fields.
- **Payments and Zoho CRM:** take payments, use subforms and pass data to the CRM.

### Pros

- **Low-cost volume:** each step up adds a lot of room, and Basic already takes 10,000 submissions a month for $10.
- **Useful free plan:** 500 submissions a month, with Google Sheets included.

### Cons

- **3 forms on free:** that's enough to try it, though most businesses need more.
- **Built around Zoho:** its closest ties are to Zoho's own apps.

### Pricing

- **Free:** $0, for 3 forms and up to 500 submissions a month.
- **Basic:** $10 a month billed yearly, with 10,000 submissions.
- **Standard:** $25 a month billed yearly, with 25,000 submissions.
- **Professional:** $50 a month billed yearly, with 75,000 submissions.

## Which form builder for Google Sheets should you pick?

All eight can add the row, so choose by the second job the form has to do:

- **A quick internal form at no cost:** [Google Forms](https://www.google.com/forms/about/).
- **A free plan with room to grow:** [Fillout](https://www.fillout.com/) or [Tally](https://tally.so/).
- **Updating rows that already exist:** [Jotform](https://www.jotform.com/) or [Paperform](https://paperform.co/).
- **A lot of answers on a small budget:** [Zoho Forms](https://www.zoho.com/forms/).
- **A polished form for customers:** [Typeform](https://www.typeform.com/), if 10 free answers a month or a paid plan works for you.
- **A follow-up email to each lead as well as a row:** [Claritia](/), on Growth if you want your own wording.

Volume can change the answer, so price the plan you'd really use. This is what each tool would cost the farm for 320 answers a month:

:::chart
title: Monthly price for 320 answers sent to Google Sheets, billed yearly
unit: $
pick: Claritia Growth
Google Forms: 0
Fillout Free: 0
Tally Free: 0
Zoho Forms Free: 0
Jotform Bronze: 34
Claritia Growth: 47
Paperform Pro: 49
Typeform Plus: 56
:::

The farm should start with Tally or Fillout and pay nothing. If it later wants one confirmation email for each order, Tally Pro covers that for $24 a month billed yearly. Claritia makes sense when the emails should wait, branch on the answers or work alongside campaigns and social posts.

If you take orders too, you can start from a finished form:

:::banner picture
title: Start from a finished order form
text: Change the products and dates, then share the link or add it to your site.
button: Open the custom order form
link: /templates/ecommerce-custom-order
show: /assets/blog/ui/tpl-ecommerce-custom-order-cover.webp
:::

## How to send form answers to Google Sheets

Connect your Google account, pick a sheet and publish the form. The steps are similar in every tool. In Claritia, on any plan, they are:

1. **Connect Google Sheets.** Go to **Apps** and sign in with Google.
2. **Pick the sheet.** Open the form's **Sync** tab, add Google Sheets, and pick a sheet or make a new one. You can also paste the link of a sheet you already have.
3. **Publish the form.** New answers reach the sheet as they come in.
4. **Send a test.** Fill in the form once and check the new row.

After that, every order follows the same path:

:::steps
title: From Noor's phone to your packing list
form | Noor orders her box | On her phone
save | Her answer is saved | In Claritia first
grid | A row is added | One column for each question
mail | She gets a confirmation | With her pickup day and time
:::

Don't stop at "the row is there." Check that each answer is in the right column and in a form you can use:

:::board
title: What to check in the test row
columns: Look at | What you want to see | Test
Every answer | Under its own heading | +Correct
Pickup day | Spelled as in the form | +Correct
Time sent | Your local time | -Shown in UTC
Skipped question | An empty cell | +Correct
pop: search | One column to fix | A formula turns UTC into local time
:::

Three habits keep the sheet reliable afterward, whichever tool you use:

- **Keep the connected tab for raw answers.** Build charts and totals in another tab, so a new row can't break them.
- **Move columns before you connect.** If you add or move one later, check the mapping again.
- **Reconnect if rows stop coming in.** The link to your Google account can expire. Paperform, for example, says it can end after six months or a password change.

***Pro tip:** Test where new questions land before you add your own columns, such as "Packed" or "Paid." Once you know, put them to the far right, where a new answer won't overwrite them.*

## FAQs about form builders for Google Sheets

### What is the best form builder for Google Sheets?

It depends on who fills in the form. Google Forms is the simplest for internal use, and Tally and Fillout are strong free choices for customers. If each answer is a lead you want to email back, Claritia does both on every plan, and your own wording starts on Growth.

### Can I connect a form to a Google Sheet I already have?

Yes. Google Forms, Claritia, Tally, Paperform and Zoho Forms all let you pick an existing spreadsheet. Make a copy of your sheet first, in case the columns don't line up.

### What happens when I add a new question to the form?

It depends on the tool. Claritia adds a new column for it on the next answer. With some others, you match the new question to a column yourself, so send a test answer after every change.

### Can I send old answers to Google Sheets?

Sometimes. Tally can export the submissions you already have when you set up the integration, so they show up as rows. For other tools, check the help page before you rely on it.

### Is there a free form builder for Google Sheets?

Yes, there are several. Google Forms is free, and Fillout, Tally, Jotform, Paperform, Zoho Forms, Typeform and Claritia include the sync on their free plans. The number of answers ranges from 10 a month on Typeform to unlimited within fair use on Tally.

## Get started with Claritia

Choose a form builder that adds each answer once, loses none of them and has room for your busiest month. Then test it with one real answer before you share the form.

If your sheet is a list of people waiting to hear from you, have the form write back as well. In Claritia, you can build the form, check the email it drafts and watch the rows arrive in Google Sheets, all during the free trial. Read how the [Google Sheets integration](/integrations/google-sheets) works, or see all [integrations](/integrations).

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your first form and its follow-up email, free for 14 days.
