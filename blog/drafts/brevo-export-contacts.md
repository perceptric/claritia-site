---
title: How to Export Contacts From Brevo and Import Them (2027)
description: Export your contacts from Brevo to a CSV, split off everyone who opted out, and import the rest into a new tool without emailing someone who said no.
category: Email
kind: switch
logos: /assets/logos/brevo.svg
date: 2027-07-15
---

Ben unsubscribed from your newsletter last November. As long as he's in Brevo, he's fine. Brevo remembers, and it won't send him another campaign even if you ask it to.

Then you export your contacts, and Ben turns into a row in a spreadsheet. Row 2,114. If you upload that spreadsheet to a new tool, it sees a name and an email address, the same as all the others, and on Friday Ben gets your newsletter.

That's really the only hard part of moving out of Brevo. The export is a few clicks. This guide goes through those first, and then through the bit that keeps Ben out of it: how to split the file, what to upload first, and what to do about the people who unsubscribe after you've left.

**To export contacts from Brevo, open your Contacts page, clear any filters, choose Export under "More actions," pick your columns and download the CSV when the bell icon tells you it's ready.** Before you import it anywhere, move everyone who opted out into a second file. Load that one into your new tool's block list first, and the subscribers after.

- Export the columns that show who opted out. Without them, you can't tell Ben from anyone else.
- Keep the first download untouched and do your sorting in a copy.
- Go back to Brevo for new unsubscribes every week, for at least 30 days after your last email from there.

## How to Export Your Contacts From Brevo

