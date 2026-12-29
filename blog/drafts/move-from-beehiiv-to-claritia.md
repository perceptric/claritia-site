---
title: How to Move Your beehiiv Newsletter to Claritia (2027)
description: See which parts of a beehiiv newsletter move to Claritia, what to download first, how to import readers safely, and when it's better to stay on beehiiv.
category: Email
kind: switch
logos: /assets/logos/beehiiv.png
date: 2027-01-06
---

Moving a newsletter from beehiiv to Claritia means importing your readers and then rebuilding the welcome email and the sign-up form around them. Tags, custom fields, sign-up dates and unsubscribes can all come along. Paid subscriptions, the referral program, ad deals and the public archive can't, because Claritia has no equivalent for them.

For this reason, the first question is whether you should move at all. beehiiv is built for people whose newsletter is the business, and it helps them earn money from their readers. Claritia is built for businesses that use a newsletter to bring in customers. If you're in the second group, most of what matters to you will transfer. If you're in the first, you would lose the features that pay you.

This guide helps you decide, and then takes you through the move in order: what to download first, what to do about paying readers, how to run the import, what each tool costs at 10,000 readers, how to send your first issues, and when it's safe to close the old account.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to upload a few readers and draft your next issue before you change anything in beehiiv.

## Key takeaways

- Download two files from beehiiv before you change anything: all your posts, and the full subscriber export. Each download link works for 24 hours.
- You can import with an API key on Growth and up, or with a CSV file on any plan, including the trial. Only a workspace owner can start a move with the API key.
- The API import keeps unsubscribed readers unsubscribed. If you use a CSV file, you add those addresses to **Blocked addresses** yourself.
- If any readers pay you through beehiiv, decide what happens to them before you downgrade or close anything.
- The price depends on how often you send. At 10,000 readers, a weekly letter costs less in Claritia, as long as you stay within 40,000 emails a month. Two or more letters a week cost less in beehiiv.

## Should you move from beehiiv to Claritia?

Move if your newsletter exists to sell something else, such as software, a service or a course. Stay if the newsletter itself earns the money. beehiiv was made for publishers, and paid subscriptions, ads and recommendations between newsletters are the parts it does best. They're also the parts that Claritia doesn't have.

