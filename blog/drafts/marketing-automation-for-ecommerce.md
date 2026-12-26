---
title: Marketing Automation for Ecommerce: 8 Flows to Set Up (2027)
description: Eight marketing automation flows for ecommerce with the waits, forks and stop rules for each, plus which ones need Klaviyo or Omnisend and what they cost.
category: Workflows
kind: workflow
date: 2027-02-01
---

Eight flows cover nearly everything an online store can hand over to software, and six of them run on information you already have: who signed up, who started a checkout and who ordered. The other two need a tool that watches your shop floor, so it knows what people looked at and what's back on the shelf.

That split is the most useful thing to know before you pay for anything. Below you'll find the settings for all eight, a way to work out your own waiting times from past orders, and a test you can run with one real purchase.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to have your first order flow drafted this week, ready for your Shopify store.

## Key takeaways

- Flows built on sign-ups, checkouts and orders work with most tools. In Claritia the checkout and order flows need a Shopify store.
- For "looked at a product and left" or automatic back-in-stock alerts, choose Klaviyo.
- If your store runs on WooCommerce, BigCommerce or Wix, look at Omnisend first.
- Take your waits from your own order dates. Ten past customers are enough for a first guess.
- Shopify's built-in tool can handle several of these for very little money, so check it before you shop around.

## What are the 8 best marketing automation flows for ecommerce?

A **flow** is a short set of automatic messages with a starting point, some waiting and an end. What decides whether you can run one is the middle column here.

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

Klaviyo's help pages explain how it [tracks the products people view](https://help.klaviyo.com/hc/en-us/articles/115005080407) on a Shopify store. Omnisend's pricing page mentions ready-made flows for welcome, cart and after-purchase, and groups based on shopping behavior. It doesn't mention product views or stock alerts, so ask before you sign up for either of those.

Our example store is Fernlea Tea, an imaginary shop that sells loose-leaf tea on Shopify to about 5,000 people. Tea suits this well, because it runs out.

## Which ecommerce flows should you send before the first order?

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 1. New subscriber | Now, day 2, day 6 | Did they say loose leaf or bags? | They order |
| 2. Looked and left | 4 hours, then nothing for 14 days | Have they ordered before? | They open a checkout |
| 3. Left at checkout | 1 hour, then 22 hours | New customer or regular? | They order, or it's been two days |

**1. New subscriber.** Ask one question on the form and use the answer as your fork. It means Fernlea never sends teapot tips to someone who drinks from a mug at a desk. If the person orders on day one, end this flow, because the next one takes over from there.

**2. Looked and left.** This is the flow people worry feels creepy, and the settings are what keep it polite. Wait until the visit is clearly over. Only send it if they looked at the same product twice, and hold off for two weeks before you ever do it again. A shopper who's just glancing around shouldn't be followed home.

