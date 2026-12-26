---
title: Mailchimp Salesforce Integration: Setup, Limits and Options (2027)
description: How the Mailchimp Salesforce integration works in 2027. Learn which version you have, what syncs and when, the limits, the effect on your bill, and other routes.
category: Integrations
kind: integration
date: 2027-03-30
---

Mailchimp and Salesforce do connect, through an app you install in Salesforce. Your leads and contacts can go into a Mailchimp audience, and opens and clicks can show up beside each person in the CRM.

There are two generations of that app, though, and most guides mix them up. If yours was set up before May 1, 2024, you're on the older one from Mailchimp. Anything newer is a separate app made by a company called Beaufort 12. The settings, the steps and the people who'll help you are different, so start by working out which one is yours.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see the email side of a marketing tool that also keeps leads and contacts in step with Salesforce.

## Key takeaways

- New setups use the Salesforce Integration by Beaufort 12. Mailchimp sends its users there for support too.
- On the older app, audience changes pass across every hour, and opens and clicks arrive once a day, at midnight.
- One Salesforce account links to one Mailchimp account.
- Mailchimp charges by stored contacts, so pulling in a whole CRM can multiply your bill.
- For two-way sync in a single tool, Claritia includes it on the Scale plan at $399 a month. That only makes sense for bigger lists or busier teams.

## What are the versions of the Mailchimp Salesforce integration?

