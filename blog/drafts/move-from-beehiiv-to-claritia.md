---
title: How to Move Your beehiiv Newsletter to Claritia (2027)
description: See which parts of a beehiiv newsletter move to Claritia, what to download first, how to import readers safely, and when it's better to stay on beehiiv.
category: Email
kind: switch
logos: /assets/logos/beehiiv.png
date: 2027-01-06
---

Moving a newsletter from beehiiv to Claritia means importing your readers, then rebuilding the welcome email and sign-up form around them. Tags, custom fields, sign-up dates and unsubscribes can all come along. Paid subscriptions, the referral program, ad deals and the public archive cannot, because Claritia has no equivalent.

That makes the first decision the most important one. If your newsletter brings customers to a business, the move is short. If the newsletter is the business, you should probably stay on beehiiv.

This guide helps you decide, then covers what to download first, how to run the import, what it costs at 10,000 readers, and when it is safe to close the old account.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to upload a few readers and draft your next issue before you change anything in beehiiv.

## Key takeaways

- Download two files from beehiiv first: all your posts and the full subscriber export. Each download link works for 24 hours.
- You can import with an API key on Growth and up, or with a CSV file on any plan, including the trial. Only a workspace owner can start a move with the API key.
- The API import keeps unsubscribed readers unsubscribed. With a CSV file, you add those addresses to **Blocked addresses** yourself.
- Decide what happens to paying readers before you downgrade or close anything.
- How often you send decides the price. At 10,000 readers, weekly sending is cheaper in Claritia, and sending every weekday is cheaper in beehiiv.

## Should you move from beehiiv to Claritia?

Move if your newsletter exists to sell something else, such as courses, bookings or products. Stay if the newsletter itself earns the money. beehiiv was built for publishers, and it is very good at helping them earn from their readers.