[![Brevo's home page](/assets/blog/tools/brevo.webp)](https://www.brevo.com/)

These steps follow Brevo's own help. If a button has moved since, its [export article](https://help.brevo.com/hc/en-us/articles/5310065850642-Export-your-contacts-from-Brevo) will have the new name.

1. **Open your Contacts page.** Clear any filter, and check that you're looking at all contacts and not at one list.
2. **Open "More actions" and choose Export.**
3. **Pick the columns.** If you aren't sure, take them all. A column you don't need does no harm. A missing one means doing this again.
4. **Choose the separator,** which is the character between columns. A comma works for most tools. If you open files in a European version of Excel, try a semicolon.
5. **Wait for the bell.** The file doesn't download by itself. Brevo prepares it and puts a notification at the bell icon, and you download it from there. A big list can take a few minutes.

Now compare two numbers: the rows in the file, and the contacts Brevo says you have. (Don't count the heading row.) If the file is shorter, a filter was probably on. It's worth the ten seconds, because half an export looks exactly like a whole one.

Save it with today's date in the name and don't touch it again. Make a copy and work in that.

## What's in the File

Every person is a row, and everything Brevo knows about them is a column. We've made up a maps API company with a newsletter to show you. Your headings will be different, so look for the meaning and not the exact words.

| EMAIL | FIRSTNAME | LISTS | EMAIL_STATUS | SMS_STATUS |
|---|---|---|---|---|
| ana@example.com | Ana | Newsletter, Beta testers | subscribed | none |
| ben@example.com | Ben | Newsletter | unsubscribed | none |
| chloe@example.com | Chloé | Webinar sign-ups | hard bounce | none |
| dev@example.com | Dev | Newsletter | subscribed | unsubscribed |
| eve@example.com | Eve | Newsletter | spam complaint | none |

There's Ben. Look at the column before his status. He's still on the Newsletter list. If you sorted this file by list and took everyone under Newsletter, you'd take him too, and Eve, who has already reported you for spam once. So the list column tells you what people were interested in. Only the status column tells you if you may write to them.

Dev is a different case. He likes the emails and doesn't want texts. If you'll be sending texts from the new tool, keep that column and treat it as a separate list of people to leave alone.

Your file might be simpler than this, with only a yes or no for "blocked." That's enough. Blocked is blocked.

## How to Split It in Two

Your new tool needs to know two things: who to email, and who never to email. One file can't say both. So sort your copy by the status column and move the rows into two new sheets.

| If the status says | Put them in | Because |
|---|---|---|
| Subscribed | People to email | They said yes |
| Unsubscribed or blocked | Do not email | They said no |
| Hard bounce | Do not email | The address doesn't exist, and trying it hurts your chances with everyone else |
| Spam complaint | Do not email | They've complained once already |
| Signed up, never confirmed | Neither file | You can't show that they agreed |
| Nothing at all | Do not email, until you find out | You'd be guessing |

The last two are where people start bargaining. It's 200 names, surely some of them want it? Maybe. If you leave out somebody who did, you've lost one reader, and they can sign up again tomorrow. If you email somebody who didn't, they may hit the spam button, and that affects whether the rest of your list sees your emails at all.

The do-not-email file only needs one column, the address. The other one should keep names, lists and whatever else you use.

**Then add it up.** Cutting and pasting rows is how people go missing. The maps company's export has 6,240 rows, and after sorting it has:

| Group | Rows | File |
|---|---|---|
| Subscribed | 5,410 | People to email |
| Unsubscribed | 610 | Do not email |
| Bounced | 170 | Do not email |
| Spam complaints | 50 | Do not email |
| **Total** | **6,240** | |

The three groups to block make 830, and 5,410 plus 830 is 6,240. Everyone's accounted for. If yours doesn't add up, find the gap before you go on. (Count the people who never confirmed as a group of their own.)

### Three things a spreadsheet will do to you

- **Break the accents.** "Chloé" becomes "ChloÃ©," and your first email says hello to her like that. Save as "CSV UTF-8" and it's usually fixed.
- **Eat the front of phone numbers.** It thinks they're ordinary numbers and drops the plus or the zero. Set that column to text before you paste anything into it.
- **Swap dates around.** 03/04/2026 is March in one country and April in another. 2026-04-03 can't be misread.

## How to Import Them Into Your New Tool

The order matters here. Block first, import second. If you do it the other way round, there's a gap of a few minutes or a few days in which Ben is a normal contact. All it takes is a welcome email that starts by itself, or a colleague who's keen to try the new tool.

:::steps
title: The order that keeps people safe
users | Export everyone | With the status column
layers | Split the file | To email, and not to email
shield | Block the second file | Before anything else goes in
mail | Import the first file | Then test it on yourself
cal | Go back to Brevo weekly | For at least 30 days
:::

Look for something called a block list or a suppression list. It's different from leaving those people out. When an address is blocked, the tool refuses to email it even if somebody adds it again. That's what you want, because next spring somebody will find an old spreadsheet and upload it to be helpful.

In Claritia, you'd do this:

1. Open **Audiences**, then **Blocked addresses**.
2. Choose **Block addresses** and paste in the column from your do-not-email file. Commas, spaces or new lines between them are all fine.
3. Search for two or three of them, to see that they're there.
4. Go back to **Audiences** and import the CSV of people to email. Claritia guesses what each column is, and you can correct it.
5. Tick the box that says these people agreed to get email from you.

That box is for everybody in the file at once. If you've split it properly you can tick it with a clear conscience.

Know this before step 2, though: a blocked address gets nothing from Claritia, and that includes receipts and password resets. Somebody can be tired of your newsletter and still pay for your product every month. If you're planning to send receipts from Claritia too, think about those people first.

### Try to email someone you've blocked

If the block list didn't load, nothing on the screen will tell you. So test it on yourself before Friday:

1. Add your own second email address to the blocked list.
2. Make a small list with that address and a colleague's.
3. Send it a short hello.
4. Your colleague should get it. You shouldn't.
5. Unblock yourself.

If it turns up in both inboxes, stop and look at how the blocked list went in. You've found the mistake while it was only annoying you.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and test the whole thing with ten contacts before you move thousands.

## Don't Forget Brevo Yet

The new tool is running and it feels finished. But the emails you sent from Brevo are still sitting in people's inboxes, and the unsubscribe links in them still go to Brevo.

On Tuesday, Ana finally reads the one from three weeks ago and clicks unsubscribe. Brevo writes it down. Your new tool has no idea. On Friday it sends her the next one, and as far as Ana can tell, you asked what she wanted and then ignored her.

There's a law about this in the US as well. According to the [CAN-SPAM guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business), an unsubscribe link has to work for at least 30 days after you send the email, and you have ten business days to act on it. Other places have other rules, so check the ones where your readers live.

You have to carry these across by hand for a while:

- **Two days after you move,** export the newest opt-outs from Brevo and block them in the new tool. Your last email from Brevo is the one people are still opening.
- **Every week after that,** do it again. It takes five minutes. Put a repeating reminder in your calendar on the day you move, because by week three you'll have forgotten Brevo exists.
- **At least 30 days after your last Brevo email,** do it one final time. Then you can think about the account.

## Should You Close Your Brevo Account?

Not until you've checked what else it's doing. A contact export doesn't bring any of this along:

- Receipts or password emails that your website sends through Brevo
- Sign-up forms still sitting on your pages
- Deals in Brevo's sales tools

The receipts are the nasty one. Close the account and customers pay, hear nothing, and start writing to ask if it worked.

**Going down to the free plan** is what most people should do first. According to [Brevo's cancellation article](https://help.brevo.com/hc/en-us/articles/208593449-Cancel-your-subscription), that's where you land when you cancel a paid plan. You stop paying and your data stays. It won't wait forever, though. [Free accounts that nobody uses for four months are deleted](https://help.brevo.com/hc/en-us/articles/4410311028626-About-the-deletion-of-inactive-Free-plan-accounts), so log in now and then if you want to keep it.

**Closing it is permanent.** Only the owner can, in the general settings, and Brevo makes you type a word to confirm. The [closing guide](https://help.brevo.com/hc/en-us/articles/208677629-Permanently-close-your-Brevo-account) has the details. On Enterprise you go through your success manager.

Whichever it is, save these first: the untouched export, your last list of opt-outs, your best email designs, a note of how each automation works, and your campaign reports. Keep the opt-outs the longest. They're your record of who asked you to stop.

## Is Claritia a Good Place to Move To?

If you mostly send newsletters and Brevo does that fine, stay where you are. Both tools charge by the email. Brevo's Standard plan starts at [$18 a month for 5,000](https://www.brevo.com/pricing/), read on December 22, 2026, and Claritia's Growth plan is $59 for 10,000.

People move to [Claritia](/platform/email) for the work around the email. Say the maps company has a webinar on its new routing API coming up. That's a newsletter, a few posts and a sign-up form, made by one person in three different places. In Claritia you describe the webinar once and get all of it as drafts, and nothing goes out until you approve it.

![An email being written in Claritia, with the request on the left and the design on the right](/assets/blog/ui/ui-email-write.webp)

If that isn't your problem, our list of [Brevo alternatives](/blog/best-brevo-alternatives) has cheaper ones, and some that send texts.

## Conclusion

You can do the export today, even if you're not moving until autumn. You'll have a backup, and you'll finally see how many of your contacts you may write to, which is a number you'll want before you compare prices anywhere.

When you do move: export, split, block, import, and keep going back to Brevo for a month. When you're ready to say hello from the new place, there's wording you can borrow in our [welcome email guide](/blog/welcome-email).

## FAQ

### Does the Brevo export include unsubscribed contacts?

If you export all contacts with no filter on, it should. To be sure, search the file for somebody you know has opted out.

### Can I export only the people who unsubscribed?

Brevo can filter contacts, so you may be able to show just those and export what you see. If you can't find the right filter, export everyone and sort by the status column.

### Why hasn't my export downloaded?

It doesn't start by itself. Look at the bell icon for a notification. A long list takes a few minutes.

### Can I ask unsubscribed people if they'd like to come back?

Not by email, since that's the thing they said no to. A sign-up form on your website or a link inside your app is fine, because then they come to you.

### Do my automations export too?

No, only people and their details. Write down what starts each one, how long it waits and what it sends, and build it again from your notes.
