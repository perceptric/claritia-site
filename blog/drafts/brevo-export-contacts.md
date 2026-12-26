---
title: How to Export Contacts From Brevo and Import Them (2027)
description: Export your Brevo contacts and carry every opt-out with them. Includes a sample CSV layout, a way to split the file, and what to check before you close.
category: Email
kind: switch
logos: /assets/logos/brevo.svg
date: 2027-07-15
---

You can export every Brevo contact from the Contacts page as a CSV, a plain file that any spreadsheet can open. The export takes a few minutes. Making sure nobody who opted out gets an email from your next tool takes a little longer, and it's the part worth your full attention.

Here's the problem. A CSV is only rows of text. In Brevo, a person who unsubscribed is protected by the system. In a spreadsheet, that same person is one more address in column A, and nothing stops you from emailing them. So we'll export, split the file in two, and load the "no" list before the "yes" list.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and test the whole routine with ten contacts before you move thousands.

## Key takeaways

- To export everyone, open Brevo's contacts with no list or filter switched on, or you'll only get part of your audience.
- Include the columns that show who has opted out. Without them the file can't tell a fan from someone who left.
- Turn one export into two files: people you may email, and people you must not.
- Block the second group in your new tool first, then import the first group.
- Unsubscribes keep arriving after you've moved, because old emails still have working links. Check for new ones every week for a month.

## How to export contacts from Brevo

