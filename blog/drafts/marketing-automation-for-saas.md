---
title: Marketing Automation for SaaS: Workflows, Setup and Tools (2027)
description: Set up marketing automation for SaaS: what your app has to report, a 14-day trial workflow with every check, a test plan, and four tools with prices.
category: Workflows
kind: workflow
date: 2027-01-18
---

Karl paid for your app on the second day of his trial. He tried it, he liked it, he got his card out.

On day eleven he got an email from you: "Your trial is ending soon! Here are our plans."

So now Karl is writing to support to ask whether his payment went through. The same email went to Ines, who gave up on her first evening and hasn't been back. She's being asked for money for something she never got to work.

Nearly every trial starts out this way, with a list of emails and a day next to each one. It's quick to set up, and it treats everybody who signed up on a Tuesday as the same person. The fix is to let the emails look at what each person has done before they go out. This guide shows you how to do that for one trial, from the signals your app sends to the afternoon you spend testing it.

To set up marketing automation for SaaS, have your app tell your email tool about a handful of things: a trial started, the person finished setup, the person paid. Then build one trial workflow of about six emails, and put a check in front of each one so it only goes to people it fits. Stop the whole thing the moment someone pays.

- Start with the trial. Emails for paying customers can come later.
- Expect an hour or two of a developer's time, and then none.
- Test it with four pretend people before a real one goes through.

## Your Email Tool Can't See Your App

This is the part that surprises people. You bought a tool that promises to send the right email at the right time, you connected your list, and it knows an address, a first name and the day they joined. Whether Ines ever finished setup is written down in your app's database, and that's where it stays until your app passes it on.

It does that by sending little messages, which developers call events. "ines@example.com started a trial." "karl@example.com paid."

We'll use one made-up app from here on. It's for software teams that get more feature requests than they can count. It puts the requests on a public board, customers vote on them, and a trial lasts 14 days. The first thing a new customer does is build that board by adding requests to it. After that they can share it and collect votes.

Here's everything its trial emails need to know:

| What happened | What it's for |
|---|---|
| A trial started, and when it ends | Sets off the welcome email |
| Someone joined by invitation | Keeps the sales emails away from staff, and shows a colleague is on board |
| The board is ready (five requests added) | Tells you who's stuck |
| The first real vote came in | Tells you who's getting something out of it |
| They paid | Stops the trial emails |
| They closed the account | Stops everything except receipts |

Only the first two send anything by themselves. The rest are facts that sit there until the workflow needs to look something up. Those are the ones teams forget to ask for, because nothing breaks without them. The emails still go out on time. Everybody just gets the same ones.

You may be tempted to track every click while you have a developer's attention. Don't. Each signal is something that can quietly stop working when a button moves. If you wouldn't send a different email because of it, leave it out.

:::copy Message to your developer
Hi [name],

I'm setting up our trial emails, and I need the app to tell our email tool when a few things happen. Each time, please send the person's email address, what happened and when.

1. A trial started. Include the date it ends.
2. Someone was invited and joined. Include whose account it is.
3. They finished setup. For us that's [five requests added].
4. They did the main thing for the first time: [a vote from a customer, not a demo one].
5. They paid.
6. They closed the account.

Which of these do we already record somewhere?

Two things that would help: send "trial started" only after the email address is saved, and only once, even if the connection drops and the app tries again.

Thanks,
[your name]
:::

Those last two lines come from things that go wrong in real life. When people sign up through Google, the address can be saved a moment after the account, and then the message arrives with nobody to write to. And apps like to try again when a connection drops, so your tool hears about one trial twice and says welcome twice.

## Find the Step That Matters

Number 3 on that list is the important one. It's the point where your app starts being useful to somebody, and people in software call it activation. For the feedback app, it's the board. Before the requests are in, you're looking at an empty screen. Afterward you're looking at what your own customers have asked for.

You probably have a guess about yours. Check it, it only takes an hour. Open the accounts of your last 20 paying customers and write down what each had done by the end of their second day. Then do the same for 20 people who left.

| By the end of day two | Of 20 who paid | Of 20 who left |
|---|---|---|
| Confirmed their email | 20 | 18 |
| Added five requests | 17 | 4 |
| Invited a colleague | 8 | 2 |

If you'd only looked at the first column, you'd have picked "confirmed their email." All 20 did it! But so did nearly everyone who left. The board is where the two groups split.

Twenty people isn't many, so treat the answer as a good guess and look again in six months. And make sure it's something a person can finish in one sitting. If the step needs a data export from their old supplier, your first email will be asking for something they can't do yet.

## Build the Trial Workflow

Now the emails. In the old version you had a list of days. In this one there's a question next to nearly every day, and sometimes the answer is to send nothing.

| When | The question | If yes | If no |
|---|---|---|---|
| Right away | None | Welcome, with one job: add your first five requests | |
| 24 hours later | Is the board ready? | Nothing | An offer to build it for them |
| Day 4 | Have they had a vote? | How to share the board in your app and by email | "What got in the way?" |
| Day 8 | Has a colleague joined? | Nothing | Why the support team will want a login |
| Day 11 | None | Price, plan and what happens on day 14 | |
| Day 15 | None | "What was missing?" | |