| | Older app | Newer app |
|---|---|---|
| Set up | Before May 1, 2024 | On or after May 1, 2024 |
| Made by | Mailchimp | Beaufort 12 |
| Can new customers install it? | No | Yes, from Mailchimp's integration page |
| Who helps you | Mailchimp support | Beaufort 12 |
| Public setup guide | [Mailchimp's help article](https://mailchimp.com/help/connect-mailchimp-for-salesforce/) | Beaufort 12's own help pages |

Not sure? Ask whoever looks after Salesforce to check when the app was installed. In the older one there's a tab named **MC Setup**.

We read Mailchimp's article on December 22, 2026. It describes the older app in detail and only points toward the newer one. So wherever we give exact settings below, they're for the older app. If you're starting fresh, use them as a list of questions and check the answers with Beaufort 12, including what it costs.

## What data syncs between Mailchimp and Salesforce?

| What | Direction | How often, on the older app |
|---|---|---|
| New Mailchimp contacts and segments | Mailchimp to Salesforce | Every hour |
| Opens, clicks and sends | Mailchimp to Salesforce | Once a day, at midnight |
| Leads and contacts you choose | Salesforce to Mailchimp | When you run a query |
| New leads made from Mailchimp contacts | Mailchimp to Salesforce | Only if you switch it on |

That daily update shapes how your sales team should use it. If a lead clicks "see pricing" at 9 in the morning, the rep won't see it until the next day. For a monthly newsletter, that's fine. For a hot lead, it's slow, so give people a form or a reply address as well.

The app shows regular emails and RSS emails. Other kinds of Mailchimp sends may not appear in Salesforce at all, so check before you promise your sales director a full picture.

## What should you decide before you connect Mailchimp and Salesforce?

Installing is the quick part. Undoing a messy sync takes much longer. Try to settle these with your Salesforce admin first.

1. **Whose Mailchimp login will hold the connection?** It needs Manager access or higher. If that person leaves or their role drops, you'd have to disconnect and connect again, so a shared admin login is safer than an intern's.
2. **Should Mailchimp create leads?** With this on, everyone added to your audience becomes a lead, giveaway entrants and students included. Most sales teams are happier with it off.
3. **Which audience goes across?** One main audience is far easier to look after than five.
4. **Which fields matter?** Name, company, lead status and owner cover most emails. Every extra field is one more thing to keep tidy.
5. **Do you need opens and clicks in Salesforce?** They take up storage space there. You can choose to sync subscribers only, or limit how long the activity is kept.

### How to map Mailchimp fields to Salesforce

Here's one for a firm that rents out construction lifts. Copy it, change the right-hand columns, and get it agreed before anyone opens the settings.

| Salesforce field | Mailchimp field | Which one is right if they differ? |
|---|---|---|
| Email | Email address | Salesforce |
| First name, last name | First name, last name | Salesforce |
| Company | Company | Salesforce |
| Lead status | Stage | Salesforce, always |
| Equipment type | Interest | Mailchimp, from the sign-up form |
| Email opt-out | Unsubscribed | Whichever says "no" |

The last row is the one to be strict about. If a person has opted out in either tool, treat them as opted out in both.

## How to set up the Mailchimp Salesforce integration

**If you're new,** open the Salesforce listing on Mailchimp's integrations page and follow the link to the current app. Expect to need a Salesforce admin and your Mailchimp login. Button names may differ from anything you've read elsewhere, including here, so keep Beaufort 12's guide open beside you.

**If you're on the older app** and need to reinstall it, Mailchimp support has to send you the install link. The setup then runs in four stages:

1. **Install it for all users, in your live Salesforce.** In a sandbox, the practice copy many admins like to use, data doesn't sync properly.
2. **Sign in to Mailchimp** from the MC Setup tab, and choose whether it may create leads.
3. **Match the fields** for each audience you use, and save the others without mapping them.
4. **Pick a sync setting** for each audience, then turn on data sync. The first one can take several hours with a large list.

Your Salesforce edition matters too. The older app needs Enterprise, Unlimited, Performance, Developer, Force.com or Professional. On Professional, you have to ask Salesforce to switch on API access first.

Afterward, each person who'll use it needs permission in Salesforce, either as a Mailchimp User, who can see the data, or a Mailchimp Admin, who can also build queries.

## How does the Salesforce integration affect your Mailchimp bill?

This is where a tidy project turns into an expensive one. Mailchimp counts everyone stored in your audience, including [people who've unsubscribed](https://mailchimp.com/help/about-mailchimp-pricing-plans/) and people who never signed up.

Say the lift rental firm has 2,300 newsletter readers and 12,500 leads in Salesforce. Send all of them across and it holds 14,800 contacts, which needs the 15,000 size.

:::chart
title: Mailchimp Standard each month as the contact count grows
unit: $
2,500 contacts: 60
5,000 contacts: 100
15,000 contacts: 230
40,000 contacts: 410
note: Billed monthly, before any sale. Read on December 22, 2026.
:::

The bill goes [from $60 to $230 a month](https://mailchimp.com/pricing/marketing/), and many of those leads may never have agreed to a newsletter. A better plan is to send across only people who gave permission and match a purpose, such as "open leads who asked for a quote this year". That might be 1,900 people, and the bill would be $100.

## Why is Mailchimp not syncing with Salesforce?

| What you see | Likely reason | What to try |
|---|---|---|
| Opens and clicks are missing | The audience is set to subscribers only, or it's still the same day | Change the sync setting, then wait for midnight |
| Everything stopped at once | The connected Mailchimp user left or lost Manager access | Disconnect, then connect with a lasting admin login |
| Hundreds of odd new leads | Lead creation is on | Turn it off before you clean up, or they'll keep coming |
| A colleague can't see Mailchimp data | They have no permission set | Ask the admin to add Mailchimp User |
| Nothing happens in your test account | You're in a sandbox | Test in the live account with a tiny audience |

## What are the alternatives to the Mailchimp Salesforce integration?

**Move a file by hand.** Export a list from Salesforce, import it to Mailchimp and note the date. It's free and perfectly respectable for one email a month. The weak spot is opt-outs, which you have to carry back yourself each time.

**ActiveCampaign.** It lists a Salesforce connection on its [Enterprise plan](https://www.activecampaign.com/pricing), at $255 a month for 2,500 contacts or $375 for 5,000, both billed yearly. You'd get much deeper automation than Mailchimp offers. Our [ActiveCampaign and Mailchimp comparison](/blog/activecampaign-vs-mailchimp) covers the rest.

**Claritia.** [Two-way Salesforce sync](/integrations/salesforce) is part of the Scale plan, which is $399 a month or $319 billed yearly. Every five minutes it picks up new and changed leads, contacts and accounts. Changes you make go back, while the owner and lead status stay as Salesforce has them. Form answers and emails show on the person's record as completed tasks.

![A contact shown in a CRM and in Claritia, with Salesforce listed as in sync both ways](/assets/blog/ui/ui-email-crm-sync.webp)

*Claritia's sync panel with sample people and companies. Salesforce appears in the list at the bottom.*

To be fair about the money: Mailchimp Standard costs less than our Scale plan until you hold about 40,000 contacts. Scale includes 200,000 emails, unlimited contacts and 50 social accounts, so it suits a team that sends a lot and wants campaigns, posts and forms from one place. If you only need a newsletter tied to your CRM, keep Mailchimp.

Smaller Claritia plans don't include the Salesforce sync, and neither does the free trial. [Book a demo](/#demo) if you'd like to see it running first.

## FAQs about the Mailchimp Salesforce integration

### Is the Mailchimp Salesforce integration free?

Mailchimp's help article doesn't give a price for the newer app. Check Beaufort 12's page or its listing in Salesforce's app store before you plan around it, and add your Mailchimp plan on top.

### Does Mailchimp work with Salesforce Professional edition?

The older app does, once Salesforce turns on API access for your account. For the newer one, ask Beaufort 12.

### Can you connect two Mailchimp accounts to one Salesforce account?

With the older app you can't. It links one Mailchimp account, though that account can have several audiences.

### Is the Mailchimp Salesforce sync two-way?

Partly. People can move in both directions, and email activity goes into Salesforce. It's built for passing people to an email list and reporting back, so don't expect every field to match at every moment.

### Do Mailchimp unsubscribes sync to Salesforce?

Test this before your first send. Unsubscribe with your own address in Mailchimp, wait for a sync, and look at your record in Salesforce. Then try it the other way around.

### Is Salesforce's own email tool better than Mailchimp?

Salesforce sells its own marketing products, and a large team already deep in Salesforce should look at them. We couldn't read its prices for this guide, so ask its sales team for a full quote with setup included.

## How do you get started with Claritia?

Find out which app you have and who owns the login behind it. If the answer is "someone who left last year", you've just found the first job.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to try the emails, posts and forms, and ask us to show you the Salesforce side.

While you have your admin's attention, our guide to [lead routing in Salesforce](/blog/salesforce-lead-routing) helps with what happens once a lead arrives. Take the field map to that same meeting. An hour of talking now will save everyone a week of tidying up.
