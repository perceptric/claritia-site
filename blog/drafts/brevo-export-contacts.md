---
title: How to Export Contacts From Brevo and Import Them (2027)
description: Export your Brevo contacts and carry every opt-out with them. Includes a sample CSV layout, a way to split the file, and what to check before you close.
category: Email
kind: switch
logos: /assets/logos/brevo.svg
date: 2027-07-15
---

You can export all your Brevo contacts from the Contacts page as a CSV, which is a plain file that any spreadsheet can open. The export itself takes a few minutes. The part that needs more care comes afterward, when you load the file into a new tool and have to make sure that nobody who opted out gets an email.

The risk comes from what a CSV is. Inside Brevo, a person who unsubscribed is protected, because the system refuses to send them a campaign. In the file, the same person is one row of text among thousands. If you import the whole file, your new tool has no way of knowing that this person said no, and it will email them along with everyone else.

This guide shows how to avoid that. You export the contacts, split the file into people you may email and people you must not, and load the second group into your new tool before the first. It also covers what to do about people who unsubscribe after the move, and whether to close your Brevo account.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and test the whole routine with ten contacts before you move thousands.

## Key takeaways

- To export everyone, open Brevo's contacts with no list or filter switched on. Otherwise you only get part of your audience.
- Include the columns that show who has opted out. Without them, the file can't tell a subscriber from someone who left.
- Turn one export into two files: people you may email, and people you must not.
- Block the second group in your new tool first, and then import the first group.
- Unsubscribes keep arriving after you've moved, because old emails still have working links. Check for new ones every week for a month.

## The process at a glance

The whole move has five parts. The order matters more than the speed, because each step protects the next one:

:::steps
title: From Brevo to your new tool
users | Export everyone from Brevo | With the opt-out columns
layers | Split the file in two | May email, and must not email
shield | Block the opt-outs first | The new tool now refuses them
mail | Import the subscribers | Test before the first real send
cal | Check Brevo every week | For at least 30 days
:::

You could import first and clean up afterward, and the result would look the same on paper. The difference is what happens in between. If an automation starts as soon as people are added, or a colleague sends a newsletter that afternoon, the people who opted out are in the list. When they're blocked before anything else is loaded, a mistake later in the day can't reach them.

## How to export contacts from Brevo

