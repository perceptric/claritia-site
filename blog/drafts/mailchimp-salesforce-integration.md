---
title: Mailchimp Salesforce Integration: Setup, Limits and Options (2027)
description: Find out which Mailchimp app for Salesforce you have, set it up in the right order, and see what syncs, how late it arrives and what it adds to your bill.
category: Integrations
kind: integration
date: 2027-03-30
---

The instructions say to open the MC Setup tab. You look along the top of Salesforce. There's no MC Setup tab.

You haven't missed a step. There are two Mailchimp apps for Salesforce. They do about the same job, their names are easy to mix up, and most of the instructions you'll find online are for the old one, which new customers can't install anymore.

So we'll begin by working out which one is yours. After that, this guide goes through what travels between the two tools, what to agree on before you connect them, the setup itself, and what it does to your Mailchimp bill. Read that last part before anyone presses anything, because the bill can go up a lot.

To connect Mailchimp and Salesforce today, a Salesforce admin installs the app made by Beaufort 12, which you'll find through Mailchimp's integrations page. If your company connected the two before May 1, 2024, you already have Mailchimp's own older app. Either way, you sign in to Mailchimp, match the fields in both tools and choose what to sync.

- Salesforce leads don't flow into Mailchimp by themselves on the older app. Somebody has to send them.
- Opens and clicks reach Salesforce once a day, at midnight.
- Mailchimp charges for every contact it stores, so sending over your whole CRM can turn a $60 bill into a $230 one.

## Which Mailchimp App for Salesforce Do You Have?

Ask whoever looks after Salesforce when the connection was set up. If nobody remembers, look for that MC Setup tab. If it's there, you have the old one.

