---
title: How to Move From Mailchimp to Claritia (2027)
description: Move your Mailchimp audience to Claritia in seven steps. See what transfers, what to rebuild, and how to send your first campaigns without hurting delivery.
category: Email
kind: switch
logos: /assets/logos/mailchimp.svg
date: 2026-12-26
updated: 2026-12-29
---

Moving from Mailchimp to Claritia takes two jobs: importing your contacts, and rebuilding the templates, forms and automations around them. The import takes a few minutes. The rebuild takes about an afternoon.

The order matters more than the speed. If an old form still points to Mailchimp after you leave, new sign-ups land in a list nobody reads. If both tools run the same automation, new subscribers get two welcome emails. Keep Mailchimp open until every form and automation runs in Claritia.

This guide explains what transfers and what doesn't, walks through the move in seven steps, and covers how to send your first campaigns safely.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, and see your first campaign drafted before you pay for anything.

## Key takeaways

- The import brings over each contact's email, first and last name, tags, sign-up date and permission status.
- With the direct connection, unsubscribed contacts stay unsubscribed and bounced addresses stay blocked. With a CSV upload, you add those addresses to **Blocked addresses** yourself.
- Templates, past campaigns, automations, reports and custom fields do not transfer. Turn important fields into tags before you import.
- Connect your sending domain first, because the records can take up to a day to update.
- Send your first campaign to your most active readers, then to everyone else over about two weeks.

## Should you move from Mailchimp to Claritia?

Move if you have a large list and email it a few times a month, or if you want email, social posts and forms in one tool. Stay if your list is small and Mailchimp already does what you need.

