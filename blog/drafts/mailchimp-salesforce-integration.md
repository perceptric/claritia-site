---
title: Mailchimp Salesforce Integration: Setup, Limits and Options (2027)
description: How the Mailchimp Salesforce integration works in 2027. Learn which version you have, what syncs and when, the limits, the effect on your bill, and other routes.
category: Integrations
kind: integration
date: 2027-03-30
---

Many companies keep their leads and customers in Salesforce and send their newsletter from Mailchimp. Without a connection between the two, the marketing team has to export a list each time it sends an email, and the sales team can't see who opened it.

The Mailchimp Salesforce integration connects them. It's an app that you install in Salesforce. It can put your leads and contacts into a Mailchimp audience, which is Mailchimp's name for a list, and it can show opens and clicks beside each person in Salesforce.

There are two generations of this app, and guides often mix them up. If your company set it up before May 1, 2024, you're on the older app, which Mailchimp made. Newer setups use a separate app from a company called Beaufort 12. The settings, the setup steps and the people who can help you are different for each. This guide starts with how to tell which one you have. It then covers what syncs and when, what to decide before you connect, what it does to your Mailchimp bill, and which other tools can do the same job.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see the email side of a marketing tool that also keeps leads and contacts in step with Salesforce.

## Key takeaways

- New setups use the Salesforce Integration by Beaufort 12. Mailchimp also sends its users there for support.
- On the older app, audience changes reach Salesforce every hour, and opens and clicks arrive once a day, at midnight.
- The older app links one Salesforce account to one Mailchimp account.
- Mailchimp charges by stored contacts, so adding your whole CRM to it can multiply your bill.
- Claritia includes two-way Salesforce sync on its Scale plan, at $399 a month. That only makes sense for bigger lists or busier teams.

## Versions of the Mailchimp Salesforce integration

Find out which app you have before you change any setting, because instructions for one won't match the other. The date it was installed is the simplest test:

