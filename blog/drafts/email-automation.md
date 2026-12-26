---
title: Email Automation: How It Works and 9 Workflow Examples (2027)
description: Nine email automation workflows for small teams, each tied to a real trigger, with the steps, the stop rule, words to borrow and a count of what they send.
category: Email
kind: workflow
date: 2027-07-05
---

Email automation is software that sends an email by itself when something happens, such as a sign-up, a form answer or an order. You write the email and set the rules once, and the software applies them to each person at the right moment.

The hard part is choosing which emails to automate. A small team can start with two or three, and add more once those run well.

This guide covers nine workflows that suit a small business. For each one, you'll see what starts it, what it sends and when it stops. You'll also see how many emails all nine add up to, which one to build first, and what the tools charge.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to describe any of these nine in a sentence and get the whole workflow drafted for you.

## Key takeaways

- Every automation needs an event to start it. If you can't name the event, send a newsletter.
- Build one workflow at a time. The welcome and the inquiry reply are the best two to start with.
- Give each workflow a stop rule, so nobody gets a sales email about something they bought yesterday.
- All nine together send about 1,000 emails a month for our example business, about an eighth of what its newsletter sends.
- Review them every three months. A workflow keeps quoting last spring's prices until someone updates it.

## How does email automation work?

Nearly every workflow, in any tool, is built from the same five parts:

| Part | What it means | Example |
|---|---|---|
| **Trigger** | The event that starts it | Someone fills in the quote form |
| **Action** | What happens | Send an email, or alert a teammate |
| **Wait** | A pause | Two days |
| **Check** | A question with two paths | Have they bought since? |
| **Stop** | When it ends for that person | As soon as they buy |

Spend the most time on the trigger, because it has to be something your tool can see. An email tool knows when someone joins a list or clicks a link. It knows about an order only if your store is connected, and it doesn't know about a phone call unless a person records it.

The example we'll use throughout is illustrative. Anvil & Edge sells kitchen knives online, sharpens knives for restaurants and teaches a sharpening class on Saturdays. Before it builds anything, it checks which events its email tool can see:

:::board
title: What the email tool can see at Anvil & Edge
columns: Event | Where it happens | Can it start a workflow?
Someone fills in the quote form | Website form | +Yes
Someone orders a knife | Connected Shopify store | +Yes
Someone clicks "Class dates" | Newsletter | +Yes
A chef calls about sharpening | Phone | -Only if a person adds it
pop: bolt | Three of four can start one | The phone call needs a person
:::

## 9 examples of email automation workflows

Six of the nine follow a sign-up, a form or an order, so most small businesses can use them right away. The numbers match the sections below.

| | Workflow | Trigger | Emails |
|---|---|---|---|
| 1 | Welcome | Joins your list | 3 |
| 2 | Inquiry reply | Fills in a form | 2 |
| 3 | Event reminder | Fills in a sign-up form | 3 |
| 4 | Link click follow-up | Clicks a certain link | 1 |
| 5 | First purchase thank-you | Places a first order | 1 |
| 6 | How-to, then a review request | An order, plus a wait | 2 |
| 7 | Restock reminder | An order, plus a longer wait | 1 |
| 8 | New client onboarding | Makes a payment | 2 |
| 9 | Re-engagement | Matches a "gone silent" group | 2 |

## Email automation workflows for new contacts

These four are for people who have shown interest and haven't bought yet. Speed matters most here, because interest fades quickly.

### 1. Welcome email workflow

- **Starts when:** someone joins your list.
- **Sends:** a greeting right away, a useful tip two days later, and a first offer three days after that.
- **Stops when:** they buy. They move to workflow 5.

This workflow runs most often, so write it with care. Say how often you'll email, and give the reader something useful in the first message:

:::email
from: Wes at Anvil & Edge
subject: Welcome, and a quick way to test your knives
Hi Aiko, thank you for joining our list. We write twice a month about choosing knives and keeping them sharp.
Here's a test you can do tonight. Rest the blade on a ripe tomato and pull it back without pressing. A sharp knife breaks the skin right away.
button: See how to sharpen at home
pop: cal | "Twice a month" | She knows what to expect
:::

Our [welcome email examples](/blog/welcome-email) include a complete three-part series you can copy.

### 2. Inquiry reply workflow

- **Starts when:** someone fills in your contact or quote form.
- **Sends:** a reply within a minute, and a follow-up after three days if you haven't spoken.
- **Stops when:** a teammate marks the inquiry as handled, or takes the person out after a reply.

People often contact two or three companies at once. A quick, specific answer keeps you in the running while you finish what you're doing. Here is the first email in full:

> **Subject:** We received your sharpening request
> **Preview:** You'll have a quote by noon tomorrow.
>
> Hi {first name},
>
> Thank you for asking about sharpening for your restaurant. Mags handles our quotes, and she'll send you a price by noon tomorrow.
>
> One detail would help her: are any of the knives serrated? Those take longer to sharpen, so they cost a little more. Reply with a rough count, or send a photo of the knives.
>
> **[Send a photo]**
>
> If it's urgent, call us at 555-0172.
>
> Wes Tanner
> Anvil & Edge

**Why it works:** it gives a name, a deadline and one easy thing to do. A check can improve it further. If someone needs more than 20 knives sharpened, the workflow alerts Mags so she can call the same day:

:::board
title: One quote form, two paths
columns: When | More than 20 knives | 20 or fewer
Right away | The reply above | The same reply
Right away | #Slack message to Mags | No alert
Same day | Mags calls | Mags emails a quote
3 days later | Mags follows up herself | +Follow-up email
pop: bell | Large orders get a call | Mags hears within a minute
:::

### 3. Event reminder workflow

- **Starts when:** someone signs up for your class, webinar or open day.
- **Sends:** a confirmation right away, a "what to bring" note two days before, and a short reminder on the morning.
- **Stops when:** they tell you they can't come.

The middle email does the most work. Tell people where to park, what to wear and what happens in the first ten minutes, because small uncertainties keep people at home. Include a one-click way to give up the seat, so you can offer it to someone else.

This is what Benoît receives after he books the class on Saturday, July 24:

:::week
title: Benoît's emails before the class
Mon, July 12 | form | He books a seat | Confirmation right away
Thu, July 22 | list | What to bring | Parking, apron, two knives
Sat, July 24 | bell | See you at 10 am | Sent at 7 am
pop: users | "Can't make it?" | One click frees his seat
:::

### 4. Link click follow-up workflow

- **Starts when:** someone clicks a certain link in one of your emails.
- **Sends:** one short, personal note the next day.
- **Stops when:** it's sent. One is enough.

Suppose your newsletter links to a page about the Saturday class. Everyone who clicked was at least curious. A day later, they could receive this:

> **Subject:** The sharpening class on July 24
> **Preview:** Four places are left, and beginners are welcome.
>
> Hi {first name},
>
> Thank you for your interest in our Saturday sharpening class. The next one is on July 24, and four places are left. No experience is needed, and most people who come are beginners.
>
> **[Reserve a place]**
>
> If you have a question, reply to this email and I'll answer it.
>
> Wes Tanner
> Anvil & Edge

Use this workflow only for links that show clear intent, such as prices or dates. A follow-up to every click feels like surveillance.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a quote form and draft the reply that goes out when someone fills it in.

## Email automation workflows for customers

These five are for people who have already paid you. Their job is to help the customer get good use from what they bought, which is also what brings them back.

Workflows 5, 6 and 7 all start from the same order, so plan them together. For a first order that arrives after four days, the timeline looks like this:

:::steps
title: What one order starts
heart | One hour later | Thank-you (5)
page | Day 5 | How to care for the knife (6)
star | Day 19 | Review request (6)
bell | About six months | Time to sharpen? (7)
:::

### 5. First purchase thank-you workflow

- **Starts when:** a customer places their first order.
- **Sends:** one email about an hour later.
- **Stops when:** it's sent.

Your store already sends a receipt, so this email can be personal. Say who is packing the order, when it ships and what to do if something is wrong. Leave out product recommendations, because the customer has just finished buying.

### 6. Product how-to and feedback workflow

- **Starts when:** the same order comes in.
- **Sends:** a how-to around the day it arrives, and a review request two weeks later.
- **Stops when:** they return the item or contact you with a problem. Someone on your team has to take them out.

Set the first wait to your normal delivery time. For a knife, the how-to could cover three things that ruin the edge, starting with the dishwasher. Help comes first because customers can only review something they've used.

### 7. Restock reminder workflow

- **Starts when:** they order something that runs out or wears down.
- **Sends:** one email shortly before they'd need it again.
- **Stops when:** they've already reordered. Put this check right before the send.

> **Subject:** Is it time to sharpen your knives?
> **Preview:** It's been six months. Here's a quick way to check.
>
> Hi {first name},
>
> It's been about six months since we sharpened your knives. If you cook most days, they're probably starting to lose their edge.
>
> To check, rest the blade on a ripe tomato and pull it back without pressing. If it doesn't break the skin, it's time to sharpen.
>
> **[Book a sharpening]**
>
> The price is $8 a knife, the same as last time, and we return them within four days. If yours pass the test, you can safely wait another month.
>
> Wes Tanner
> Anvil & Edge