[![Brevo's home page](/assets/blog/tools/brevo.webp)](https://www.brevo.com/)

These steps come from Brevo's published help. Menus get renamed from time to time, so if a button has a different name on your screen, [Brevo's export article](https://help.brevo.com/hc/en-us/articles/5310065850642-Export-your-contacts-from-Brevo) will have the current wording.

1. Open your Contacts page. Clear any filter, and make sure you aren't inside a single list.
2. Look under **More actions** and choose **Export**.
3. Pick the columns. If you aren't sure, take them all. A column you don't need does no harm, and a missing one means doing the export again.
4. Choose the separator, which is the character placed between columns. A comma suits most tools. If you open files in a European version of Excel, a semicolon often works better.
5. Wait for the notification at the bell icon, and then download the file.

Before you do anything with the file, compare two numbers: how many rows it has, and how many contacts Brevo says you have. If the file is shorter, a filter was probably still on. This is easy to miss, because a partial file looks exactly like a complete one until someone notices that the people from last year's workshop are gone.

Keep this first download unchanged and put the date in its name. Do all your sorting in a copy. If something goes wrong in the spreadsheet later, you can start again from the original without going back to Brevo.

## What a Brevo contact export file looks like

A contact export has one row for each person and one column for each thing Brevo knows about them. The table below is an example layout, using the list of a pottery studio we made up for this guide. Your column names will differ, so look for the same meaning and don't worry about the exact labels.

| EMAIL | FIRSTNAME | LISTS | EMAIL_STATUS | STATUS_DATE | SMS_STATUS |
|---|---|---|---|---|---|
| ana@example.com | Ana | Newsletter, Kiln club | subscribed | 2025-03-02 | none |
| ben@example.com | Ben | Newsletter | unsubscribed | 2026-11-19 | none |
| chloe@example.com | Chloé | Workshops | hard bounce | 2026-08-07 | none |
| dev@example.com | Dev | Newsletter | subscribed | 2024-09-30 | unsubscribed |
| eve@example.com | Eve | Newsletter | spam complaint | 2026-05-12 | none |

If you open the file as raw text, the top line would read `EMAIL,FIRSTNAME,LISTS,EMAIL_STATUS,STATUS_DATE,SMS_STATUS`. Each comma marks where one column ends and the next begins.

The column that matters most is the email status, because it holds each person's answer to the question "May we write to you?" Ana said yes. Ben said yes once and then changed his mind. Notice that Ben is still on the Newsletter list. If you sorted this file by list and imported everyone under Newsletter, he would go straight into your new tool as a subscriber.

Dev shows a second point. He's happy to get emails and has said no to texts. Brevo handles both, so one person can give two different answers. If you plan to send texts later, keep that column as well, and treat it as a separate list of people to leave alone.

Your export may be simpler than this one. Some files only have a yes or no for "blocked," with no reason given. That is enough for this job, since a blocked person stays blocked whatever the reason was.

## How to separate subscribed and unsubscribed Brevo contacts

Your new tool needs two different instructions: whom to email, and whom to refuse. One mixed file can't give it both, so you split the copy in two. Sort it by the status column, and move each group of rows into one of two new sheets. This table shows where each status goes:

| Status in your export | Goes in | Why |
|---|---|---|
| Subscribed, active | People to email | They said yes and haven't changed their mind |
| Unsubscribed or blocked | Do not email | They asked you to stop |
| Hard bounce | Do not email | The address doesn't exist, and sending to it hurts your reputation with inboxes |
| Marked you as spam | Do not email | They've already complained once, and a second email makes it worse |
| Signed up but never confirmed | Neither, for now | You can't show that they agreed |
| Blank | Do not email, until you know | You'd be guessing about someone's consent |

The last two rows are the ones people argue about, since they look like lost subscribers. The reasoning is the same for both. If you leave out someone who would have liked your emails, you lose one reader, and they can sign up again. If you email someone who never agreed, you may get a complaint, and complaints affect whether your emails reach everyone else.

The "do not email" file only needs one column, the address, because its single job is to tell the new tool whom to refuse. The other file keeps names, lists and anything else you use.

### Check that nobody is missing

Moving rows between sheets by hand is where mistakes happen. One selection that stops a few rows early, and those people are in neither file. A short sum finds this. Suppose the studio's export has 6,240 rows:

:::board
title: The pottery studio's split
columns: Group | Rows | File
Subscribed | 5,410 | +People to email
Unsubscribed | 610 | -Do not email
Bounced | 170 | -Do not email
Spam complaints | 50 | -Do not email
pop: check | 5,410 + 830 = 6,240 | Every row is in one of the files
:::

The three groups to block add up to 830. Together with the 5,410 subscribers, that makes 6,240, which matches the original. If your totals don't match, find the gap before you import anything. If you set aside people who never confirmed, count them as a third group, so that the sum still works.

### Common problems with a Brevo CSV file

Spreadsheets try to be helpful with the data you paste into them, and three of their corrections cause trouble in contact files. Look for these before you save:

- **Accents become odd symbols.** "Chloé" turns into "ChloÃ©", and then your first email greets her with that. Saving the file as "CSV UTF-8" usually fixes it.
- **Phone numbers lose a character.** The spreadsheet reads them as ordinary numbers and drops the plus sign or the first zero. Set the column to text before you paste.
- **Dates change meaning.** 03/04/2026 is March 4 in one country and April 3 in another. A format such as 2026-04-03 can only be read one way.

## How to import unsubscribed Brevo contacts into a new tool

Whatever tool you're moving to, look for its suppression list or block list. The name differs between tools and the idea is the same. It's a list of addresses that the system refuses to email, even if somebody adds them again later. That last part is what makes it better than simply leaving these people out of the import. If a colleague finds an old spreadsheet next spring and uploads it, the block still holds.

In Claritia, which is our own product, it works like this:

1. Open **Audiences** and choose **Blocked addresses**.
2. Pick **Block addresses** and paste in the column from your "do not email" file. You can separate the addresses with commas, spaces or new lines.
3. Search for two or three of them to confirm that they're there.
4. Go back to **Audiences** and import the CSV of people to email. Claritia guesses which column is which from the headings, and you can change its guess.
5. Tick the box that says they agreed to get email from you.

The box in step 5 covers everyone in the file at once. You can only tick it honestly if the file contains nobody who opted out, and that is the reason for splitting it first.

There is one thing to know about blocked addresses. They get nothing from Claritia, and that includes receipts and order updates. Someone can unsubscribe from your newsletter and still buy from you, so if you plan to send receipts through Claritia as well, think about those customers before you block them.

### Test the block before your first send

A block list that was filled in wrongly looks the same as one that works. The only way to know is to try to email someone on it, and the safest person to try is yourself:

:::checklist Test the block list
- Add your own second email address to the blocked list
- Put that address in a small list, together with a colleague's
- Send the list a short hello
- Confirm that your colleague gets it and you don't
- Unblock your own address again
:::

If the email arrives at both addresses, stop there and check how the blocked list was loaded. You've found the problem while it only affected you.

## How to handle Brevo unsubscribes after you switch tools

At this point the move looks finished, and your new tool is sending. But the emails you sent from Brevo are still in people's inboxes, and their unsubscribe links still lead to Brevo.

Suppose Ana opens a newsletter that the studio sent three weeks ago and clicks unsubscribe. Brevo records it. Your new tool doesn't hear about it, because the two aren't connected, and on Friday it sends her the next newsletter. From Ana's side, she asked you to stop and you ignored her.

In the United States there is also a rule about this. The [CAN-SPAM guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) says that an unsubscribe link has to work for at least 30 days after you send the email, and that you have ten business days to honor a request. Other countries have their own rules, so ask a lawyer about the places where your readers live.

The solution is to carry the new opt-outs across yourself until the old emails are no longer in use. A simple calendar covers it:

| When | What to do |
|---|---|
| Moving day | Full export, split, block, import |
| Two days later | Export the newest opt-outs from Brevo and block them in the new tool |
| Every week for the next month | The same again |
| At least 30 days after your last Brevo email | One final export of opt-outs, then decide about closing |

The first check comes early because your most recent Brevo email is the one people are still opening. After that, a weekly check keeps you well inside the ten business days. It's a small task that is easy to forget once the new tool is running, so put it in your calendar on moving day as a repeating reminder.

## Should you downgrade or close your Brevo account?

After the last opt-out check, you may not need Brevo for contacts any more. Before you decide what to do with the account, find out whether anything else depends on it. A contact export doesn't bring these along:

- Receipts or password emails that your website or shop sends through Brevo
- Sign-up forms that are still on your pages
- Deals in Brevo's sales tools

The first one causes the most trouble. If your shop sends its receipts through Brevo and the account disappears, customers pay and hear nothing, and you find out when they start to write in.

**Moving to the free plan** keeps your account and your data. According to [Brevo's cancellation article](https://help.brevo.com/hc/en-us/articles/208593449-Cancel-your-subscription), that is where canceling a paid plan takes you. It stops the payments and leaves you a way back, so it's the better first step for most people. It doesn't last forever, however. [Free accounts left unused for four months are deleted](https://help.brevo.com/hc/en-us/articles/4410311028626-About-the-deletion-of-inactive-Free-plan-accounts), so set a reminder if you want to keep it.

**Closing the account can't be undone.** Only the owner can do it, from the general settings, where Brevo asks you to type a word to confirm. The [closing guide](https://help.brevo.com/hc/en-us/articles/208677629-Permanently-close-your-Brevo-account) has the details, and Enterprise customers go through their success manager.

Whichever you choose, save these first: the unchanged contact export, the final opt-out list, your best email designs, notes on every automation, and your campaign reports. The opt-out list is the one to keep the longest, because it's your record of who asked you to stop and when.

## Is it worth switching from Brevo to Claritia?

It depends on why you're leaving, since price alone is rarely a good reason. Brevo charges by emails sent, as Claritia does, and its Standard plan starts at [$18 a month from 5,000 emails](https://www.brevo.com/pricing/), billed monthly (read on December 22, 2026). Claritia's Growth plan is $49 a month for 10,000 emails. If you mostly send newsletters and Brevo works well for you, we'd suggest that you stay.

The reason to switch is the work around the emails. A small business that announces a new class needs an email, a few social posts and a sign-up form, and often one person makes all of them in three different tools. In Claritia, you describe the class once. It drafts the emails, posts and form as one plan in your brand's voice, and nothing goes out until you approve it.

You can read more about [email in Claritia](/platform/email), or look at our [list of Brevo alternatives](/blog/best-brevo-alternatives) if you need something else, such as texts or a lower price.

![An email being written in Claritia, with the request on the left and the design on the right](/assets/blog/ui/ui-email-write.webp)

## FAQs about exporting Brevo contacts

### Does Brevo's export include unsubscribed contacts?

An export of all contacts should include everyone, as long as no filter is on. To be sure, search the file for someone you know has opted out, and look for the column that shows it.

### Can I export only unsubscribed contacts from Brevo?

Brevo lets you filter contacts, so you may be able to show the blocked ones and export that view. If you can't find the right filter, export everybody and sort the file by status.

### Why is my Brevo export taking so long?

It can take a few minutes, and longer for a big list. The download doesn't start by itself, so look at the bell icon for the notification.

### Can I ask unsubscribed contacts to subscribe again?

Don't email them to ask, because an email is exactly what they opted out of. Put a sign-up form on your site or a note at the till, so that the decision is theirs.

### Do Brevo automations export with contacts?

No. The export contains people and their details. Write down what starts each automation, what it sends and how long it waits, and rebuild it in the new tool from your notes.

## Get started with Claritia

You can run the export today, even if you don't plan to move for months. It gives you a backup, and the status column shows how many of your contacts you may actually email, which is useful to know before you compare prices anywhere.

When you're ready to move, keep to the order in this guide: export, split, block, import, and then check Brevo every week until the old emails are a month old.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to block your opt-outs first, and then bring in the readers who want to hear from you.

For the first email from the new tool, our [welcome email guide](/blog/welcome-email) has wording you can use.
