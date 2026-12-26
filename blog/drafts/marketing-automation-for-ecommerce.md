---
title: Marketing Automation for Ecommerce: 8 Flows to Set Up (2027)
description: Eight marketing automation flows for ecommerce with the waits, forks and stop rules for each, plus which ones need Klaviyo or Omnisend and what they cost.
category: Workflows
kind: workflow
date: 2027-02-01
---

Marketing automation for ecommerce is software that sends a message when a shopper does something, such as joining your list, leaving a checkout or placing an order. You set the rules once, and the software applies them to every shopper.

Eight flows cover most of what a store can automate. Six of them use information you already have: who signed up, who started a checkout and who ordered. The other two need a tool that also tracks product views and stock levels.

Know which of the eight you want before you pay for anything. Otherwise you may buy a large tool for flows you never switch on, or a small one that can't run the flow you need most.

This guide gives the waits, forks and stop rules for all eight flows, shows how to work out your own timing from past orders, and compares what the tools cost.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have your welcome flow and first-order email drafted this week.

## Key takeaways

- Most tools can run flows built on sign-ups, checkouts and orders. In Claritia the checkout flow needs a Shopify store, and order flows can start from Shopify or a Stripe payment.
- Choose Klaviyo if you want "looked at a product and left" emails or automatic back-in-stock alerts.
- Look at Omnisend first if your store runs on WooCommerce, BigCommerce or Wix.
- Set your waits from your own order dates. Ten past customers are enough for a first estimate.
- Check Shopify's built-in tool before you shop around. It handles several of these flows for very little money.

## The 8 best marketing automation flows for ecommerce

A **flow** is a short set of automatic messages with a starting point, one or more waits and an end. The column "Your tool has to see" decides whether you can run it.

| | Flow | Your tool has to see | Claritia with Shopify | When you need a store tool |
|---|---|---|---|---|
| 1 | New subscriber | A sign-up form | Yes | No need |
| 2 | Looked and left | Product pages people view | No | Klaviyo |
| 3 | Left at checkout | A checkout without an order | Yes | Omnisend or Klaviyo, if you aren't on Shopify |
| 4 | First order | A new customer | Yes | Same as above |
| 5 | After delivery | An order, plus your shipping time | Yes | Same as above |
| 6 | Time to reorder | An order, plus how long it lasts | Yes, with one wait for everyone | Klaviyo, if each product runs out at its own speed |
| 7 | Back in stock | Your stock levels | Only by hand | Klaviyo |
| 8 | Gone silent | Past orders | Yes, as a group | No need |

Two notes on the store tools. Klaviyo's help pages explain how it [tracks the products people view](https://help.klaviyo.com/hc/en-us/articles/115005080407) on a Shopify store. Omnisend's pricing page mentions ready-made flows for welcome, cart and after-purchase, and groups based on shopping behavior. It doesn't mention product views or stock alerts, so ask before you sign up for either.

Our example is Fernlea Tea, an illustrative store on Shopify that sells loose-leaf tea and tea bags to about 5,000 people. Tea is a useful example because customers run out and buy again.

Every flow needs three settings: a wait, a fork and an end. Here they are for the flow that reminds Fernlea's customers to reorder:

:::board
title: Three settings for the reorder flow
columns: Setting | The question it answers | Fernlea's setting
Wait | How long before the message goes out? | #34 days after an order
Fork | What sends people down different paths? | #Ordered since then?
End | When does the flow stop? | #When the customer orders
pop: flag | The end protects your customers | Nobody gets a message that no longer fits
:::

Settle these three before you write any emails. They decide whether a message is welcome, and no wording can fix one that arrives at the wrong time.

## Flows to send before the first order

These three flows are for people who are interested and haven't paid yet. They are the easiest to overdo, so each one ends early.

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 1. New subscriber | Now, day 2, day 6 | Did they say loose leaf or bags? | They order |
| 2. Looked and left | 4 hours, then nothing for 14 days | Have they ordered before? | They open a checkout |
| 3. Left at checkout | 1 hour, then 22 hours | New customer or regular? | They order, or it's been two days |

### 1. Ask new subscribers one question and use the answer

One question on your sign-up form gives you the fork. It keeps Fernlea from sending teapot advice to someone who uses tea bags at a desk.

