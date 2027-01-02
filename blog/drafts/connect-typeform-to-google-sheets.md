---
title: Typeform to Google Sheets: How to Connect Them (2027)
description: Connect Typeform to Google Sheets, check your first row, and set up a summary tab with three formulas that still works after somebody edits a question.
category: Integrations
kind: integration
date: 2027-05-06
---

On Friday the sheet said 41 sign-ups. On Monday it says zero.

Nobody canceled. The form is fine, people are still filling it in, and their answers are in the spreadsheet. But over the weekend somebody made a question a bit friendlier, and your formula is still looking in the old place.

Connecting Typeform to Google Sheets takes a few minutes and we'll do that first. Then we'll spend a bit longer on setting up the sheet, so that the Monday above doesn't happen to you. It isn't hard. It's three tabs and three formulas, and you can copy the formulas from here.

To connect Typeform to Google Sheets, open your form in Typeform, go to Connect, find Google Sheets, click Connect and sign in to the Google account that should own the file. Let it make a new spreadsheet, publish the form and send one answer. Every new response after that is added as a row.

- Typeform says its free plan includes integrations, and Google Sheets is on its list of apps.
- Your own test answers count toward your monthly limit.
- Never type in the tab where the answers arrive.

## Before You Connect Them

You need a published form, a Google account and a few answers to spare.

**Think about whose Google account it is.** The spreadsheet belongs to whoever signs in. If that's a colleague's private Gmail and she leaves, your sign-up list goes with her. Use an account that belongs to the company.