**Why it works:** it helps the customer decide for themselves, and it says plainly when they don't need you yet. To find the right wait, look at how long customers usually leave between orders and take off a week or two. An estimate is fine for the first version.

Some customers will write back with their result. Answer in person, and put the next reminder in your calendar:

:::chat
Aiko: Mine still cut the tomato cleanly. I'll wait.
You: Good to hear. I'll check in again next month. Until then, wash them by hand and they'll last longer.
Aiko: Will do, thank you.
:::

### 8. New client onboarding workflow

- **Starts when:** a payment goes through.
- **Sends:** a "what happens next" note right away, and a check-in after two weeks.
- **Stops when:** the check-in is sent.

People often question a purchase in the hour after they pay. Give them the next date, the name of the person to call and a list of what you need from them. If you run an app, use "created an account" as the trigger. Our guide to [email for SaaS](/blog/saas-email-marketing) covers that version.

### 9. Re-engagement email workflow

- **Starts when:** someone matches a group such as "ordered twice, nothing for a year."
- **Sends:** a friendly note with some news, and a goodbye two weeks later if there's no answer.
- **Stops when:** they click or order, or when you take them out after a reply.

Many businesses put this one off, and it keeps your list healthy. We've written [seven re-engagement emails](/blog/re-engagement-email) for it, including the goodbye.

### Abandoned cart email workflow

If you sell online, add a cart reminder to this list. It needs a tool that can see your checkout. For Shopify stores, Claritia has a trigger that starts when a shopper has typed their email at checkout and hasn't finished an hour later.

Claritia can't do this for WooCommerce, Wix or other stores, and it has no trigger for someone who only looked at a product. Klaviyo and Omnisend go deeper for online stores and have texts built in. Our [abandoned cart email guide](/blog/abandoned-cart-email) has eight examples and compares the tools.

## How many emails these workflows send

All nine workflows together send far fewer emails than a weekly newsletter. Here is a normal month for Anvil & Edge, with illustrative numbers:

| Workflow | People a month | Emails each | Total |
|---|---|---|---|
| 1. Welcome | 120 | 3 | 360 |
| 2. Inquiry reply | 30 | 2 | 60 |
| 3. Class reminder | 40 | 3 | 120 |
| 4. Link click | 50 | 1 | 50 |
| 5. First order | 80 | 1 | 80 |
| 6. How-to and review | 80 | 2 | 160 |
| 7. Restock | 60 | 1 | 60 |
| 8. New client | 15 | 2 | 30 |
| 9. Re-engagement | 45 | 2 | 90 |
| **All nine** | | | **1,010** |

Its newsletter goes to 2,000 people four times a month, which is 8,000 emails. The workflows add about an eighth on top of that, and each one arrives when it's most useful:

:::chart
title: Emails Anvil & Edge sends in a month
unit:
pick: All nine workflows
Newsletter: 8000
All nine workflows: 1010
:::

## Email automation workflow to set up first

Start with the workflow that takes over something you do by hand every week:

| If your week mostly looks like… | Begin with | Then add |
|---|---|---|
| Answering quote requests | 2 | 8 |
| Packing orders | 5 | 6 and 7 |
| Running classes or events | 3 | 1 |
| Writing a newsletter | 1 | 9 |
| Selling software | 8, started by a sign-up | 1 |

Build the first one, let it run for two weeks and read every reply. What customers write back will improve the second.

Anvil & Edge does all four kinds of work, so it starts where a slow answer costs the most and adds one workflow at a time:

:::board
title: Anvil & Edge's order of work
columns: Weeks | Workflow | Why now
1 and 2 | 2. Inquiry reply | Quotes were waiting until evening
3 and 4 | 1. Welcome | 120 new subscribers a month
5 and 6 | 5. First order | 80 new customers a month
7 and 8 | 3. Class reminder | Empty seats on Saturdays
pop: flag | One every two weeks | Time to read the replies
:::

## How much does email automation cost?

Between $0 and $49 a month for a small list. Many tools keep automation for a higher plan or limit how much you get, so check the last column before you compare prices. We read these pages on December 22, 2026, and all the prices are month to month.

