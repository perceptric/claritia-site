---
title: Marketing Automation for Ecommerce: 8 Flows to Set Up (2027)
description: Eight marketing automation flows for ecommerce with the waits, forks and stop rules for each, plus which ones need Klaviyo or Omnisend and what they cost.
category: Workflows
kind: workflow
date: 2027-02-01
---

Marketing automation for ecommerce is software that sends a message when a shopper does something, such as joining your list, leaving a checkout or placing an order. You set the rules once, and the software applies them to every shopper.

For a small store, the benefit is timing. A new customer has questions on the day the package arrives, and someone who buys coffee or tea needs more of it a few weeks later. You know this, but you can't check every order every morning and write to the right people by hand. Automation does the checking for you.

The difficulty is knowing what to set up. The tools advertise dozens of automations, and store owners often choose one before they've decided what they need from it. Some pay for a large tool and use a small part of it. Others choose a small tool, and later find that it can't see the one thing their most important message depends on.

This guide covers eight automations that suit most online stores. For each one, it explains when the message should go out, who should get a different version and when it should stop. It then shows how to work out the timing from your own past orders, which ones to set up first, how to test them, and what the tools cost.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have your welcome flow and first-order email drafted this week.

## Key takeaways

- Most tools can run automations based on sign-ups, checkouts and orders. In Claritia the checkout flow needs a Shopify store, and order flows can start from Shopify or a Stripe payment.
- Choose Klaviyo if you want to write to people who looked at a product and left, or to send automatic back-in-stock alerts.
- Look at Omnisend first if your store runs on WooCommerce, BigCommerce or Wix.
- Base your waiting times on your own order dates. Ten past customers are enough for a first estimate.
- Check Shopify's built-in tool before you shop around. It handles several of these automations for very little money.

## The 8 best marketing automation flows for ecommerce

Most email tools call an automation a **flow**. A flow is a short set of messages that starts when something happens, waits, sends an email, and ends. You can only run it if your tool can see the thing that starts it. A tool that isn't connected to your checkout, for example, has no way of knowing that someone just left without paying.

This is why the column "Your tool has to see" matters more than any other in this table:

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

Six of the eight use information that every store already has: who signed up, who started a checkout and who ordered. The other two, numbers 2 and 7, need a tool that also follows which products people view or how many you have in stock. If you don't need those two, you have many more tools to choose from.

Klaviyo's help pages explain how it [tracks the products people view](https://help.klaviyo.com/hc/en-us/articles/115005080407) on a Shopify store. Omnisend's pricing page mentions ready-made flows for welcome, cart and after-purchase, and groups based on shopping behavior. It doesn't mention product views or stock alerts, so ask before you sign up for either.

### The three settings every flow needs

We'll use one example through this guide. Fernlea Tea is an illustrative store on Shopify that sells loose-leaf tea and tea bags to about 5,000 people. Tea works well as an example because customers finish it and buy again.

Every flow in this guide has the same three settings. The **wait** is how long the flow pauses before it sends something. The **fork** is a question that divides people, so that each group gets a message that fits. The **end** is what makes the flow stop. Here they are for the flow that reminds Fernlea's customers to order more tea:

:::board
title: Three settings for the reorder flow
columns: Setting | The question it answers | Fernlea's setting
Wait | How long before the message goes out? | #34 days after an order
Fork | What sends people down different paths? | #Ordered since then?
End | When does the flow stop? | #When the customer orders
pop: flag | The end protects your customers | Nobody gets a message that no longer fits
:::

Decide on these three before you write any emails. A customer who ordered tea yesterday doesn't want a reminder to buy tea, and it makes no difference how well the reminder is written. The settings decide whether a message is welcome, and the words can only improve one that already is.

## Flows to send before the first order

The first three flows are for people who are interested but haven't paid yet. These are the easiest to overdo. Someone who has looked at a product or left an address hasn't agreed to much, and a long series of emails can put them off before they've bought anything. So each of these flows ends early:

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 1. New subscriber | Now, day 2, day 6 | Did they say loose leaf or bags? | They order |
| 2. Looked and left | 4 hours, then nothing for 14 days | Have they ordered before? | They open a checkout |
| 3. Left at checkout | 1 hour, then 22 hours | New customer or regular? | They order, or it's been two days |

### 1. Welcome new subscribers

A welcome flow introduces your store to someone who has just joined your list. The usual problem is that you know nothing about that person except an email address, so everyone gets the same introduction. Fernlea would end up sending advice about teapots to someone who drops a tea bag in a mug at work.

One question on the sign-up form solves this. It should be easy to answer, and the answer should change what you send:

:::form
title: Get tea notes from Fernlea
text: Three emails a month, chosen by how you make your tea.
Your email | hazel@example.com
How do you make your tea? | *Loose leaf, in a pot* / Bags, in a mug / A bit of both
button: Sign me up
:::

The welcome itself can be three emails, each with one job. The first says hello, the second helps the reader choose, and the third deals with the last practical worry before an order, which is usually shipping or returns. The answer on the form changes the first two:

:::board
title: One answer, two paths
columns: When | Loose leaf, in a pot | Bags, in a mug
Now | Hello, and three loose teas to try first | Hello, and three boxes of bags to try first
Day 2 | Which loose teas are mild or strong | Which bags are mild or strong
Day 6 | Shipping and returns | The same email
pop: flow | Hazel takes the first path | People who chose both do too
:::

Fernlea writes five emails in total and every subscriber receives three. The last one is the same for everyone, because shipping doesn't depend on how you make tea.

If someone orders on the first day, this flow should end. That person no longer needs help choosing, and the first-order flow takes over from there.

### 2. Follow up on a product someone viewed

This flow writes to someone who looked at a product and left without starting a checkout. It can bring people back, but it needs the most care of the eight. The shopper didn't give you anything or ask you for anything. They only looked, and an email that arrives a few minutes later tells them that they were being watched.

Three rules keep it acceptable:

- **Wait until the visit is clearly over.** Four hours is a reasonable start.
- **Look for repeated interest.** Someone who has viewed the same product twice is probably considering it. A single view may have been an accident.
- **Leave a long gap.** Don't send another for at least two weeks.

The wording matters too. The email should be about the product, and it should tell the reader something that would help them decide. Compare two versions of the same reminder:

:::compare
left: Feels intrusive
right: Feels helpful
"We saw you looking at our smoked tea" | "What our smoked tea tastes like, and how to brew it"
Ten minutes after the visit | Four hours after the visit
After every visit | Once in two weeks at most
:::

The version on the right would be worth reading even if the shopper had never visited the product page. That's a good test for this flow. If the email only makes sense because you were watching, rewrite it.

### 3. Bring people back to an unfinished checkout

Someone who started a checkout is much closer to buying than someone who only looked, so most stores get this flow running first. The timing is simple: one message after an hour, for people who were interrupted, and another about 22 hours later. What makes the difference is the fork, because two kinds of people leave a checkout.

The first kind has bought from you before. They know what your tea is like and how your shipping works. Something interrupted them, and all they need is a way back:

> Hi Omar, your breakfast tea is still in your cart. You can finish the order here.

The second kind has never ordered. They may have stopped because they weren't sure about something, and a link alone won't change that. Their version should answer the likely question before it asks them to finish:

:::email
from: Fernlea Tea
subject: Your smoked tea is still in your cart
Hi Hazel, you left a tin of our smoked tea at the checkout. It has a strong flavor, so it's reasonable to wonder whether you'll like it.
If you don't, you can send it back. Reply to this email if you have a question before you order.
button: Finish my order
pop: shield | The return policy comes first | It answers a new shopper's main worry
:::