**3. Left at checkout.** The fork matters more than the timing. A regular who forgot to finish needs a link and nothing else. A new shopper may need an answer about shipping or returns. The clothing brand minnow uses this split, according to [a Klaviyo customer story](https://klaviyo.com/au/customers/case-studies/minnow): returning customers get a plain reminder, and new ones are shown the welcome discount they already had.

That story has another idea worth borrowing. When someone is in the welcome flow and leaves a checkout, minnow pauses the welcome until the checkout emails are done. If your tool can't pause, let the welcome skip anyone who started a checkout in the last two days.

In Claritia, the checkout flow begins once a Shopify checkout has sat unfinished for an hour. The shopper has to have typed an email address by then. If you also use Shopify's own free reminder, keep only one of the two switched on.

## Which ecommerce flows should you send after the first order?

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 4. First order | 2 hours | None | It's sent |
| 5. After delivery | Shipping time plus 1 day, then 12 more days | Did they write in with a problem? | They reply, or it's been sent |
| 6. Time to reorder | Your usual gap, minus a week | Have they ordered since? | They order |

**4. First order.** One message is enough. The order confirmation has the facts, so this one can say what happens next and who to write to. Start it from "new customer" and leave "order" alone here, or your regulars will be welcomed again every month.

**5. After delivery.** Count from the day it arrives. If Fernlea ships in three days, the brewing tips go out on day four and the review request on day 16. Orders abroad take longer, so if you ship overseas, give those customers a separate path with an extra week in it.

Someone with a broken jar shouldn't be asked for five stars. Most email tools can't see that a complaint came in, which means a person has to take that customer out of the flow. It helps to write this down for whoever answers your mail.

**6. Time to reorder.** Put the check right before the send: have they ordered since? People often restock early, and a reminder two days after they've done it makes the shop look forgetful. The next section shows how to choose the wait.

![A Claritia workflow that begins with a new Shopify customer and sends three emails](/assets/blog/ui/ui-email-workflow.webp)

*The first-order flow and two follow-ups, set out in Claritia. Northwind Coffee is a sample brand.*

### When should you send a reorder email?

You don't need a data team for this one. Pick ten people who've ordered at least twice, and count the days between their first and second order. Here are Fernlea's, from shortest to longest:

**24, 31, 33, 38, 40, 42, 45, 52, 61, 90**

The middle of the list falls between 40 and 42, so the usual gap is about 41 days. Take off a week, and the reminder goes out on day 34. Three of the ten had already reordered by then, and the check catches them. The other seven get the note while there's still some tea in the tin.

Use the middle value here. The average is about 46 days, because one slow drinker at 90 days drags it up, and by then many people would have run out.

If you sell things that last very different lengths of time, do this for each kind. That's also the point where one wait for everybody stops working, and a tool like Klaviyo starts to earn its price.

## Which ecommerce flows bring customers back?

| Flow | Waits | The fork | It ends when |
|---|---|---|---|
| 7. Back in stock | None, send it at once | How many are left? | It's sold out again |
| 8. Gone silent | Twice your usual gap, then 10 days | One past order, or several? | They click, order or say goodbye |

**7. Back in stock.** Speed helps, and so does being fair. If 200 people are waiting for 40 tins, write to the first 60 who asked, then to more the next day if any are left.

Without a tool that sees your stock, you can still do a manual version. Put a [back-in-stock form](/templates/ecommerce-back-in-stock) on the sold-out page to collect addresses. When the delivery lands, someone presses send. For a small shop with a few sell-outs a year, that's often plenty.

**8. Gone silent.** "Silent" depends on what you sell. With Fernlea's 41-day gap, a customer who's been away for 82 days is worth a note. A mattress shop would wait years. Give someone who's ordered five times a warmer message than a person who bought once in a sale, since they've earned it.

In Claritia you describe that group in a sentence, such as "ordered twice or more, nothing in 82 days," and new people join it on their own.

## Which ecommerce flows should you set up first?

Building all eight at once is a lot, and it makes mistakes hard to trace. A calmer order for most stores looks like this:

1. **Left at checkout,** because those people are closest to buying.
2. **First order and after delivery,** since everyone who buys passes through them.
3. **New subscriber,** once you're putting effort into growing your list.
4. **Time to reorder,** if what you sell runs out.
5. **Gone silent,** after you have a year of orders to look at.
6. **Looked and left** and **back in stock** last, when the first ones have shown they're paying their way.

For the words inside each email, our guide to [ecommerce email marketing](/blog/email-marketing-for-ecommerce) has seven of them written out.

## How to test ecommerce marketing automation

Use an address your store has never seen, and buy something small. You can refund it afterward.

| Step | What you do | What should happen |
|---|---|---|
| 1 | Sign up through your form | The welcome arrives within a few minutes |
| 2 | Start a checkout, type your email and close the tab | A reminder after about an hour, and the welcome holds back |
| 3 | Use the link in the reminder and pay | The second reminder never comes |
| 4 | Wait a few hours | One first-order note |
| 5 | Order again the next day | No second "welcome, new customer" |
| 6 | Unsubscribe | Marketing stops, and the shipping email still arrives |

Steps 3 and 5 are where problems tend to show up. If you only have ten minutes, do those two.

## What are common problems with ecommerce marketing automation?

- **Two tools send the same reminder.** Shopify's email and your new one both go out. You'd spot it in step 2.
- **The review request beats the parcel.** A slow week at the post office is enough. Add three days to flow 5 in December and take them off again in January.
- **A code gets shared around.** If your welcome code turns up on a coupon site, orders with it will jump while sign-ups stay flat. Give each code an end date.
- **A flow links to something you no longer sell.** Check every link twice a year, on the same day you change your clocks.
- **Refunds count as orders.** Someone who sent everything back gets a cheerful reorder note. Ask your tool how it treats refunded orders, because they vary.

## How much does marketing automation for ecommerce cost?

Say Fernlea sends three newsletters a month. Its flows add the following, with made-up but realistic numbers.

| Flow | People a month | Emails each | Total |
|---|---|---|---|
| New subscriber | 150 | 3 | 450 |
| Left at checkout | 90 | 1 or 2 | 150 |
| First order | 110 | 1 | 110 |
| After delivery | 260 | 2 | 520 |
| Time to reorder | 180 | 1 | 180 |
| Gone silent | 120 | 2 | 240 |
| **All flows** | | | **1,650** |

With 15,000 newsletter emails, that's 16,650 a month. Here's what each tool charges for it, billed monthly and read on December 22, 2026.

| Tool | Monthly cost | How many of the 8 |
|---|---|---|
| [Shopify Messaging](https://www.shopify.com/email-marketing) | About $7 | It has welcome, upsell and win-back templates, custom workflows and free checkout emails |
| [Claritia](/pricing) | $59 | Six on Shopify, plus posts, forms and pages |
| [Omnisend](https://www.omnisend.com/pricing/) Standard | $81 | The order and checkout flows on many store builders; texts are on Pro at $90 |
| [Klaviyo](https://www.klaviyo.com/pricing) Email | $100 | All eight, with texts billed on top |

[![Klaviyo's homepage for online stores and consumer brands](/assets/blog/tools/klaviyo.webp)](https://www.klaviyo.com/)

If you run Shopify and money is tight, begin with Shopify's own tool. If flows bring in a big share of your sales, Klaviyo's extra $41 a month over Claritia buys flows 2 and 7 and much finer control. Keep an eye on its contact count as you grow, though. Our [Klaviyo pricing guide](/blog/klaviyo-pricing) shows where the bill tends to climb.

[Claritia](/solutions/ecommerce) makes the most sense when flows are only half the job. You connect [Shopify](/integrations/shopify), describe a flow in a sentence, and it drafts the steps and the emails for an owner to approve. The store connection starts on Growth, so the trial is for drafting.

Then the same tool writes the launch email, the Instagram posts and the page for your spring blend. Texts work through your own Twilio account.

## FAQs about marketing automation for ecommerce

### What is marketing automation for ecommerce?

It's software that sends a message when a shopper does something, like joining your list, leaving a checkout or placing an order. You set the rules once, and it follows them for each person.

### Which ecommerce flow makes the most money?

It varies from store to store, but the checkout reminder is a sensible first pick because those shoppers had already chosen something. Compare the orders from each flow after two months, and give your time to the one that's ahead.

### Can Claritia send browse abandonment emails?

No. It has no trigger for people who only viewed a product. Klaviyo does, so choose that if browsing emails are important to you.

### Does Claritia work with WooCommerce or Wix?

You can put its forms on many kinds of websites, so flow 1 works. The checkout and order triggers are for Shopify. Omnisend links to WooCommerce, BigCommerce and Wix.

### How many ecommerce flows should a small store have?

Three good ones will do more for you than eight half-finished ones. Checkout, first order and after delivery make a strong set for the first few months.

### Do ecommerce flows replace newsletters?

They sit beside them. Flows answer something a person did, while a newsletter shares your news. People in the middle of a checkout flow can skip that week's newsletter.

## How do you get started with Claritia?

Find ten customers who've ordered twice, write down the days between their orders and circle the middle of the list. That one number sets the wait for flow 6 and flow 8, and it takes about fifteen minutes.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days, and start by drafting the two order flows.

Then make yourself a cup of something and place that test order. It's strangely satisfying to see your own shop write to you at the right moment.