The main difference is what you pay for. Mailchimp charges by contacts, and [unsubscribed contacts count too](https://mailchimp.com/help/about-mailchimp-pricing-plans/) unless you archive them. Claritia charges by emails sent, with no contact limit.

Here is how that changes the bill. Mailchimp's prices were read on December 22, 2026, and Claritia's on December 29:

| Contacts | Mailchimp Standard | Claritia, 4 emails a month to everyone |
|---|---|---|
| 500 | $20 | $59 |
| 2,500 | $60 | $59 |
| 5,000 | $100 | $74 |
| 10,000 | $135 | $104 |
| 25,000 | $310 | $249 |

Mailchimp is cheaper for a list of 500. At 2,500 the two cost almost the same. Claritia is cheaper from 5,000 contacts, and the gap grows with the list.

:::chart
title: Monthly cost with 4 emails to everyone
unit: $
series: Mailchimp Standard | Claritia
500 contacts: 20 | 59
2,500 contacts: 60 | 59
5,000 contacts: 100 | 74
10,000 contacts: 135 | 104
25,000 contacts: 310 | 249
:::

- **Strong fit:** lists above 2,500 contacts, and teams that also manage social posts and forms.
- **Consider staying:** lists under about 2,500 contacts, anyone who relies on Mailchimp's free plan, and anyone who sends texts through Mailchimp. Claritia's Free plan only covers 500 emails a month.

## What you can move from Mailchimp to Claritia

Your contacts transfer. Most of what you built for them does not. This is what happens when you connect Mailchimp and run the import:

| | Transfers? | What to do |
|---|---|---|
| Email, first name, last name | Yes | Nothing |
| Tags | Yes | Nothing |
| Sign-up date | Yes | Nothing |
| Unsubscribed contacts | Yes, still unsubscribed | Nothing |
| Bounced addresses | Yes, still blocked | Nothing |
| Pending or archived contacts | Yes, without permission to email | Ask them to sign up again if needed |
| Other fields, such as birthday or city | No | Turn the important ones into tags first |
| Templates and past campaigns | No | Copy the few you reuse |
| Automations | No | Rebuild them (step 5) |
| Reports | No | Export the ones you need |

Custom fields are the easiest item to miss. If you use a field to decide who gets an email, create a tag for each value before you import, because tags transfer with the contact.

Here is an example we'll follow through the guide. The details are illustrative. A company that sells a design tool has 3,400 contacts, a monthly newsletter and a Mailchimp field called "What do you design?" Before the move, its marketer turns that field into three tags: Websites, Mobile apps and Presentations.

:::compare
left: Stored as a field
right: Stored as a tag
What Sam designs: Websites | Sam, tagged Websites
Stays behind in Mailchimp | Moves with Sam's contact record
You have to ask 3,400 people again | You can email website designers on day one
:::

## What you need to move from Mailchimp to Claritia

Set aside about three hours, and have these ready before you start:

- Your Mailchimp login
- Access to your domain settings, where you bought your web address
- A list of the automations that are live right now
- An owner's login in Claritia, because only an owner can run the move

Check the domain access first. The password often sits with whoever built the website, and waiting for it can hold up every other step.

:::steps
title: The move in seven steps
layers | Clean up Mailchimp | Fields become tags
globe | Connect your domain | Up to a day
users | Import contacts | A few minutes
shield | Check unsubscribes | Before any send
flow | Rebuild automations | And replace forms
send | Send in groups | Active readers first
lock | Close Mailchimp | After a full month
:::

## Step 1: Clean up your Mailchimp account

Clean up before you import, so old data doesn't follow you into the new account.

1. Decide which audiences you still use. Each one becomes a separate list in Claritia.
2. Turn the custom fields you rely on into tags.
3. Tag everyone who opened or clicked in the last two months, then add a second tag to anyone else who was active in the last six. You send to these groups first in step 6.
4. Export the reports you want to keep. Recent open and click rates give you a baseline to compare against.
5. Copy the text of your best emails into a document.

Do not skip the third item. Once you leave Mailchimp, you no longer have an easy way to see who your most active readers are.

## Step 2: Connect your sending domain to Claritia

Connect your domain before you import anyone. Domain records can take anywhere from a few minutes to a day to update.

Add the domain in Claritia, then copy the records it gives you into your domain settings. The records prove that your emails really come from you, which helps them reach the inbox.

- **Copy and paste every record.** One missing character can stop a record from working.
- **Keep Mailchimp's records in place.** Both sets can exist side by side during the move.
- **Carry on while you wait.** You can start step 3 before the domain is confirmed, but don't send a campaign until it is.

## Step 3: Import Mailchimp contacts into Claritia

There are two ways to import. You can connect Mailchimp directly, or upload a CSV file that you exported from it. Both work during the free trial.

To import with the direct connection:

1. In Claritia, go to **Apps** and find **Move from another tool**.
2. Choose Mailchimp and sign in.
3. Pick the audiences you want. Claritia shows the size of each one.
4. Start the move.

The import runs in the background, so you can close the page. If the connection drops, press **Try again** and it continues from where it stopped, without creating duplicates.

The design tool company has three audiences in Mailchimp and still uses two of them, so it moves those two:

:::board
title: Choose what to move from Mailchimp
columns: Audience | Contacts | Move it?
Monthly newsletter | 3,150 | +Yes
Beta testers | 250 | +Yes
Test list from 2022 | 0 | -Leave behind
pop: users | 3,400 contacts to move | The number to check afterward
:::

When it finishes, compare the size of each new list with the number in Mailchimp. Then open three contacts you know and check their tags.

### If you upload a CSV file, keep your unsubscribes separate

A CSV upload asks you to confirm that everyone in the file agreed to receive your emails. Split the export into two groups first:

- **Contacts you can email:** upload these under **Audiences**, and check that each column matches the right field.
- **Unsubscribed and bounced contacts:** paste these addresses into **Blocked addresses**. A blocked address receives nothing from Claritia, including receipts.

The trial includes 1,000 emails. That's enough to test with one small group. To email all 3,400 contacts, you'd need Growth.

## Step 4: Check your Mailchimp unsubscribes in Claritia

Check your unsubscribes before you send anything. Emailing people who have opted out can break the law in many countries, and it leads to spam complaints.

Look up three kinds of contact:

- **Someone who unsubscribed in Mailchimp.** They should show as unsubscribed, or as blocked if you uploaded a file.
- **Someone whose address bounced.** They should show as blocked.
- **Someone who opted out in another tool.** If your help desk or billing system keeps its own list, make sure those people are unsubscribed or blocked in Claritia too.

This is what you should see when you look up four contacts you know:

:::board
title: Four contacts to check
columns: Contact | Tag | Permission
Sam Reed | #Websites | +Subscribed
Ana Flores | #Mobile apps | +Subscribed
Leo Grant | #Presentations | -Unsubscribed
billing@old-address.example | No tag | -Blocked
pop: shield | Two people to leave alone | Leo opted out, and the last address bounced
:::

***Pro tip:** Mailchimp keeps collecting unsubscribes from emails you already sent. Check it again on the morning of your first Claritia send.*

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to draft the welcome email you'll need for the next step.

## Step 5: Rebuild Mailchimp automations in Claritia

Start with the automation that matters most, which for most businesses is the welcome email. Describe it to Claritia in one sentence:

> When someone joins the Newsletter list, send a welcome email right away, wait three days, then send our most popular guide.

Claritia drafts the workflow and the emails in your brand. Edit them, then switch the workflow on.

![A workflow in Claritia with a welcome email, a delay and a follow-up](/assets/blog/ui/ui-email-workflow.webp)

Next, replace your sign-up forms. Create a new [form in Claritia](/platform/forms) and put it where the Mailchimp form is now. In this example the form asks two questions, and the second one adds the right tag from the first day:

:::form
title: Get the monthly product newsletter
text: One email a month, with new features and a design tip.
Your email | sam@example.com
What do you design? | *Websites* / Mobile apps / Presentations
button: Send me the newsletter
:::

Old forms are easy to overlook. Check these places before you move on:

- The website footer
- The checkout page
- Link pages on your social profiles
- QR codes on conference banners and slides

Rebuild only the one or two templates you use often. Claritia reads your website for colors, fonts and tone, so new emails already match your brand.

Once the workflow is live and every form points to Claritia, turn off the same automation in Mailchimp. New sign-ups then get one welcome email, from one tool.

***Pro tip:** Sign up through the new form with a personal address before you remove the old one. This confirms that the form feeds the right list and that the welcome email arrives.*

## Step 6: Send your first emails after leaving Mailchimp

Send to small groups first, and reach your full list over about two weeks. Inbox providers watch for sudden changes in how a sender behaves, and a full-list send on day one can look like spam.

Start with the people most likely to open:

:::week
title: Your first two weeks of sending
Day 1 | mail | Opened or clicked in the last two months | First tag
Day 4 | mail | Others active in the last six months | Second tag
Day 11 | mail | Everyone who hasn't had it yet | No tag
:::

Two groups are enough for a list under about 2,000.

Keep the first email short, and ask for a reply. Replies are a good sign to inbox providers, and the answers are useful to you. The first send could look like this:

:::email
from: Your product team
subject: Our newsletter has a new home
Hi Sam, we've moved our newsletter to a new tool. You're still on the list, and you don't need to do anything.
We're planning the spring release now. Which part of designing a website takes you the longest? Reply and tell us.
button: See what's new this month
:::

Expect lower open rates from the later groups. If bounces or spam complaints rise, pause and check the domain records from step 2 before you send again.

## Step 7: Close your Mailchimp account

Keep Mailchimp open for one full month after the move. That gives you time to find any form or automation you missed.

You are ready to close it when no new contact has joined your old Mailchimp list for two weeks. Then finish these three tasks:

1. Import once more with **Move again**, to catch anyone who joined through an old form.
2. Download a full export of your Mailchimp audience and store it safely.
3. Check your billing date, then downgrade or close the account.

A new sign-up in the old list means one form still points to Mailchimp. Go back through the places from step 5 to find it. In the example, the check turns up one:

:::board
title: Where people still sign up
columns: Place | Form in use | Status
Website footer | Claritia | +Done
Checkout page | Claritia | +Done
Link page on Instagram | Claritia | +Done
QR code on the conference banner | Mailchimp | -Replace
pop: flag | One late sign-up | It came from the conference banner
:::

Replace that form, run **Move again**, then start the two weeks again.

## FAQs about moving from Mailchimp to Claritia

### Will I lose my subscribers if I leave Mailchimp?

No. The import copies your contacts to Claritia, and the originals stay in Mailchimp until you delete them.

### Do my Mailchimp automations transfer to Claritia?

No. You rebuild each automation in Claritia by describing it in a sentence, then editing the draft. Turn off the Mailchimp version once the new one is live and your forms point to Claritia.

### How long does it take to move from Mailchimp to Claritia?

Plan for about three hours of work, spread over a few weeks. The import itself runs in the background and is usually quick. Domain records, forms and the welcome email take most of the time.

### Can I use Mailchimp and Claritia at the same time?

Yes, and you should for the first month. Make sure each automation runs in only one of the two tools, so nobody receives the same email twice.

### Will my emails go to spam after switching from Mailchimp?

It is less likely if you connect your domain, start with active readers and keep unsubscribed and bounced addresses off your list. Results can vary in the first two weeks while inbox providers get used to the new sender.

### How much does Claritia cost after the trial?

Growth costs $59 a month with 10,000 emails, or $47 a month when you pay yearly. If the trial ends before you choose a plan, your workspace moves to the Free plan, with 500 emails and 100 form answers a month.

## Get started with Claritia

A move from Mailchimp comes down to sequence: clean up, connect the domain, import, check unsubscribes, rebuild, send in groups, and close the old account last.

Start by writing down every automation that is live in Mailchimp today. If you have two, such as a welcome email and a reminder for beta testers, that list tells you how long the rebuild will take.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and upload one small audience as a CSV to test the import.

If you want help with the move, [book a demo](/#demo) and the Claritia team will go through it with you.