The clothing brand minnow divides its shoppers this way, according to [a Klaviyo customer story](https://klaviyo.com/au/customers/case-studies/minnow). Returning customers get a plain reminder, and new ones are shown the welcome discount they already had.

The same story describes another useful rule. A new subscriber who leaves a checkout is in two flows at once, and could receive a welcome email and a checkout reminder on the same day. When this happens, minnow pauses the welcome until the checkout emails are done. If your tool can't pause a flow, let the welcome skip anyone who started a checkout in the last two days.

In Claritia, this flow starts when a Shopify checkout has been unfinished for an hour. There are three conditions. The shopper must have typed an email address by then, or there's nobody to write to. It works for Shopify stores only, and the connection starts on the Growth plan. And if you already use Shopify's own free reminder, switch one of the two off, so that shoppers don't get both.

## Flows to send after the first order

The next three flows are for people who have already paid. Many stores stop writing at this point, or send only a receipt. But a new customer is waiting for a package and pays attention to your emails, so this is a good time to be useful to them. Most of the work here is getting the wait right:

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 4. First order | 2 hours | None | It's sent |
| 5. After delivery | Shipping time plus 1 day, then 12 more days | Has a problem been reported? A person checks this | Both emails are sent, or you take the customer out |
| 6. Time to reorder | Your usual gap, minus a week | Have they ordered since? | They order |

### 4. Thank first-time customers

One short email is enough here. The order confirmation already lists the products and the price, so this note should cover what the confirmation leaves out: what happens next, when the package should arrive, and who to contact if something goes wrong.

Pay attention to what starts the flow. Most tools let you choose between "new customer" and "order", and the two sound alike. If you choose "order", the flow starts every time anyone buys. A customer who has been ordering for three years gets an email that welcomes them to the store, and it tells them that you haven't noticed them. Choose "new customer".

### 5. Help customers use what they bought

This flow has two emails. The first explains how to use the product, and the second asks for a review. Both depend on the customer having the product in their hands, so count the days from delivery and not from the order. Fernlea's orders take three days to arrive, which gives this timeline:

:::week
title: Hazel's first order, day by day
Day 0 | check | She pays for a tin of smoked tea | Flow 4 sends its note
Day 3 | home | The package arrives | No email
Day 4 | page | How to brew it | Flow 5, first email
Day 16 | star | How do you like it? | Flow 5, second email
:::

The brewing tips arrive the day after the tin does, when Hazel is most likely to need them. The review request waits almost two weeks, so she has time to form an opinion. If Fernlea had counted from the order and chosen two days, Hazel would have received brewing tips for tea she didn't have yet.

Keep the first email practical. It should help the customer get a good result the first time:

:::email
from: Fernlea Tea
subject: How to brew your smoked tea
Hi Hazel, your tin should be with you by now. This tea is easy to brew too strong, so here is what we recommend.
Use one spoon for each cup and water just off the boil. Take the leaves out after three minutes, because by five it turns bitter.
It goes well with anything buttery.
button: See more ways to brew it
:::

This also protects the store. Someone who brews the tea for too long and finds it bitter will probably blame the tea, and the review will say so.

Two situations need extra care. Orders abroad take longer, so if you ship overseas, give those customers a separate path with an extra week in it. The other is a customer whose jar arrived broken, who shouldn't be asked for five stars. Most email tools can't see that a complaint came in, so someone has to take that customer out of the flow. Write this step down for whoever answers your mail.

### 6. Remind customers to reorder

If you sell something that runs out, this flow writes to customers shortly before they need more. It's helpful to them, because they don't have to remember, and it brings a second order to the store.

It has one common fault. People often restock early, and a reminder that arrives two days after a new order makes the store look careless. The way to avoid it is to ask "Has this customer ordered since?" at the right moment. Some stores check at the beginning of the wait, when the answer is always no. Place the check immediately before the email goes out, and it will catch everyone who bought in between.

The other question is how long the wait should be, and you can answer that from your own orders.

### How to work out when to send a reorder email

The email should arrive about a week before most people run out. That gives them time to order and receive the package. You can't see how much tea is left in someone's tin, but you can see how long people usually take to order again. Ten past customers are enough for a first estimate:

1. Pick ten people who have ordered at least twice.
2. Count the days between their first and second order.
3. Write the numbers from shortest to longest, and find the middle.

These are Fernlea's ten customers:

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

With ten numbers, the middle falls between the fifth and the sixth, which are 40 and 42. So the usual gap is about 41 days. Take off a week, and the reminder goes out on day 34. By then, three of the ten have already ordered again, and the check removes them:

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

You may be tempted to use the average, since it's easier to calculate. The trouble is that one slow customer can change it. Bea took 90 days, and she alone pulls Fernlea's average up to about 46. A wait based on that number would be five days longer, and more people would have run out or bought tea somewhere else by the time the email arrived. The middle value isn't affected by one unusual customer.

Leave November and December orders out of your ten as well. Gifts are often bought close together, which can make the usual gap look shorter than it is for the rest of the year.

This method gives you one wait for everyone, which is fine when your products last about the same time. If you sell both a small tin that lasts three weeks and a large bag that lasts four months, repeat the calculation for each. A tool like Klaviyo becomes more useful at that point, because it can give each product its own timing.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to get your reorder email written before your next customer runs out.

## Flows that bring customers back

The last two flows are for people who couldn't get what they wanted and people who have stopped buying. In a small store neither one runs often, so they can wait until the first six are working.

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 7. Back in stock | None, send it at once | How many are left? | It's sold out again |
| 8. Gone silent | Twice your usual gap, then 10 days | One past order, or several? | They click, order or say goodbye |

### 7. Tell people when a product is back

When a product sells out, some shoppers will leave an address and ask to hear when it returns. These are some of the easiest sales a store can make, because the person has already decided. The risk is in writing to too many people at once. Suppose Fernlea's smoked tea sold out, and 200 people asked to be told. When the delivery comes, it holds only 40 tins:

:::stats
title: The day the smoked tea returns
200 | people are waiting
40 | tins arrived
60 | people get the first email
:::

If all 200 people hear at the same moment, 40 of them can buy a tin, and the other 160 may click through to a page that says "sold out" for the second time. That is worse than no email. So Fernlea writes to the first 60 people who asked. Not all of them will still want the tea, which is why the number is a little higher than the stock. If any tins are left the next day, it writes to the next group.

To do this automatically, your tool has to see your stock levels. Without one, you can run it by hand:

1. Put a [back-in-stock form](/templates/ecommerce-back-in-stock) on the sold-out page to collect addresses.
2. Count your stock when the delivery arrives.
3. Send the email yourself, starting with the oldest requests.

For a small store that sells out a few times a year, this is often enough, and it's not a reason to pay for a larger tool.

### 8. Write to customers who have gone silent

This flow contacts people who used to buy and have stopped. Many stores choose a round number for it, such as 90 days, but the right number depends on what you sell. Someone who hasn't bought tea for three months has probably found another shop. Someone who bought a mattress three months ago won't need another one for years.

So define "silent" by how often your own customers normally buy. Fernlea's usual gap is 41 days. A customer who has been away for twice as long, 82 days, has missed an order they would normally have made, and it makes sense to write.

What you say depends on how well you know the person:

- **Several orders:** write warmly and mention what they used to buy.
- **One order in a sale:** keep it short, and give one reason to look again. This person may have come for the price alone.

Omar has ordered five times, so his email can refer to that:

:::email
from: Fernlea Tea
subject: A spring blend for breakfast tea drinkers
Hi Omar, you've ordered our breakfast tea five times, so we thought you'd like to know about our spring blend. It's just as strong, with a little more citrus.
If you've changed what you drink in the morning, reply and tell us. We read every answer.
button: See the spring blend
:::

The email gives him a reason to come back that fits what he likes, and it also asks what changed. If several regulars reply with the same answer, Fernlea has learned something it couldn't see in its orders.

In Claritia you describe each group in a sentence, such as "ordered twice or more, nothing in 82 days," and new people join it automatically. Make a second group for people with one order, so each gets the right version.

## Which flows should you set up first?

Start with the flows closest to a purchase, because they reach people who have already shown that they want to buy. Setting up all eight at once takes a long time, and it also makes mistakes hard to trace. If a customer receives two emails on the same day, and eight new flows are running, you'll have to look through all of them to find the cause.

This order suits most stores:

1. **Left at checkout,** because those shoppers are closest to buying.
2. **First order and after delivery,** because every buyer passes through them.
3. **New subscriber,** once you're working on growing your list.
4. **Time to reorder,** if what you sell runs out.
5. **Gone silent,** after you have a year of orders to look at.
6. **Looked and left** and **back in stock** last, when the first flows are paying their way.

Adjust it to what you sell. A store with one large product, such as cribs, can leave out the reorder flow, since few people buy a second one. Fernlea does the opposite and moves that flow up a place, because its sales depend on the second tin:

:::steps
title: Fernlea's setup order
form | Left at checkout | Shopify can see it
heart | First order and after delivery | Every buyer gets these
cal | Time to reorder | Moved up, because tea runs out
mail | New subscriber | When list growth starts
users | Gone silent | After a year of orders
search | Looked and left, back in stock | Last, with a store tool
:::

One flow a week is a good pace. Build it, watch a few real customers go through it, and start the next one when you're satisfied.

This guide is about when to send and who to send to. For the words inside each email, our guide to [ecommerce email marketing](/blog/email-marketing-for-ecommerce) has seven of them written out in full.

## How to test your flows

The best way to test a flow is to go through it as a customer. A preview shows you what an email looks like, but it can't show you whether the email arrives at the right time, or stops when it should. Use an email address your store has never seen, buy something small, and refund it afterward.

| Step | What you do | What should happen |
|---|---|---|
| 1 | Sign up through your form | The welcome arrives within a few minutes |
| 2 | Start a checkout, type your email and close the tab | A reminder after about an hour, and the welcome holds back |
| 3 | Use the link in the reminder and pay | The second reminder never comes |
| 4 | Wait a few hours | One first-order note |
| 5 | Order again the next day | No second "welcome, new customer" |
| 6 | Unsubscribe | Marketing stops, and the shipping email still arrives |

Steps 3 and 5 find the most problems, because both check that something *doesn't* arrive. It's easy to notice a missing email and much harder to notice one that shouldn't be there. If you only have time for part of the test, do those two.

Write the results down as you go. A failure then points to its own cause:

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

This is the fault described under the first-order flow. Fernlea chose the wrong starting point, and one test order was enough to find it before any regular customer did.

While you test, open each message on your phone and check three more things:

- Links go to the right product.
- The first name is filled in, and the greeting still works when it's missing.
- Replies go to an address that someone reads.

## What can go wrong later

A flow that passes its test can still fail months later. The flow itself hasn't changed, but the store around it has: products are discontinued, the mail slows down, someone turns on another app. These are the problems to watch for:

- **Two tools send the same reminder.** Shopify's email and your new one both go out. Step 2 of the test catches it.
- **The review request arrives before the package.** One slow week in the mail is enough. Add three days to flow 5 in December, and remove them in January.
- **A code gets shared.** If your welcome code appears on a coupon site, orders with it rise while sign-ups stay flat. An end date on each code limits the damage.
- **A flow links to something you no longer sell.** Check every link twice a year. The day the clocks change is an easy date to remember.
- **Refunds count as orders.** Someone who returned everything gets a reorder email. Ask your tool how it treats refunded orders, because tools differ.

You don't need to watch the flows every day. Look at them once a month, and compare the orders each one brought with the month before. If a number has risen or fallen sharply, open that flow first, because something in the store has probably changed.

It also helps to keep one page that lists every flow with its start, its waits and the date you last checked it. When a customer forwards an odd email and asks why they got it, you can find the flow behind it in a minute. Fernlea's page could look like this:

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

A store of Fernlea's size pays between about $7 and $100 a month. The range is wide because the tools charge for different things. Shopify and Claritia charge for the emails you send, while Omnisend and Klaviyo charge for the number of people on your list. To compare them, you need both numbers.

Fernlea has 5,000 people on its list and sends them three newsletters a month, which makes 15,000 emails. The flows add these, using illustrative numbers:

| Flow | People a month | Emails each | Total |
|---|---|---|---|
| New subscriber | 150 | 3 | 450 |
| Left at checkout | 90 | 1 or 2 | 150 |
| First order | 110 | 1 | 110 |
| After delivery | 260 | 2 | 520 |
| Time to reorder | 180 | 1 | 180 |
| Gone silent | 120 | 2 | 240 |
| **All flows** | | | **1,650** |

All six flows together send 1,650 emails, about a tenth of what the newsletters send. This is worth knowing before you hesitate over adding another flow. Flows reach a few people at a time, so they add little to the bill, and the newsletters decide most of it.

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

### Which tool should you choose?

The cheapest tool isn't always the best value, because a flow that brings in orders can pay for a higher price. It depends on what flows do for your store:

- **You run Shopify on a tight budget:** choose Shopify Messaging. It's the store builder's own email tool, so it's already in your admin, and nothing here comes close to $7.
- **Your store isn't on Shopify:** choose Omnisend. It's an email, text and web push tool for online stores, and it covers the checkout and order flows.
- **Flows bring in a large share of your sales:** choose Klaviyo, an email and text marketing platform built around customer data. It costs $41 a month more than Claritia here, and that pays for flows 2 and 7 and much finer control.
- **Flows are only part of your work:** consider Claritia, an agentic marketing platform that also handles launches and social posts.

[![Klaviyo's homepage for online stores and consumer brands](/assets/blog/tools/klaviyo.webp)](https://www.klaviyo.com/)

If you choose Klaviyo, watch its contact count as you grow, because the price follows it. Our [Klaviyo pricing guide](/blog/klaviyo-pricing) shows where the bill tends to rise.

## How to set up ecommerce flows with Claritia

[Claritia](/solutions/ecommerce) is our own product. It runs email flows, social posts, forms and campaigns from one place, and it suits small teams that pack the orders and write the emails too.

In most tools you build a flow by placing each step on a diagram, and then you write each email. In Claritia, after you connect [Shopify](/integrations/shopify), you describe the flow in a sentence. It drafts the steps and the emails, and an owner approves them before anything goes live. This one starts with a new customer:

![A Claritia workflow that begins with a new Shopify customer and sends three emails](/assets/blog/ui/ui-email-workflow.webp)

You still make the decisions from this guide, such as the wait, the fork and the end. Claritia does the building and the first draft. The same tool can then write the launch email, the Instagram posts and the page for Fernlea's spring blend.

It has limits that matter to a store. It can't see product views or stock levels, so flow 2 isn't possible and flow 7 has to be sent by hand. The store connection starts on Growth, so use the trial for drafting. Texts work through your own Twilio account.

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

A few flows with the right timing will do more for your store than a long list of half-tested ones, and the timing comes from your own orders. So begin there. Find ten customers who have ordered twice, write down the days between their orders, and circle the middle of the list. That number sets the wait for flows 6 and 8.

Then set up the checkout reminder, and place a test order before you build the next one. The test shows you exactly what your next customer will receive.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, and start by drafting the emails for your two order flows.