[![beehiiv's home page](/assets/blog/tools/beehiiv.webp)](https://www.beehiiv.com/)

Find the row that describes your newsletter:

| Your newsletter | Our advice |
|---|---|
| Readers pay you to receive it | Stay. beehiiv takes 0% of paid subscriptions, and Claritia doesn't offer them |
| Sponsors or beehiiv's ads pay for it | Stay. Claritia has no ad network |
| New readers mostly come from recommendations and referrals | Stay, or expect slower growth while you replace that source |
| It's a hobby with fewer than 2,500 readers | Stay. beehiiv's free plan has unlimited sends |
| It wins bookings, orders or clients for a business | Consider moving |
| It's one part of your marketing, next to social posts and forms | Strong fit for a move |

If two rows apply, look at where your last ten customers or sponsors came from. The answer usually settles it.

The rest of this guide follows one example, with illustrative details. A language school has 10,000 readers and sends a letter every Tuesday with a phrase, a short lesson and the next course date:

:::email
from: Your language school
subject: How to order a coffee in Italian
photo: cappuccino
Ciao Greta, this week's phrase is "un cappuccino, per favore." Italians order it in the morning and rarely after lunch.
Our beginner course starts on Tuesday, and a few places are still open.
button: Book a place
pop: cal | The letter sells the course | Readers pay nothing for it
:::

The school's income comes from course bookings, and it has never used beehiiv's ad tools. It would gain from having three things in one place: the weekly letter, the booking request form for each course, and the Instagram posts that announce a new term. It belongs in the last two rows, so moving makes sense.

## What you can move from beehiiv to Claritia

Your readers transfer. Most of what you built around them stays behind or has to be rebuilt. This is what happens when you connect beehiiv with an API key:

| In beehiiv | What happens in Claritia |
|---|---|
| Active subscribers | Join your list, with permission to email them |
| Unsubscribed readers | Stay unsubscribed |
| Addresses marked invalid | Stay blocked |
| People who never confirmed | Come over without permission, so they receive nothing |
| Tags and sign-up dates | Move with each reader |
| Custom fields, such as city or first name | Move with each reader, if you collect them |
| Automations | You rebuild them |
| Email design | Claritia makes a new one from your website's colors and fonts |
| Old issues | You save them and choose where they live |
| Opens, clicks and other numbers | Stay in beehiiv, so export them |
| Paid tiers, referral rewards, ads, podcast | No equivalent in Claritia |

The import does not trigger a welcome email. Someone who has read your letter for three years won't be greeted as a new subscriber.

Write down three things before you start, because they decide how much rebuilding you have:

- Each automation you run, with its emails and waiting times
- The tags you use to choose who receives what
- The issues people still find and read

The school has one automation, a welcome email with two follow-ups. It also has six tags, and three of them mean the same thing. Tags arrive exactly as they are, so it merges them in beehiiv first:

:::board
title: Tags to tidy before the move
columns: Tag in beehiiv | Readers | Keep as
Spanish | 4,100 readers | #Spanish
spanish | 620 readers | #Spanish
ES-2024 | 380 readers | #Spanish
Italian | 3,300 readers | #Italian
beginner | 2,450 readers | #Beginner
old form test | 12 readers | -Delete
pop: users | Three spellings, one group | 5,100 Spanish learners in one tag
:::

Add two more tags while you are there. Tag the readers who opened or clicked in the last two months as "Active", and those who did so in the last six as "Occasional". Opens and clicks stay behind in beehiiv, so these tags are how you'll find your most engaged readers when you send your first issues.

With the list tidy, the move follows this order:

:::steps
title: The move from beehiiv, start to finish
save | Export your files | Posts and subscribers
chat | Settle paid subscriptions | If you have any
globe | Connect your domain | Up to a day
users | Import your readers | API key or CSV file
flow | Rebuild the welcome email | And replace the forms
send | Send in groups | About two weeks
lock | Close beehiiv | After a full month
:::

## How to export your posts and subscribers from beehiiv

Download your posts and your subscribers before you do anything else. These two files are your backup, and beehiiv lets any admin export them on every plan.

Open **Settings** in the left panel, check that you're in the right publication, then choose **Export Data**.

1. Under posts, pick **Export All Posts**. You get a CSV, a file any spreadsheet can open, with published, archived and draft issues.
2. Under subscribers, pick **Export All Subscribers**. Choose the full version, because the quick one leaves out custom fields and statistics.
3. Wait for the email from beehiiv and download each file the same day. The [links stop working after 24 hours](https://www.beehiiv.com/support/article/12258595483543-exporting-post-content-or-subscriber-data-from-beehiiv).
4. Open both files, then store a copy somewhere other than your laptop.

You don't need to read every row of the subscriber file. Check three things:

- The number of rows is close to your number of readers.
- Each custom field you collect has its own column.
- People who have unsubscribed are clearly marked.

If a link expires while your account is still open, look under the historical exports on the same page or request a new file.

## Moving paid subscribers from beehiiv

Settle this before the import, because it is the part that can cost you money. Your paid readers signed up through beehiiv, and Claritia can't take over charging them. Importing their email addresses moves the reader and leaves the payment behind.

Ask beehiiv's support two questions in writing before you downgrade or close a publication with paying readers:

- What happens to active paid subscriptions?
- How do refunds work for people who paid for a year?

Then tell those readers what will change, and when. They gave you a card number, so they should hear about it from you first.

Many newsletters can split the two jobs: the paid letter stays on beehiiv, and the business emails move. You pay for both tools, and you need to keep a paid beehiiv plan, because paid subscriptions start on Lite. The income from the paid letter may cover that cost. A reader on a yearly subscription might ask about it like this:

:::chat
Tomas: I paid for a full year in May. Do I lose the rest of it?
You: No. Your paid letter and your subscription stay exactly where they are.
Tomas: And the emails about courses?
You: Those move to our new system this month. You'll keep getting both.
:::

With paid readers settled, you can move the rest of the list.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and test it with a handful of readers while your letter stays where it is.

## How to import beehiiv subscribers into Claritia

Connect your sending domain first, then import. Claritia gives you a few short records to add wherever you manage your web address, and they show inboxes that the mail really comes from you.

The records can take up to a day to update. You can import while you wait, but don't send an issue until the domain is confirmed. Leave beehiiv's own records in place, because beehiiv is still sending for you.

There are two ways to bring readers over:

| | With an API key | With a CSV file |
|---|---|---|
| Claritia plan | Growth and up | Any plan, including the trial |
| beehiiv plan | A paid plan | Any plan |
| Unsubscribed readers | Stay unsubscribed | You add them to **Blocked addresses** |
| Late sign-ups | Press **Move again** | Export and upload again |

An API key is a long password that lets one tool read another. beehiiv includes API access on every plan but limits exporting through it to paid plans, so use a CSV file if you're on the free one. Menu names change, so check [beehiiv's help center](https://www.beehiiv.com/support) for the current way to create a key. Paste it only into the tool you're connecting.

Once you have the key:

1. Open **Apps** in Claritia and scroll to **Move from another tool**.
2. Choose beehiiv and paste the key.
3. Review your publications. Claritia lists each one with its number of active readers. Untick any you don't want.
4. Start the move. It runs in the background, so you can close the tab.

If something interrupts the import, press **Try again** and it carries on from the same place. **Move again** picks up anyone who joined later, without creating doubles.

### If you use a CSV file, split it before you upload

The full export contains everyone, including people who left. Claritia asks you to confirm that every person in an upload agreed to hear from you, so make two lists:

- **Active, confirmed readers.** Upload these under **Audiences** and match each column to the right field.
- **Unsubscribed and invalid addresses.** Paste these into **Blocked addresses**, so they stay protected even if someone adds them to a list again later.

Leave out anyone who never confirmed their address.

### Check a few readers before you send anything

Look up one reader of each type. The unsubscribed one matters most, because emailing someone who asked you to stop damages trust and can break the law. This is what the school should see after an API import:

:::board
title: The same four readers, before and after
columns: Reader | In beehiiv | In Claritia
Greta Lind | Active, tagged Italian | +Subscribed
Paolo Neri | Active, tagged Spanish | +Subscribed
Noor Aziz | Unsubscribed in June | -Unsubscribed
Ida Holm | Never confirmed | -No permission
pop: shield | Noor stays unsubscribed | Her choice moved with her
:::

If all four look right, compare the size of the new list with the number of active readers in beehiiv.

### Rebuild your welcome email and replace the old form

Describe the welcome series to Claritia in one sentence, such as "welcome new readers, then send two follow-ups a week apart." It drafts the workflow and the emails. Edit them, then switch the workflow on.

Next, replace the beehiiv sign-up form with a [Claritia form](/platform/forms). The school asks one extra question, and the answer tells it which course to write about:

:::form
title: One phrase a week, in your inbox
text: It comes on Tuesdays and takes two minutes to read.
First name | Greta
Email | greta@example.com
Which language? | Spanish / *Italian* / Not sure yet
button: Send me the first one
:::

Old copies of the form are easy to miss, so check each of these places:

- Your website, including the footer and any popups
- Your social profiles
- Your email signature
- Old posts and partner sites that link to your beehiiv page

Turn off the automation in beehiiv once the new workflow is live and all your forms point to Claritia. If you switch it off sooner, people who join through an old form get no welcome. If you leave it on, some may get two.

## Where to move your beehiiv newsletter archive

Move your best old issues to your own website. Claritia sends email and doesn't host an archive of past newsletters, so those pages disappear when you close your beehiiv publication.

The archive is worth a few hours of work. People find old issues through Google, and other sites link to them. You don't have to move everything, and your posts export already contains the text:

1. Pick your ten or twenty most-read issues.
2. Republish them as articles on your own site.
3. If you use a web address you own, check whether you can point the old links at the new pages.

The school sorts its issues by one test: would this still help a reader next year?

:::board
title: Which old issues get a new page
columns: Issue | Visits last month | Decision
How to order coffee in Italian | 410 visits | +Republish
Ten Spanish words you already know | 365 visits | +Republish
What to say when you didn't catch that | 190 visits | +Republish
Spring course dates | 6 visits | -Leave behind
Closed on Monday | 2 visits | -Leave behind
pop: search | Phrase guides bring the visits | Useful in any year
:::

If your archive brings in a steady stream of readers, you can also keep a small beehiiv publication open for it.

## beehiiv vs Claritia pricing for 10,000 subscribers

At 10,000 readers, Claritia costs less if you send weekly, and beehiiv costs less if you send every weekday. The two tools count different things:

- **beehiiv** charges by subscribers, with unlimited sends.
- **Claritia** charges by emails sent, with unlimited contacts.

The chart shows the monthly price at four sending schedules, billed monthly. Claritia's figures are the Growth plan plus extra email packs. beehiiv's price was read on December 22, 2026.

:::chart
title: Monthly cost for 10,000 readers, by how often you send
unit: $
series: beehiiv Lite | Claritia
4 issues a month: 139 | 79
8 issues a month: 139 | 109
12 issues a month: 139 | 129
22 issues a month: 139 | 199
:::

Claritia is cheaper up to about three issues a week. With one letter a week, the school pays $79 in Claritia and $139 for beehiiv Lite. If it started a daily phrase email, beehiiv would be the cheaper choice.

Count your extra sends before you compare. A reminder about a course costs nothing more in beehiiv, and it adds to your total in Claritia. This is the school's month when a new term opens:

:::board
title: Emails in a month with a new term
columns: Send | Readers | Emails
Weekly letter, 4 issues | 10,000 readers | 40,000 emails
Last places on the course | 600 who clicked | 600 emails
Total | 5 sends | 40,600 emails
pop: mail | 600 over the 40,000 mark | One more pack, $10 that month
:::

That month costs $89, which is still below beehiiv Lite. A month with five Tuesdays and no reminder costs the same.

For your own list size, use [beehiiv's calculator](https://www.beehiiv.com/pricing) and Claritia's [pricing page](/pricing), which lists the plans and extra email packs.

## How to tell subscribers you are moving from beehiiv

Tell readers a few days ahead, in one short email sent from beehiiv. It helps them recognize you in their inbox and gives them a chance to leave. Here is one you can adapt:

> **Subject:** Our letter is moving to a new system
>
> Hello,
>
> Over the next two weeks, this letter will start to come from a new system. The sender name stays the same.
>
> If you haven't heard from us two weeks from now, please check your spam or promotions folder and move us back to your inbox.
>
> You don't have to sign up again. If you'd rather stop here, the unsubscribe link below still works.

Some readers will use that link, which leaves you with people who want the letter. Check beehiiv again on the morning of your first Claritia issue, and block anyone who has unsubscribed since the import.

Then send to small groups first and reach the full list over about two weeks. Inbox providers are wary of a new sender that starts with a large volume, so begin with the readers most likely to open. Use the two tags you added before the move:

:::week
title: The school's first two weeks in Claritia
Day 1 | mail | First issue, to "Active" | Tuesday
Day 4 | mail | First issue, to "Occasional" | Friday
Day 8 | mail | Second issue, to both groups | Tuesday
Day 11 | mail | Second issue, to everyone else | Friday
:::

From day 15, the whole list gets the letter on Tuesday. The last group misses one issue, so leave urgent news out of the first one. With fewer than about 2,000 readers, two groups are enough.

Opens can dip during these two weeks and usually recover. If bounces or spam complaints rise, pause and check your domain records before you send again.

***Pro tip:** Don't send the same issue from both tools. Once a group starts getting the letter from Claritia, a second copy from beehiiv looks like a mistake and invites complaints.*

## When to close your beehiiv account

Keep beehiiv open for one full month after the import. By then, every sign-up form should be replaced, and late problems have had time to appear.

Closing a publication may be impossible to undo, so wait until every item on this list is done. Here is where the school stands after three weeks:

:::board
title: Ready to close beehiiv?
columns: Check | Status
Both export files saved, opened and backed up | +Done
Paying readers told and payments settled | +None to settle
Phrase guides live on the school's website | +Done
No new sign-ups in beehiiv for two weeks | -One on Friday
A full month since the import | ~One week to go
pop: flag | One form still points to beehiiv | It was on a partner's website
:::

The school asks the partner to swap the link, runs **Move again** to bring over the late sign-up, and restarts the two-week count. If you imported by CSV, export the new sign-ups and upload them.

Check your billing date before you downgrade or close the account. An extra month of overlap costs far less than a lost archive. Our [guide to leaving Mailchimp](/blog/move-from-mailchimp-to-claritia) follows the same order if you have a second list there.

## FAQs about moving from beehiiv to Claritia

### Can I move my beehiiv subscribers without asking them to sign up again?

Yes, for active readers who agreed to your emails. With the API import, their permission and sign-up date move with them. People who never confirmed their address can't be emailed until they sign up properly.

### Do beehiiv automations transfer to Claritia?

No, you rebuild them. Describe each one in a sentence, such as "welcome new readers, then send our three best issues a week apart," and edit the draft Claritia makes.

### Will my beehiiv referral program work in Claritia?

No, Claritia has no referral program. If readers have earned rewards they haven't received, send those before you close the publication.

### Can I keep the free beehiiv plan as an archive?

Often, yes. The free plan covers up to 2,500 subscribers, so it can suit a small publication you keep for its web pages. If your account is above that number, check with beehiiv first.

### Which has a better free plan, beehiiv or Claritia?

beehiiv does. It is free up to 2,500 readers with unlimited sends. Claritia has no free plan. It has a 30-day trial with 1,000 emails, then starts at $49 a month, or $39 a month billed yearly.

## Get started with Claritia

A newsletter that supports a business is straightforward to move if you work in order. Save the files, connect the domain, import, check the unsubscribes, and keep the old account until nobody signs up there anymore.

Your first step is the export: the posts file and the full subscriber file. It takes about five minutes, changes nothing in your account, and gives you a useful backup even if you decide to stay.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, with no card, and upload a small group of active readers to test it.

When you're ready to plan the next few issues, our [guide to email for small businesses](/blog/email-marketing-for-small-business) covers what to send first.