| | Older app | Newer app |
|---|---|---|
| Set up | Before May 1, 2024 | On or after May 1, 2024 |
| Made by | Mailchimp | A company called Beaufort 12 |
| Can you install it today? | Only to reinstall it, with a link from Mailchimp support | Yes, from Mailchimp's integrations page |
| Who helps when it breaks | Mailchimp support | Beaufort 12 |
| Where the instructions are | [Mailchimp's help article](https://mailchimp.com/help/connect-mailchimp-for-salesforce/) | Beaufort 12's own help pages |

We read Mailchimp's article on December 22, 2026. It describes the older app closely and mostly just points to the newer one. So when we give an exact time or button below, it's for the older app. If you're setting up the newer one, use the same points as questions for Beaufort 12, and ask what its app costs while you're at it, because Mailchimp's article doesn't say.

## What Goes Across, and When

"Synced" sounds like both tools always agree. They don't, quite. Each kind of information has its own direction and its own timetable:

| What | Which way | When (older app) |
|---|---|---|
| New Mailchimp contacts and segments | To Salesforce | Every hour |
| Sends, opens and clicks | To Salesforce | Once a day, at midnight |
| Leads and contacts from Salesforce | To Mailchimp | When somebody runs a query |
| New leads made from Mailchimp contacts | To Salesforce | Only if you switch it on |

Look at the third row. You add a lead to Salesforce on Monday, you send the newsletter on Thursday, and that lead doesn't get it. Nothing is broken. The lead was never sent over. Someone has to run a query, which is a search like "open leads in Texas", and the people it finds go to Mailchimp.

The second row is the one sales will ask about. Say you sell visitor sign-in software to companies with several offices. At nine on Tuesday morning, an office manager opens your email and clicks "See prices". It's the best sign you've had all week. Your rep finds out on Wednesday, because the click sits in Mailchimp until midnight.

For a monthly newsletter that's fine. For somebody who's ready to buy, it's a long time. The fix is to give eager people something quicker than a click: put "Just reply to this email and Marta will call you" under the prices. A reply lands in Marta's inbox straight away.

One more gap. The older app shows regular emails and RSS emails, the ones built from a blog feed. Other kinds of Mailchimp sends may not appear in Salesforce. If your sales director expects to see every email a lead ever got, find that out before you promise it.

## What to Agree on Before You Connect Them

Connecting takes an afternoon. Untangling 900 wrong records takes a lot longer, and you'll be doing it in two systems. So get marketing and your Salesforce admin in a room for half an hour and settle these.

**Whose Mailchimp login is it?** The connection runs through one person's account, and that person needs Manager access or higher. When they leave, or somebody lowers their role, the connection goes too, and you'll have to disconnect and start again. Use a shared admin login.

**Should Mailchimp make leads?** If you switch this on, everyone who joins your list becomes a lead in Salesforce. That includes the student writing an essay about office security and the 300 people who entered the giveaway. Most sales teams will want this off.

**Which audience?** An audience is Mailchimp's word for a list. Each one has its own fields and its own settings, so connecting five means doing the work five times. Start with your main one.

**Do you want opens and clicks in Salesforce at all?** They take up storage there. If your reps won't look at them, you can sync subscribers only, or keep the activity for a shorter time.

**When the two disagree, who's right?** Salesforce says she works at one company, Mailchimp says she works at another. Pick a winner for each field now. For the visitor sign-in company, it might look like this:

| Salesforce field | Mailchimp field | Who's right? |
|---|---|---|
| Email | Email address | Salesforce |
| First and last name | First and last name | Salesforce |
| Company | Company | Salesforce |
| Lead status | Stage | Salesforce |
| Product interest | Interest | Mailchimp, because they picked it on the sign-up form |
| Email opt-out | Unsubscribed | Whichever one says no |

Salesforce wins most rows, because that's where people talk to customers and fix their details. The last row has no exceptions. If someone said stop in either place, stop in both. They won't care which system hadn't heard.

And keep it to about this many fields. Each one you add is another thing that can be out of date.

## How to Set Up the Mailchimp Salesforce Integration

### If you're new to it

1. Get your Salesforce admin and your Mailchimp login ready.
2. Open the Salesforce listing on Mailchimp's integrations page and follow the link to the app.
3. Work through Beaufort 12's setup guide, with your field table next to you.
4. Send over a very small group first, and look at a few of those people in both tools.

We can't give you button names for this one, and we'd rather say so than guess. The app belongs to Beaufort 12, and its own guide will be right when an article isn't.

### If you're reinstalling the older app

You'll need a link from Mailchimp support. Also check your Salesforce edition. The app works with Enterprise, Unlimited, Performance, Developer, Force.com and Professional. If you're on Professional, ask Salesforce to turn on API access first.

1. **Install it for all users, in your live account.** Admins like to try things in a sandbox, a practice copy of Salesforce, and normally they're right. This app doesn't sync properly in one, so you'd be chasing a fault that isn't there.
2. **Open MC Setup and log in to Mailchimp.** This is also where you say whether it may create leads.
3. **Match the fields** for the audience you chose. Save the other audiences without matching anything.
4. **Pick a sync setting for each audience**, then turn on data sync. With a long list, the first one can take several hours, so start it before you go home.

Then give people access. A **Mailchimp User** can see the email data in Salesforce. A **Mailchimp Admin** can also run the queries that send people to Mailchimp. Keep the second group to one or two people. You'll see why in a moment.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see your next campaign drafted as emails, posts and a form. The Salesforce part is on the Scale plan, so it isn't in the trial.

## What It Does to Your Mailchimp Bill

A lead in Salesforce costs you nothing extra. The same lead in Mailchimp does, every month, whether you write to them or not. Mailchimp counts everyone stored in your audience, including [people who've unsubscribed](https://mailchimp.com/help/about-mailchimp-pricing-plans/) and people who never signed up for anything.

Let's do it for the visitor sign-in company. It has 2,300 newsletter readers in Mailchimp and 12,500 leads in Salesforce. These are [Mailchimp's Standard prices](https://mailchimp.com/pricing/marketing/), before any sale, read on December 22, 2026:

| What it sends over | Contacts in Mailchimp | Price a month |
|---|---|---|
| Nobody | 2,300 | $60 |
| Open leads who asked for a quote this year (1,900) | 4,200 | $100 |
| Every lead it has | 14,800 | $230 |

"Just sync everything" costs $170 a month more than today, or $2,040 a year. And a good part of those 12,500 people never agreed to a newsletter, so it would be paying to store people it shouldn't email.

The middle row is what we'd do. It costs $40 more, and every person in it has a reason to hear from you.

So before anyone runs a query, look at how many people it finds. Add that to the contacts you have, and check the price for the total. You can't take it back quietly afterwards, either. Mailchimp bills on the highest count in the month, so deleting 10,000 people on Friday doesn't undo Tuesday.

## Why Is Mailchimp Not Syncing With Salesforce?

Usually it's one of these. They're for the older app, though the second one can happen to any connection.

| What you see | What's probably going on | What to do |
|---|---|---|
| No opens or clicks | It's still the same day, or the audience is set to subscribers only | Wait until after midnight, then check the sync setting |
| Everything stopped at once | The Mailchimp user behind it left, or lost Manager access | Disconnect, and reconnect with a shared admin login |
| Hundreds of strange new leads | Lead creation is on | Turn it off first, then clean up |
| One colleague can't see anything | They haven't been given access | Ask the admin to make them a Mailchimp User |
| Nothing works in your sandbox | It isn't meant to | Test in the live account with a tiny audience |

If everything stopped on the same day, ask whether anybody left the company that week before you write to support.

One more test, before you trust it with real people. Unsubscribe your own address in Mailchimp, give it a day, and look yourself up in Salesforce. Then do it the other way round. If your "no" doesn't arrive on the other side, you need to know that before your next send.

## Do You Need the App at All?

**If you send once a month, a file is fine.** Export the people you want from Salesforce, import them to Mailchimp, done. It's free and you see exactly who's going in. You do have to carry the unsubscribes back to Salesforce yourself after each send, because Salesforce won't know about them. Put it in the calendar right after the send, or it won't happen.

**If you want longer follow-up for leads, look at ActiveCampaign.** It does a lot more automation than Mailchimp. It lists its Salesforce connection on the [Enterprise plan](https://www.activecampaign.com/pricing), which is $255 a month for 2,500 contacts and $375 for 5,000, billed yearly.

**If nobody has time to run queries, look at Claritia.** It's a marketing platform for email, social posts, forms and campaigns. [Salesforce sync](/integrations/salesforce) goes both ways. Every five minutes it picks up new and changed leads, contacts and accounts, so the lead you add on Monday is there for Thursday's email. Changes you make in Claritia go back, except the owner and the lead status, which stay as sales left them. Each form answer and email shows up on the person's record as a completed task.

It costs $499 a month, or $399 billed yearly, because the sync is only on the Scale plan. That's more than Mailchimp Standard until you have well over 50,000 contacts, so don't switch for the sync alone. It starts to make sense when you'd also use the 200,000 emails, the social accounts and the forms, and could cancel something else. If a newsletter is all you need, stay with Mailchimp. You can [see it in a demo](/#demo) first.

## Conclusion

Most of the trouble with this integration comes down to a login that belonged to someone who's gone, or a query that was too big. Both are easy to prevent if you think of them first.

Ask your admin two questions today: which app do we have, and whose Mailchimp login is it using? If the answer to the second one is "I think it was Greg's", start there.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, without a card, and ask us to show you the Salesforce side.

## FAQ

### Is the Mailchimp Salesforce integration free?

Mailchimp's help article doesn't give a price for the newer app, so check with Beaufort 12. You'll also pay for a Mailchimp plan, and that goes up with every contact you send over.

### Does Mailchimp work with Salesforce Professional?

The older app does, after Salesforce turns on API access for you. For the newer one, ask Beaufort 12 before you plan anything.

### Can I connect two Mailchimp accounts to one Salesforce account?

Not with the older app. It takes one Mailchimp account, though that account can have several audiences in it.

### Is the sync two-way?

Partly. People can go in both directions, and email activity goes to Salesforce. But leads only go to Mailchimp when somebody sends them, so don't expect the two to match all day long.

### Do unsubscribes go from Mailchimp to Salesforce?

Test it with your own address, in both directions, before you rely on it. It's two minutes of work and a day of waiting.

### Is Salesforce's own email tool better than Mailchimp?

If your marketing team already works in Salesforce all day, it's worth a look. We couldn't read its prices for this guide. Ask for a quote with the setup included.
