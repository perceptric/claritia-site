---
title: Typeform to Google Sheets: How to Connect Them (2027)
description: Connect Typeform to Google Sheets, check what lands in the spreadsheet, and run a short test before you edit a question and break your formulas.
category: Integrations
kind: integration
date: 2027-05-06
---

Typeform has a built-in Google Sheets connection. You switch it on for one form, sign in to Google, and new answers are added to a spreadsheet while you get on with your day.

The setup is the easy bit. Trouble tends to arrive three weeks later, when someone rewords a question and the totals on your summary page turn to zero. So we'll connect it first, then build the sheet in a way that can cope with changes.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to collect answers and email each person back from the same place.

## Key takeaways

- Typeform's pricing page lists Google Sheets among its apps, and says the free plan includes integrations.
- Every submitted response counts toward your monthly limit, and that includes your own tests on a published form.
- Leave the tab where answers arrive alone. Do your sorting, notes and sums in other tabs.
- Before you edit a live form, try the same change on a copy. It takes five minutes, and we've written out the test below.
- If rows stop appearing, check your response limit first.

## What do you need to connect Typeform to Google Sheets?

You'll need three things: a published typeform, a Google account that can create spreadsheets, and a quick look at how many responses you have left this month.

| Typeform plan | Billed yearly, a month | Billed monthly | Responses a month |
|---|---|---|---|
| Free | $0 | $0 | 10 |
| Basic | $28 | $39 | 100 |
| Plus | $56 | $79 | 1,000 |
| Business | $91 | $129 | 10,000 |

