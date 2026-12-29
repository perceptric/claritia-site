---
title: 8 Best Form Builders With Conditional Logic in 2027
seo_title: 8 Best Conditional Logic Form Builders in 2027
description: Compare 8 form builders with conditional logic. See which ones skip steps, run calculations and keep logic on the free plan, with real prices for 2027.
category: Forms
kind: logic
date: 2026-11-05
updated: 2026-12-26
---

Conditional logic is a set of rules that change a form while someone fills it in. A person who picks "Just browsing" skips the budget questions, and a person who picks "Ready to buy" sees the booking step.

Tally and Fillout are the best places to start for free, Jotform suits long forms with many branches, and Claritia carries the logic on into the follow-up emails. The same two words cover very different features, so check the rules before you build thirty of them in the wrong tool.

This guide explains what good form logic can do, how to test it, and how eight tools compare on rules, limits and price.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form with rules, step skips and totals, and test every path before you pay.

## Key takeaways

- Seven of these eight tools let you use a free plan or trial. Gravity Forms is paid from the start, with a demo to try first.
- Basic logic shows or hides one question. Deeper logic skips pages, works out totals and uses hidden values.
- Check what happens after the rules run: which ending people see, where the answer goes and which email they get.
- Top picks: [Claritia](/), [Typeform](https://www.typeform.com/), [Fillout](https://www.fillout.com/), [Jotform](https://www.jotform.com/), [Tally](https://tally.so/), [Paperform](https://paperform.co/), [Zoho Forms](https://www.zoho.com/forms/) and [Gravity Forms](https://www.gravityforms.com/).
- [Claritia](/) is the best match when the answers should also decide the follow-up email and reach your CRM.

Our prices are from December 22, 2026, read on each company's pricing page, and Claritia's are from December 29. For Zoho Forms, we read the limits on December 26 and the prices in November 2026.

## What is a form builder with conditional logic?

A form builder with conditional logic is a tool for making forms that follow "if this, then that" rules. A rule can show a question, hide it, skip a page or choose the ending.

Our example is a small pet boarding business, with illustrative details. It wants one booking request form for every pet, so it needs these rules:

| When the owner answers | The form does this |
|---|---|
| "Cat" | Skips the page of dog questions |
| "Dog" | Asks how big the dog is and whether it likes other dogs |
| "Yes, takes medicine" | Shows a box for the name and the dose |
| How many nights | Works out an estimated total |
| "It's our first stay" | Ends with an invitation to visit |

Theo has a large dog that takes a tablet each morning. His version of the form includes every dog question:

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

A form like this uses up to six features:

- Rules that show or hide a question
- Page skips that jump past whole steps
- Calculations for scores and totals
- Hidden fields that carry values such as UTM tags, the small labels in a link that name the campaign
- Different endings for different answers
- Logic in the emails sent after the form

You may not need all six. A contact form with one extra question works well with the first.

## How to choose a form builder with conditional logic

Start with your most complicated form and work backward. The word "logic" on a pricing page says very little, and these five checks show what you would really get.

### 1. Make sure the rules can skip whole pages

Showing and hiding single questions is enough for a short form. Once a group of questions depends on one answer, you need page skips.

The boarding form has several questions that only matter for dogs. One rule that skips the page is much easier to maintain than a separate rule for each question. Compare what Theo sees with what Ines sees, who has one healthy cat:

:::board
title: One form, two customers
columns: Question | Theo, large dog | Ines, one cat
Pet's name | +Shown | +Shown
Size | +Shown | #Skipped
Likes other dogs? | +Shown | #Skipped
Medicine: name and dose | +Shown | #Skipped
How many nights? | +Shown | +Shown
pop: flow | One rule skips the dog page | Medicine has a rule of its own
:::

In each tool you try, check that you can combine two answers in one rule, such as "dog" and "first stay", and that you can see all the rules in one place.

### 2. Test real rules on the free plan

A feature list can't show you how a rule behaves. Build it, answer the form as a customer would, and see whether it does what you meant.

Write down each path and the result you expect before you start. The notes from a first test might look like this:

:::board
title: Testing the boarding form
columns: Answer | What should happen | Result
Cat | Jumps to the dates | +Works
Dog, large | Asks about other dogs | +Works
Yes, takes medicine | Opens the dose box | -Box stays hidden
Dog, then back to cat | Clears the dog answers | ~Still to test
pop: search | One broken rule | A dose could go missing
:::

The last test is the one people forget. A visitor who changes the first answer can leave old answers behind.

Three details decide how far a free plan takes you: how many responses you can collect, which rules are held back for paid plans, and whether the tool's badge appears on the form.

***Pro tip:** Write your rules on paper as "If they say X, show Y" before you open any tool. You will know how many you need, and you can run the same test in each builder.*

### 3. Check that the form can add up answers

If your form needs a price, a score or a total, calculations matter as much as rules. Some tools include them for free, and others keep them for a higher plan.

They have three common uses:

- **An estimate:** nights multiplied by a nightly rate, shown before the customer sends the form.
- **A score:** points for each answer, so you can see who is a close fit.
- **A cutoff:** a total that decides which ending or question comes next.

For the boarding business, an estimate answers the most common question, "How much would five nights be?" With example rates, Theo's looks like this:

:::board
title: Theo's estimate for 5 nights
columns: Item | Rate a night | Total
Large dog | $48 | $240
Medicine given by staff | $5 | $25
Estimate | $53 | #$265
pop: grid | 5 nights × $53 | Shown before he sends the form
:::

### 4. Follow the answer after the form

Someone has to act on the result once the rules have run. If every answer lands in one inbox, a person still has to sort them.

The answer could go to an inbox or a spreadsheet, a CRM, a particular person chosen by the answers, or a follow-up email that changes with them. The best setups use the same answer twice, so a first-time customer and a regular each get the right message without any sorting:

:::steps
title: What one answer can do
form | Theo picks "first stay" | One tap in the form
flow | The ending changes | He's invited to visit
mail | The email changes too | It suggests a time to come by
check | Staff are prepared | They know it's a first stay
:::

### 5. Compare the caps as well as the price

A low price can come with a low limit. Check what each plan counts: responses or submissions a month, forms, people who can log in, and features held back, such as custom endings or partial responses.

Then compare the limit with your busiest month. The boarding business gets most of its requests before summer trips and the winter holidays:

:::chart
title: Boarding requests a month
unit:
February: 25
May: 60
July: 140
December: 115
:::

A plan with 100 free submissions covers February and May, then runs out in July and December, when the bookings matter most.

## The 8 best form builders with conditional logic in 2027

This table compares the tools on price and on the logic you can use before paying:

| Tool | Best for | Free plan | Paid from | Logic on the free plan |
|---|---|---|---|---|
| [Claritia](/) | Forms that branch into follow-up emails | Yes, 100 submissions a month | $47 a month, billed yearly | Yes, with step skips and calculations |
| [Typeform](https://www.typeform.com/) | One question at a time | Yes, 10 responses a month | $28 a month, billed yearly | Yes, with scores and calculations |
| [Fillout](https://www.fillout.com/) | Generous free limits | Yes, 1,000 responses a month | $15 a month, billed yearly | Yes, with calculations |
| [Jotform](https://www.jotform.com/) | Long forms with many rules | Yes, 5 forms and 100 submissions a month | $34 a month, billed yearly | Yes |
| [Tally](https://tally.so/) | Free forms with no submission cap | Yes, unlimited within fair use | $24 a month, billed yearly | Yes, with calculations |
| [Paperform](https://paperform.co/) | Forms that read like a page | Yes, 30 submissions a month | $49 a month, billed yearly | Yes, calculations from Pro |
| [Zoho Forms](https://www.zoho.com/forms/) | Teams already on Zoho | Yes, 3 forms and 500 submissions a month | $10 a month, billed yearly (November 2026) | Not clear on the pricing page |
| [Gravity Forms](https://www.gravityforms.com/) | WordPress sites | No free version | $59 a year | On every license |

If you plan to run a live form on a free plan, the monthly limit matters most. Tally is unlimited within fair use, and these are the limits of the other five tools with logic on a lasting free plan:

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

[Claritia](/) is an agentic marketing platform for email, social posts, forms and campaigns, and it is made by us. Choose it if someone's answers should decide which email goes out next.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

One sentence is enough to start a form, or you can begin with one of 1,000 templates. You then add rules, page skips and totals. The same answers do a second job after the form is sent. At the boarding business, a first-time customer gets an email about visiting, and a returning one gets a short confirmation of the dates.

You set this up in a workflow. This one belongs to a company that gives quotes, and it splits by team size where the boarding business would split by "first stay":

![A Claritia workflow that starts from a form, branches on an answer, and takes different steps on each side](/assets/blog/ui/ui-forms-follow-up.webp)

Claritia drafts the emails, and you approve them before the workflow goes live. Theo, who has never visited, could receive this one:

:::email
from: Your pet boarding team
subject: Would you and Biscuit like to look around first?
Hi Theo, thanks for asking about 5 nights in July. We'd be glad to meet Biscuit.
Since it's your first stay with us, you're welcome to come by any weekday after 3 and see the kennels.
button: See photos of the kennels
pop: flow | Sent for "first stay" | Returning customers get another email
:::

### Key features

- **Logic on every plan:** rules, step skips, calculations and formulas all work on the Free plan too.
- **Hidden fields:** the form can save UTM tags and the page a visitor came from, and fill in known answers from the link.
- **Branching follow-ups:** a workflow takes a different path for each answer or click.
- **Claritia's AI form builder:** it writes the questions from a plain sentence, ready for your rules.

### Pros

- **A complete test before you pay:** every kind of rule is open on the Free plan and during the trial.
- **One set of answers for form and email:** nobody has to sort people by hand.
- **Teammates are free:** the number is unlimited on every paid plan.

### Cons

- **It's a newer tool:** the well-known names have larger app marketplaces and communities.
- **No Zapier or Make apps yet:** check their status before you plan around them.
- **No built-in meeting booking:** you would use a scheduling tool next to it.

### Pricing

The trial lasts 14 days, needs no card, and covers 1,000 emails, 250 form submissions and 100 AI credits. After it, you move to the Free plan unless you pick another. Every plan has the same form logic, so you choose mostly by volume:

- **Free:** $0 for one person, with 500 emails, 100 submissions and 100 AI credits a month. Forms carry a Claritia badge.
- **Growth:** $59 a month, or $47 when you pay for the year. The monthly limits are 10,000 emails, 2,500 submissions and 2,000 AI credits. Your own email wording and timing start here, along with CRM connections, e-signatures and Stripe payments.
- **Pro:** $199 a month, or $159 when you pay for the year. The limits rise to 50,000 emails, 10,000 submissions and 7,500 AI credits. It adds partial answers and a custom sending domain for follow-ups.
- **Scale:** $499 a month, or $399 when you pay for the year. Submissions are unlimited, with 200,000 emails and 20,000 AI credits a month. Salesforce and forms on your own domain are the main additions.
- **Enterprise:** custom volume and a named account manager.

A pack of 10,000 more emails costs $15 on Growth, $10 on Pro and $7 on Scale.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and build your first branching form, with 14 days to test each path.

## 2. Typeform

[Typeform](https://www.typeform.com/) is a form builder known for its design, and it shows one question at a time. That format hides the branching well: a person who skips four questions never notices, because the next question on screen is always one that fits.

Logic is on every plan, including the free one, along with scores and calculations. A score helps when space is limited. The boarding business could rate each request for its last free kennels:

:::score
title: Is this stay a good fit?
The dates fall in a slower week | +40
Gets on with other dogs | +30
Has stayed before | +20
Needs medicine twice a day | -10
verdict: Send to the booking page
:::

Requests above 60 points could go to the booking page, and the rest to a "let's talk first" ending. Keep safety requirements out of the score. Up-to-date vaccinations should be a separate rule, so that points can't make up for a missing one.

[![Typeform homepage](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

Typeform works for surveys and quizzes too. It accepts video and audio replies, sends responses to tools such as HubSpot, Google Sheets and Notion, and books Calendly meetings. Payments and file uploads need a paid plan.

### Key features

- **One question at a time:** a long branching form stays easy to follow.
- **Typeform AI:** it can draft a form from a prompt.
- **AI answer analysis:** it sums up open-ended replies, on Business.

### Pros

- **Smooth branching:** skipped questions leave no gaps on the page.
- **Design control:** you can adjust how each question looks.

### Cons

- **Tight response limits:** July's 140 requests are more than Basic includes.
- **A free plan for testing only:** ten responses check your rules and little more.

### Pricing

All prices are billed yearly:

| Plan | Price a month | Responses a month |
|---|---|---|
| Free | $0 | 10 |
| Basic | $28 | 100 |
| Plus | $56 | 1,000 |
| Business | $91 | 10,000 |

Count last month's form answers before you choose. At the limit, Typeform makes your forms private until the next month, unless you upgrade or add responses.

## 3. Fillout

[Fillout](https://www.fillout.com/) is an online form builder for branded forms, surveys and quizzes. It suits you if you want to build a complicated form and run it free for a while.

The free plan has logic, calculations, payments and file uploads, with 1,000 responses a month and unlimited forms and seats. You and your colleagues can test rules with real visitors at real volume.

The gap to know about is endings. Custom endings and redirects start on Starter, so the free form says the same goodbye to everyone. The boarding business wants three:

:::board
title: Endings for the boarding form
columns: Answer | Ending page | Fillout plan
First stay | Come and see the kennels | ~Starter
Returning customer | We're checking your dates | ~Starter
No vaccination record | Please send the vet's note | ~Starter
pop: page | One ending on the free plan | Everyone gets the same goodbye
:::

You can also build scheduling forms that sync with Google Calendar or Outlook, PDFs from the answers, and login forms where people edit what they sent. Login forms and signatures need Starter.

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

### Key features

- **Two ways to build:** drag and drop, or a description for its AI.
- **Free integrations:** HubSpot, Airtable, Google Sheets, Notion and Mailchimp.
- **Partial submissions and drop-off rates:** on Business.

### Pros

- **Room for a busy month:** the free limit is about seven times July's requests.
- **No seat charges:** everyone who maintains the rules can log in.

### Cons

- **A badge on free forms:** it disappears completely on Pro.
- **Salesforce costs more:** it takes the Team or Enterprise plan.

### Pricing

Fillout is free for 1,000 responses a month. Billed yearly, Starter costs $15 a month for 2,000 responses, Pro costs $40 for 5,000, and Business costs $75 with no response limit.

## 4. Jotform

[Jotform](https://www.jotform.com/) is a drag and drop form builder that handles long, detailed forms well. If yours is an application or an intake form with dozens of branches, start here.

Its rules can show fields, skip pages, change emails and send people to different thank-you pages. Jotform says conditional logic is on every plan, including the free one.

With that many rules, clear names matter. This list is easy to check because each question has a short label:

:::board
title: Rules for the boarding form
columns: If | Then | Type
Pet type is Dog | Show the dog page | #Page
Medicine is Yes | Show the dose box | #Field
First stay is Yes | Show the visit page at the end | #Thank-you page
Nights is over 14 | Email the manager | #Email
pop: pen | Short names help | "If Question 14 is Yes" explains nothing
:::

Around the rules, you get prefilled fields, translations, recurring payments, PDFs made from submissions, and links to CRMs and spreadsheets. Businesses, schools, nonprofits and public agencies all use it.

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

### Key features

- **Four kinds of rules:** fields, pages, emails and thank-you pages.
- **Answer piping:** a later question can repeat an earlier answer.
- **AI help:** the form generator is free to use, and AI Agents are on every plan with limits by tier.

### Pros

- **A wide range of rules:** it copes with forms that have dozens of branches.
- **Logic at no cost:** you can build the complete form on Starter.

### Cons

- **A small free plan:** 100 submissions would run out in July.
- **One user on each plan below Enterprise:** colleagues can't have their own login.

### Pricing

Starter is free, with 5 forms and 100 submissions. Bronze costs $34 a month for 1,000 submissions, Silver $39 for 2,500 and Gold $99 for 10,000, all billed yearly.

## 5. Tally

[Tally](https://tally.so/) is a form builder that includes logic and math at no charge. It is the best value here for a solo founder or a small team.

The free plan has conditional logic, calculations, and unlimited forms and submissions within its fair use rules. That covers the boarding form's dog page, its nightly total and a busy July.

Building in Tally feels like writing in a document. You type the questions, then insert blocks for ratings, uploads, signatures, payments, logic, calculations and hidden fields. Answer piping lets a later question use the pet's name:

:::chat
Your form: Who's coming to stay with you?
Ines: Miso
Your form: How many nights will Miso be here?
Ines: Four
:::

You can embed a form or show it as a popup, and answers can go to Notion, Airtable or Google Sheets. Tally is hosted in Europe and doesn't use cookie tracking.

[![Tally homepage](/assets/blog/tools/tally.webp)](https://tally.so/)

### Key features

- **Logic blocks in the document:** each rule sits next to the question it affects.
- **Stripe payments and signatures:** on the free plan.
- **Languages:** more than 45, including right-to-left ones.

### Pros

- **No submission limit to watch:** within fair use, a busy month doesn't cost more.
- **Quick to learn:** if you can edit a document, you can build a form.

### Cons

- **Drop-off data costs more:** partial submissions and drop-off analytics start on Pro.
- **Fewer native integrations:** you may rely on Zapier or Make.

### Pricing

Free covers unlimited forms and submissions within fair use. Pro costs $29 a month, or $24 billed yearly. Business costs $89, or $74 billed yearly. Paying for the year takes off two months.

## 6. Paperform

[Paperform](https://paperform.co/) is a form builder that mixes questions with text and pictures. It works well for quotes, bookings and any question that needs explaining first.

A Paperform form looks like a web page. The boarding business could show photos of the kennels, explain how a stay works, and ask for dates and pet details further down the same page. You can switch to one question at a time if you prefer.

[![Paperform homepage](/assets/blog/tools/paperform.webp)](https://paperform.co/)

Conditional logic is on every plan, while spreadsheet-style formulas for prices and scores start on Pro. You can test your rules for free, but a nightly total means paying.

### Key features

- **Appointment field:** on every plan, with Google Calendar sync.
- **Calculations assistant:** AI help with formulas, from Pro.
- **Payments:** Stripe, PayPal, Braintree and Square on every plan.
- **Contracts:** you can send one to sign through Papersign.

### Pros

- **Space to explain:** people read what they need right where they decide.
- **Unlimited submissions on Pro:** within fair use.

### Cons

- **A very small free plan:** 30 submissions a month is just above February's 25 requests.
- **Partial responses cost more:** they start on Pro.

### Pricing

After the free plan, Pro costs $49 a month and Business $124, both billed yearly. Going from $0 to $49 is a large step, so be sure you will use the page layout first.

## 7. Zoho Forms

[Zoho Forms](https://www.zoho.com/forms/) is Zoho's form builder, made to work with the company's other apps. If your team already uses Zoho CRM, it is the natural choice. Without that, there is less reason to pick it.

Its rules are detailed. The pricing page lists field rules, form rules, page rules and set value actions, each with an advanced version. It doesn't make clear which plan has which, so ask before you commit.

Zoho Forms is strongest when answers go through review. A long stay, for example, might need two approvals:

:::board
title: Stays waiting for approval
columns: Pet | Request | Step
Miso | 4 nights | +Approved
Biscuit | 5 nights, medicine | ~With the manager
Rocky | 21 nights | ~Needs a second approval
pop: users | Long stays get two checks | Short ones move faster
:::

It can also build a form from a prompt, turn PDFs or photos of paper forms into online ones, read business cards or IDs, and collect entries offline in a mobile app.

[![Zoho Forms homepage](/assets/blog/tools/zoho-forms.webp)](https://www.zoho.com/forms/)

### Key features

- **Four rule types:** field, form and page rules, and set value actions.
- **Zoho CRM:** a CRM field and the integration are on every plan.
- **Subforms and payments:** both work without code.

### Pros

- **Detailed rules:** complex forms have plenty of options.
- **High limits:** Basic accepts 10,000 submissions a month.

### Cons

- **Unclear plan limits:** it is hard to tell which rules your plan includes.
- **A small free plan:** it stops at three forms.

### Pricing

The free plan has 500 submissions a month. When we read the prices in November 2026, Basic cost $10 a month and Standard $25, billed yearly.

## 8. Gravity Forms

[Gravity Forms](https://www.gravityforms.com/) is a paid form plugin for WordPress. Choose it if you want every entry stored on your own server.

Conditional logic is on every license, and it works on fields as well as on the emails and confirmation messages sent afterward. The boarding business could send dog requests to one person and cat requests to another. An add-on handles rules that mix AND with OR.

The visual editor covers simple contact forms and long ones with several pages, calculations, and save and continue. If you know WordPress well, you can go further with user registration, posts created from entries and a REST API.

[![Gravity Forms homepage](/assets/blog/tools/gravity-forms.webp)](https://www.gravityforms.com/)

### Key features

- **Notifications routed by the answers:** the right person gets each request.
- **Advanced Conditional Logic:** an add-on for grouped AND and OR rules.
- **HubSpot and email tools:** their add-ons come with Basic.

### Pros

- **Your own data:** entries stay on your server.
- **Logic in both places:** the same answers can control the form and its emails.

### Cons

- **No free version:** a demo is available, so test your rules there before you buy.
- **WordPress only:** it doesn't work with other site builders.
- **Useful extras cost more:** payments start on Pro, and webhooks and partial entries need Elite.

### Pricing

- **Basic:** $59 a year for 1 site.
- **Pro:** $159 a year for 3 sites.
- **Elite:** $259 a year for unlimited sites.

## Which form builder with conditional logic should you pick?

Decide what should happen once the rules have run, then choose:

- **The answers should change the follow-up email:** [Claritia](/).
- **You want to run real rules for free:** [Tally](https://tally.so/), or [Fillout](https://www.fillout.com/) with up to 1,000 responses a month.
- **The form is a long application with many branches:** [Jotform](https://www.jotform.com/).
- **The look of each question matters most:** [Typeform](https://www.typeform.com/).
- **People need to read before they answer:** [Paperform](https://paperform.co/).
- **Answers go through approvals or into Zoho CRM:** [Zoho Forms](https://www.zoho.com/forms/).
- **Entries must stay on your own WordPress server:** [Gravity Forms](https://www.gravityforms.com/).

The boarding business should start with Tally. Its free plan covers the dog page, the nightly total and the 140 requests in July. If staff then spend their evenings writing to first-time customers, Claritia Growth is worth $47 a month billed yearly, because it sends each group its own email.

If you price stays by the night yourself, our [dog boarding calculator](/templates/pets-dog-boarding-calculator) already adds up nights, dogs, size, room and extras. Keep the formula and change the rates.

***Pro tip:** Before a form goes live, fill it in once for every path, and go back at least once to change your first answer. Forgotten rules usually show up there.*

## FAQs about form builders with conditional logic

### What is conditional logic in a form?

It's a set of "if this, then that" rules inside the form. For example, "If someone picks Dog, show the question about size." Everyone else never sees that question.

### Which form builders have conditional logic on the free plan?

Typeform, Fillout, Jotform, Tally, Paperform and Claritia all include it. Their free limits run from 10 responses a month on Typeform to unlimited within fair use on Tally. Claritia's free plan stops at 100 submissions a month.

### Does conditional logic make forms shorter?

Yes, for the person filling it in, who has fewer questions to get through. The form behind it may get longer, because you can add questions that only a few people see.

### Can conditional logic do math?

Often, because many builders pair logic with calculations. Tally, Fillout, Typeform and Claritia have both on their free plans. You can show the total to the visitor or use it in a rule.

### Can a form route people based on their answers?

Yes. Rules can send each person to a different page or thank-you message. In Claritia, the follow-up emails can branch on the answers as well, and writing them in your own words takes Growth.

## Get started with Claritia

Choose the tool whose rules cover your most complicated form, and make sure the answers lead somewhere useful. A small test tells you most of what you need to know:

1. Ask one question that splits visitors into two groups.
2. Show each group its own next question.
3. Plan one short follow-up email for each group.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build that two-path form today and see where each answer leads.

To look around first, see how [Claritia forms](/products/forms) handle logic and start follow-up emails.
