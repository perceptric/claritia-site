---
title: SendGrid Pricing 2027: API and Marketing Plan Costs
seo_title: SendGrid Pricing 2027: API and Marketing Plans
description: SendGrid sells two separate plans. See what the Email API and Marketing Campaigns cost in 2027, what extra emails do to your bill, and which one you need.
category: Email API
kind: price
logos: /assets/logos/twilio.svg
logo: /assets/logos/twilio.svg
name: SendGrid
date: 2027-01-14
---

SendGrid is an email service owned by Twilio, and it sells two products with separate prices. The Email API is for emails that your app or website sends, such as receipts, and it starts at $19.95 a month for 50,000 emails. Marketing Campaigns is for newsletters, and it starts at $15 a month for 5,000 contacts.

The two look similar from the outside, because both send email and both carry the SendGrid name. This is where many buyers go wrong. They sign up for the API, connect it to their website, and only then find out that the newsletter tools belong to the other product. The bill they planned for turns into two.

So the first decision is which product you need, and only after that which size. This guide explains the difference between the two, lists what each plan costs, shows how extra emails are charged, and works through the bill of one small company. It ends with four ways to pay less and a comparison with our own product.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send app emails and newsletters on one plan with no contact limit.

## Key takeaways

- **Email API** is for emails your app sends. Essentials costs $19.95 for 50,000 emails, and Pro starts at $89.95 for 100,000.
- **Marketing Campaigns** is for newsletters. Basic starts at $15, and Advanced starts at $60.
- There is no lasting free plan. The trial allows 100 emails a day for 60 days.
- Automated marketing emails, such as a welcome email, need the Advanced plan. Basic only sends one-time campaigns.
- If you go over your limit on a paid plan, SendGrid keeps sending and adds the extra emails to next month's invoice.

We read the prices on Twilio's [Email API](https://www.twilio.com/en-us/products/email-api/pricing) and [Marketing Campaigns](https://www.twilio.com/en-us/products/marketing-campaigns/pricing) pages on December 22, 2026.

## SendGrid Email API vs Marketing Campaigns

To tell the two apart, ask where the email comes from. If your software creates it, because a customer ordered something or asked for a new password, you need the Email API. If a person writes it for a list of readers, you need Marketing Campaigns.

The products also look very different when you use them. An API is a connection between two programs. A developer sets it up once, and from then on your website can send emails by itself, with nobody opening SendGrid at all. Marketing Campaigns is a dashboard, where someone signs in, writes an email, chooses who should get it and sends it.

There is one case that confuses people, which is the automatic welcome email. It goes out without anyone pressing a button, so it seems to belong to the API. But a marketer writes it and it goes to people who joined a list, so SendGrid sells it as part of Marketing Campaigns.

We'll price SendGrid for one example throughout this guide. The company is illustrative: four people run online entry for local running races. Their email falls into two groups:

- **Email API:** entry confirmations, password resets, and the start time and bib number that go out the day before a race
- **Marketing Campaigns:** a newsletter about upcoming races, and a welcome email for new subscribers

In the week of a race, both products are in use almost every day:

:::week
title: Race week, by SendGrid product
Mon | pen | "Two days left to enter" | Campaigns
Tue | bolt | Entry confirmations | Email API
Thu | bolt | Password resets | Email API
Sat | bolt | Start times and bibs | Email API
Sun | pen | Race photos and results | Campaigns
:::

Runners don't see a difference between these emails, since they all come from the same company. SendGrid does, and it bills them separately. If your own week looks like this one, expect to pay for both plans and add the two prices together. If you find only one kind of email in it, you can skip the section about the other product.

## How much does the SendGrid Email API cost?

The Email API costs between $19.95 and $799 a month for up to 1.5 million emails. The price depends on how many emails you send, and the number of people you send them to makes no difference. Ten emails to one customer cost the same as one email each to ten.

| Plan | Emails a month | Price | What it adds |
|---|---|---|---|
| Free trial | 100 a day for 60 days | $0 | A way to test |
| Essentials | 50,000 | $19.95 | Templates and basic reports |
| Essentials | 100,000 | $34.95 | The same, with more email |
| Pro | 100,000 | $89.95 | Dedicated IP, single sign-on, up to 1,000 teammates |
| Pro | 300,000 | $249 | The same, with more email |
| Pro | 700,000 | $499 | The same, with more email |
| Pro | 1,500,000 | $799 | The same, with more email |
| Premier | Custom | Ask sales | Help from an account team |