These come from [Typeform's pricing page](https://www.typeform.com/pricing), read on December 22, 2026. On the free plan, two test answers use up a fifth of your month, so make them count.

It also helps to choose the right Google account now. If the sheet belongs to a colleague's personal account and they leave, the answers go with them. A shared work account is a safer home.

## How to connect Typeform to Google Sheets

Typeform's help site didn't let us in when we wrote this, so we'll give you the order of the steps and leave out the exact button names. They may differ a little from what you see. If you get stuck, search for "Google Sheets" in [Typeform's help center](https://help.typeform.com/hc/en-us).

1. Open the form you want to connect and find the area where Typeform lists the apps it works with.
2. Choose Google Sheets and sign in to the Google account that should own the spreadsheet.
3. Allow the access it asks for. It needs permission to write to your sheets.
4. Let it create a new spreadsheet, if you're offered the choice. A fresh one is easier to trust than a sheet that already has your notes in it.
5. Publish the form and send one real answer.
6. Open the spreadsheet and look for your test.

Do this for each form you want to connect. It's worth naming the spreadsheet after the form as well, because "Untitled 4" is no help in October.

## How do Typeform responses appear in Google Sheets?

Expect one row for each person and one column for each question, with the date they answered. Your test row tells you the rest, so go through it slowly:

- **The headings.** Note how each question appears at the top. You'll use these words in your formulas later.
- **Multiple choice.** If someone picks two options, see if they share one cell or get a column each.
- **Skipped questions.** They should be blank. Check that a blank in one column hasn't pushed the others along.
- **Phone numbers.** A spreadsheet can drop the first zero from a number, so look at yours closely.
- **The date.** Click it. If the sheet treats it as text, date formulas won't work until you change the format.

Write down anything odd. Five minutes here saves a lot of guessing when there are 300 rows.

## What happens in Google Sheets when you edit a Typeform question?

It depends on the kind of edit, and this is where we have to be honest: we couldn't confirm Typeform's exact behavior from its own pages. Here's a safe way to find out for your form.

**Run this test on a copy.** Duplicate the form, connect the copy to its own new spreadsheet, and submit one answer. Then make these four changes one at a time, sending another answer after each.

| The change | What to look for | Why it matters |
|---|---|---|
| Reword a question | Does the old heading change, or does a second column appear? | Formulas that look for the old words will miss |
| Add a question in the middle | Does its column land in the middle or at the end? | Formulas that use column letters may point to the wrong place |
| Delete a question | Does the column stay, with blanks from now on? | You'll want the old answers |
| Change the order | Do the columns move? | Same risk as adding one |

That's five answers in total. On the free plan it's half your month, so you may want to wait for a paid plan or pick the two changes you make most often.

Until you've run it, a good rule is to treat live questions gently. Fixing a typo is usually fine. If the meaning changes, say from "How many people?" to "How many adults?", add a new question and retire the old one. The numbers wouldn't be comparable anyway.

## How to set up a Google Sheet for Typeform responses

Let's say you teach bike repair and take class sign-ups through a typeform. Set up three tabs.

**Tab 1, the answers.** This is where new rows arrive. Keep whatever name it came with, and don't sort, color or type in it. If you add notes next to moving data, they can end up beside the wrong person.

**Tab 2, Summary.** Your totals live here. The trick is to find each column by its heading, so nothing breaks when a column moves.

First, give two areas of your answers tab a name, using the feature Google Sheets calls Named ranges. Select all the columns with answers, plus a few spare ones for future questions, and name them **Answers**. Then select the first row and name it **Headings**.

Now you can paste these into Summary. This one lists every email address and skips the blanks:

`=TOCOL(INDEX(Answers, 0, MATCH("Email", Headings, 0)), 1)`

This one counts the people who chose a class:

`=COUNTIF(INDEX(Answers, 0, MATCH("Class", Headings, 0)), "Brakes and gears")`

And this one counts sign-ups from the last seven days:

`=COUNTIF(INDEX(Answers, 0, MATCH("Date", Headings, 0)), ">="&TODAY()-7)`

Swap **Email**, **Class** and **Date** for the headings in your own sheet, copied exactly. When a question is reworded, you only need to change the words inside the quotes.

**Tab 3, Follow-up.** Make four columns: email, who's replying, status and next step. Paste in each new email address as you deal with it. Because this tab doesn't move, your notes stay with the right person.

### How to check Typeform responses in Google Sheets every week

1. Open Summary and look at last week's count.
2. Copy any new email addresses into Follow-up.
3. Put a name next to each one.
4. Mark anyone who's waited more than two working days, and write to them first.

## Why are Typeform responses not showing in Google Sheets?

Check these in order. The first one is easy to forget.

1. **Your response limit.** At 100%, Typeform makes your forms private until next month or an upgrade. It emails you at 90% and 100%, so search your inbox.
2. **The Google sign-in.** If someone changed the password or removed Typeform's access, you'll need to connect again.
3. **The spreadsheet.** Look for a renamed tab, a deleted column or a file that's been moved to the trash.
4. **The form.** Make sure people are filling in the form you connected, and that nobody shared the link to a copy.

Your answers should still be safe in the meantime, because Typeform keeps responses in your account and lets you download them. You can fill the gap in your sheet from that file.

[![Typeform's home page with its AI form builder](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

## Can you move Typeform responses to Google Sheets without an integration?

Maybe you don't. If you look at your answers once a month, download the responses and open the file in Google Sheets. There's nothing to keep connected, and nothing to break.

A live connection earns its place when several people work from the sheet, or when a late reply costs you something. If someone signs up for Saturday's class on Friday night, you'll want to see it before Monday.

## How does Claritia work with Typeform and Google Sheets?

A spreadsheet is great at remembering things. It won't write to anyone, though, and that's why the Monday routine above needs a person.

If replying is the part that slips, [Claritia](/) can take it on. You can keep your typeform. On Growth, each answer comes into Claritia the moment it's sent, then goes on to Google Sheets while a workflow sends the welcome email you've approved.

If you build the form in Claritia too, we can answer the editing question for certain. Add a question, and the sheet gets a new column for it with the next answer. Each row starts with the time, an ID for that answer and the form's name. If a send has to run twice, it finds its own row first, so you won't see doubles.

![Claritia's list of connected tools, with HubSpot, Slack and Sheets switched on](/assets/blog/ui/ui-forms-integrations.webp)

*One answer, saved in Sheets and posted to the team at the same time. The names are sample data.*

Growth costs $49 month to month, or $39 on yearly billing, for up to 2,000 form answers and 10,000 emails. If you only need rows in a sheet, Typeform's own connection will do that without another subscription. Have a look at the [Google Sheets](/integrations/google-sheets) and [Typeform](/integrations/typeform) pages to see both setups.

## FAQs about connecting Typeform to Google Sheets

### Is the Typeform Google Sheets integration free?

Typeform says its free plan includes integrations, and Google Sheets is in its list of apps. The limit you'll feel is 10 responses a month across all your forms.

### Can I send old Typeform responses to Google Sheets?

You can always download them and import the file. We couldn't confirm that connecting also brings in earlier responses, so check the sheet after you connect.

### Can I connect one Typeform to two spreadsheets?

A simpler way is to send answers to one sheet and let the second read from it. In Google Sheets, the `IMPORTRANGE` function copies a range from another file and keeps it up to date.

### Do Typeform test answers count toward the response limit?

Yes, if you send them through the published form. Typeform says that testing in the preview doesn't count, and neither do its AI-generated test responses.

### Can Google Sheets send an email when someone fills in a form?

Not without help. You'd need a script, an add-on or a tool that sends email. Our guide to [form builders for Google Sheets](/blog/google-sheets-form-builder) lists several that do both.

### Is a CRM better than Google Sheets for form responses?

Once two or more people share the follow-up, it often is, because everyone can see who spoke to whom. If you use HubSpot, here's how to [connect it to Typeform](/blog/typeform-hubspot-integration).

## How do you get started with Claritia?

Connect one form, send one careful test and copy the three formulas into a Summary tab. Next time you want to change a question, you'll know what to try first.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days when you'd like the welcome email to send itself.

A tidy sheet is a small thing, and it makes Monday mornings noticeably calmer.
