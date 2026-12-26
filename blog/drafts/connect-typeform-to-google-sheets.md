---
title: Typeform to Google Sheets: How to Connect Them (2027)
description: Connect Typeform to Google Sheets, check what lands in the spreadsheet, and run a short test before you edit a question and break your formulas.
category: Integrations
kind: integration
date: 2027-05-06
---

Typeform has a built-in connection to Google Sheets. You turn it on for a form, sign in to Google, and from then on every new answer is added to a spreadsheet as a new row. Nobody has to download a file or copy anything by hand.

The connection itself is quick to set up. The problems usually start later, when somebody changes the form. A colleague rewords a question or adds a new one in the middle, and the formulas on your summary page stop finding the column they were written for. The totals drop to zero, and because the form still works, it can take weeks before anyone notices.

This guide covers both parts. First it shows how to connect the two and check that the data arrives correctly. Then it shows how to set up the spreadsheet so that a change to the form doesn't break it, and what to do when rows stop appearing.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to collect answers and reply to each person by email from the same place.

## Key takeaways

- Google Sheets is in the list of apps on Typeform's pricing page, and the page says that the free plan includes integrations.
- Every response you submit counts toward your monthly limit, including your own tests on a published form.
- Don't edit the tab where the answers arrive. Do your sorting, notes and totals in other tabs.
- Before you change a live form, try the same change on a copy. This guide includes a short test for it.
- If new rows stop appearing, check your response limit first.

## What you need to connect Typeform to Google Sheets

You need three things before you start: a published typeform, a Google account that can create spreadsheets, and enough responses left this month to run a test.

The third is easy to overlook. Typeform counts every submitted response, and your own test answers are responses too. How much that matters depends on your plan:

| Typeform plan | Billed yearly, a month | Billed monthly | Responses a month |
|---|---|---|---|
| Free | $0 | $0 | 10 |
| Basic | $28 | $39 | 100 |
| Plus | $56 | $79 | 1,000 |
| Business | $91 | $129 | 10,000 |

