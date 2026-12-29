---
title: 8 Best Form Builders With Conditional Logic in 2027
seo_title: 8 Best Conditional Logic Form Builders in 2027
description: Compare 8 form builders with conditional logic. See which ones skip steps, run calculations and keep logic on the free plan, with real prices for 2027.
category: Forms
kind: logic
date: 2026-11-05
updated: 2026-12-29
---

Nobody likes answering questions that have nothing to do with them. If you run a pet boarding business and ask a cat owner how the cat gets along with other dogs, that person starts to wonder whether you read these things. Conditional logic fixes this by changing the form as someone fills it in, so each person only sees what applies to them.

Almost every form builder now lists conditional logic as a feature, but the words cover a wide range. In one tool it means showing one extra question. In another, the same answer can skip a page, work out a price, pick the thank-you message and decide which email goes out the next day.

This guide compares eight form builders on how far their logic goes, which rules you can use for free, and what the paid plans cost. For most people, Tally and Fillout are the best places to start, because both include logic and calculations at $0. Jotform suits long forms with a lot of branches, and Claritia is the one to look at if the answers should also decide the follow-up email.

## What is conditional logic in a form builder?

Conditional logic is a set of "if this, then that" rules. If someone picks "Dog," show the question about size. If they pick "Cat," skip that page. You set the rules when you build the form, and visitors never see them.

Here's what that could look like on a booking request form for a pet boarding business:

| When the owner answers | The form does this |
|---|---|
| "Cat" | Skips the page of dog questions |
| "Dog" | Asks how big the dog is and whether it likes other dogs |
| "Yes, takes medicine" | Shows a box for the name and the dose |
| How many nights | Works out an estimated total |
| "It's our first stay" | Ends with an invitation to visit |

And this is the form as the owner of a large dog would see it. Somebody with a healthy cat would go straight from the pet's name to the dates:

:::form
title: Ask for a stay
Who's coming? | Cat / *Dog*
What's your dog's name? | Biscuit
How big is Biscuit? | Small / Medium / *Large*
Does Biscuit like other dogs? | *Yes* / Some of them / Prefers people
Any medicine? | No / *Yes*
Name and dose | One tablet with breakfast
button: Next: your dates
pop: flow | Opened by "Dog" | Cat owners skip the size question
:::

You may not need all of this. For a contact form with one extra question, any tool below will do.

## What to look for in a form builder's logic

- **Can a rule skip a whole page?** Hiding questions one at a time is fine on a short form. Once five questions depend on one answer, a single page rule is much easier to look after than five separate ones.
- **Can you use it before paying?** Check which rules are held back for higher plans, and how many answers the free plan takes. You want to test with real visitors if you can.
- **Can it do math?** Prices, scores and totals need calculations, which some tools include for free and others charge for.
- **Can the ending change?** A new customer and a regular usually need different next steps, and custom endings are sometimes a paid extra.
- **What happens to the answer afterwards?** If every submission lands in the same inbox, you still have to sort them by hand. Some tools can route a request to the right person or send a different email.

The last point is easy to overlook, because the form itself seems finished. This is how much work one tap can save when the logic carries on:

:::steps
title: What one answer can do
form | The owner picks "first stay" | One tap in the form
flow | The ending changes | An invitation to visit
mail | The email changes too | It suggests a time to come by
check | Staff are prepared | They know it's a first stay
:::

## The 8 best form builders with conditional logic in 2027

The last column shows what you can do with rules before you pay anything:

| Tool | Best for | Free plan | Paid from | Logic on the free plan |
|---|---|---|---|---|
| [Claritia](#1-claritia) | Answers that decide the next email | 100 submissions a month | $47 a month, billed yearly | Yes, with page skips and calculations |
| [Typeform](#2-typeform) | One question at a time | 10 responses a month | $28 a month, billed yearly | Yes, with scores and calculations |
| [Fillout](#3-fillout) | Testing with real visitors for free | 1,000 responses a month | $15 a month, billed yearly | Yes, with calculations |
| [Jotform](#4-jotform) | Long forms with many branches | 5 forms, 100 submissions a month | $34 a month, billed yearly | Yes |
| [Tally](#5-tally) | Free forms without a submission cap | Unlimited within fair use | $24 a month, billed yearly | Yes, with calculations |
| [Paperform](#6-paperform) | Forms that explain as they ask | 30 submissions a month | $49 a month, billed yearly | Yes, but calculations need Pro |
| [Zoho Forms](#7-zoho-forms) | Companies using Zoho CRM | 3 forms, 500 submissions a month | $10 a month, billed yearly | Not clear on the pricing page |
| [Gravity Forms](#8-gravity-forms) | WordPress sites | None, demo only | $59 a year | Included with every license |

Each price is from the company's own pricing page, read on December 22, 2026 (December 29 for Claritia). For Zoho Forms, the prices date from December 29 and the limits from December 26.

If you'd like to stay on a free plan, the number of answers it accepts will matter more than its rules. Tally has no set limit, and this is how the other five with free logic compare:

:::chart
title: Free answers a month on plans that include logic
unit:
Typeform: 10
Paperform: 30
Claritia: 100
Jotform: 100
Fillout: 1,000
:::

## 1. Claritia

[![Claritia homepage](/assets/blog/tools/claritia-home.webp)](/)

- **Best for:** businesses where different answers need different replies
- **Pricing:** Free plan; from $59/month, or $47 billed yearly; free 14-day trial without a card
- **What stands out:** the branches in the form continue in the emails

[Claritia](/) is an AI marketing platform that brings forms, email and social posts together. You can write a form from one sentence or start with one of 1,000 templates, then add your rules. Show-if logic, page skips, calculations and formulas are available on all plans, so the Free plan and the paid ones work the same way here.

Where it goes further than the rest of this list is after the submit button. An answer can start an email workflow that waits, checks what the person said, and takes one path or another. In this example, a company that gives quotes sends large teams one way and small teams another:

![A Claritia workflow that starts from a form, branches on an answer, and takes different steps on each side](/assets/blog/ui/ui-forms-follow-up.webp)

A boarding business could do the same with "first stay." Regulars would get a short note confirming the dates, and a new customer might get this instead:

:::email
from: Your pet boarding team
subject: Would you and Biscuit like to look around first?
Hi Theo, thanks for asking about 5 nights in July. We'd be glad to meet Biscuit.
Since it's your first stay with us, you're welcome to come by any weekday after 3 and see the kennels.
button: See photos of the kennels
pop: flow | Sent for "first stay" | Returning customers get another email
:::

Claritia writes the first version of these emails, and they stay off until you approve them. Forms can also carry hidden fields, which record details like the campaign someone came from or the page they were on.

### Claritia pros and cons

Choose Claritia if you're already sorting form answers by hand and writing two or three versions of the same reply. The rules do the sorting, and you can test every path on the Free plan or in the trial.

If the logic only needs to live inside the form, you don't have to spend $59 a month to get it. Tally and Fillout both have strong rules for free.

**Where Claritia shines:**
- **The same rules on every plan**: You won't build a form and then discover that a page skip needs an upgrade. Paperform, for instance, keeps calculations for paid plans.
- **Emails follow the answers**: Workflows can branch on what someone picked or on whether they clicked, which none of the other tools here focus on.
- **Known answers can be filled in**: A link can carry details you already have, so returning customers have less to type.

**What could be improved:**
- **Custom follow-ups start on Growth**: To use your own wording and timing in the emails, you need a paid plan.
- **Zapier and Make aren't options yet**: If your other tools depend on one of those, check before you commit.
- **Bookings happen elsewhere**: Claritia doesn't have its own meeting scheduler, so you'd link to one from the thank-you page.

### Claritia pricing

Since the logic is the same throughout, you're choosing by volume. You can see everything on the [pricing page](/pricing):

- **Free**: $0 for one person. 100 submissions and 500 emails a month, with a badge on your forms.
- **Growth**: $59/month, or $47 billed yearly. 2,500 submissions and 10,000 emails, your own follow-up wording, CRM connections and Stripe payments.
- **Pro**: $199/month, or $159 billed yearly. 10,000 submissions, 50,000 emails and your own sending domain for follow-ups.
- **Scale**: $499/month, or $399 billed yearly. No cap on submissions, 200,000 emails, Salesforce, and your own domain for forms.
- **Enterprise**: custom.

Extra emails come in packs of 10,000, at $15 on Growth, $10 on Pro and $7 on Scale.

## 2. Typeform

[![Typeform homepage](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

- **Best for:** quizzes and short customer-facing forms where design matters
- **Pricing:** Free plan; Basic $28, Plus $56 and Business $91 a month with yearly billing
- **What stands out:** skipped questions leave no trace, because people only see one at a time

[Typeform](https://www.typeform.com/) shows a single question on the screen, and the next one depends on the answer. That format suits conditional logic very well. On an ordinary page, questions appear and disappear as you type, which can feel odd. Here, someone who skips four questions has no idea they existed.

Logic is part of the free plan, and so are scores and calculations. A score is useful when you need to compare people and not only sort them. If the boarding business had a few kennels left for a holiday week, it could give each request some points:

:::score
title: Is this stay a good fit?
The dates fall in a slower week | +40
Gets on with other dogs | +30
Has stayed before | +20
Needs medicine twice a day | -10
verdict: Send to the booking page
:::

Requests above a certain score could go to the booking page, while the rest get a message suggesting a call. Just keep safety questions out of the score. Up-to-date vaccinations should be a rule of their own, so that points elsewhere can't make up for a missing one.

Answers can go to HubSpot, Google Sheets or Notion, and people can reply with video or audio. Payments and file uploads are for paid plans.

### Typeform pros and cons

Typeform is the best looking way to put branching in front of customers, and it's especially good for quizzes and lead forms with only a few questions on each path.

It's a poor match for long applications, where people want to look back at what they wrote. Jotform is better at those. The response limits are also tight enough that a popular form will need the $56 plan or higher.

**Where Typeform shines:**
- **Branching feels natural**: Each question follows from the last one, so a complicated form still feels short.
- **Scores are included early**: You can build and test a scored quiz without paying.
- **You control the look**: You can adjust the design of each question to match your brand.

**What could be improved:**
- **Free means ten answers**: That's enough to check your rules, but you couldn't put the form on a live website.
- **Forms go private at the limit**: On Basic, the 101st person in a month can't get in unless you upgrade or add responses.
- **Reading the results costs more**: AI summaries of open answers are on Business.

### Typeform pricing

All prices are per month on yearly billing:

| Plan | Price | Responses a month | Seats |
|---|---|---|---|
| Free | $0 | 10 | Not stated |
| Basic | $28 | 100 | 1 |
| Plus | $56 | 1,000 | 3 |
| Business | $91 | 10,000 | 5 |

## 3. Fillout

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

- **Best for:** testing complicated rules with real traffic before you pay
- **Pricing:** Free plan; paid plans at $15, $40 and $75 a month, billed yearly
- **What stands out:** logic, calculations, payments and unlimited seats all come free

[Fillout](https://www.fillout.com/) is an online form builder you can use by dragging fields around or by describing the form to its AI. Its free plan is a good place to learn how logic works, because you're given the rules, the calculations and enough responses to see how people really move through the form. A thousand a month is plenty for most small businesses.

Seats are free too. That helps with logic in particular, since the person who set up the rules isn't always the one who has to fix them.

The part you'll miss on the free plan is the ending. Everyone gets the same goodbye until you upgrade to Starter, which adds custom endings and redirects. If your form sorts people into groups, you'll probably want that quite soon:

:::board
title: Three endings for one form
columns: Answer | Ending page | Fillout plan
First stay | Come and see the kennels | ~Starter
Returning customer | We're checking your dates | ~Starter
No vaccination record | Please send the vet's note | ~Starter
pop: page | One ending on the free plan | Everyone gets the same goodbye
:::

Fillout also makes scheduling forms that sync with Google Calendar or Outlook, and it can turn answers into a PDF.

### Fillout pros and cons

Fillout is the easiest recommendation here for a small team. You can build the entire form, watch it work for a month, and only pay if you need different endings or a cleaner look.

If you're on your own and expect more than a thousand answers a month, Tally's free plan is roomier. If you'd like the logic to go on into a series of emails, look at Claritia.

**Where Fillout shines:**
- **A free plan you can rely on**: When you go over the limit, the form keeps collecting responses and the count starts again on the 1st.
- **It connects to a lot for nothing**: HubSpot, Airtable, Google Sheets, Notion and Mailchimp are all available at $0.
- **The first upgrade is small**: Custom endings cost $15 a month, about half of what Typeform's first plan costs.

**What could be improved:**
- **A Fillout badge on free forms**: Starter still shows light branding, and you need Pro to remove it.
- **Finding weak spots costs $75**: Partial submissions and drop-off rates, which tell you where a branch loses people, are on Business.
- **Salesforce isn't on the normal plans**: It takes Team or Enterprise.

### Fillout pricing

Prices are for yearly billing, with responses counted per month:

- **Free**: $0 for 1,000 responses.
- **Starter**: $15/month for 2,000 responses, plus custom endings, signatures and CAPTCHA.
- **Pro**: $40/month for 5,000 responses, custom fonts and no badge.
- **Business**: $75/month with no response limit.

## 4. Jotform

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

- **Best for:** applications and intake forms with dozens of rules
- **Pricing:** Free plan; Bronze $34, Silver $39 and Gold $99 a month, billed yearly
- **What stands out:** rules can change fields, pages, emails and thank-you pages

[Jotform](https://www.jotform.com/) is a drag and drop builder used by businesses, schools, nonprofits and public agencies, and it's comfortable with long, detailed forms. Its rules come in four kinds. They can show or hide a field, skip a page, change who gets an email, or send people to a different thank-you page. According to Jotform, you get conditional logic on every plan, including the free one.

With that much freedom, a form can get messy quickly. Short, clear question names make a big difference, since you'll be reading them in a list of rules:

:::board
title: Rules for a pet boarding form
columns: If | Then | Type
Pet type is Dog | Show the dog page | #Page
Medicine is Yes | Show the dose box | #Field
First stay is Yes | Show the visit page at the end | #Thank-you page
Nights is over 14 | Email the manager | #Email
pop: pen | Short names help | "If Question 14 is Yes" explains nothing
:::

You can also prefill fields, translate the form, reuse an earlier answer in a later question, and take recurring payments. There's a free AI generator if you'd like help with the first draft.

### Jotform pros and cons

If you're building an admissions form, a medical intake form or anything else that runs to several pages, Jotform has the widest choice of rules among the hosted tools here. HIPAA features are available on Gold and Enterprise, which matters for health data.

For a team, the single login is a real drawback. Complicated logic is easier to maintain when more than one person can open it, and Fillout, Paperform and Claritia all allow that at a lower tier.

**Where Jotform shines:**
- **Rules reach the emails too**: You can alert a manager only when a request is unusual, so nobody has to read every one.
- **You can build the full form for free**: The rules aren't cut down on Starter, only the volume is.
- **Room for big forms**: The field limit is 100 per form on Starter and rises to 1,000 on Gold.

**What could be improved:**
- **100 free submissions a month**: A seasonal business could pass that in a single busy month.
- **One user below Enterprise**: Your colleagues can't have a login of their own.

### Jotform pricing

These are monthly prices when you pay for the year:

- **Starter**: $0 for 5 forms and 100 monthly submissions.
- **Bronze**: $34 for 25 forms and 1,000 submissions.
- **Silver**: $39 for 50 forms and 2,500 submissions.
- **Gold**: $99 for 100 forms and 10,000 submissions.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a branching form and see where each answer leads.

## 5. Tally

[![Tally homepage](/assets/blog/tools/tally.webp)](https://tally.so/)

- **Best for:** solo founders and freelancers who don't want to count submissions
- **Pricing:** Free plan; Pro $24 and Business $74 a month, billed yearly
- **What stands out:** logic and math are free, with no fixed cap on answers

[Tally](https://tally.so/) is a form builder that looks and behaves like a document. You type your questions, then insert blocks for ratings, uploads, payments and everything else. Logic is a block as well, so a rule sits right beside the question it affects. When you come back to the form six months later, you can read it from top to bottom and see what happens where.

Conditional logic, calculations, hidden fields and answer piping are all on the free plan. Answer piping means a question can use something the person has already told you, which makes a form feel a lot less like paperwork:

:::chat
Your form: Who's coming to stay with you?
Customer: Miso
Your form: How many nights will Miso be here?
Customer: Four
:::

You can embed the form or show it as a popup, and answers can go to Notion, Airtable or Google Sheets. Tally is hosted in Europe, doesn't use cookie tracking, and supports more than 45 languages, including ones that read right to left.

### Tally pros and cons

For one person, this is the best value on the list. The boarding form above, with its dog page, its nightly total and all of its busy months, would fit the free plan within the fair use rules.

The free plan doesn't include team members, though, and it won't tell you where people give up. If either of those is important and you'd like to stay at $0, Fillout at least gives your colleagues a login.

**Where Tally shines:**
- **Busy months cost nothing extra**: There's a fair use policy but no monthly number to keep an eye on.
- **Rules are easy to find**: They're in the form itself and not in a separate settings screen.
- **You can take money for free**: Stripe payments and signatures don't need an upgrade.

**What could be improved:**
- **Drop-off data needs Pro**: Partial submissions and drop-off analytics help you find a broken branch, and they start at $24 a month.
- **Some connections take a detour**: You may need Zapier or Make for apps that Tally doesn't link to directly.

### Tally pricing

Paying by the year takes off two months:

- **Free**: $0, with unlimited forms and submissions under fair use.
- **Pro**: $24/month billed yearly, or $29 month to month. Adds unlimited team members, partial submissions and your own domain, and removes the branding.
- **Business**: $74/month billed yearly, or $89 month to month. Verifies email addresses and keeps 90 days of old versions.

## 6. Paperform

[![Paperform homepage](/assets/blog/tools/paperform.webp)](https://paperform.co/)

- **Best for:** quotes and bookings that need some explaining first
- **Pricing:** Free plan; Pro $49 and Business $124 a month, billed yearly
- **What stands out:** the form reads like a web page, with rules running underneath

[Paperform](https://paperform.co/) lets you mix questions with text and pictures on one page. A boarding business could show photos of the kennels, explain what a stay includes, and ask for dates further down. If that's more than you want, the form can switch to one question at a time.

Conditional logic is on every plan. The formulas that work out prices and scores are like the ones in a spreadsheet, and they start on Pro, where you also get an AI assistant that helps you write them. So you can test your branches for free, but a form that adds up a nightly rate means paying.

It's well equipped for taking bookings too. There's an appointment field that syncs with Google Calendar, payments through Stripe, PayPal, Braintree and Square, and contracts to sign through Papersign.

### Paperform pros and cons

Paperform is a good choice when people have questions before they're ready to answer yours. You can put the explanation right next to the decision, and hide the parts that don't apply.

If your form is short and needs no introduction, you'd be paying for layout you don't use. Tally and Fillout both include calculations on their free plans.

**Where Paperform shines:**
- **Explanations sit beside the questions**: People don't have to open another tab to find out what a "standard stay" means.
- **Bookings and payments come free**: Both work on the free plan, within its 30 submissions.
- **Nobody is left out**: Every plan has unlimited users.

**What could be improved:**
- **Going from $0 to $49 is a big step**: There's nothing in between, so be sure you want the page layout first.
- **Only 30 free submissions a month**: You'll be able to test the form with a few customers, and then you'll need Pro.

### Paperform pricing

- **Free**: $0 for 30 submissions a month, with conditional logic.
- **Pro**: $49/month billed yearly. Calculations, scoring, partial submissions and unlimited submissions within fair use.
- **Business**: $124/month billed yearly. More storage, more signed documents and one custom domain.

## 7. Zoho Forms

[![Zoho Forms homepage](/assets/blog/tools/zoho-forms.webp)](https://www.zoho.com/forms/)

- **Best for:** companies whose requests need approval before anything happens
- **Pricing:** Free plan; Basic $10 and Standard $25 a month, billed yearly
- **What stands out:** answers can go through several approvals and into Zoho CRM

[Zoho Forms](https://www.zoho.com/forms/) is part of Zoho's collection of business apps, and it's designed to work with the others. A Zoho CRM field and the CRM integration are on all plans, so a new answer can become a customer record without a connector.

The logic is detailed. Zoho lists field rules, form rules, page rules and "set value" actions, which fill in a field for you, and there's an advanced version of each. We couldn't tell from the pricing page which plan includes which, so ask about the exact rules you need before you buy.

What you can count on is a good review process once the form is in. A request can pass through more than one person, which is useful when some answers need a second look:

:::board
title: Stays waiting for approval
columns: Pet | Request | Step
Miso | 4 nights | +Approved
Biscuit | 5 nights, medicine | ~With the manager
Rocky | 21 nights | ~Needs a second approval
pop: users | Long stays get two checks | Short ones move faster
:::

It can also create a form from a prompt, a PDF or a photo, and its mobile app collects entries offline.

### Zoho Forms pros and cons

If your team works in Zoho CRM every day, this is the sensible pick. The price is low, the limits are high, and you won't have to maintain a link between two companies' products.

Without the rest of Zoho, there's less reason to choose it, especially while the plan details are unclear. Jotform has a similar range of rules and says plainly that you get them on every plan.

**Where Zoho Forms shines:**
- **Lots of options for complex forms**: Four kinds of rules cover fields, pages, whole forms and values.
- **Cheap at high volume**: Basic takes 10,000 submissions a month for $10.
- **Forms within a form**: Subforms let people add several items, and they work without any code.

**What could be improved:**
- **It's hard to tell what's included**: The pricing page lists the rules without making their plans clear.
- **You only get three free forms**: That's fine for a trial but tight for a business.

### Zoho Forms pricing

We read these prices in November 2026, and they're for yearly billing:

- **Free**: $0 for 3 forms and 500 submissions a month.
- **Basic**: $10/month for 10,000 submissions a month.
- **Standard**: $25/month, with a higher submission limit. Zoho also sells larger plans above this one.

## 8. Gravity Forms

[![Gravity Forms homepage](/assets/blog/tools/gravity-forms.webp)](https://www.gravityforms.com/)

- **Best for:** WordPress sites that want to keep every entry on their own server
- **Pricing:** a yearly license at $59, $159 or $259, depending on sites and add-ons
- **What stands out:** rules apply to the emails and confirmation messages as well as the fields

[Gravity Forms](https://www.gravityforms.com/) is a paid plugin for WordPress. You build forms in a visual editor inside your dashboard, and it handles short contact forms as well as long ones with several pages, calculations, and a button to save and come back later.

Conditional logic comes with every license, and it works in more places than you might expect. You can use it on fields, on the notifications sent to your team and on the message people see at the end. Dog requests could go to one person and cat requests to another, for example. If you need rules that mix AND with OR, there's an add-on called Advanced Conditional Logic.

If you or your developer know WordPress well, there's more to explore, such as registering users, creating posts from entries and a REST API.

### Gravity Forms pros and cons

This is a great fit if your site is on WordPress and you care about where your data lives. At $59 a year, it's also the cheapest paid option in this guide.

If you use another website builder, it won't work for you. If you'd like to try your rules on a live form without paying, start with a free plan from one of the hosted tools, because Gravity Forms only offers a demo.

**Where Gravity Forms shines:**
- **Your entries stay with you**: They're stored on your own server and not in someone else's account.
- **Requests reach the right person**: Notifications can be routed by the answers, so you don't need a shared inbox.
- **Email tools are included from the start**: Basic comes with add-ons for HubSpot, Mailchimp, Brevo and others.

**What could be improved:**
- **No free version**: Check your rules in the demo before you buy a license.
- **Payments aren't on Basic**: Stripe, Square, PayPal and Mollie start on Pro.
- **Some useful add-ons are at the top**: Webhooks, signatures and partial entries need Elite.

### Gravity Forms pricing

Licenses are sold by the year, and the price depends on how many sites you have:

- **Basic**: $59 for 1 site.
- **Pro**: $159 for 3 sites, with payment add-ons and Zapier.
- **Elite**: $259 for unlimited sites, with Salesforce, webhooks, signatures and priority support.

## Which form builder with conditional logic should you choose?

Start with what should happen once the rules have done their work:

- You want the answers to decide which follow-up email goes out: **Claritia**
- You want a short, good-looking form or a scored quiz: **Typeform**
- You want to test real rules for free, with your team: **Fillout**
- You have a long application with a lot of branches: **Jotform**
- You work alone and want free logic with no submission cap: **Tally**
- You need to explain things before people answer: **Paperform**
- You need approvals, or you already use Zoho CRM: **Zoho Forms**
- You run WordPress and want to keep the entries yourself: **Gravity Forms**

For a small business like the pet boarding one, Tally's free plan is a sensible start. If you later find that you spend your evenings writing to first-time customers, that's the point where a tool like Claritia starts to pay for itself.

## How to test your rules before the form goes live

Write your rules on paper first, as "If they say X, show Y." You'll know how many you need, and you can try the same list in every tool. Then note what should happen on each path and check it yourself:

:::board
title: Testing a pet boarding form
columns: Answer | What should happen | Result
Cat | Jumps to the dates | +Works
Dog, large | Asks about other dogs | +Works
Yes, takes medicine | Opens the dose box | -Box stays hidden
Dog, then back to cat | Clears the dog answers | ~Still to test
pop: search | One broken rule | A dose could go missing
:::

The last line of that test is the one people tend to skip. Visitors change their minds, and if someone goes back to alter the first answer, details from the wrong branch can stay behind. Go back at least once on every path.

If your form shows a price, check the math in the same way. At $48 a night for a large dog and $5 a night for giving medicine, five nights should come to $265:

:::board
title: An estimate for 5 nights
columns: Item | Rate a night | Total
Large dog | $48 | $240
Medicine given by staff | $5 | $25
Estimate | $53 | #$265
pop: grid | 5 nights × $53 | Shown before the form is sent
:::

If you charge by the night, this [dog boarding calculator](/templates/pets-dog-boarding-calculator) already adds up nights, dogs, size, room and extras. You only need to put in your own rates.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days to test a form with rules, page skips and totals.

To see how the rules and the emails fit together, have a look at [forms in Claritia](/products/forms).

## FAQs about form builders with conditional logic

### What is conditional logic in a form?

It's a rule that changes the form based on an answer, such as showing a question about size only to people who picked "Dog." Everyone else never sees it.

### Which form builders have conditional logic on the free plan?

Tally, Fillout, Jotform, Typeform, Paperform and Claritia. Their limits are very different, from 10 responses a month on Typeform to 1,000 on Fillout, while Tally has a fair use policy and no set number.

### Does conditional logic make forms shorter?

It makes them shorter for the person answering. Your version may get longer, because you can add questions that only a few people will ever see.

### Can conditional logic do math?

The rules don't, but many form builders offer calculations beside them. Tally, Fillout, Typeform and Claritia include both for free, and you can use a total in a rule as well as show it to the visitor.

### Can a form route people based on their answers?

Yes. Jotform can send people to different thank-you pages, Gravity Forms can notify different colleagues, and Claritia can send a different series of emails to each group.