| | Older app | Newer app |
|---|---|---|
| Set up | Before May 1, 2024 | On or after May 1, 2024 |
| Made by | Mailchimp | Beaufort 12 |
| Can new customers install it? | No | Yes, from Mailchimp's integration page |
| Who helps you | Mailchimp support | Beaufort 12 |
| Public setup guide | [Mailchimp's help article](https://mailchimp.com/help/connect-mailchimp-for-salesforce/) | Beaufort 12's own help pages |

If nobody remembers the date, ask the person who manages Salesforce to look for a tab named **MC Setup**. That tab belongs to the older app.

We read Mailchimp's help article on December 22, 2026. It describes the older app in detail and only points toward the newer one, so the exact settings and times in this guide are for the older app. If you're setting up the integration for the first time, treat them as a list of questions. Check each answer with Beaufort 12, and ask what its app costs as well.

## Data that syncs between Mailchimp and Salesforce

The two tools don't mirror each other all the time. Each kind of information moves in its own direction and on its own schedule, and some of it only moves when you ask for it:

| What | Direction | How often, on the older app |
|---|---|---|
| New Mailchimp contacts and segments | Mailchimp to Salesforce | Every hour |
| Opens, clicks and sends | Mailchimp to Salesforce | Once a day, at midnight |
| Leads and contacts you choose | Salesforce to Mailchimp | When you run a query |
| New leads made from Mailchimp contacts | Mailchimp to Salesforce | Only if you switch it on |

The third row is the one that people misunderstand most easily. New leads in Salesforce don't appear in Mailchimp by themselves. Someone has to run a query, which is a search such as "all open leads in Texas", and the people it finds are then sent across.

The second row affects your sales team. Suppose a lead opens your newsletter at 9 in the morning and clicks "See pricing". The click is a sign that they're thinking about buying, but it stays in Mailchimp until midnight:

:::steps
title: How a click reaches the sales team on the older app
mail | A lead clicks "See pricing" | Tuesday, 9:00
chart | Mailchimp records the click | Tuesday, 9:00
cal | The daily update runs | At midnight
users | The sales rep sees it in Salesforce | Wednesday morning
:::

For a monthly newsletter, a day's delay doesn't matter. For someone who is ready to talk, it's slow. The way around this is to give that person something faster than a click to respond with, such as a form or a reply address in the email. A reply reaches a person right away.

There is also a gap in what you can see. The older app shows regular emails and RSS emails, which are the ones made automatically from a blog feed. Other kinds of Mailchimp sends may not appear in Salesforce at all. If your sales director expects to see every email a lead received, check this first.

## What to decide before you connect Mailchimp and Salesforce

Installing the app is the easy part. Undoing a bad sync is much harder, because by then the wrong records are already in both tools. The following five decisions prevent most of the trouble, and your Salesforce admin should be part of each one.

1. **Whose Mailchimp login will hold the connection?** The app works through one person's account, and that person needs Manager access or higher. If they leave the company, or their role is lowered, you have to disconnect and connect again. A shared admin login is safer than the account of whoever happens to be doing the setup.
2. **Should Mailchimp create leads?** With this setting on, everyone who joins your audience becomes a lead in Salesforce. That includes students and people who only entered a giveaway, and your sales team would have to sort through them. Most sales teams are happier with it off.
3. **Which audience should sync?** Each audience has its own fields and settings, so one main audience is much easier to look after than five.
4. **Which fields matter?** Name, company, lead status and owner are enough for most emails. Every extra field is another thing that can be wrong or out of date.
5. **Do you need opens and clicks in Salesforce?** They take up storage space there. If your sales team won't use them, you can sync subscribers only, or limit how long the activity is kept.

### How to map Mailchimp fields to Salesforce

The fourth decision needs a little more work. Mapping a field means telling the app that a field in one tool holds the same information as a field in the other. You also need to agree on what happens when the two disagree. If Salesforce says that someone works at one company and Mailchimp says another, one of them has to win.

Here is an example for a sample firm that rents out construction lifts. We'll use the same firm later to work out the cost.

| Salesforce field | Mailchimp field | Which one is right if they differ? |
|---|---|---|
| Email | Email address | Salesforce |
| First name, last name | First name, last name | Salesforce |
| Company | Company | Salesforce |
| Lead status | Stage | Salesforce, always |
| Equipment type | Interest | Mailchimp, from the sign-up form |
| Email opt-out | Unsubscribed | Whichever says "no" |

In most rows Salesforce wins, because the sales team talks to these people and updates their records. Equipment type is different. The person chose it themselves on the sign-up form, so Mailchimp has the better answer.

The last row is the one to be strict about. If someone has opted out in either tool, treat them as opted out in both. A person who unsubscribed and then gets another email has a good reason to complain, and it won't matter to them which system was wrong.

Copy the table, change it to match your own fields, and have both teams agree on it before anyone opens the settings.

## How to set up the Mailchimp Salesforce integration

The steps depend on which app you're using.

### If you're setting it up for the first time

You'll use the newer app. Open the Salesforce listing on Mailchimp's integrations page and follow the link to it. You'll need a Salesforce admin and your Mailchimp login. Follow Beaufort 12's own guide for the setup, because its buttons and settings may have different names from the ones in older articles, including this one.

### If you're reinstalling the older app

New customers can't install this version. If you already use it and need to install it again, Mailchimp support has to send you the link. The setup then has four stages:

1. **Install it for all users, in your live Salesforce account.** Many admins prefer to try new apps in a sandbox, which is a practice copy of the account. With this app, data doesn't sync properly in a sandbox, so a test there will look broken even if you've done everything right.
2. **Sign in to Mailchimp** from the MC Setup tab, and choose whether it may create leads.
3. **Match the fields** for each audience you use, following the table you agreed on. Save the other audiences without mapping them.
4. **Pick a sync setting** for each audience, then turn on data sync. With a large list, the first sync can take several hours.

Your edition of Salesforce matters too. The older app needs Enterprise, Unlimited, Performance, Developer, Force.com or Professional. On Professional, you have to ask Salesforce to turn on API access first, which is what lets another program read and change your records.

When the sync is running, give access to the people who will use it. A Mailchimp User can see the data in Salesforce. A Mailchimp Admin can also build the queries that send people to Mailchimp. Keep the second group small, because as the next section shows, a single query can change your bill.

## How the integration affects your Mailchimp bill

Salesforce and Mailchimp count people differently. Adding a lead to Salesforce doesn't change what you pay for Mailchimp, but sending that lead across does. Mailchimp charges for everyone stored in your audience, including [people who've unsubscribed](https://mailchimp.com/help/about-mailchimp-pricing-plans/) and people who never signed up for your emails.

This is the monthly price of Mailchimp's Standard plan at four sizes, before any sale. We read it on December 22, 2026:

:::chart
title: Mailchimp Standard each month as the contact count grows
unit: $
2,500 contacts: 60
5,000 contacts: 100
15,000 contacts: 230
40,000 contacts: 410
:::

The lift rental firm has 2,300 newsletter readers, so it pays $60. It also has 12,500 leads in Salesforce. If the marketing team sends all of them across, the audience grows to 14,800 contacts, and the bill goes [from $60 to $230 a month](https://mailchimp.com/pricing/marketing/). That's $2,040 more over a year. Many of those leads may never have agreed to a newsletter, so the firm would be paying for people it shouldn't be emailing.

A better plan is to send across only the people who gave permission and who fit a purpose. For the rental firm, that could be "open leads who asked for a quote this year". If the query finds 1,900 people, the audience grows to 4,200 contacts and the bill is $100. The firm pays $40 more than before, and every added person has a reason to hear from it.

Run the query in Salesforce first and look at how many people it finds. Add that number to your current Mailchimp contacts and check the price for the total. Mailchimp bases the bill on the highest count in the month, so removing people a few days later doesn't undo a query that was too broad.

## Why is Mailchimp not syncing with Salesforce?

When the sync looks broken, the cause is usually a setting or a permission. These are the common ones on the older app:

| What you see | Likely reason | What to try |
|---|---|---|
| Opens and clicks are missing | The audience is set to subscribers only, or it's still the same day | Change the sync setting, then wait for midnight |
| Everything stopped at once | The connected Mailchimp user left or lost Manager access | Disconnect, then connect with a lasting admin login |
| Hundreds of odd new leads | Lead creation is on | Turn it off before you clean up, or they'll keep coming |
| A colleague can't see Mailchimp data | They have no permission set | Ask the admin to add Mailchimp User |
| Nothing happens in your test account | You're in a sandbox | Test in the live account with a tiny audience |

Check the first two before you call anyone. Missing opens on the day of a send are normal, because the daily update hasn't run yet. And if everything stopped on the same day, ask whether someone left the company that week.

## Alternatives to the Mailchimp Salesforce integration

The integration isn't the only way to email the people in your CRM. There are three other routes, and the right one depends on how often you send and how much you want to happen by itself.

### Move a file by hand

You can export a list from Salesforce, import it to Mailchimp and write down the date. It's free, and for one email a month it's a perfectly good method. You also decide each time exactly who is added.

The weak point is opt-outs. When someone unsubscribes in Mailchimp, Salesforce doesn't know, so you have to carry that back yourself after each send. If you forget, the next export may include a person who asked you to stop.

### ActiveCampaign

ActiveCampaign is an email tool with much deeper automation than Mailchimp, so it suits teams that want long follow-up sequences for their leads. It lists a Salesforce connection on its [Enterprise plan](https://www.activecampaign.com/pricing), which costs $255 a month for 2,500 contacts or $375 for 5,000, both billed yearly. Our [ActiveCampaign and Mailchimp comparison](/blog/activecampaign-vs-mailchimp) covers the other differences.

### Claritia

Claritia is our own product, a marketing platform for email, social posts, forms and campaigns. [Two-way Salesforce sync](/integrations/salesforce) is part of its Scale plan, which costs $399 a month, or $319 if you pay yearly.

It deals with the two delays described above. Every five minutes, it picks up new and changed leads, contacts and accounts from Salesforce, so nobody has to run a query. Changes you make in Claritia go back to Salesforce, except for the owner and the lead status, which stay as Salesforce has them. Form answers and emails appear on the person's record as completed tasks, where the sales rep already looks.

![A contact shown in a CRM and in Claritia, with Salesforce listed as in sync both ways](/assets/blog/ui/ui-email-crm-sync.webp)

The price needs an honest comparison. Mailchimp Standard costs less than our Scale plan until you hold about 40,000 contacts, so the sync alone isn't a reason to move. Scale includes 200,000 emails a month, unlimited contacts and 50 social accounts. It suits a team that sends a lot and wants its campaigns, posts and forms in one place. If you only need a newsletter that is connected to your CRM, keep Mailchimp.

Smaller Claritia plans don't include the Salesforce sync, and neither does the free trial. [Book a demo](/#demo) if you want to see it running before you decide.

## FAQs about the Mailchimp Salesforce integration

### Is the Mailchimp Salesforce integration free?

Mailchimp's help article doesn't give a price for the newer app. Check Beaufort 12's page or its listing in Salesforce's app store before you plan around it, and add the cost of your Mailchimp plan.

### Does Mailchimp work with Salesforce Professional edition?

The older app does, once Salesforce turns on API access for your account. For the newer app, ask Beaufort 12.

### Can you connect two Mailchimp accounts to one Salesforce account?

You can't with the older app. It links to one Mailchimp account, though that account can have several audiences.

### Is the Mailchimp Salesforce sync two-way?

Partly. People can move in both directions, and email activity goes into Salesforce. The app is built to pass people to an email list and report back on them, so don't expect every field to match at every moment.

### Do Mailchimp unsubscribes sync to Salesforce?

Test this before your first send. Unsubscribe with your own address in Mailchimp, wait for a sync, and look at your record in Salesforce. Then do the same in the other direction.

### Is Salesforce's own email tool better than Mailchimp?

Salesforce sells its own marketing products, and a large team that already does most of its work in Salesforce should look at them. We couldn't read the prices for this guide, so ask its sales team for a full quote that includes setup.

## Get started with Claritia

Begin with two questions for your Salesforce admin: which app do we have, and whose Mailchimp login is it connected to? If the login belongs to someone who has left, or is about to, fix that before anything else. Then agree on the field map, and check the contact count of your first query against Mailchimp's prices.

If you find that you need the sync to run by itself in both directions, and you also manage forms and social posts, compare that setup with Claritia's Scale plan.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to try the emails, posts and forms, and ask us to show you the Salesforce side.

Our guide to [lead routing in Salesforce](/blog/salesforce-lead-routing) explains the next step, which is what should happen once a lead arrives.