[![Brevo's home page](/assets/blog/tools/brevo.webp)](https://www.brevo.com/)

A quick note before the steps. We put these together from Brevo's published help, and menus do get renamed. If a button is called something else on your screen, [Brevo's export article](https://help.brevo.com/hc/en-us/articles/5310065850642-Export-your-contacts-from-Brevo) will have today's wording.

1. Open your contacts page. Clear any filter, and make sure you aren't inside a single list.
2. Look under **More actions** for the **Export** choice.
3. Pick the columns. When in doubt, take them all, because a spare column does no harm and a missing one means doing this again.
4. Choose the separator, which is the character placed between columns. A comma suits most tools. If you open files in a European version of Excel, a semicolon often behaves better.
5. Wait for the notification at the bell icon, then download the file.

Now compare two numbers: the rows in your file and the contacts Brevo says you have. If the file is short, a filter was probably still on. That's a common slip and an easy one to fix.

Keep this first download untouched, with the date in its name. Do all your sorting in a copy.

## What does a Brevo contact export file look like?

This is an example layout, using a pottery studio's list. Your own column names will differ, so match the meaning and don't worry about the exact labels.

| EMAIL | FIRSTNAME | LISTS | EMAIL_STATUS | STATUS_DATE | SMS_STATUS |
|---|---|---|---|---|---|
| ana@example.com | Ana | Newsletter, Kiln club | subscribed | 2025-03-02 | none |
| ben@example.com | Ben | Newsletter | unsubscribed | 2026-11-19 | none |
| chloe@example.com | Chloé | Workshops | hard bounce | 2026-08-07 | none |
| dev@example.com | Dev | Newsletter | subscribed | 2024-09-30 | unsubscribed |
| eve@example.com | Eve | Newsletter | spam complaint | 2026-05-12 | none |

As raw text, the top line of that file would read `EMAIL,FIRSTNAME,LISTS,EMAIL_STATUS,STATUS_DATE,SMS_STATUS`.

Look at Dev's row for a second. He's happy to get email and has said no to texts. Brevo handles both, so one person can hold two different answers. If you plan to send texts later, keep that column too.

You may find that your export has a simple yes or no for "blocked", with no reason given. That's fine. A blocked person stays blocked whatever the reason was.

## How to separate subscribed and unsubscribed Brevo contacts

Sort the copy by the status column, then cut and paste into two new sheets. This table tells you which way each row goes.

| Status in your export | Goes in | Why |
|---|---|---|
| Subscribed, active | People to email | They said yes and haven't changed their mind |
| Unsubscribed or blocked | Do not email | They asked you to stop |
| Hard bounce | Do not email | The address doesn't exist, and sending to it hurts your reputation with inboxes |
| Marked you as spam | Do not email | They're upset already, so please leave them be |
| Signed up but never confirmed | Neither, for now | You can't show that they agreed |
| Blank | Do not email, until you know | A guess here is a guess about someone's consent |

The "do not email" file needs only one column, the address. The other file keeps names, lists and anything else you use.

Then do one small sum, because it catches nearly every mistake. Suppose the studio's export has 6,240 rows:

- 5,410 people to email
- 830 not to email (610 unsubscribed, 170 bounced, 50 complaints)
- 5,410 plus 830 makes 6,240, so nobody has gone missing

If your two files don't add up to the original, stop and find the gap before you import anything.

### What are common problems with a Brevo CSV file?

Accents can turn into odd symbols, so "Chloé" becomes "ChloÃ©". Saving the file as "CSV UTF-8" usually cures it.

Phone numbers can lose their plus sign or their first zero when a spreadsheet decides they're ordinary numbers. Set that column to text before you paste.

Dates written as 03/04/2026 mean March in one country and April in another. A format such as 2026-04-03 leaves no doubt.

## How to import unsubscribed Brevo contacts into a new tool

Whatever tool you're moving to, look for its suppression list or block list. The names differ, and the idea is the same: a list of addresses the system refuses to email, even if somebody adds them again by accident.

In Claritia it works like this:

1. Open **Audiences** and choose **Blocked addresses**.
2. Pick **Block addresses** and paste in the column from your "do not email" file. Commas, spaces or new lines between addresses are all fine.
3. Search for two or three of them to check they're there.
4. Go back to **Audiences**, import the CSV of people to email. Claritia guesses which column is which from the headings, and you can change its guess.
5. Tick the box that says they agreed to get email from you. It covers everyone in the file, which is exactly why the split comes first.

A blocked address gets nothing from Claritia, receipts and order updates included. If you plan to send those through us as well, keep it in mind.

Now test it. Add your own second email address to the blocked list, put it in a small list with a colleague's, and send that list a hello. Your colleague should get it and you shouldn't. Once you've seen it work, unblock your own address again.

## How to handle Brevo unsubscribes after you switch tools

The move is done and your new tool is sending. Meanwhile, somebody opens an email you sent from Brevo three weeks ago and clicks unsubscribe. That "no" lands in Brevo, and your new tool has no idea.

In the United States, the [CAN-SPAM rules](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) say an unsubscribe link has to work for at least 30 days after you send, and that you have ten business days to honor a request. Other countries have their own rules, so it's worth asking a lawyer about the places your readers live.

A simple calendar covers it:

| When | What to do |
|---|---|
| Moving day | Full export, split, block, import |
| Two days later | Export the newest opt-outs from Brevo and block them. This first one tends to be the biggest |
| Every week for the next month | The same again |
| At least 30 days after your last Brevo email | One final export of opt-outs, then decide about closing |

A weekly check keeps you well inside those ten business days. It's five minutes of work, and a repeating calendar reminder is the best way to make sure it happens.

## Should you downgrade or close your Brevo account?

Contacts are only part of what lives in Brevo. Before you decide, look for three other things: receipts or password emails that your website or shop sends through it, sign-up forms still sitting on your pages, and deals in its sales tools. A contact export won't bring any of them along, and receipts that stop working are the kind of surprise nobody enjoys.

**Going down to the free plan** keeps your account and your data. According to [Brevo's cancellation article](https://help.brevo.com/hc/en-us/articles/208593449-Cancel-your-subscription), canceling a paid plan moves you there. Set a reminder, though, because [free accounts left unused for four months are deleted](https://help.brevo.com/hc/en-us/articles/4410311028626-About-the-deletion-of-inactive-Free-plan-accounts).

**Closing the account can't be undone.** Only the owner can do it. Look in the general settings for the option to close the account, where Brevo asks you to type a word to confirm. The [closing guide](https://help.brevo.com/hc/en-us/articles/208677629-Permanently-close-your-Brevo-account) has the details, and Enterprise customers go through their success manager.

Have these saved first: the untouched contact export, the final opt-out list, your best email designs, notes on every automation, and your campaign reports.

## Is it worth switching from Brevo to Claritia?

Brevo is good value, so it's a fair question. It charges by emails sent, as Claritia does, and its Standard plan starts at [$18 a month from 5,000 emails](https://www.brevo.com/pricing/), billed monthly (read on December 22, 2026). Claritia's Growth plan is $49 a month for 10,000. If you mostly send newsletters and Brevo is treating you well, staying is sensible.

People tend to move to us when they want the emails, the social posts and the sign-up form to come out of one plan, written in their own voice and waiting for their approval. You can look at [what email in Claritia covers](/platform/email), or read our [list of Brevo alternatives](/blog/best-brevo-alternatives) for other directions.

![An email being written in Claritia, with the request on the left and the design on the right](/assets/blog/ui/ui-email-write.webp)

*Asking for an email in Claritia. The coffee brand is sample data.*

## FAQs about exporting Brevo contacts

### Does Brevo's export include unsubscribed contacts?

An export of all contacts should hold everyone, as long as no filter is on. Check it by searching the file for someone you know has opted out, and by looking for a column that shows it.

### Can I export only unsubscribed contacts from Brevo?

Brevo lets you filter contacts, so you may be able to show the blocked ones and export that view. If you can't find the right filter, export everybody and sort the file.

### Why is my Brevo export taking so long?

It can take a few minutes, and longer for a big list. Look at the bell icon for the notification instead of waiting for a download to start by itself.

### Can I ask unsubscribed contacts to subscribe again?

Please don't email them to ask, since that's the very thing they opted out of. A sign-up form on your site or a note at the till is a kinder way, because then they choose.

### Do Brevo automations export with contacts?

No. The export holds people and their details. Write down what starts each automation and what it sends, and rebuild from your notes.

## How do you get started with Claritia?

Run the export today, even if moving is months away. It gives you a backup, and one look at the status column will tell you how tidy your list really is.

> **[Try Claritia free](https://app.tryclaritia.com/signup)**, block your opt-outs first, and then bring in the readers who want to hear from you.

When you're writing that first email from the new address, our [welcome email guide](/blog/welcome-email) has wording you can borrow. Looking after the people who said no is a small kindness, and it makes the people who said yes easier to reach.