:::form
title: Get tea notes from Fernlea
text: Three emails a month, chosen by how you make your tea.
Your email | hazel@example.com
How do you make your tea? | *Loose leaf, in a pot* / Bags, in a mug / A bit of both
button: Sign me up
:::

Each of the three messages then has one job: say hello, help with the choice, and answer the last worry. The answer on the form changes the first two:

:::board
title: One answer, two paths
columns: When | Loose leaf, in a pot | Bags, in a mug
Now | Hello, and three loose teas to try first | Hello, and three boxes of bags to try first
Day 2 | Which loose teas are mild or strong | Which bags are mild or strong
Day 6 | Shipping and returns | The same email
pop: flow | Hazel takes the first path | People who chose both do too
:::

If someone orders on day one, end this flow. The first-order flow takes over from there.

### 2. Wait before you mention a product someone viewed

A message about a viewed product can feel intrusive, so the settings have to be cautious. Use three rules:

- **Wait until the visit is clearly over.** Four hours is a reasonable start.
- **Look for repeated interest.** Send it only when someone has viewed the same product twice.
- **Leave a long gap.** Don't send another for at least two weeks.

Tone matters as much as timing. Compare two versions of the same reminder:

:::compare
left: Feels intrusive
right: Feels helpful
"We saw you looking at our smoked tea" | "What our smoked tea tastes like, and how to brew it"
Ten minutes after the visit | Four hours after the visit
After every visit | Once in two weeks at most
:::

### 3. Treat regulars and new shoppers differently at checkout

In this flow the fork matters more than the timing. A regular who forgot to finish needs only a link:

> Hi Omar, your breakfast tea is still in your cart. You can finish the order here.

A new shopper may first need an answer about shipping or returns:

:::email
from: Fernlea Tea
subject: Your smoked tea is still in your cart
Hi Hazel, you left a tin of our smoked tea at the checkout. It has a strong flavor, so it's reasonable to wonder whether you'll like it.
If you don't, you can send it back. Reply to this email if you have a question before you order.
button: Finish my order
pop: shield | The return policy comes first | It answers a new shopper's main worry
:::