Most of the table is simple, because more emails cost more money. The part that needs a decision is in the middle. At 100,000 emails a month, you can pay $34.95 for Essentials or $89.95 for Pro, and both send the same number of emails. Three differences explain most of that gap, and they matter to different kinds of business.

**A dedicated IP.** Every email is sent from an internet address, called an IP address, and inboxes keep track of how each one behaves. On Essentials, you share addresses with other SendGrid customers. On Pro, you get one that only you send from, so your reputation depends on nobody else. That sounds better in every case, but a dedicated address needs large, regular volume to work well. Below about 100,000 emails a month, the shared addresses on Essentials are usually fine.

**Teammates.** Essentials allows one more person besides you, and Pro allows up to 1,000. If all four people at the race company want a login, they need Pro, even if they send very little.

**Email history.** You can search the last 3 days of emails on Essentials and the last 7 on Pro. This seems like a small detail until a customer reports a missing email. Suppose Marta entered a race on Monday, and on Friday she writes that her confirmation never came. Someone at the company needs to look it up, and what they find depends on the plan:

:::board
title: Friday's search for Marta's confirmation
columns: Plan | How far you can search | Monday's email
Essentials | Back to Tuesday | -Out of reach
Pro | Back to last Friday | +Found
pop: search | One day too late | Essentials keeps three days of history
:::

On Essentials, the company can't tell Marta whether the email was sent, or whether her address had a spelling mistake in it. It can only send another one and hope. People often write several days after something goes wrong, so this will happen more than once.

You don't have to pay $55 more a month to solve it, though. The information can be kept somewhere else.

***Pro tip:** Have your app record the date and address each time it sends an email. You can then answer that question on the cheaper plan.*