[![beehiiv's home page](/assets/blog/tools/beehiiv.webp)](https://www.beehiiv.com/)

Most newsletters fit one of these descriptions. Find the row that sounds like yours:

| Your newsletter | Our advice |
|---|---|
| Readers pay you to receive it | Stay. beehiiv takes 0% of paid subscriptions, and Claritia doesn't offer them |
| Sponsors or beehiiv's ads pay for it | Stay. Claritia has no ad network |
| New readers mostly come from recommendations and referrals | Stay, or expect slower growth while you replace that source |
| It's a hobby with fewer than 2,500 readers | Stay. beehiiv's free plan has unlimited sends |
| It wins trials, demos or customers for a company | Consider moving |
| It's one part of your marketing, next to social posts and forms | Strong fit for a move |

Some newsletters fit two rows. A consultant might have a few sponsors and also win clients through the letter. In that case, look at where your last ten customers or sponsors came from. If most of the money came from clients, the newsletter supports a business, and the sponsors are a small extra you could give up. If most of it came from sponsors, giving them up would cost you more than a new tool could return.

To show how the move works in practice, the rest of this guide follows one example, with illustrative details. A company that makes a database editor has 10,000 readers and sends them a letter every Tuesday. Each issue has a query, a short lesson and the date of the next live webinar:

:::email
from: Your database editor
subject: How to find duplicate rows in MySQL
Hi Greta, this week's query groups your table by email and shows every address that appears more than once. You can paste it in and change the names.
Our beginner webinar is on Tuesday, and a few places are still open.
button: Save my place
pop: cal | The letter fills the webinar | Readers pay nothing for it
:::

Readers get the letter for free, and the company earns its income when some of them come to a webinar, start a trial and buy the editor. It has never used beehiiv's ad tools or charged for an issue, so it has nothing to lose there. It does have a different problem. The letter is in one tool, the registration form for each webinar is in another, and the LinkedIn posts that announce a new webinar series are in a third. When a webinar date changes, someone has to correct it in three places. Having all three together is what the company would gain, so it belongs in the last two rows of the table, and moving makes sense.

## What you can move from beehiiv to Claritia

Your readers transfer, along with what you know about them. Most of what you built around them, such as automations and designs, has to be rebuilt or stays behind. It helps to see the full list before you start, because the import runs by itself, and the rebuilding is the part that needs your time.

This is what happens to each part when you connect beehiiv with an API key:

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

The first four rows are the most important ones. Each reader arrives with the same permission they had before: people who want your letter keep getting it, and people who left don't start hearing from you again. The import doesn't trigger a welcome email either, so someone who has read your letter for three years won't be greeted as a new subscriber.

The rows about automations, design and old issues are your to-do list. To find out how long that list is, write down three things while you still have beehiiv open in front of you:

- Each automation you run, with its emails and the waiting time between them.
- The tags you use to choose who receives what.
- The issues that people still find and read.

The software company's list is short. It has one automation, a welcome email with two follow-ups, and six tags. When the marketer looks at those tags, though, three of them turn out to mean the same thing.

### Tidy your tags before you move them

Tags arrive in Claritia exactly as they are in beehiiv, including the mistakes. This matters because you use tags to choose who gets an email. If Postgres users are spread over three tags and you send a webinar invitation to one of them, the others never hear about the webinar, and nothing tells you that they were left out.

It's easier to fix this before the move, while you're still in the tool you know. Here is what the company decides about its six tags:

:::board
title: Tags to tidy before the move
columns: Tag in beehiiv | Readers | Keep as
Postgres | 4,100 readers | #Postgres
postgres | 620 readers | #Postgres
PG-2024 | 380 readers | #Postgres
MySQL | 3,300 readers | #MySQL
beginner | 2,450 readers | #Beginner
old form test | 12 readers | -Delete
pop: users | Three spellings, one group | 5,100 Postgres users in one tag
:::

After the cleanup, one tag covers all 5,100 Postgres users, and the next webinar invitation will reach every one of them.

While you're working on tags, add two new ones. Tag the readers who opened or clicked in the last two months as "Active", and those who last did so within six months as "Occasional". You need them because opens and clicks stay behind in beehiiv. After the move, Claritia won't know which readers were interested and which ones stopped reading a year ago. The tags carry that information across, and you'll use them when you send your first issues.

### The order of the move

With the list tidy, the rest of the move has seven steps:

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

The order matters. The files come first because they're your backup if anything goes wrong later. The import comes before the forms, because a new form isn't useful until the list behind it is in place. And beehiiv stays open until the end, so that readers who sign up through an old form aren't lost. The following sections take the steps one at a time.

## How to export your posts and subscribers from beehiiv

Download your posts and your subscribers before you do anything else. Everything you do later changes something, either in beehiiv or in Claritia, and these two files let you go back and check how things were. beehiiv lets any admin export them on every plan, including the free one.

Open **Settings** in the left panel, check that you're in the right publication, and choose **Export Data**. Then:

1. Under posts, pick **Export All Posts**. You get a CSV, which is a file any spreadsheet can open. It includes your published, archived and draft issues.
2. Under subscribers, pick **Export All Subscribers**, and choose the full version. The quick version leaves out custom fields and statistics, which are the details you'd miss later.
3. Wait for the email from beehiiv and download each file the same day. The [links stop working after 24 hours](https://www.beehiiv.com/support/article/12258595483543-exporting-post-content-or-subscriber-data-from-beehiiv).
4. Open both files, and store a copy somewhere other than your laptop.

The fourth step is easy to skip, because a downloaded file feels like a finished job. But you won't need this backup until after the account is closed, and if the file turns out to be incomplete at that point, you can't export it again. You don't have to read every row. In the subscriber file, check three things:

- The number of rows is close to your number of readers.
- Each custom field you collect has its own column.
- People who have unsubscribed are clearly marked.

If a link expires while your account is still open, you haven't lost anything. Look under the historical exports on the same page, or request a new file.

## Moving paid subscribers from beehiiv

If all your readers get the letter for free, as they do in our example, you can skip to the import. If some of them pay you, settle this part first, because it's the part of the move that can cost you money.

A paid reader is really two things: an email address, and a payment that beehiiv collects for you. The import moves the address. It can't move the payment, because Claritia doesn't offer paid subscriptions and can't take over charging anyone. If you imported these readers and then closed beehiiv, you would still be able to email them, but you'd have no way to keep charging them, and some of them would have paid for issues they hadn't received yet.

Before you downgrade or close a publication with paying readers, ask beehiiv's support two questions in writing:

- What happens to active paid subscriptions?
- How do refunds work for people who paid for a year?

Then tell those readers what will change, and when. They trusted you with a card number, so they should hear it from you before they notice it on a statement.

Many newsletters don't have to choose between the two tools, because they send two kinds of email. The paid letter can stay on beehiiv while the business emails, such as webinar invitations and product news, move to Claritia. The cost is that you pay for both. You need to keep a paid beehiiv plan, because paid subscriptions start on Lite, so check that the income from the paid letter covers it.

If you split the two, readers will want to know which part affects them. A reader on a yearly subscription might ask about it like this:

:::chat
Tomas: I paid for a full year in May. Do I lose the rest of it?
You: No. Your paid letter and your subscription stay exactly where they are.
Tomas: And the emails about webinars?
You: Those move to our new system this month. You'll keep getting both.
:::

Tomas has one worry, which is the money he has already paid, and the first reply answers it. The rest is detail. Once your paying readers know where they stand, you can move everyone else.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and test it with a handful of readers while your letter stays where it is.

## How to import beehiiv subscribers into Claritia

The import has two parts: you connect the web address you send from, and then you bring the readers over.

Start with the address, which is called your sending domain. Claritia gives you a few short records to add wherever you manage your web address. They work like a signature. Inboxes read them to confirm that a message with your name on it really comes from you, and without them your letter is more likely to be treated as suspicious.

The records can take up to a day to update. You can import readers while you wait, but don't send an issue until the domain is confirmed. Leave beehiiv's own records in place as well. beehiiv is still sending your letter for now, and it needs them for the same reason.

There are two ways to bring the readers over, and your plans decide which one you can use:

| | With an API key | With a CSV file |
|---|---|---|
| Claritia plan | Growth and up | Any plan, including the trial |
| beehiiv plan | A paid plan | Any plan |
| Unsubscribed readers | Stay unsubscribed | You add them to **Blocked addresses** |
| Late sign-ups | Press **Move again** | Export and upload again |

An API key is a long password that lets one tool read another. With a key, Claritia reads your list from beehiiv directly, including who has unsubscribed, so there is less for you to do by hand and less to get wrong. Use this way if you can. beehiiv includes API access on every plan but only allows exports through it on paid plans, so if you're on the free one, you'll need the CSV file.

### Import with an API key

Create the key in beehiiv first. Menu names change, so check [beehiiv's help center](https://www.beehiiv.com/support) for the current way to do it. Treat the key like any other password, and paste it only into the tool you're connecting. Then, in Claritia:

1. Open **Apps** and scroll to **Move from another tool**.
2. Choose beehiiv and paste the key.
3. Review your publications. Claritia lists each one with its number of active readers. Untick any you don't want.
4. Start the move. It runs in the background, so you can close the tab.

If something interrupts the import, press **Try again** and it carries on from the same place. There is a second button, **Move again**, for later. It picks up anyone who joined beehiiv after your first import, without creating doubles. You'll need it, because people will keep signing up through your old forms until you've replaced them all.

### Import with a CSV file

With a file, you do the sorting that the API would have done for you. The full export contains everyone who was ever on your list, including people who asked to leave. If you upload it as it is, those people become subscribers again.

Claritia asks you to confirm that every person in an upload agreed to hear from you, so split the file into two lists first:

- **Active, confirmed readers.** Upload these under **Audiences** and match each column to the right field.
- **Unsubscribed and invalid addresses.** Paste these into **Blocked addresses**. You could simply delete them, but then nothing would stop a colleague from adding one of them back by accident next year. A blocked address stays protected even if someone adds it to a list again.

Leave out anyone who never confirmed their address. They didn't finish signing up, so you don't have their permission.

### Check a few readers before you send anything

Whichever way you imported, look up one reader of each type before you go on. It takes four searches, and it shows you whether permissions came across correctly while a mistake is still easy to fix.

This is what the company should see after an API import:

:::board
title: The same four readers, before and after
columns: Reader | In beehiiv | In Claritia
Greta Lind | Active, tagged MySQL | +Subscribed
Paolo Neri | Active, tagged Postgres | +Subscribed
Noor Aziz | Unsubscribed in June | -Unsubscribed
Ida Holm | Never confirmed | -No permission
pop: shield | Noor stays unsubscribed | Her choice moved with her
:::

Noor is the one to check most carefully. If Greta's tag were missing, the company could add it later and nobody would be harmed. If Noor were marked as subscribed, she would get an email she had asked not to receive, which damages trust and can break the law.

If all four look right, compare the size of the new list with the number of active readers in beehiiv. The two should be close. A large difference means that a group was left out or a file was only partly uploaded.

### Rebuild your welcome email and replace the old form

Your readers are now in Claritia, but new ones are still joining through beehiiv. Two things have to change before that stops: the email that new readers receive, and the form they fill in.

Start with the email, so that it's ready before anyone needs it. Describe the welcome series to Claritia in one sentence, such as "welcome new readers, then send two follow-ups a week apart." It drafts the workflow and the emails. Read them, edit what doesn't sound like you, and switch the workflow on.

Next, replace the beehiiv sign-up form with a [Claritia form](/platform/forms). This is a good moment to think about what you ask. The company adds one question to its new form:

:::form
title: One query a week, in your inbox
text: It comes on Tuesdays and takes two minutes to read.
First name | Greta
Email | greta@example.com
Which database do you use? | Postgres / *MySQL* / Not sure yet
button: Send me the first one
:::

On the old form, the company only learned a name and an address, and every new reader got the same letter. With the answer to the third question, it knows which webinar to invite Greta to. It's one extra tap for her, and she's more likely to get emails she can use.

The form itself is quick to replace. Finding all the copies of the old one takes longer, because they collect in places you no longer think about. Check each of these:

- Your website, including the footer and any popups
- Your social profiles
- Your email signature
- Old posts and partner sites that link to your beehiiv page

Turn off the automation in beehiiv only when the new workflow is live and all your forms point to Claritia. If you switch it off sooner, people who join through an old form get no welcome at all. If you leave it on for good, some readers may get two.

## Where to move your beehiiv newsletter archive

Move your best old issues to your own website. On beehiiv, each issue is also a web page, and people can find it long after you sent it. Claritia sends email and doesn't host an archive of past newsletters, so those pages disappear when you close your beehiiv publication.

That can be a real loss. People find old issues through Google, and other sites link to them, so an issue from two years ago may still bring you new readers every week. When the page is gone, so are those visitors.

You don't have to move everything, however. Most issues were about something that has passed, and nobody is looking for them now. Your posts export already contains the text, so the work is mostly choosing:

1. Pick your ten or twenty most-read issues.
2. Republish them as articles on your own site.
3. If your publication uses a web address you own, check whether you can point the old links at the new pages.

The company sorts its issues by asking whether each one would still help a reader next year:

:::board
title: Which old issues get a new page
columns: Issue | Visits last month | Decision
How to find duplicate rows in MySQL | 410 visits | +Republish
Ten Postgres shortcuts worth learning | 365 visits | +Republish
What to check when a query is slow | 190 visits | +Republish
Spring webinar dates | 6 visits | -Leave behind
Support hours on Monday | 2 visits | -Leave behind
pop: search | Query guides bring the visits | Useful in any year
:::

The visits agree with the question. The three query guides are useful in any year, and people are still reading them. The webinar dates and the support hours were only useful in the week they went out. In future, those three guides will bring visitors to the company's own website, where they can also try the editor.

If your archive brings in a steady stream of readers and moving it is too much work, you can also keep a small beehiiv publication open for it.

## beehiiv vs Claritia pricing for 10,000 subscribers

The two tools count different things, so neither is cheaper for everyone:

- **beehiiv** charges by the number of subscribers, and you can send as often as you like.
- **Claritia** charges by the number of emails you send, and you can have as many contacts as you like.

This means that your sending schedule decides the answer. In beehiiv, a second issue in the same week costs nothing extra. In Claritia, it doubles the number of emails, and the price goes up.

The chart shows both at 10,000 readers, for four schedules. The prices are for monthly billing. Claritia's figures are the cheapest plan that fits each schedule, plus the extra email packs it needs. That's Growth, at $59 with 10,000 emails, for the first row, Pro for the second and Scale for the last two. beehiiv's price was read on December 22, 2026, and Claritia's on December 29.

:::chart
title: Monthly cost for 10,000 readers, by how often you send
unit: $
series: beehiiv Lite | Claritia
4 issues a month: 139 | 104
8 issues a month: 139 | 229
12 issues a month: 139 | 499
22 issues a month: 139 | 513
:::

Four issues a month is the schedule in our example, at one letter a week. The company would pay $104 in Claritia and $139 for beehiiv Lite. That's the only schedule here where Claritia costs less. At 8 issues a month, which is about two a week, it costs $90 more than beehiiv. At 12 it costs $360 more, and at 22, which is every weekday, $374 more. If it ever started a second weekly letter, beehiiv would be the cheaper choice.

A newsletter is rarely all you send, though. In beehiiv, a reminder about a webinar is free, so you may not have been counting them. In Claritia, every reminder adds to the total, so count them before you compare. This is the company's month when a new webinar series opens:

:::board
title: Emails in a month with a new webinar series
columns: Send | Readers | Emails
Weekly letter, 4 issues | 10,000 readers | 40,000 emails
Last places on the webinar | 600 who clicked | 600 emails
Total | 5 sends | 40,600 emails
pop: mail | 600 over the 40,000 mark | Too many for Growth, so Pro that month
:::

The four letters fit Growth and its three extra packs exactly. The reminder is small, because it only goes to the 600 people who clicked on the webinar, but it takes the company over the 40,000 mark. Growth can't add a fourth pack, so that month needs Pro, at $199, which is $60 more than beehiiv Lite. A month with five Tuesdays and no reminder costs the same. To stay on Growth in a four-letter month, the company could leave out 150 readers who never open, which saves the 600 emails.

To compare the two for your own list, use [beehiiv's calculator](https://www.beehiiv.com/pricing) and Claritia's [pricing page](/pricing), which lists the plans and the extra email packs. Multiply your readers by the issues you send in a month, and add your reminders.

## How to tell subscribers you are moving from beehiiv

Tell your readers a few days ahead, in one short email sent from beehiiv. They don't care which tool you use, and the email shouldn't dwell on it. It has two practical purposes. It asks them to look in their spam folder if the letter goes missing, and it gives anyone who has lost interest an easy way to leave.

Here is one you can adapt:

> **Subject:** Our letter is moving to a new system
>
> Hello,
>
> Over the next two weeks, this letter will start to come from a new system. The sender name stays the same.
>
> If you haven't heard from us two weeks from now, please check your spam or promotions folder and move us back to your inbox.
>
> You don't have to sign up again. If you'd rather stop here, the unsubscribe link below still works.

Some readers will use that link. They unsubscribe in beehiiv, however, and by then they may already have been imported into Claritia as active. So check beehiiv again on the morning of your first Claritia issue, and block anyone who has left since the import.

### Send your first issues in groups

When you're ready to send, don't write to everyone at once. Send to small groups first and reach the full list over about two weeks. To an inbox provider, a sender it has never seen that suddenly mails 10,000 people can look the same as a spammer. If it sees a smaller number of messages first, and people open them, it has a reason to trust the larger sends that follow.

This is also why you begin with the readers most likely to open, and it's what the two tags from earlier are for:

:::week
title: The first two weeks in Claritia
Day 1 | mail | First issue, to "Active" | Tuesday
Day 4 | mail | First issue, to "Occasional" | Friday
Day 8 | mail | Second issue, to both groups | Tuesday
Day 11 | mail | Second issue, to everyone else | Friday
:::

The "Active" readers get the first issue on Tuesday, and the "Occasional" ones get it on Friday. The next Tuesday, both groups get the second issue together. Everyone else joins on the Friday after that, and from day 15 the whole list gets the letter on Tuesday, as before.

The last group misses one issue along the way, so leave urgent news out of the first one. If you have fewer than about 2,000 readers, two groups are enough.

Opens can dip during these two weeks, and they usually recover. Bounces and spam complaints are more serious. If either one rises, pause and check your domain records before you send again, because sending more mail while inboxes distrust you makes the problem worse.

***Pro tip:** Don't send the same issue from both tools. Once a group starts getting the letter from Claritia, a second copy from beehiiv looks like a mistake and invites complaints.*

## When to close your beehiiv account

Keep beehiiv open for one full month after the import. By the end of that month, the whole list should be reading the letter from Claritia, every form should be replaced, and problems that take a while to show up have had time to appear.

There's no benefit in being early. Closing a publication may be impossible to undo, so a detail you forgot could be gone for good. Work through a list instead, and wait until every item is done. Here is where the company stands after three weeks:

:::board
title: Ready to close beehiiv?
columns: Check | Status
Both export files saved, opened and backed up | +Done
Paying readers told and payments settled | +None to settle
Query guides live on the company's website | +Done
No new sign-ups in beehiiv for two weeks | -One on Friday
A full month since the import | ~One week to go
pop: flag | One form still points to beehiiv | It was on a partner's website
:::

The interesting line is the fourth one. The company had replaced every form on its own website, and it would have said that this job was finished. Then one person signed up in beehiiv on Friday, through a form on a partner's site that nobody had remembered. If the account had already been closed, that reader would have been lost, and so would everyone after them.

The company asks the partner to swap the link, runs **Move again** to bring over the late sign-up, and starts the two-week count again. If you imported by CSV, export the new sign-ups and upload them instead.

When everything on the list is done, check your billing date, and then downgrade or close the account. If the date falls before you're ready, pay for one more month. That costs far less than a lost archive. If you have a second list in Mailchimp, our [guide to leaving Mailchimp](/blog/move-from-mailchimp-to-claritia) follows the same order.

## FAQs about moving from beehiiv to Claritia

### Can I move my beehiiv subscribers without asking them to sign up again?

Yes, for active readers who agreed to your emails. With the API import, their permission and sign-up date move with them. People who never confirmed their address can't be emailed until they sign up properly.

### Do beehiiv automations transfer to Claritia?

No, you rebuild them. Describe each one in a sentence, such as "welcome new readers, then send our three best issues a week apart," and edit the draft that Claritia makes.

### Will my beehiiv referral program work in Claritia?

No, Claritia has no referral program. If readers have earned rewards they haven't received, send those before you close the publication.

### Can I keep the free beehiiv plan as an archive?

Often, yes. The free plan covers up to 2,500 subscribers, so it can suit a small publication that you keep for its web pages. If your account is above that number, check with beehiiv first.

### Which has a better free plan, beehiiv or Claritia?

beehiiv does. It's free up to 2,500 readers with unlimited sends. Claritia's Free plan stops at 500 emails a month. Paid plans start at $59 a month, or $47 a month billed yearly, and there's a 14-day trial with 1,000 emails.

## Get started with Claritia

A newsletter that supports a business is straightforward to move if you work in order. Save the files, connect the domain, import the readers and check the unsubscribes. Then replace the forms, send in groups, and keep the old account until nobody signs up there anymore.

Your first step is the export: the posts file and the full subscriber file. It takes about five minutes and changes nothing in your account. Even if you decide to stay on beehiiv, you'll have a backup of everything you've written.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, with no card, and upload a small group of active readers to test it.

When you're ready to plan the next few issues, our [guide to email for small businesses](/blog/email-marketing-for-small-business) covers what to send first.