| Tool | Cheapest plan with automation | Price a month | The limit |
|---|---|---|---|
| [MailerLite](https://www.mailerlite.com/pricing) | Free | $0 up to 250 people | 3 automations of up to 5 steps |
| [Omnisend](https://www.omnisend.com/pricing/) | Free | $0 up to 250 people | Ready-made store workflows; your own start on Standard, from $16 |
| [Mailchimp](https://mailchimp.com/pricing/marketing/) | Essentials | $13 at 500 people | Up to 4 steps in each |
| [Brevo](https://www.brevo.com/pricing/) | Standard | $18, from 5,000 emails | Unlimited automations |
| [GetResponse](https://www.getresponse.com/pricing) | Starter | $19 at 1,000 people | 1 automation; unlimited from $59 |
| [HubSpot](https://www.hubspot.com/pricing/marketing) | Starter | $20 a seat | Up to 10 automated actions |
| [Claritia](/pricing) | Growth | $49 for 10,000 emails | Emails you send; contacts are unlimited |

If you want one welcome series and little else, choose MailerLite's free plan. If you want several workflows and send more to a growing list, compare the prices at your own list size, because most of these tools charge more as it grows.

## How to set up email automation in Claritia

[Claritia](/platform/email) is our own product, an agentic marketing platform for email, social posts, forms and campaigns. A workflow can start from a completed form, a new name on a list, a link click, a [Shopify](/integrations/shopify) order, a [Stripe](/integrations/stripe) payment or an event from your own app. That covers workflows 1 to 8. For workflow 9, you describe the silent group in plain words, and new matches join it automatically.

To build one, describe what you want:

> When someone fills in the quote form, reply right away. Tell Mags in Slack if they have more than 20 knives. Follow up after three days.

Claritia draws the steps and writes the emails in your brand's voice. You edit them, and the workflow goes live once an owner approves it. This one starts from a quote form and splits by the size of the customer's team:

![A Claritia workflow that starts from a quote form and splits into two paths by team size](/assets/blog/ui/ui-forms-follow-up.webp)

Three details to know before you start:

- **Volume:** Anvil & Edge's 9,010 emails a month, newsletter included, fit inside Growth at $49.
- **Connections:** Shopify, Stripe and Slack start on Growth, so use the trial to draft the emails and test a form.
- **Replies:** a workflow can't see a reply in your inbox. When a customer writes back, take them out before the next email is due.

Texts are possible too, through your own Twilio account.

## Common email automation mistakes

### 1. Sending one person two workflows on the same day

Someone joins your list, buys within an hour, and has four emails by the evening. Add a check for recent orders to the welcome workflow, so buyers move straight to the thank-you.

### 2. Turning a workflow on for everyone

A new welcome series should start with the next person who joins. A contact who has been on your list for three years will be confused by a welcome.

### 3. Putting dates and prices in the text

Link to a page for anything that changes, so you update it once. If an email has to name a price or a date, add it to your review list.

### 4. Forgetting to check old workflows

Set aside 20 minutes every three months. Read each email as a customer would, and press every button. A short record shows you what needs attention:

:::board
title: Workflow review at Anvil & Edge, October
columns: Workflow | What the check found | Status
1. Welcome | All links work | +Fine
2. Inquiry reply | Mags is on leave until November | -Change the name
3. Class reminder | Still says July 24 | -Update the date
7. Restock | $8 a knife is correct | +Fine
pop: pen | Two fixes in 20 minutes | Customers never see the mistakes
:::

## FAQs about email automation

### What is email automation?

It's email that sends itself when a certain event happens, following steps you set up in advance. A welcome message after a sign-up is the most common example.

### What's an example of follow-up email automation?

Someone asks for a quote through your form. They get an instant reply that says when to expect an answer, and a short follow-up three days later if nobody has spoken to them. Take them out of the workflow as soon as they write back.

### How many automated emails do you need?

Most small teams do well with two or three workflows in the first year. Nine is a reasonable long-term goal, and you can get there one at a time.

### Is email automation free?

It can be, for small lists. MailerLite and Omnisend both include some automation on their free plans for up to 250 people. Larger lists and longer workflows usually need a paid plan.

### Are automated emails impersonal?

They don't have to be. Write each one as if it's going to a single customer, sign it with a real name and make sure replies reach you. Good timing makes an email feel more personal too.

### What's the difference between email automation and a newsletter?

A newsletter goes to everyone on a day you choose. An automated email goes to one person when they do something. Most businesses need both.

## Get started with Claritia

Find your row in the table under "Email automation workflow to set up first." Write that one email today in plain text, and read it aloud before you open any software.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and paste in what you wrote. You'll get the steps, the waits and a designed version to approve.

Let that workflow run for two weeks before you add the next. If you don't have a form or a list to start it from yet, begin with our guide to [building an email list](/blog/how-to-build-an-email-list).
