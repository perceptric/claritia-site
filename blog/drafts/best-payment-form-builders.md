---
title: 7 Best Ways to Take Payments With an Online Form (2027)
description: Seven form builders that take payments, with what each costs in a quiet month and a busy one, the limits to watch, and deposit wording you can copy.
category: Forms
kind: form
date: 2027-03-10
---

If you take bookings, you probably know the awkward gap between "yes, that date is free" and the money arriving. You send your bank details, hold the date and wait. Meanwhile someone else asks for the same day, and you have to chase the first person for an answer.

A form that takes payment closes that gap. The customer chooses a date, fills in their details and pays, all in one go. If they don't pay, the date is still open for somebody else.

Nearly every form builder says it can do this, but the details differ a lot. Some only work with Stripe, and some allow a thousand answers a month but only a hundred payments. This guide compares seven tools on which payment services they support, which plan you need, and what you'd pay in a quiet month and a busy one.

If you already use Stripe and just want a simple form, the short answer is Tally, which does it for free.

## What is an online form with payment?

It's an ordinary form with a payment field at the end. You get one record that shows who the customer is, what they want and what they've paid.

The form builder doesn't handle the money itself. That's done by a payment processor such as Stripe, PayPal or Square, which charges the card, keeps its fee and sends you the rest. So you need two things that work together, a form and a processor.

These forms are most useful for booking deposits, classes and workshops, donations, and small orders that fit on a page. If you sell dozens of products in different sizes, an online store will serve you better.

## Why take the payment in the form?

- **People pay while they're keen.** They've just picked a date, so it's the easiest moment to ask. By tomorrow it's another item on a to-do list.
- **You don't have to match payments to names.** Bank transfers often arrive with an unclear reference. With a form, the name and the amount come in together.
- **You find out who's serious.** Someone who isn't sure will stop at the deposit, and you'll know before you turn another customer away.

## What to look for in a payment form

- **Does it support your processor?** If you already use Square to sell at trade shows, a form that only knows Stripe means a second account and two sets of payouts to check.
- **How many payments are included?** Look for a payment limit as well as a submission limit, because they can be very different.
- **Can you pay for one month?** That matters if most of your sales come in a single season. Some prices here are only shown for a full year.
- **What does the customer see afterwards?** They should get a clear confirmation, and ideally an email. Check which plan sends it.

## The 7 best online forms with payment in 2027

The prices are for an example hardware startup that builds custom keyboards. It takes 8 deposits in a normal month and 120 orders in December. Each price is the smallest plan that covers the month:

| Tool | Best for | 8 payments | 120 payments | Processors it names |
|---|---|---|---|---|
| [Claritia](#1-claritia) | Emails after the payment | $59 | $59 | Stripe, PayPal, Square |
| [Tally](#2-tally) | Free forms with Stripe | $0 | $0 | Stripe |
| [Paperform](#3-paperform) | Showing what you sell | $0 | $49, billed yearly | Stripe, PayPal, Square, Braintree |
| [Cognito Forms](#4-cognito-forms) | One busy season | $0 | $24 | Not on the page |
| [Jotform](#5-jotform) | A few payments a month | $0 | $39, billed yearly | Not on the page |
| [Gravity Forms](#6-gravity-forms) | WordPress sites | $159 a year | The same $159 | Stripe, PayPal, Square, Mollie |
| [Wufoo](#7-wufoo) | Less common processors | $399 a year | The same $399 | Eight, with Authorize.Net |

Your processor's own fee is added in every case. Tally and Paperform say they don't charge one on top, and Claritia doesn't handle the money. The other four don't mention it on their pricing pages, so ask before you decide.

We checked the pricing pages on December 22, 2026, and [Claritia's](/pricing) on January 2, 2027.

### 1. Claritia

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

- **Best for:** paid bookings and deposits that need instructions and reminders afterwards
- **Pricing:** Growth $59/month, or $47 billed yearly; no payments on the Free plan
- **What stands out:** the amount can come from the answers, and the same form starts the emails

[Claritia](/platform/forms) is an AI marketing platform with forms, email, workflows and social posts. Its forms collect a payment as part of the submission, through your own [Stripe](/integrations/stripe), [PayPal](/integrations/paypal) or [Square](/integrations/square) account. Two limits decide whether it fits: payments need a paid plan, and every charge is one-time. For a subscription or a monthly installment, you'd need another tool.

![A quote form total of $2,560 for 40 people with onboarding, and a 20% deposit of $512 to pay today with Stripe](/assets/blog/ui/ui-forms-plan-quote.webp)

#### How a payment form works in Claritia

1. **Start from a template or a request.** There are ready forms for a [deposit request](/templates/general-deposit-request) and an [event registration](/templates/events-registration). You can also describe the order to Tia, the AI agent.
2. **Set the price.** Enter a fixed amount, or write a calculation that uses the answers. The example above multiplies 40 people by $52, adds $480 for onboarding when it's chosen, and takes 20% of the total.
3. **Connect the processor.** You link your own account and choose one of five currencies. The money goes to that account, and the processor takes its usual fee.
4. **Decide what people see after paying.** The thank-you page can show a message and a button, a calendar for picking a time, or a page on your website.
5. **Write the emails.** The form comes with a confirmation to the customer and a notice to the team. Add the later ones to the same workflow.

#### Key features

- **Calculated amounts:** formulas use if, min, max and rounding, so a form can add an early-bird discount, set a minimum charge, or ask for a share of a changing total.
- **Extras that appear when needed:** a question such as "Do you need on-site setup?" can show for hardware orders only, and its price joins the sum when the answer is yes.
- **Limits on places:** a form can close on a set date or after a number of submissions. For a training day with 12 seats, set the limit to 12.
- **Reminders before the date:** a delay can be counted back from an event date. Joining instructions can go out two days before a session, whenever the person booked.
- **Workflows that start from Stripe:** a new Stripe customer or a Stripe payment can begin a workflow too, including payments made outside the form.
- **Signature with the payment:** people can draw a signature under the terms. It's saved with the answer, without a signing certificate.

![A workflow that starts from a new Stripe customer and sends three emails, with a two-day delay after the first](/assets/blog/ui/ui-email-workflow.webp)

#### Who benefits most

- **Hardware startups** taking preorders can hold a place with a deposit and send build updates to the same list.
- **Training and events teams** sell a seat, confirm it and send the joining link from one setup.
- **Agencies and consultants for software companies** can charge a share of a quote that changes with the scope.
- **Finance staff** get a table of submissions they can search, export as CSV or save as PDF.

#### Claritia pros and cons

Claritia pays for itself when someone is writing the same instructions to every buyer. It replaces the email tool you'd connect to most of the other forms here.

If all you need is a pay button, $59 a month is far too much. Use Tally with Stripe, or Paperform's free plan for PayPal and Square. Cognito Forms is better for a business that only sells in one season.

**Where Claritia shines:**
- **Deposits from a changing total**: The percentage is worked out from the calculated price, so large and small orders each pay the right share.
- **The same bill in a busy month**: Growth includes 2,500 submissions, so 8 deposits and 120 orders cost the same.
- **Buyers stay on your contact list**: You can later email everyone who ordered, with a segment based on a tag, a list or a custom field.

**What could be improved:**
- **No payments on Free**: They work in the 14-day trial, so run a small real charge then. Keeping them takes Growth.
- **No subscriptions or installment plans**: The second half of a deposit needs a second form, with its link sent in an email.
- **Weak value in a quiet month**: Four of the other tools cost nothing for eight deposits.
- **Three processors only**: Anyone tied to Authorize.Net should look at Wufoo, and Mollie users at Gravity Forms.

#### Claritia pricing

Payments are included in every paid plan, and the submission limit is the number to check:

- **Free**: $0, for building the form and testing its calculations.
- **Growth**: $59/month, or $47 billed yearly, with 2,500 submissions and 10,000 emails.
- **Pro**: $199/month, or $159 billed yearly, with 10,000 submissions, 50,000 emails and follow-ups from your own domain.
- **Scale**: $499/month, or $399 billed yearly, with unlimited submissions, 200,000 emails and your own form domain.

### 2. Tally

[![Tally's homepage, showing its free form builder](/assets/blog/tools/tally.webp)](https://tally.so/)

- **Best for:** anyone with a Stripe account and a small budget
- **Pricing:** free, payments included; Pro $29/month for emails to customers
- **What stands out:** no fee from Tally and no set limit on orders

[Tally](https://tally.so/) is an online form builder where you type your form like a document. Payments through Stripe are [part of the free plan](https://tally.so/pricing), together with logic and calculations. As long as you stay within fair use, there's no limit on how many people can pay.

For a fixed price, such as a $65 online course, setup is simple. If you want to charge a percentage of a total that changes, test that first. Tally can calculate on the free plan, but the page doesn't say whether a payment can use the result.

The missing part is the confirmation email. The free plan can show a thank-you page, but emailing the customer needs Pro. Someone who has just paid $300 will expect a message, so either upgrade or check whether Stripe can send a receipt.

#### Tally pros and cons

For most people who use Stripe and take simple payments, Tally is all they need. It costs nothing in a quiet month and nothing in a busy one.

If your customers use PayPal or Square, go to Paperform. And if each booking needs several emails, Claritia will save you more time than Tally saves you money.

**Where Tally shines:**
- **You only pay Stripe**: Tally doesn't take a share of the sale.
- **Seasonal rushes are free**: You don't have to change plans for one big month.
- **Calculations are included**: Even without paying, you can add up quantities and options.

**What could be improved:**
- **Only Stripe is named**: You'll need an account there before you can start.
- **Emails to customers cost $29 a month**: That's the feature you're most likely to want after a payment form goes live.
- **Its name is on free forms**: That may matter if you're asking people for a large deposit.

#### Tally pricing

You only need a paid plan for the extras:

- **Free**: $0, with payments and unlimited submissions within fair use.
- **Pro**: $29/month, or $24 billed yearly, with customer emails and no Tally name.
- **Business**: $89/month, or $74 billed yearly, with email verification.

### 3. Paperform

[![Paperform's homepage for forms, signatures and workflows](/assets/blog/tools/paperform.webp)](https://paperform.com/)

- **Best for:** things people like to see before they buy
- **Pricing:** free up to 30 orders a month, then $588 a year for Pro
- **What stands out:** four payment processors, even on the free plan

[Paperform](https://paperform.com/) is a form builder that looks more like a web page. You can put photos and paragraphs between the questions, which makes a real difference for something like a new pair of headphones. People decide because of the picture and the description, then pay on the same page.

It's also the simplest way to start with PayPal or Square. Both work on [the free plan](https://paperform.com/pricing/), along with Stripe and Braintree, and Paperform says it doesn't add a transaction fee.

You get 30 submissions a month before you have to upgrade. Pro removes that limit within fair use and adds calculations, products and subscriptions. It's $49 a month billed yearly, or $588, and we couldn't find a price for paying monthly. That makes it a poor deal if you're only busy in December.

#### Paperform pros and cons

Small hardware makers, course creators and trainers with fewer than 30 orders a month can use Paperform for free and get a much better-looking form than most.

If your orders come in one short burst, Cognito Forms lets you pay for a single month. If you have to calculate a total but don't want to pay, look at Tally.

**Where Paperform shines:**
- **You can keep your processor**: If you're on Square or PayPal, you don't have to open a Stripe account.
- **The form does the selling**: You don't need a separate page to explain what people are buying.
- **Your whole team can see the orders**: Users are unlimited on every plan.

**What could be improved:**
- **One popular post could use up the free plan**: Thirty orders isn't many if something sells well.
- **Totals need Pro**: On the free plan, you can't multiply a price by a quantity.
- **You commit to a year**: That's the only price on the page.

#### Paperform pricing

Prices are given per month for a yearly plan:

- **Free**: $0, with 30 submissions and all four processors.
- **Pro**: $49, with unlimited submissions, products, coupons and calculations.
- **Business**: $124, with more storage, single sign-on and user roles.
- **Enterprise**: custom pricing.

### 4. Cognito Forms

[![Cognito Forms' homepage](/assets/blog/tools/cognito-forms.webp)](https://www.cognitoforms.com/)

- **Best for:** small businesses with one busy season
- **Pricing:** free for 100 entries a month; Pro $24/month, paid monthly
- **What stands out:** payments on every plan, and you can upgrade for a single month

[Cognito Forms](https://www.cognitoforms.com/) is an online form builder that takes payments on all of its plans. You get 100 entries a month [for free](https://www.cognitoforms.com/pricing), and Pro raises that to 2,000 for $24.

Because you can pay monthly, it suits seasonal work. You could spend most of the year on the free plan, upgrade for a busy December and go back down in January. With Paperform or Jotform, the prices we saw were for a full year.

Before you build anything, ask support two questions: which processors do you support, and do you add your own fee? The pricing page doesn't answer either one, and both affect what you'll really pay.

#### Cognito Forms pros and cons

One person who takes a steady number of small orders can run this for free for a long time. The entries and the payments sit in one list, which keeps the bookkeeping simple.

If several people need to see the orders, it stops being cheap. Free and Pro are for one user, and Team costs $62 a month. Tally Pro includes unlimited teammates for $29.

**Where Cognito Forms shines:**
- **A low cost for a short rush**: Our keyboard maker would pay $24 for December and nothing in the other months.
- **A useful free plan**: One hundred paid orders a month is more than many small businesses take.
- **You can test Pro properly**: Paid plans have a 14-day trial.

**What could be improved:**
- **Payment details are missing**: You have to ask about processors and fees.
- **No second login until Team**: That's a jump from $24 to $62.
- **Branding on the free plan**: Your customers will see Cognito's name when they pay.

#### Cognito Forms pricing

Here are the prices if you pay month by month:

- **Individual**: free, for 100 entries.
- **Pro**: $24, for 2,000 entries and no Cognito name.
- **Team**: $62, for 10,000 entries, five users and approvals.
- **Business**: $129, for 25,000 entries.
- **Enterprise**: $199, for unlimited entries.

Paying yearly brings Pro down to $19 and Team to $49.

### 5. Jotform

[![Jotform's homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

- **Best for:** businesses with a couple of bookings a week
- **Pricing:** 10 payments a month for free; Bronze $34/month and Silver $39/month billed yearly
- **What stands out:** a template for nearly every kind of order or booking form

[Jotform](https://www.jotform.com/) is a large online form builder with thousands of templates and more than 150 integrations. If you take one or two bookings a week, the 10 free payments a month may be all you ever need.

Read the limits closely before you upgrade. Jotform [counts payments separately](https://www.jotform.com/pricing/) from submissions, and the payment limit is one tenth of the submission limit. Bronze is advertised with 1,000 submissions, but it only includes 100 payments.

That changes which plan you need. For 120 orders in a month, Bronze isn't enough, and Silver comes to $468 for the year.

#### Jotform pros and cons

Jotform suits people who make several different forms and only take payment on some of them. The templates get you started faster than any other tool here.

If payments are most of what you do, the limits work against you. Tally has no payment limit, and Cognito Forms counts every entry the same. Our list of [Jotform alternatives](/blog/best-jotform-alternatives) covers more options, including ones with more than one user.

**Where Jotform shines:**
- **Free for a small number of bookings**: You won't pay anything until your eleventh payment in a month.
- **Less to build yourself**: Order forms, booking forms and donation forms are all in the template library.
- **A discount for good causes**: Nonprofits and schools pay half price on Bronze, Silver and Gold.

**What could be improved:**
- **Low payment limits**: Check this number first, because it's smaller than the one you'll notice.
- **One user below Enterprise**: Your colleagues can't have their own login.
- **Processors aren't on the pricing page**: Confirm that yours is supported and ask about fees.

#### Jotform pricing

The payment limit for each plan matters most here. Prices are per month, billed yearly:

- **Starter**: $0, with 10 payments and 100 submissions.
- **Bronze**: $34, with 100 payments and 1,000 submissions.
- **Silver**: $39, with 250 payments and 2,500 submissions.
- **Gold**: $99, with 1,000 payments and 10,000 submissions.
- **Enterprise**: custom pricing.

### 6. Gravity Forms

[![Gravity Forms' homepage](/assets/blog/tools/gravity-forms.webp)](https://www.gravityforms.com/)

- **Best for:** WordPress sites with someone who maintains them
- **Pricing:** Pro $159/year, the cheapest license with payments
- **What stands out:** one yearly price, with no order limit listed

[Gravity Forms](https://www.gravityforms.com/) is a form plugin for WordPress. You buy a license once a year, and the page [doesn't list a limit](https://www.gravityforms.com/pricing/) on entries, so 12 orders and 1,200 should cost you the same.

The $59 Basic license has no payment add-ons, so you need Pro. That adds Stripe, Square, PayPal Checkout and Mollie, and covers three websites. Coupon codes are kept for the $259 Elite license.

Since the plugin runs on your own site, you're responsible for updating it and checking that payments still work afterwards. Another popular plugin is [WPForms](https://wpforms.com/pricing/), where payments come with the Pro license at a normal price of $399 a year.

#### Gravity Forms pros and cons

If your site is on WordPress and you sell all year round, Gravity Forms is good value. It costs about $13 a month and keeps customers on your own website.

If nobody looks after your site, a broken update could stop orders without you noticing. Pick one of the online tools, where the company takes care of that.

**Where Gravity Forms shines:**
- **Growth doesn't cost extra**: You won't be moved to a bigger plan after a good month.
- **A good range of processors**: Mollie is there too, which none of the others here name.
- **Three sites on one license**: That's helpful if you run more than one business.

**What could be improved:**
- **You can't use it outside WordPress**: There's no version for other websites.
- **You do the maintenance**: Put a monthly test payment in your calendar.
- **No free plan**: You can sign up for a demo, but taking a real payment means buying Pro.

#### Gravity Forms pricing

Pick the license by whether you need payments and coupons:

- **Basic**: $59/year for one site, without payments.
- **Pro**: $159/year for three sites, with the four payment add-ons.
- **Elite**: $259/year for unlimited sites, with coupons, signatures and priority support.

### 7. Wufoo

[![Wufoo's homepage](/assets/blog/tools/wufoo.webp)](https://www.wufoo.com/)

- **Best for:** businesses that use Authorize.Net or another less common processor
- **Pricing:** payments from Professional, $399 a year
- **What stands out:** it names eight payment services

[Wufoo](https://www.wufoo.com/) is an online form builder owned by SurveyMonkey. It's here because of its [list of payment services](https://www.wufoo.com/pricing/): Stripe, PayPal, Square, Authorize.Net, Braintree, Chargify, Freshbooks and USAePay.

If your company has used Authorize.Net for years and changing would be a headache, Wufoo is the only tool in this guide that names it. That can easily be worth more than a cheaper plan elsewhere.

You'll need the Professional plan, since Free and Starter don't take payments. It has unlimited forms, 5,000 entries and five users. The page doesn't say if entries are counted by the month, so confirm that if you expect a lot of orders.

#### Wufoo pros and cons

Wufoo makes sense for an office that's tied to one of those processors, or one where five people have to share the work.

For everybody else, there are cheaper options. Tally does the basics for free, and Gravity Forms Pro costs $240 a year less if you're on WordPress.

**Where Wufoo shines:**
- **Support for older processors**: You can keep your current payment account and still get an online form.
- **Five users included**: Bookkeeping and customer service can each have a login.
- **Plenty of templates**: There are more than 400 to start from.

**What could be improved:**
- **No cheap way in**: Payments start at $399 a year, and there's no free way to test them.
- **Monthly prices weren't visible**: We only saw figures for yearly billing.
- **Fees aren't explained**: Ask whether Wufoo adds anything to what your processor charges.

#### Wufoo pricing

Billed yearly, the plans that matter for payments are:

- **Free and Starter**: $0 and $195 a year, both without payments.
- **Professional**: $399 a year, or $33.25 a month.
- **Advanced**: $999 a year, or $83.25 a month, with 20 users.
- **Ultimate**: $2,523 a year, with 60 users.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build the form, the price and the thank-you emails, then turn payments on when you choose a paid plan.

## How to ask for a deposit clearly

The usual misunderstanding is simple. A customer sees "$300", thinks that's the full price, and is unhappy when they learn there's more to pay.

To avoid that, show the full price first and the deposit under it. Put the exact amount on the button:

:::form
title: Reserve your team's training day
text: We train one team a day.
Date | *Tue, May 18* / Thu, May 27 / Thu, June 3
On-site training, from your quote | $1,200
Deposit today, 25% | $300
button: Pay $300 deposit
:::

Your terms should be above the button as well. People will accept a strict rule if they see it before they pay, and they'll be annoyed if it turns up in an email the next day. Here's some wording to adapt:

:::copy Deposit terms
**You're paying a [$300] deposit today** to hold [Tuesday, May 18].

**The other [$900]** is due by [May 4]. We'll email you a link.

**If you cancel before [April 15],** you get the deposit back. After that we keep it, because [your trainer's travel has been booked].

**Questions?** Reply to your receipt and [name] will answer.
:::

Giving the reason helps. "Deposits are non-refundable" sounds harsh, while an explanation that you've already paid for the travel is easy to understand.

To collect the rest, make a second form with a single price and send the link about a week before it's due. If your tool can't calculate a percentage, charge everyone the same fixed deposit.

## How to test a payment form before you share it

Start with your processor and the number of payments in your busiest month. Those two facts usually leave you with two or three tools. Build the same small form in each, open it on your phone, and pay yourself a dollar. Then check:

- **The screen after paying.** It should say clearly that the payment worked and what happens next.
- **The name on your bank statement.** If customers don't recognize it, they may dispute the charge.
- **How to refund the dollar.** You'll have to do it for a real customer one day, so learn how now.

If both work well, choose the one that was easier to fill in on a phone.

## Which payment form should you choose?

- Customers need reminders and instructions after they pay: **Claritia**
- You use Stripe and don't want to pay for a form: **Tally**
- You use PayPal or Square and get up to 30 orders a month: **Paperform**
- You're busy for a month or two each year: **Cognito Forms**
- You take up to ten payments a month: **Jotform**
- Your website runs on WordPress: **Gravity Forms**
- You're tied to Authorize.Net or another older processor: **Wufoo**

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if you'd like your booking emails to go out by themselves.

## Online payment form FAQs

### Can I take payments with a free online form?

Yes. Tally has no set limit within fair use. Cognito Forms allows 100 entries a month on its free plan, Paperform allows 30 submissions, and Jotform allows 10 payments.

### Can Google Forms or Microsoft Forms take payments?

We didn't find payments on the pages we read for either tool. You can add a payment link to the confirmation message, but you'd have to match the payments to the answers yourself.

### Do form builders take a cut of each payment?

Tally, Paperform and WPForms say they don't, and Claritia sends the money straight to your own processor account. The processor always charges its own fee. If a tool's page doesn't mention fees, ask before you publish your form.

### Is it safe to pay through an online form?

Yes, if the card is entered in the tool's payment field, because that passes it to the processor. Never ask for a card number in a normal text box, where anyone with access to the answers could read it.

### Can the price change depending on the answers?

Often it can. Claritia does it from Growth and Paperform from Pro. With the other tools, enter your own prices in a test form before you rely on it.