The clothing brand minnow uses this split, according to [a Klaviyo customer story](https://klaviyo.com/au/customers/case-studies/minnow). Returning customers get a plain reminder, and new ones are shown the welcome discount they already had.

The same story describes a second useful rule. When someone in the welcome flow leaves a checkout, minnow pauses the welcome until the checkout emails are done. If your tool can't pause a flow, let the welcome skip anyone who started a checkout in the last two days.

In Claritia, the checkout flow starts when a Shopify checkout has been unfinished for an hour. Three conditions apply:

- The shopper must have typed an email address by then.
- It works for Shopify stores only, and the connection starts on Growth.
- If you also use Shopify's free reminder, switch one of the two off.

## Flows to send after the first order

These flows are for people who have already paid, so their job is to be useful at the right moment. Most of the work is getting the wait right.

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 4. First order | 2 hours | None | It's sent |
| 5. After delivery | Shipping time plus 1 day, then 12 more days | Has a problem been reported? A person checks this | Both emails are sent, or you take the customer out |
| 6. Time to reorder | Your usual gap, minus a week | Have they ordered since? | They order |

### 4. Send new customers one short note

One message is enough. The order confirmation already has the facts, so use this note to say what happens next and who to contact.

Start the flow from "new customer" and leave "order" alone. A flow that starts from every order welcomes your regulars again each time they buy, and a customer of three years will notice.

### 5. Count the days from delivery

Start the clock on the day the package arrives. Fernlea's orders take three days, which gives this timeline:

:::week
title: Hazel's first order, day by day
Day 0 | check | She pays for a tin of smoked tea | Flow 4 sends its note
Day 3 | home | The package arrives | No email
Day 4 | page | How to brew it | Flow 5, first email
Day 16 | star | How do you like it? | Flow 5, second email
:::

The brewing tips arrive while the tin is new. The review request waits until Hazel has had almost two weeks to form an opinion. Keep the first email practical:

:::email
from: Fernlea Tea
subject: How to brew your smoked tea
Hi Hazel, your tin should be with you by now. This tea is easy to brew too strong, so here is what we recommend.
Use one spoon for each cup and water just off the boil. Take the leaves out after three minutes, because by five it turns bitter.
It goes well with anything buttery.
button: See more ways to brew it
:::

Orders abroad take longer. If you ship overseas, give those customers a separate path with an extra week in it.

A customer whose jar arrived broken shouldn't be asked for five stars. Most email tools can't see that a complaint came in, so someone has to take that customer out of the flow. Write this step down for whoever answers your mail.

### 6. Check for a new order right before the reminder

Place the check immediately before the send: has this customer ordered since? People often restock early, and a reminder two days after they did makes the store look careless. A check at the start of the wait misses everyone who buys in between.

The remaining question is how long to wait.

### When to send a reorder email

Send it about a week before most people run out. You can estimate that from ten past customers:

1. Pick ten people who have ordered at least twice.
2. Count the days between their first and second order.
3. Write the numbers from shortest to longest, and find the middle.

These are Fernlea's ten:

**24, 31, 33, 38, 40, 42, 45, 52, 61, 90**

:::chart
title: Days before each of the ten bought tea again
unit:
Hazel: 24
Omar: 31
Priya: 33
Luke: 38
Mei: 40
Tom: 42
Ana: 45
Joel: 52
Ruth: 61
Bea: 90
:::

The middle falls between 40 and 42, so the usual gap is about 41 days. Take off a week, and the reminder goes out on day 34. By then three of the ten have already reordered, and the check removes them:

:::board
title: The reorder flow on day 34
columns: Customer | Ordered again? | What the flow does
Hazel | Yes, on day 24 | #Ends
Omar | Yes, on day 31 | #Ends
Priya | Yes, on day 33 | #Ends
Luke | Not yet | +Sends the reminder
Mei | Not yet | +Sends the reminder
pop: users | Seven of ten get the email | Three don't need it
:::

Use the middle value here, because one slow customer distorts the average. Bea's 90 days pull Fernlea's average up to about 46, and a reminder based on that number would reach many people after they had run out.

If your products last very different lengths of time, repeat this for each kind. At that point one wait for everyone stops working, and a tool like Klaviyo starts to earn its price.

***Pro tip:** Leave November and December orders out of your ten. Gifts are often bought close together, which can make the usual gap look shorter than it is for the rest of the year.*

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to get your reorder email written before your next customer runs out.

## Flows that bring customers back

The last two flows are for people who couldn't get what they wanted and people who stopped buying. Neither runs often in a small store, so set them up after the first six are steady.

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 7. Back in stock | None, send it at once | How many are left? | It's sold out again |
| 8. Gone silent | Twice your usual gap, then 10 days | One past order, or several? | They click, order or say goodbye |

### 7. Write to waiting shoppers in the order they asked

Speed matters in this flow, and so does fairness. Suppose Fernlea's smoked tea sold out, and 200 people asked to hear when it returned. Only 40 tins arrive:

:::stats
title: The day the smoked tea returns
200 | people are waiting
40 | tins arrived
60 | people get the first email
:::

Email the first 60 people who asked, then more the next day if any tins are left. If all 200 hear at once, most of them click through to a sold-out page for the second time.

Without a tool that sees your stock, you can run this flow by hand:

1. Put a [back-in-stock form](/templates/ecommerce-back-in-stock) on the sold-out page to collect addresses.
2. Count your stock when the delivery arrives.
3. Send the email yourself, starting with the oldest requests.

For a small store that sells out a few times a year, this is often enough.

### 8. Decide what silent means for your shop

Define "silent" by how often your customers normally buy. Fernlea's usual gap is 41 days, so a customer who has been away for 82 days is worth contacting. A mattress store would wait years.

The fork is how much history you share:

- **Several orders:** write warmly and mention what they used to buy.
- **One order in a sale:** keep it short, and give one reason to look again.

Omar has ordered five times, so his email can refer to that:

:::email
from: Fernlea Tea
subject: A spring blend for breakfast tea drinkers
Hi Omar, you've ordered our breakfast tea five times, so we thought you'd like to know about our spring blend. It's just as strong, with a little more citrus.
If you've changed what you drink in the morning, reply and tell us. We read every answer.
button: See the spring blend
:::

In Claritia you describe each group in a sentence, such as "ordered twice or more, nothing in 82 days," and new people join it automatically. Make a second group for people with one order, so each gets the right version.

## Flows to set up first

Start with the flows closest to a purchase. Building all eight at once takes a long time and makes mistakes hard to trace.

This order suits most stores:

1. **Left at checkout,** because those shoppers are closest to buying.
2. **First order and after delivery,** because every buyer passes through them.
3. **New subscriber,** once you're working on growing your list.
4. **Time to reorder,** if what you sell runs out.
5. **Gone silent,** after you have a year of orders to look at.
6. **Looked and left** and **back in stock** last, when the first flows are paying their way.

Adjust it to what you sell. A store with one large product, such as cribs, can drop the reorder flow. Fernlea moves that flow up a place, because its sales depend on the second tin:

:::steps
title: Fernlea's setup order
form | Left at checkout | Shopify can see it
heart | First order and after delivery | Every buyer gets these
cal | Time to reorder | Moved up, because tea runs out
mail | New subscriber | When list growth starts
users | Gone silent | After a year of orders
search | Looked and left, back in stock | Last, with a store tool
:::

One flow a week is a good pace. Build it, watch a few real customers go through it, then start the next.

For the words inside each email, our guide to [ecommerce email marketing](/blog/email-marketing-for-ecommerce) has seven of them written out in full.

## How to test ecommerce marketing automation

Test your flows by becoming a customer. Use an email address your store has never seen, buy something small, and refund it afterward.

| Step | What you do | What should happen |
|---|---|---|
| 1 | Sign up through your form | The welcome arrives within a few minutes |
| 2 | Start a checkout, type your email and close the tab | A reminder after about an hour, and the welcome holds back |
| 3 | Use the link in the reminder and pay | The second reminder never comes |
| 4 | Wait a few hours | One first-order note |
| 5 | Order again the next day | No second "welcome, new customer" |
| 6 | Unsubscribe | Marketing stops, and the shipping email still arrives |

Most problems appear in steps 3 and 5. If you only have time for part of the test, do those two. Here is how a failure looks when you write the results down:

:::board
title: Results of Fernlea's test order
columns: Test | What arrived | Result
Sign up | Welcome, after two minutes | +Pass
Leave a checkout | Reminder, after an hour | +Pass
Pay from the reminder | No second reminder | +Pass
Order again | Another new-customer note | -Fix
Unsubscribe | Shipping email only | +Pass
pop: bolt | Flow 4 starts from "order" | Change it to "new customer"
:::

While you test, open each message on your phone and check three things:

- Links go to the right product.
- The first name is filled in, and the greeting still works when it's missing.
- Replies go to an address that someone reads.

## Common problems with ecommerce marketing automation

A flow that passes its test can still go wrong later, because the store around it keeps changing. Watch for these five problems:

- **Two tools send the same reminder.** Shopify's email and your new one both go out. Step 2 of the test catches it.
- **The review request arrives before the package.** One slow week in the mail is enough. Add three days to flow 5 in December, and remove them in January.
- **A code gets shared.** If your welcome code appears on a coupon site, orders with it rise while sign-ups stay flat. An end date on each code limits the damage.
- **A flow links to something you no longer sell.** Check every link twice a year. The day the clocks change is an easy date to remember.
- **Refunds count as orders.** Someone who returned everything gets a reorder email. Ask your tool how it treats refunded orders, because tools differ.

A review once a month is enough. If one flow's orders rise or fall sharply in a week, open that flow first, because something in the store has probably changed.

Keep one page that lists every flow with its start, its waits and the date you last checked it. When a customer forwards an odd email, you can find the flow behind it in a minute. Fernlea's page could look like this:

:::board
title: Fernlea's list of flows
columns: Flow | Starts with | Waits | Last checked
Left at checkout | Unfinished checkout | 1 hour, then 22 hours | +May
First order | New customer | 2 hours | +May
Time to reorder | Order | 34 days | +May
New subscriber | Sign-up form | Now, day 2, day 6 | -October
pop: link | Check this one next | Its links may be out of date
:::

## How much does marketing automation for ecommerce cost?

A store of Fernlea's size pays between about $7 and $100 a month. Newsletters make up most of the emails, so the flows themselves add little.

Suppose Fernlea sends three newsletters a month to its 5,000 people. That is 15,000 emails. The flows add these, using illustrative numbers:

| Flow | People a month | Emails each | Total |
|---|---|---|---|
| New subscriber | 150 | 3 | 450 |
| Left at checkout | 90 | 1 or 2 | 150 |
| First order | 110 | 1 | 110 |
| After delivery | 260 | 2 | 520 |
| Time to reorder | 180 | 1 | 180 |
| Gone silent | 120 | 2 | 240 |
| **All flows** | | | **1,650** |

The total is 16,650 emails a month. This is what each tool charges for that, billed monthly and read on December 22, 2026:

| Tool | Monthly cost | How many of the 8 |
|---|---|---|
| [Shopify Messaging](https://www.shopify.com/email-marketing) | About $7 | It has welcome, upsell and win-back templates, custom workflows and free checkout emails |
| [Claritia](/pricing) | $59 | Six on Shopify, plus posts, forms and pages |
| [Omnisend](https://www.omnisend.com/pricing/) Standard | $81 | The order and checkout flows on many store builders; texts are on Pro at $90 |
| [Klaviyo](https://www.klaviyo.com/pricing) Email | $100 | All eight, with texts billed on top |

:::chart
title: Fernlea's monthly bill with each tool
pick: Claritia Growth
Shopify Messaging: 7
Claritia Growth: 59
Omnisend Standard: 81
Klaviyo Email: 100
:::

The right choice depends on what flows do for your store:

- **You run Shopify on a tight budget:** choose Shopify Messaging. It's the store builder's own email tool, so it's already in your admin, and nothing here comes close to $7.
- **Your store isn't on Shopify:** choose Omnisend. It's an email, text and web push tool for online stores, and it covers the checkout and order flows.
- **Flows bring in a large share of your sales:** choose Klaviyo, an email and text marketing platform built around customer data. It costs $41 a month more than Claritia here, and that pays for flows 2 and 7 and much finer control.
- **Flows are only part of your work:** consider Claritia, an agentic marketing platform that also handles launches and social posts.

[![Klaviyo's homepage for online stores and consumer brands](/assets/blog/tools/klaviyo.webp)](https://www.klaviyo.com/)

If you choose Klaviyo, watch its contact count as you grow. Our [Klaviyo pricing guide](/blog/klaviyo-pricing) shows where the bill tends to rise.

[Claritia](/solutions/ecommerce) is our own product. It runs email flows, social posts, forms and campaigns from one place, and it suits small teams that pack the orders and write the emails too.

After you connect [Shopify](/integrations/shopify), you describe a flow in a sentence. Claritia drafts the steps and the emails, and an owner approves them before the flow goes live. This one starts with a new customer:

![A Claritia workflow that begins with a new Shopify customer and sends three emails](/assets/blog/ui/ui-email-workflow.webp)

The same tool can then write the launch email, the Instagram posts and the page for Fernlea's spring blend. The store connection starts on Growth, so use the trial for drafting. Texts work through your own Twilio account.

## FAQs about marketing automation for ecommerce

### What is marketing automation for ecommerce?

It's software that reacts to what shoppers do. Someone joins your list, leaves a checkout or places an order, and the right message follows without anyone sending it by hand.

### Which ecommerce flow makes the most money?

It varies by store. The checkout reminder is a sensible first choice, because those shoppers had already picked something. Compare the orders from each flow after two months, and give your time to the one that is ahead.

### Can Claritia send browse abandonment emails?

No. Claritia has no trigger for people who only viewed a product. Klaviyo does, so choose it if browsing emails are important to you.

### Does Claritia work with WooCommerce or Wix?

Only in part. Its forms work on many kinds of websites, so you can run flow 1, and a Stripe payment can start an order flow. The checkout trigger is for Shopify only. For cart reminders on WooCommerce, BigCommerce or Wix, look at Omnisend.

### How many ecommerce flows should a small store have?

Three complete flows are worth more than eight unfinished ones. Checkout, first order and after delivery are a strong set for the first few months.

### Do ecommerce flows replace newsletters?

No, you need both. Flows respond to something one person did, and a newsletter shares your news with everyone. Someone in the middle of a checkout flow can skip that week's newsletter.

## Get started with Claritia

A few well-timed flows, with waits based on your own orders, will do more for your store than a long list of half-tested ones.

Start with the timing. Find ten customers who have ordered twice, write down the days between their orders, and circle the middle of the list. That number sets the wait for flows 6 and 8, and it takes about fifteen minutes to find.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, and start by drafting the emails for your two order flows.

Once your store is connected and the first flow is live, place the test order. It shows you exactly what your next customer will receive.