**Count your tests.** Typeform counts every submitted answer, and yours are no exception. From [its pricing page](https://www.typeform.com/pricing), read on December 22, 2026:

| Typeform plan | Billed yearly, a month | Billed monthly | Answers a month |
|---|---|---|---|
| Free | $0 | $0 | 10 |
| Basic | $28 | $39 | 100 |
| Plus | $56 | $79 | 1,000 |
| Business | $91 | $129 | 10,000 |

On a paid plan, test as much as you like. On the free one, two tests are a fifth of your month. Looking at the form in the preview doesn't count, so do your proofreading there.

## How to Connect Typeform to Google Sheets

The steps come from [Typeform's guide to the integration](https://help.typeform.com/hc/en-us/articles/360029256192-How-to-set-up-the-Typeform-Google-Sheets-integration). Typeform changes its menus now and then, so if a button has moved, look there.

1. **Open your form in Typeform and go to Connect.** In older versions it's called Integrations.
2. **Find Google Sheets and click Connect.** Sign in to the right Google account. Check the address before you click yes.
3. **Allow access.** It has to be able to write to your spreadsheets, because that's how the rows get there.
4. **Choose a new spreadsheet.** You can also paste in the link to one you already have, but an old file with your own notes in it makes it hard to see what came from Typeform.
5. **Click Finish.** If the form already has answers, you can send up to about 1,000 of them to the sheet as well. Half-finished ones don't come along.
6. **Publish the form** and answer it once, as a customer would. Then open the spreadsheet and look for yourself.

The connection is for this form only. If you have three forms, do it three times. They can share one spreadsheet, and each form gets a tab of its own, named after the form. So give your forms sensible names first. Three tabs called "My new form" are no help to anyone in March.

Two things can stop it from working. If you pick a spreadsheet you already have, its tabs all need different names. And it doesn't work with a Google account that has Advanced Protection switched on, which is Google's extra-strict security for people at risk of being hacked.

[![Typeform's home page with its AI form builder](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

## Read Your First Row Slowly

You should see one row for the person, one column for each question, and the date. Before real answers arrive, go through that row from left to right:

- **The headings.** This is how each question looks in the sheet. Your formulas will need these exact words.
- **Questions with several choices.** If someone picks two, do both land in one cell, or does each get its own column?
- **Skipped questions.** There should be an empty cell, and everything after it should still be under the right heading.
- **Phone numbers.** Spreadsheets think a phone number is a number, and may drop the zero at the front.
- **The date.** Click on it. If the sheet thinks it's text, formulas that count "the last seven days" won't work until you change the format.

It's one row, so whatever's wrong takes a minute to fix. In June, with 300 rows, you'd have to work out which ones are wrong first.

## Set Up the Sheet in Three Tabs

Our example is an imaginary company that sells reporting software. It runs three live training sessions for customers, called Basics, Dashboards and API, and people sign up through a Typeform. The customer success team wants to know how many are in each session, and who still needs a reply.

Three tabs will do it, and each has one job.

### Tab 1: What came in

This is the tab Typeform writes to. Leave it completely alone. Don't sort it, don't color it, don't rename it, and please don't write "called her, coming Thursday" at the end of a row.

Typeform is in charge of that tab. If the rows ever move, your note stays where it was, and then it's next to the wrong customer.

### Tab 2: What it adds up to

Make a new tab called **Summary**. This is where your totals go, and it's where Monday's zero came from.

Most people write a formula like "count everything in column D". It works until someone adds a question and the sessions move to column E. The formula carries on counting column D and gives you a number, and it looks perfectly believable.

It's safer to have the formula find the column by its heading. First, give two areas of tab 1 a name. In Google Sheets, that's called **Named ranges**.

1. Select all the columns with answers, starting from the very first one, plus a few empty ones for future questions. Name that **Answers**.
2. Select just the first row of the same columns. Name that **Headings**.

Now for the formulas. This one lists every email address and skips the empty cells:

`=TOCOL(INDEX(Answers, 0, MATCH("Email", Headings, 0)), 1)`

`MATCH` finds the column with "Email" at the top. `INDEX` fetches that column, wherever it's gone. The first line you get back is the heading itself.

This one counts the sign-ups for the Basics session:

`=COUNTIF(INDEX(Answers, 0, MATCH("Session", Headings, 0)), "Basics")`

And this one counts the sign-ups from the last seven days:

`=COUNTIF(INDEX(Answers, 0, MATCH("Date", Headings, 0)), ">="&TODAY()-7)`

Change **Email**, **Session** and **Date** to the headings in your own sheet, letter for letter. If the heading says "Which session would you like?", that's what goes between the quotation marks. And if you're in a country where Google Sheets writes decimals with a comma, put semicolons between the parts of the formula.

Now if someone adds a question or moves one, the formulas follow. If someone *rewords* one and the heading changes, you get an error, which is what you want, because you'll notice it on Monday morning. If your sheet adds a second column for the new wording instead, the formula goes on counting the old one. The test further down shows you which of the two happens in yours.

### Tab 3: Who still needs an answer

The third tab is for people. Call it **Follow-up** and give it four columns: email, who's replying, where it stands, and what's next. When somebody signs up, copy their address over and fill in the rest by hand.

| Email | Who's replying | Where it stands | Next |
|---|---|---|---|
| ana@example.com | Ruth | Answered | Send the video call link |
| leo@example.com | Ruth | Waiting for them | Confirm Dashboards |
| kai@example.com | Sam | Nobody's written yet | Write today |

Since these rows are yours, they stay put whatever happens to the form. If you share the work, never leave the second column empty. An empty box there means two people who each think the other one's done it.

Then pick a time, say Monday at nine. Look at last week's total. If it's oddly low, check the form. Copy over the new addresses, put a name next to each, and start with whoever has waited longest.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have each sign-up answered by email while your sheet fills up.

## What Happens When You Edit a Question?

We can't give you a straight answer to this one, because we couldn't confirm it on Typeform's own pages. It also depends on the edit. So here's how to find out for your own form, without risking the real one.

Make a copy of the form. Connect the copy to its own new spreadsheet and send one answer. Then make these changes one at a time, with a new answer after each:

| Change | Look at the sheet. What happened? |
|---|---|
| Reword a question | Did the heading change, or is there a second column now? |
| Add a question in the middle | Is the new column in the middle, or at the end? |
| Delete a question | Is the old column still there, with your old answers? |
| Change the order | Did the columns move? |

That's five answers in total, half a month on the free plan. If that's too many, test only the kind of change you make most.

Some edits are a bad idea even if the sheet handles them well. Say the team changes "How many people are coming?" to "How many admins are coming?" A customer who's bringing two admins and an analyst would have written 3 on Friday and writes 2 on Monday. Both land in the same column, and the total now means nothing at all. When the meaning changes, add a new question and retire the old one.

## Typeform Answers Not Showing in Google Sheets?

Look in this order. The first one has nothing to do with the spreadsheet, so it's easy to forget.

1. **Have you used up your answers?** At 100% of your plan, Typeform makes your forms private until next month or until you upgrade. Search your inbox, because it emails you at 90% and at 100%.
2. **Is Google still connected?** A new password, or someone tidying up which apps have access, can break it. Connect the two again.
3. **Has the spreadsheet changed?** Look for a renamed tab, a deleted column, or a file in the trash.
4. **Is it the right form?** If someone shared a link to a copy, the answers went to the copy.

With the last three, nothing's lost. Your answers are still in Typeform, and you can download them and fill the gap. With the first one there's nothing to recover. People came, found a closed form and left. If you have a busy season, look at the number *before* it starts.

## Do You Need a Live Connection?

Maybe not. If you look at your answers once a month, download them from Typeform, open the file in Google Sheets and you're done. Nothing can disconnect and nothing can break.

You want it live when more than one person uses the sheet, because a downloaded file is old by the next morning. And you want it live when being late costs you. If someone signs up on Wednesday night for Thursday morning's session, a file you download on Friday isn't much use to either of you.

## The Part a Spreadsheet Can't Do

In all of this, somebody still has to open the sheet and write to each new person. On a busy week, that's what doesn't get done.

[Claritia](/) takes over that part when the form is built there. Paste your Typeform's link under New form and its questions come over, but not its logic, scores or payments. Each answer then goes to [Google Sheets](/integrations/google-sheets) as a row and starts a welcome email. The person who signs up on Wednesday night gets the video call link and a short list of what to prepare, and nobody on the team has to be online to send it.

![Claritia's list of connected tools, with HubSpot, Slack and Sheets switched on](/assets/blog/ui/ui-forms-integrations.webp)

It also handles edits to the form. Add a question, and the sheet gets a new column for it with the next answer.

You can also keep your Typeform and connect it. Claritia then saves each person as a contact you can write to, but the answer doesn't start an email or reach your sheet through Claritia. Both connections are on every plan and in the trial. Growth is $59 a month, or $47 billed yearly, with 2,500 form answers and 10,000 emails a month. If rows in a spreadsheet are all you're after, you don't need it. Typeform's own connection does that already. Our [Typeform page](/integrations/typeform) shows how the two work together.

## Conclusion

Connect one form to one new sheet, send yourself an answer and read the row. Then make the Summary and Follow-up tabs before you have 300 sign-ups to move around.

After that, the only rule is to try changes on a copy first. And if you do find a zero one Monday morning, you'll know where to look.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, with no card, and send a welcome email to everyone who signs up.

## FAQ

### Is the Typeform Google Sheets integration free?

Typeform says its free plan includes integrations, and Google Sheets is on the list. What you'll run into is the limit of 10 answers a month, across all your forms.

### Can I get my old Typeform answers into the sheet?

Yes. Download them from Typeform and import the file. We couldn't confirm whether the connection brings in older answers by itself, so look at the sheet after you've connected it.

### Can one Typeform fill two spreadsheets?

Send it to one, and let the second one read from the first with Google's `IMPORTRANGE` function. It stays up to date, and you've only got one connection to look after.

### Do test answers count?

If you submit them on the published form, yes. Answers in the preview don't, and Typeform says the test answers its AI makes don't either.

### Can Google Sheets email someone when they fill in a form?

Not by itself. You need a script, an add-on or another tool. Several of the [form builders for Google Sheets](/blog/best-google-sheets-form-builders) we've compared can do both.

### Should I use a CRM instead?

If two or more of you share the replies, it's worth thinking about, because a CRM shows who said what to whom. If you use HubSpot, here's [how to connect it to Typeform](/blog/typeform-hubspot-integration).