And in front of every single one after the welcome: have they paid? If so, stop.

The welcome only asks for one thing. It's hard to hold back here, because you've built eight good features and you'd like to mention them. But somebody who adds five requests will find the other seven. Somebody who gets a tour of eight things has to work out for themselves which one comes first.

The "nothing" boxes matter too. A person whose board is finished and who then gets an email about how to make a board learns that your emails aren't really about them. You need them to open the one on day 11.

### The email for people who are stuck

Ines looks after the product at a small invoicing company. She had 40 requests to add and closed the tab about a third of the way through. A reminder to finish won't help her much. She knows it isn't finished. It's 40 requests, it's dull work, and a customer was waiting for an answer.

So offer to do the dull part.

:::copy Setup help, after 24 hours
**Subject:** Send me your list and I'll set up your board

Hi Ines,

Adding the requests is the slowest bit of getting started, so I'm happy to do it for you.

There's probably a spreadsheet or a long document with all of them in it. Attach it and reply to this email. A photo of sticky notes is fine too. I'll put your requests in and write back when the board's ready.

[Your name]
:::

Yes, that costs you half an hour each time someone says yes. When you're small, it's worth it. You see with your own eyes where new people get stuck, and anybody who bothers to dig out that file for you wants the product to work.

What would the dull part be in your app? Connecting a bank account, perhaps, or inviting the whole team, or typing in the price list. That's your day-one email.

### The email that asks

If there's still no vote on day 4, the board wasn't the whole story, and you can't tell from the data what the rest of it is. So ask, and keep it short enough to answer from a phone.

:::copy Check-in, day 4
**Subject:** No votes yet?

Hi Ines,

I noticed nobody has voted on your board yet. Was it a busy week, or did something get in the way?

One line is plenty. I read these myself.

[Your name]
:::

She might write back that her support lead keeps every request in his own spreadsheet and won't open another tool. You'd never have guessed that. From the outside she looked like someone who'd lost interest, and what she needs is a file he can export each morning.

### Why these days?

On the first evening people still have the app open, so leave them alone. A day later, anyone who hasn't finished has stopped. By day 4 they've had a chance to try it on a working day.

Day 11 is for the company card. The person who likes your app often isn't the person who can pay for it, and three days is about enough to ask the boss, get a yes and find the card. Send the price on day 14 and you'll lose people who wanted to stay.

If your trial is seven days, try hour 3, day 2, day 5 and day 8. If it's 30, keep the first two emails where they are and spread out the others. People get stuck in the first week however long you give them.

## Decide When It Stops

A workflow keeps going until something tells it not to. These four things should:

- **They paid.** Check before every email. The usual mistake is checking only before the last one, on the idea that nobody pays early. Karl paid early.
- **They replied.** If you're chatting with Ines about her support lead in the morning, she shouldn't get a robot in the afternoon. Not every tool notices replies, so find out if yours does. If it doesn't, somebody has to take her out by hand.
- **They unsubscribed.** They still get receipts and password resets, so send those separately.
- **They closed the account.** Asking somebody how their trial is going a week after they left is a bad look.

There's one more thing that can go wrong with time. If you give a customer an extra week, and the emails count 14 days from the signup, they'll keep saying "three days left." That's why the end date is in the message to your developer. When you extend a trial, change the date.

And colleagues need a rule of their own. Ines invites her support lead and four developers. If each new login counts as a new trial, five people who can't buy anything get your prices on day 11. Send the trial emails to whoever made the account, and give everyone they invite one short hello with no prices in it.

## Test It With Four Pretend People

You can't find the holes in a workflow by reading it. It always looks right. You have to be Karl for an afternoon.

Make four accounts with email addresses of your own, cut every wait down to a few minutes, and act out the parts. Whoever answers your support email is good at this, because they know what people really do.

| Who you are | What you do | What should arrive |
|---|---|---|
| The keen one | Finish the board, get a vote, invite somebody, pay before the price email | Welcome, then the sharing tips |
| The stuck one | Sign up, close the tab | All six |
| Karl | Pay straight away | The welcome and nothing else |
| The support lead | Join from an invitation | One short hello |

Write down the last column before you start. It's easy to spot an email that didn't come and surprisingly hard to spot one that shouldn't have.

If Karl gets the offer to build his board, you know what's missing: the payment check is only at the end. Better that you find it than he does.

Two small tips. Many inboxes ignore whatever comes after a plus sign, so you+karl@yourcompany.com and you+ines@yourcompany.com can both land in yours. And if you're importing old users, switch the workflow on *after* the import. Otherwise 2,000 people who've been with you for years get a cheerful welcome.

When it's live, look up the first 20 real people and check that what they got matches what they'd done. Then you can stop looking every morning. Run the four accounts again whenever you change the price, the trial length or the signup page.

## What to Add After the Trial

Once the trial works, there are three short ones worth having. They're easier, because they mostly start from a payment.