[![Twilio SendGrid's homepage](/assets/blog/tools/sendgrid.webp)](https://www.twilio.com/en-us/sendgrid)

## How much does SendGrid Marketing Campaigns cost?

Marketing Campaigns starts at $15 a month on Basic and $60 on Advanced. Unlike the API, it has two limits at once. Each plan covers a certain number of contacts and a certain number of emails, so a plan can fit your list and still be too small for how often you write.

| Contacts | Basic | Advanced |
|---|---|---|
| 5,000 | $15 (15,000 emails) | Starts at 10,000 |
| 10,000 | $25 | $60 (50,000 emails) |
| 20,000 | $50 | $100 |
| 50,000 | $120 | $250 |
| 100,000 | $200 | $450 |

The first row shows how the two limits work together. With 5,000 contacts and 15,000 emails, you can write to everyone three times a month. If you send a weekly newsletter, you need four or five sends, so you'd go over the email limit even though your list fits. Before you choose a row, multiply your contacts by the number of newsletters you send in a month, and check the result against the plan's email limit.

The two plans also differ in what they can do:

- **Basic** lets you design emails, split your list into groups and run A/B tests, where two versions compete and you keep the better one. It includes five sign-up forms.
- **Advanced** adds automation, such as a welcome email that goes out when someone joins. It includes fifteen forms.

Automation is therefore what you pay extra for, and at every size the plans share, Advanced costs at least twice as much:

:::chart
title: SendGrid Marketing Campaigns, monthly price by list size
unit: $
series: Basic (no automation) | Advanced
10,000 contacts: 25 | 60
20,000 contacts: 50 | 100
50,000 contacts: 120 | 250
100,000 contacts: 200 | 450
:::

It's reasonable to ask whether automation is worth that. For most small businesses, the first automation to have is a welcome email. When someone joins your list, they're interested in you that day. If the first thing they receive is a general newsletter three weeks later, some of them will have forgotten that they signed up. A welcome email arrives while they still remember. The race company's version tells new subscribers how often to expect email and gives them somewhere to start:

:::email
from: Your race company
subject: Welcome, and the next three races near you
Hi Marta, thanks for joining. We write about once a week, and you'll hear about new races before the places fill up.
If this is your first race, start with our 5K in the park. It's flat, friendly and open to walkers.
button: See this season's races
pop: bolt | Sent when someone joins | This needs the Advanced plan
:::

A new runner who reads this knows which race to choose and may enter it the same day. If you want an email like this one, budget for Advanced from the start, because Basic can't send it. If you only write a newsletter and have no plans for anything automatic, Basic does that job for much less.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have a welcome email drafted for you, ready to read before anyone gets it.

## What happens if you go over your SendGrid email limit

On a paid plan, SendGrid keeps sending and charges you for each extra email. For your customers, that is the right behavior. Someone who enters a race at the end of a busy month still gets a confirmation. For the person who pays the bill, it can be a surprise, because of two rules that are easy to miss:

- **The charge comes later.** It appears on [next month's SendGrid invoice](https://support.sendgrid.com/hc/en-us/articles/40779261694875-Twilio-SendGrid-Overage-Rates), so a spike in March shows up in April.
- **Upgrading doesn't cancel it.** If you move up halfway through the month, you still owe the extra charges you've already run up.

The race company would meet both in spring, when entries open and confirmations go out in large numbers:

:::steps
title: From a busy March to the April invoice
flag | Entries open | Early March
mail | The plan's limit is passed | Every email still goes out
up | The company upgrades | The extra charges stay
page | April's invoice arrives | With March's extra emails on it
:::

In the third step, the company does the sensible thing. It notices that it has passed the limit, moves to a bigger plan and assumes that the matter is settled. In April it pays for the bigger plan and for March's extra emails as well. The upgrade was still the right decision, but it only helps with the emails sent after it.

You can avoid this by acting before the limit instead of after it. If you know which month will be busy, upgrade at the start of that month. Twilio's own advice is that moving up a tier usually costs less than paying for extras each month, so if you go over two months in a row, the larger plan is the better choice.

The free trial works differently. It stops at 100 emails a day and ends after 60 days, so you can't run up a charge on it, but you also can't rely on it for real customers.

## Examples of SendGrid costs per month

The tables above give you the parts of the price. These three setups show how they add up, so look for the one closest to your own:

- **A small app.** Sending 30,000 receipts and sign-in codes a month fits Essentials at **$19.95**. There is no newsletter, so there is no second product.
- **A newsletter alone.** A list of 20,000 people with no automation costs **$50** on Basic. Check the plan's email limit against how often you write.
- **An app with a newsletter.** This one needs both products. The race company is in this group, and its total depends on how many people need a login.

In season, the race company sends 60,000 app emails a month. That's more than the 50,000 in the smallest plan, so it needs the 100,000 tier. Its newsletter goes to 10,000 runners about once a week, which is roughly 40,000 emails and within the plan's 50,000. It also includes a welcome email, so the plan has to be Advanced. The last question is who needs to sign in to the API side:

:::board
title: The race company's monthly SendGrid bill
columns: Product | Two API logins | Four API logins
Email API, 100,000 emails | $34.95 on Essentials | $89.95 on Pro
Marketing Campaigns, 10,000 contacts | $60 on Advanced | $60 on Advanced
Total | $94.95 for two logins | $149.95 for four
pop: users | $55 more a month | Two extra logins move the API plan to Pro
:::

The company sends the same emails in both columns. The only difference is that two more people can log in, and that costs $55 a month, or $660 over a year. In a team of four, one developer usually looks after the API and one other person can cover for them. The two who write the newsletter work in Marketing Campaigns and may never need to open the API at all. So decide who really needs access before you pay for Pro.

## How to pay less for SendGrid

Your bill follows two things you control: the emails you send and the contacts you store. These four changes reduce one or the other:

- **Remove people who never open.** Marketing Campaigns charges for stored contacts, so a yearly cleanup can drop you a tier. Going from 20,000 contacts to 10,000 on Advanced would save $40 a month.
- **Combine small alerts.** One daily summary in place of ten separate alerts uses a tenth of the emails.
- **Stay on Essentials for as long as it fits.** You can wait until you need more teammates or your own IP address.
- **Block fake sign-ups.** Each one can cost you an email and hurt your sending reputation, so protect your forms from bots.

The second of these is often overlooked, because nobody thinks of alerts to colleagues as email that costs money. The race company sends its organizers an alert for every entry. In a busy week that is hundreds of emails, and the organizers stopped reading them long ago. A single summary each evening gives them the same information in a form they can use:

:::compare
left: An alert for every entry
right: One summary each evening
Ten entries use ten emails | Ten entries use one email
Organizers stop reading them | Organizers read one email a day
A sold-out race is hard to notice | A sold-out race is in the first line
:::

For the race company, with 60,000 app emails a month, this could matter a great deal. If the alerts make up more than 10,000 of those emails, removing them brings the company under 50,000 and back to the $19.95 plan.

***Pro tip:** If you only go over in one season, compare a month or two of extra charges with the price of a bigger plan all year. Twilio's pricing page doesn't list the rate for extra emails, so ask for it first.*

## When to use SendGrid

SendGrid is a sound choice when a developer looks after your email and you expect to send a lot of it. At $19.95 for 50,000 emails, the price is low, and the plans continue well past a million emails a month, so you're unlikely to outgrow it. It suits senders who need their own IP address, since Pro includes one, and companies that already use Twilio for texts and would like to deal with one supplier.

It suits some businesses less well. If you need a lasting free plan for a small project, SendGrid doesn't have one. It's also a weaker fit when the person who sends the newsletter runs the social media accounts and the sign-up forms too. SendGrid covers the email and leaves the rest, so they'd have to add two or three more tools around it and move between them for every campaign.

## Claritia vs SendGrid pricing

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

[Claritia](/) is an agentic marketing platform that covers email, social posts, forms and whole campaigns, and it's made by us. It suits teams that want both kinds of email on one plan, along with the marketing around them. If you only need email, SendGrid costs less.

The main difference is that Claritia doesn't separate the two kinds of email. App emails and newsletters come from one monthly number, and contacts aren't charged. Growth costs $59 a month with 10,000 emails, and Pro costs $199 with 50,000. You can add more in packs of 10,000, at $15 each on Growth (up to three) and $10 each on Pro (up to five). For the same work, the two compare like this:

| What you send | SendGrid | Claritia |
|---|---|---|
| 50,000 app emails | $19.95 | $199 |
| 10,000 people, 4 newsletters, a welcome email | $60 | $199 |
| Both of the above | $79.95 | $249 |

SendGrid is cheaper in every row. The gap is widest for app emails alone, where Claritia costs about ten times as much, so an app that only needs its receipts delivered has no reason to pay for it. When you need both products, Claritia still costs about three times as much, and the question is what the extra $169 a month replaces:

- It writes your emails in your brand and plans [the whole campaign](/platform/campaigns)
- It schedules your posts to LinkedIn, Instagram, X and Facebook
- It builds your sign-up form
- Your whole team can log in at no added cost on a paid plan

Automated emails and the Shopify connection come with every plan. In this sample workflow, a new Shopify customer sets off a welcome email, a two-day delay and two follow-ups:

![A welcome email workflow in Claritia that starts with a new Shopify customer](/assets/blog/ui/ui-email-workflow.webp)

A campaign can also cover several channels. If the race company asked for one to fill its river race, it wouldn't have to write the email first and then work out what to say on Facebook. The drafts would arrive together and include posts such as this one, ready to check:

:::post facebook
from: Your race company
when: Thursday at 6:00
The River 10K is two weeks away, and it's the flattest course of our season.
If you've been waiting for a race to try your first 10K, this is a good one. Bring a friend who runs at your pace.
:::

Afterward, results are shown for each piece, so the company can see what brought people in. These numbers are illustrative:

:::board
title: Sign-ups from the River 10K campaign
columns: Piece | Sign-ups
Email: Two weeks to the River 10K | 71 sign-ups
facebook: The flattest course of our season | 34 sign-ups
instagram: The river path at sunrise | 15 sign-ups
pop: chart | 120 sign-ups in total | More than half came from the email
:::

With these results, the company would send the email again for its next race and might spend less time on Instagram. If filling races is your job, that view is useful every month. If you only need confirmations to arrive, buy SendGrid.

## FAQs about SendGrid pricing

### Is SendGrid free?

Only as a trial. You get 60 days without entering a card, at up to 100 emails a day. After that, you need a paid plan.

### How much does SendGrid cost for 100,000 emails?

It costs $34.95 a month on Essentials, or $89.95 on Pro with a dedicated IP address.

### What's the difference between SendGrid Essentials and Pro?

Pro adds a dedicated IP, single sign-on (one company login for all your tools), email testing, separate sub-accounts and up to 1,000 teammates. Essentials is the lighter plan for smaller volumes.

### Do you need both SendGrid Email API and Marketing Campaigns?

Only if you send app emails and newsletters in real volume. They are separate products, each with its own monthly price.

### Does SendGrid have a yearly discount?

Its pricing pages show monthly prices and don't mention a yearly one. For custom volume, Twilio's sales team can discuss a contract.

### What's a good SendGrid alternative with a free plan?

[Resend](https://resend.com/pricing) is free for 3,000 emails a month. It has a daily cap and some rules of its own, which our [Resend pricing guide](/blog/resend-pricing) explains.

## Get started with Claritia

SendGrid's pricing is easier to read once you choose the product first and the size second. Write down how many app emails and how many newsletters you sent last month, as two separate numbers. The first points to a row in the Email API table, and the second to a row in the Marketing Campaigns table. If one of the numbers is zero, you only need one product. Start with the smallest plan that fits, because you can move up at any time.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days with no card, and send both kinds from one place.