The numbers come from [Typeform's pricing page](https://www.typeform.com/pricing), which we read on December 22, 2026. On a paid plan, a few tests make no difference. On the free plan, two test answers use a fifth of the month, so plan them before you send them.

It's also worth thinking about the Google account before you sign in. The spreadsheet will belong to the account you choose. If that is the personal account of a colleague who later leaves the company, the customer data goes with them, and you may lose access to it. Use a shared work account that will still be there in a few years.

## How to connect Typeform to Google Sheets

We couldn't open Typeform's help pages when we prepared this guide, so the steps below describe the order of the work and not the exact names of the buttons. What you see may look slightly different. If you can't find something, search for "Google Sheets" in [Typeform's help center](https://help.typeform.com/hc/en-us).

:::steps
title: From a finished form to the first row
form | Open the form | Find its list of apps
link | Connect Google Sheets | Sign in and allow access
grid | Create a new spreadsheet | One for each form
check | Send a test answer | Look for it in the sheet
:::

1. **Open the form** you want to connect, and find the area where Typeform lists the apps it works with.
2. **Choose Google Sheets,** and sign in to the Google account that should own the spreadsheet.
3. **Allow the access it asks for.** Typeform needs permission to write to your spreadsheets, because that is how it adds the rows.
4. **Let it create a new spreadsheet,** if it offers the choice. An existing file may already contain notes or columns of your own, and then it's harder to tell what came from Typeform.
5. **Publish the form** and send one answer, as a customer would.
6. **Open the spreadsheet** and look for your answer.

The connection belongs to one form, so repeat the steps for every form you want to connect. Name each spreadsheet after its form while you're there. With several forms, a list of files that are all called "Untitled" makes it difficult to find the right one later.

## How Typeform responses appear in Google Sheets

You can expect one row for each person and one column for each question, together with the date of the answer. That is the general shape, but the details matter as soon as you use the data in a formula. Your test row already contains them, so go through it from left to right before real answers arrive:

- **The headings.** Look at how each question appears at the top of its column. Your formulas will use these exact words later.
- **Multiple choice.** If a person can choose two options, check whether both appear in one cell or in a column each. This decides how you can count them.
- **Skipped questions.** They should leave an empty cell. Check that the answers after an empty cell are still under the right heading.
- **Phone numbers.** A spreadsheet can treat a phone number as an ordinary number and remove the zero at the start. Compare the number in the sheet with the one you typed.
- **The date.** Click on it to see whether the sheet recognizes it as a date or treats it as text. If it's text, formulas that compare dates won't work until you change the format.

Write down anything that looks unusual. With one row in the sheet, a wrong format takes a moment to correct. With 300 rows, you'd first have to find out which of them are affected.

## What happens in Google Sheets when you edit a Typeform question?

This is the question behind most broken spreadsheets, and it has no single answer, because it depends on the kind of edit. We also couldn't confirm Typeform's exact behavior on its own pages. What we can give you is a safe way to find out for your own form.

The idea is to make your mistakes on a copy. Duplicate the form, connect the copy to a new spreadsheet of its own, and submit one answer. Then make the four changes below one at a time, and send another answer after each change. If you make them all at once, you won't know which one moved the columns.

| The change | What to look for | Why it matters |
|---|---|---|
| Reword a question | Does the old heading change, or does a second column appear? | Formulas that look for the old words won't find them |
| Add a question in the middle | Does its column appear in the middle or at the end? | Formulas that use column letters may point to the wrong place |
| Delete a question | Does the column stay, with empty cells from now on? | You'll probably want to keep the old answers |
| Change the order | Do the columns move? | The risk is the same as when you add a question |

The test needs five answers in total. That's half of the month on the free plan, so if you're on it, test only the two changes you make most often.

Until you know the results, be careful with questions on a live form. Correcting a spelling mistake is usually safe. Changing the meaning of a question isn't, even if the spreadsheet handles it perfectly. Suppose you change "How many people?" to "How many adults?" A family of four would have answered 4 before the change and 2 after it. Both numbers end up under what looks like the same question, and their total means nothing. In a case like this, add a new question and stop using the old one.

## How to set up a Google Sheet for Typeform responses

You can't always control who edits the form, but you can build the spreadsheet so that an edit does less damage. The principle is to keep three kinds of information apart: what arrives from Typeform, what you calculate from it, and what your team writes down. Each gets its own tab.

As an example, we'll use a person who teaches bicycle repair and takes sign-ups for the classes through a typeform.

### Tab 1: the answers

New rows arrive here, and nothing else happens in this tab. Leave its name as it is. Don't sort it, don't color it and don't type in it.

The reason is that Typeform controls this tab and you don't. If you write "called her on Tuesday" next to a row, and the rows later move, your note can end up next to a different person. Notes are safe only in a place that Typeform doesn't write to.

### Tab 2: a summary

Your totals go into a second tab, called Summary. Most people write formulas that point to a column letter, for example "count everything in column D". This works for as long as the answers stay in column D. If a change to the form puts them in column E and the formula doesn't follow, it counts the wrong column without showing an error.

You can avoid this by letting the formula look for the heading. First, give two areas of the answers tab a name, with the Google Sheets feature called Named ranges:

1. Select all the columns with answers, beginning with the first one, plus a few empty columns for future questions. Name this area **Answers**.
2. Select the first row of the same columns. Name it **Headings**.

Now you can use both names in the Summary tab. This formula lists every email address and leaves out the empty cells. The first line of the list is the heading itself:

`=TOCOL(INDEX(Answers, 0, MATCH("Email", Headings, 0)), 1)`

It works in two steps. The `MATCH` part finds out which column has the heading "Email", and the `INDEX` part returns that column, wherever it is. The same method lets you count the people who chose a certain class:

`=COUNTIF(INDEX(Answers, 0, MATCH("Class", Headings, 0)), "Brakes and gears")`

This one counts the sign-ups from the last seven days:

`=COUNTIF(INDEX(Answers, 0, MATCH("Date", Headings, 0)), ">="&TODAY()-7)`

Replace **Email**, **Class** and **Date** with the headings in your own sheet, copied exactly as they appear. If a question is added or moved, the formulas still find their column. If a question is reworded, they show an error until you change the words between the quotation marks, which is better than a wrong total that looks right.

### Tab 3: follow-up

The third tab is for your team. It has four columns: the email address, who is replying, the status and the next step. When a new person signs up, paste their address into this tab and fill in the rest by hand. For the repair class, it could look like this:

:::board
title: The Follow-up tab for a bike repair class
columns: Email | Who replies | Status | Next step
ana@example.com | Sam | +Answered | Send directions
leo@example.com | Sam | ~Waiting | Confirm the class
kai@example.com | Kim | -No reply | Write today
pop: users | One name on each row | Everyone knows who should write
:::

Because these are your own rows, they don't move when the form changes, and each note stays with the right person. The column with the names is the most useful one. When two people share a list and no name is written down, each of them can easily assume that the other has already answered.

### How to check Typeform responses in Google Sheets every week

The spreadsheet only helps if someone looks at it, so choose a fixed time each week and go through the same four steps:

1. Open the Summary tab and look at last week's count. If it's unusually low, there may be a problem with the form.
2. Copy the new email addresses into the Follow-up tab.
3. Write a name next to each one.
4. Find everyone who has waited more than two working days, and answer them first.

## Why are Typeform responses not showing in Google Sheets?

When rows stop appearing, there are four likely places to look. Check them in this order, because the first has nothing to do with the spreadsheet and is easy to forget:

1. **Your response limit.** When you reach 100% of your plan, Typeform makes your forms private until the next month or until you upgrade. No new answers can arrive, so no new rows appear. Typeform sends an email at 90% and at 100%, so search your inbox for it.
2. **The Google sign-in.** If somebody changed the password or removed Typeform's access to the account, connect the two again.
3. **The spreadsheet.** Look for a tab that was renamed, a column that was deleted, or a file that was moved to the trash.
4. **The form.** Make sure that people are filling in the form you connected. If someone shared the link to a copy, the answers go to the copy.

In the last three cases, the answers people sent should still be safe. Typeform stores the responses in your account and lets you download them, so you can fill the gap in the spreadsheet from that file. In the first case there is nothing to recover, because people couldn't send the form. That's the reason to watch the limit in a busy month.

[![Typeform's home page with its AI form builder](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

## How to move Typeform responses without an integration

You may not need a live connection. If you only look at your answers once a month, download the responses from Typeform and open the file in Google Sheets. It takes a little work each time, but there's no connection that can fail and no formula that depends on it.

A live connection is worth having in two situations. The first is when several people work from the same spreadsheet, because a downloaded file is already out of date by the next day. The second is when a late reply has a cost. If somebody signs up on Friday evening for a class on Saturday, a file that you download on Monday is no use to either of you.

## How Claritia works with Typeform and Google Sheets

A spreadsheet stores the answers, but it doesn't reply to anyone. In the setup above, a person still has to open the tab, find the new names and write to each of them. In a busy week this is the step that gets left out.

[Claritia](/), our own product, can do that part. You can keep your typeform. From the Growth plan, each answer arrives in Claritia as soon as it's sent. From there it goes on to Google Sheets, and at the same time a workflow sends the welcome email you've approved. The spreadsheet is still there for your team, and the person who signed up already has an answer.

If you also build the form in Claritia, we can answer the question about edits with certainty. When you add a question, the spreadsheet gets a new column for it with the next answer. Each row begins with the time, an ID for the answer and the name of the form. If a row has to be sent a second time, Claritia looks for the existing one first, so you don't get duplicates.

![Claritia's list of connected tools, with HubSpot, Slack and Sheets switched on](/assets/blog/ui/ui-forms-integrations.webp)

Growth costs $49 a month, or $39 on yearly billing, and includes up to 2,000 form answers and 10,000 emails a month. If you only want rows in a spreadsheet, Typeform's own connection already does that, and a second subscription wouldn't add anything. The pages for [Google Sheets](/integrations/google-sheets) and [Typeform](/integrations/typeform) show how each one is set up.

## FAQs about connecting Typeform to Google Sheets

### Is the Typeform Google Sheets integration free?

According to Typeform, its free plan includes integrations, and Google Sheets is in its list of apps. The practical limit is the number of responses, which is 10 a month across all of your forms.

### Can I send old Typeform responses to Google Sheets?

Yes, if you download them and import the file. We couldn't confirm whether the connection also brings in responses from before you set it up, so look at the spreadsheet after you connect it.

### Can I connect one Typeform to two spreadsheets?

There's a simpler way to get the same result. Send the answers to one spreadsheet and let the second one read from it. The `IMPORTRANGE` function in Google Sheets copies a range from another file and keeps it up to date.

### Do Typeform test answers count toward the response limit?

They do if you submit them on the published form. Typeform says that answers in the preview don't count, and that the test responses its AI generates don't count either.

### Can Google Sheets send an email when someone fills in a form?

Not by itself. You'd need a script, an add-on or a separate tool that sends email. Several of the tools in our guide to [form builders for Google Sheets](/blog/google-sheets-form-builder) do both.

### Is a CRM better than Google Sheets for form responses?

It often is once two or more people share the follow-up, because a CRM records who spoke to whom. If your team uses HubSpot, our guide shows how to [connect it to Typeform](/blog/typeform-hubspot-integration).

## Get started with Claritia

Begin with a single form. Connect it to a new spreadsheet, send one test answer and check the row from left to right. Then add the Summary tab with the three formulas and the Follow-up tab for your notes. From then on, try every change to the form on a copy first, and your totals will still be right when the busy season comes.

If you find that the spreadsheet is in order and people are still waiting for a reply, the missing part is the email.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days to build a sign-up form that sends its own welcome email.