**A welcome for new customers.** Wait an hour, so it doesn't arrive on top of the receipt, and give them one thing that makes the app part of a normal week. For the feedback app it's a "Suggest a feature" link in the customer's own help menu. Once that's there, votes come in without anybody having to remember the board exists.

**A failed payment.** Usually it's an expired card and a customer who has no idea. So write as if that's what happened. "Your card has probably expired. Here's the link to update it, and nothing changes until next Friday." Send one that day, one on day three with what happens next, and one on day seven with the date the account will pause. Check for a payment before each.

**A goodbye.** Confirm the end date, explain how to take their data with them, and ask one question about why. Then leave them alone for a couple of months. A team that cancels in October may only be waiting for next year's budget.

## Which Tool Should You Use?

All four of these can run the trial above. What you need besides trial emails is what decides it. The prices are from December 22, 2026, and Claritia's is from December 29.

| Tool | Pick it if | Price a month |
|---|---|---|
| [Loops](https://loops.so/pricing) | You want product, marketing and receipt emails and nothing more | Free up to 1,000 contacts and 4,000 emails, then from $49 |
| [Customer.io](https://customer.io/pricing) | You also want push, texts or messages inside the app | Pay as you go. Their own example, with 50,000 emails, comes to $163 |
| [Userlist](https://userlist.com/pricing/) | You sell to companies with lots of users each | $149 for up to 10,000 users, as we read the page |
| [Claritia](/pricing) | The same people also launch features, post and make landing pages | Free for 500 emails, then $59 for 10,000, with no contact limit |

[Loops](https://loops.so/) is where most small software teams should look first, because it's made for exactly this. You can put a rule on a whole workflow, such as "still on trial," and it takes out anyone who stops matching, which saves you adding a payment check in front of every email.

[![The Loops homepage, an email tool made for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

[Customer.io](https://customer.io/) makes sense when an email is the wrong place for the message, because the person is on a phone or already in the app. You buy credits first, and sending pauses when they run out, so somebody has to keep an eye on the balance. [Userlist](https://userlist.com/) groups people by company, so you could ask whether *anyone* at Ines's company has had a vote. That's worth $149 if your customers are teams of ten. It's a lot if you have 50 accounts.

The emails themselves won't cost you much. Nobody in our workflow gets more than six, so 120 signups a month is 720 emails at the very most. A product update to 1,500 people twice a month is 3,000. When you compare prices, it's your update list you should be looking at.

## Set It Up in Claritia

In [Claritia](/solutions/saas), you write the workflow as a sentence or two, and it lays out the steps and drafts the emails. For the feedback app, the first part could be:

> When a trial starts, welcome them and ask them to add five requests. After a day, offer to build the board if it isn't ready. Stop when they pay.

The start can be an event your app sends through Claritia's API, which is on every plan. It can also come from Segment, from a filled-in form, from someone being added to a list, or from [Stripe](/integrations/stripe), which starts on the Growth plan. Nothing goes to a customer until an owner has read it and approved it.

Your developer can use the same API for receipts and sign-in codes, and there's a log of what happened to each one.

![A receipt designed in Claritia, the API call that sends it and a log of who opened it](/assets/blog/ui/ui-email-transactional.webp)

Build the "is the board ready?" step in the first week of your trial and test it, since everything else hangs on it. The failed-payment emails come ready to edit, three of them over a week. The Stripe connection only tells Claritia about new customers and payments that worked, though, so your app has to send the "payment failed" event itself. Put it on the list for your developer. And there are no messages inside your app. For those you'd need Customer.io or Userlist.

If trial emails are all you're after, Loops is free to begin with, and you'll be happy there. Claritia is a better fit when the person writing them is also the one announcing the new roadmap page on LinkedIn, sending it to customers and putting up a page for it. It drafts all of that from one request too, and our guide to [agentic marketing](/blog/agentic-marketing) shows how it goes.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe your trial in two sentences and see the emails drafted.

## Conclusion

Send the message to your developer today. It's the only part of this that depends on somebody else, and you may well hear that half of it is recorded already.

While you wait, open those 40 accounts and find your step. After that the emails almost write themselves, because you know who you're writing to: someone who's stuck on the board, someone who's doing fine, or Karl, who'd like to be left alone now.

If you've never sent email from your own domain before, sort that out first. Our [beginner's guide to email](/blog/email-marketing-for-small-business) covers it.

## FAQ

### What is marketing automation in SaaS?

It's software that sends messages based on what people do in your product. Signing up starts a series, finishing setup changes it, and paying ends it.

### Which SaaS workflow should you build first?

The trial, and you can begin with three emails: a welcome, an offer of help after 24 hours, and the price three days before the trial ends. Add the rest when you've watched some people go through it.

### Can you start without any events from your app?

Yes. Use the signup as the start and the payment as the stop, with timed emails in between. You won't know who's stuck, so offer your help to everyone on day two.

### Do you need a developer?

For an hour or two, usually. Somebody has to make the app send the events. After that, whoever writes the emails can change them alone.

### What should you measure?

Two things: how many signups reach your key step, and how many pay. If few reach it, work on the first two emails. If lots reach it and few pay, look at the price email, or the price.
