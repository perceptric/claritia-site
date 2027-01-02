---
title: What Is a Multi-Step Form? How It Works and 6 Examples (2027)
seo_title: What Is a Multi-Step Form? 6 Examples (2027)
description: What is a multi-step form? Learn when it beats a single page, how to split questions into steps, use progress bars and skips, plus 6 multi-step form examples.
category: Forms
kind: form
date: 2026-11-19
updated: 2027-01-02
---

A multi-step form is a form split into several short pages, with a **Next** button between them. It can ask the same questions as a single long page, but people see only a few at a time and skip the pages that don't apply to them.

If people keep giving up on your long form, try splitting it before you cut any questions. Seeing twenty fields at once can put people off before they read the first one.

This guide explains when a multi-step form is worth it, how to split your questions, how to use progress bars and page skips, and what six real multi-step forms ask, page by page.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to split your long form into short pages, with a progress bar and page skips.

## Key takeaways

- Use a multi-step form when you need more than six or seven answers, or when different people need different questions. Keep short forms on one page.
- Start with easy questions, keep each page on one topic, and leave file uploads and long answers for the end.
- Skip rules shorten a form the most, because nobody reads a page that doesn't apply to them.
- Partial answers show you where people stop, so you can fix that page and follow up with the people who left.
- [Claritia](/), [Typeform](https://www.typeform.com/), [Fillout](https://www.fillout.com/), [Tally](https://tally.so/) and [Gravity Forms](https://www.gravityforms.com/) all handle multi-step forms well. They differ in which plan saves partial answers.

## What is a multi-step form?

A multi-step form shows one group of questions at a time. You answer the group, select **Next**, and move on. Most have three parts:

- **Pages:** each one holds a few questions on the same topic.
- **A progress bar:** it shows how far you've come and how much is left.
- **Logic:** it skips pages that don't apply, based on earlier answers.

It's also called a multi-page form, a step form or a wizard. A close relative shows a single question on each screen, the style [Typeform](https://www.typeform.com/) is known for.

Most of the examples below use one form, and its details and numbers are illustrative. Say you work at a small payroll software company, and every new customer fills in the same setup form before their first payday. It has 32 questions, and on one long page it looks like an afternoon's work. Split by topic, it becomes seven pages, and two of them appear only for some customers:

:::board
title: A 32-question setup form in seven pages
columns: Page | Questions | Who sees it
Your company | 7 | +Everyone
Contractors | 4 | ~With contractors
Pay schedule | 4 | +Everyone
Deductions | 4 | +Everyone
Current provider | 6 | ~Switching tools
Uploads | 4 | +Everyone
Review and sign | 3 | +Everyone
pop: flow | Two pages are optional | An earlier answer decides
:::

## When to use a multi-step form

Use one when the form is long, or when people need different questions. These are the signs:

- **You need more than six or seven answers.** Intake forms, applications and quote requests feel lighter in small groups.
- **Different people need different questions.** Someone reporting a bug and someone asking about an invoice should each see only their own details page.
- **You want an easy start.** One or two simple choices on the first page get people going before they hesitate.
- **The form ends with a result.** A price or a score makes a satisfying last step.

Keep a newsletter sign-up, an RSVP or a three-field contact form on one page. Splitting those adds a click and gives people nothing in return.

The payroll company has four forms, and only two of them need steps:

:::board
title: Which forms to split
columns: Form | Questions | Layout
New customer setup | 32 | +Several pages
Price quote request | 8 | +Several pages
Ask us a question | 3 | One page
Newsletter sign-up | 1 | One page
:::

## How does a multi-step form work?

Five things happen from the first page to the last:

1. **The visitor sees page one.** It holds a few easy questions or a single choice.
2. **They select Next.** The form checks the answers on that page before it moves on.
3. **Logic picks the next page.** Based on the answers so far, the form shows the right page or jumps past the ones that don't apply.
4. **The progress bar moves forward.** The visitor always knows how much is left.
5. **The last page sends the form.** A thank-you screen, a result or a link to book a call follows.

The check in step 2 saves frustration. On a long single page, people often learn about a typo only after they press the button at the bottom, and then they have to search for it.

Take a new customer who's switching from another payroll tool and doesn't pay any contractors. This is the first page they see:

:::form
title: Your company
text: About 10 minutes. Have your last payroll report nearby.
Name | Leo Marsh
Work email | leo@example.com
Company | Example Labs
How many people do you pay? | 1–10 / *11–50* / 51–200
Do you pay contractors? | Yes / *No*
button: Next
pop: flow | One answer skips a page | No contractors, so Pay schedule is next
:::

## How to split questions into steps in a multi-step form

Write every question on its own line, then group the ones people would think about together. Each group becomes a page. These five habits put the pages in a good order.

### 1. Open with a question people can tap

Start with a simple choice, such as what someone needs or how big their team is. Tapping a button takes less effort than typing a name and email, so people get started without a second thought.

### 2. Keep each step on one topic

A page feels focused when its questions belong together: contact details, the project, the budget, the timeline. If a page title needs the word "and", as in "Your budget and your address", you probably have two pages.

Give each page a title that says what it covers, such as "Your pay schedule". It tells people why you're asking and gives the progress bar meaning.

### 3. Aim for three to five questions a page

That's short enough to take in at a glance. A page of familiar details, such as name, email and phone, can hold a few more. Open each page on your phone, and split any page that needs a lot of scrolling.

### 4. Think about where contact details go

The right place depends on how sure the person is that they'll finish:

- **On a lead form,** name and email often work better on a later page, after people have put in a little time.
- **On a setup or intake form,** they can go first, because the person already plans to finish.

A customer who has already signed up won't be put off by a page that asks for their name. Someone who only wants a price is less committed.

### 5. Save the harder questions for the end

Long written answers and file uploads take more effort. People are more willing to do them once most of the form is behind them. If you need documents, say so on the first page, so people have them ready.

Together, the five habits give the 8-question price quote form this order:

:::steps
title: Page order for the price quote form
check | What do you need? | 1 question, answered with a tap
list | Your team | 3 questions on size, countries and tools
cal | Timing | 2 questions, including the first payday
mail | Where to send the quote | 2 questions, name and email
:::

## Why use a progress bar in a multi-step form?

People are more patient when they can see the end. Without a progress bar, someone on page three can't tell whether two pages are left or ten.

The bar has to be accurate. When logic skips a page, the bar should jump ahead too, so people see they're closer to the finish. This is what the customer with no contractors would see:

:::board
title: Progress through the setup form with no contractors
columns: Page they see | Progress
Your company | 1 of 7
Pay schedule | 3 of 7
Deductions | 4 of 7
Current provider | 5 of 7
Uploads | 6 of 7
Review and sign | 7 of 7
pop: bolt | Straight from 1 to 3 | The contractors page is skipped
:::

For a very long form, a step count such as "Step 2 of 5" can be clearer than a bar alone.

In Claritia, multi-page forms come with a progress bar on every plan, including Free.

## How to skip steps in a multi-step form

Add a skip rule, which reads an answer and jumps past the pages that don't fit. In an onboarding survey, for example, someone who plans to set up your tool on their own can skip the page about a setup call.

The setup form needs two rules, one for contractors and one for switching from another tool. Together they give you four versions of the form without building four forms. The counts are the most each customer could be asked:

:::board
title: What two skip rules do for each customer
columns: Customer | Contractors | Provider | Questions
First payroll tool, employees only | Skipped | Skipped | 22
Switching, employees only | Skipped | +Shown | 28
First payroll tool, with contractors | +Shown | Skipped | 26
Switching, with contractors | +Shown | +Shown | 32
pop: check | Four paths to test | One test answer for each
:::

The contractors page holds 4 questions and the current provider page holds 6, so a customer who needs neither answers 10 fewer.

Keep the rules simple, and test each path before you share the form. Our guide to [form builders with conditional logic](/blog/best-form-builder-with-conditional-logic) compares what different tools can do.

***Pro tip:** Before you build the rules, draw the pages as boxes and connect them with arrows. Two arrows leaving a box means you need a rule there. A box with no arrow going in is a page nobody will see.*

## How to save partial answers in a multi-step form

Turn on partial answers in your form builder, if your plan includes them. Some people leave partway through any form, and this saves what they typed. It helps you in two ways:

- **You can fix the form.** You see which page loses the most people.
- **You can follow up.** If the person already gave an email address, you can offer help.

Suppose 40 customers start the setup form in January. The page-by-page count shows you where to look first. The two optional pages are left out, because nobody stopped on them:

:::board
title: Where 40 customers stopped
columns: Page | Reached it | Left here
Your company | 40 of 40 | 1
Pay schedule | 39 of 40 | 2
Deductions | 37 of 40 | 1
Uploads | 36 of 40 | -16
Review and sign | 20 of 40 | 0
pop: flag | Fix the uploads page first | 16 of the 20 who left stopped here
:::

Nearly half of the people who reach the uploads page stop there, most likely because they don't have their documents at hand. You can make the uploads optional, or let people come back to them later.

You can also write to the people who stopped. Add a short note near the form that says you save unfinished answers, and follow up only when your privacy policy allows it. Someone who stopped at the uploads page on Tuesday could receive this:

:::email
from: Your payroll app
subject: Your payroll setup is nearly done
Hi Amara, you got as far as the uploads page on Tuesday, so most of the setup is finished.
If you can't find your last payroll report, send what you have. We'll work out the rest with you.
button: Finish my setup
:::

A related feature, usually called save and finish later, puts the visitor in charge. They ask for a link by email, and it opens the form where they stopped. It suits long forms where people need to go and find a document.

In Claritia, saving to finish later and seeing which page people leave from are on every plan.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to see which page of your form people leave from, so you know what to fix.

## Examples of multi-step forms

Each example is a real template you can fill in now. Look at three things in each: what the first page asks, which answer decides the next page, and how the form ends.

All six are on the [multi-page form templates](/templates/multi-page) page, among more than 480 forms that take people through one page at a time.

:::chart
title: How many questions each example holds
unit:
Demo request, 2 pages: 8
Discovery questionnaire, 3 pages: 9
Onboarding survey, 5 pages: 22
Case evaluation, 6 pages: 26
Job application, 6 pages: 30
Tax prep intake, 7 pages: 32
:::

The larger numbers are the most anyone would answer. Skipped pages bring them down.

### 1. Multi-step demo request form

The [demo request](/templates/saas-demo-request) form has 8 questions over 2 pages, which makes it a good first one to copy.

- **Page 1, "A bit about your team":** team size, current tools, goals and timing.
- **Page 2, "Your details":** name, work email, company and job title.

It puts contact details second, as habit 4 suggests for a lead form. The first question is a single tap:

:::form
title: Demo request
text: Page 1 of 2, a bit about your team
Team size | Just me / 2–10 / *11–50* / 51–200
What do you use today? | Spreadsheets
What do you want to get done? | Stop losing track of new leads
When are you hoping to start? | *Within a month* / In 1–3 months / Just researching
button: Next
:::

### 2. Multi-step discovery questionnaire

The [discovery questionnaire](/templates/consulting-discovery) is for consultants. It has 9 questions over 3 pages, in the order a client would tell the story:

- Where things stand today
- Where they want to be
- Who makes the decision, and when

You read the answers before the first call, so neither of you spends it on background.

### 3. Multi-step onboarding survey

The [onboarding survey](/templates/saas-onboarding-survey) has 22 questions over 5 pages, from team and tools through to goals and setup help.

One answer changes the ending. People who pick "I'll set it up myself" skip the setup call page. Everyone else chooses days and times for a call.

### 4. Multi-step case evaluation form

The [case evaluation](/templates/legal-case-evaluation) form has 26 questions over 6 pages, and nobody sees all of them. The first page asks only for a location and the type of case, and the type decides what comes next:

- **Personal injury:** injury details.
- **A family matter:** family questions.
- **A work or business case:** questions about the job or the business.
- **Anything else:** straight to the timeline.

Everyone then describes what happened, adds any documents, and finishes with contact details and a consent box. Someone with an injury case answers 17 questions at most.

### 5. Multi-step tax prep intake form

The [tax prep intake](/templates/accounting-tax-intake) form is built the same way as the payroll setup form in this guide, with one topic on each page. Two of its 7 pages depend on earlier answers:

- **Dependents:** people with no dependents skip it.
- **Business income:** only people with self-employment or business income see it.

It holds 32 questions in all, and it ends with file uploads and a signature, so the slow parts come last.

:::banner picture
title: See a page get skipped
text: Answer "No" to dependents, and the form skips that page.
button: Open the tax prep form
link: /templates/accounting-tax-intake
show: /assets/blog/ui/tpl-accounting-tax-intake-cover.webp
:::

### 6. Multi-step job application form

The [job application](/templates/hr-job-application) has 30 questions over 6 pages. It covers the applicant, the role, experience, education and a few extra questions, then ends with uploads and consent.

Applicants who pick "None yet" for their years of experience skip the experience page, so first-time job seekers don't face a page of empty boxes.

## Common multi-step form mistakes

Each of these is quick to fix once you know to look for it.

### 1. Adding too many steps

Four fields across four pages is just extra clicks. Keep short forms on one page.

### 2. Starting with a hard step

A long text box or a file upload at the start can stop people before they begin. If you ask for the last payroll report on page one, people will leave to look for it and might not come back.

### 3. Leaving out a back button

People often want to correct an earlier answer. If they can't go back without losing the rest, they either start again or send you something wrong.

### 4. Sharing the form before testing every path

A skip rule that sends people to the wrong page affects everyone in that group, and they rarely write in to tell you. Fill in the form once for each kind of visitor. The payroll setup form has four, one for each row of the skip rules above.

### 5. Ending with no next step

After six pages, a bare "Submitted" is a letdown. Tell people what happens next, such as when they'll hear from you.

Check your own form against this comparison:

:::compare
left: A form that loses people
right: A form that people finish
"Upload your last payroll report" on page one | "How many people do you pay?" on page one
Everyone sees the contractors page | Only customers with contractors see it
No way back to page two | A back button that keeps every answer
"Submitted" | "We'll call you by Friday"
:::

## Tools that can build a multi-step form

All five tools can split a form into pages. The biggest difference is what you pay to see partial answers. We read these prices on December 22, 2026, and Claritia's on January 2, 2027:

| Tool | Multi-step forms start on | Partial answers start on |
|---|---|---|
| Claritia | Free plan, 100 submissions a month | Save and finish later, on every plan |
| [Typeform](https://www.typeform.com/pricing) | Free plan, 10 responses a month | Basic, $28 a month billed yearly |
| [Fillout](https://www.fillout.com/pricing) | Free plan, 1,000 responses a month | Business, $75 a month billed yearly |
| [Tally](https://tally.so/pricing) | Free plan, unlimited within fair use | Pro, $29 a month ($24 billed yearly) |
| [Gravity Forms](https://www.gravityforms.com/pricing/) | Basic, $59 a year for one site | Elite, $259 a year |

If partial answers are the main thing you need, Gravity Forms and Tally cost the least here. Gravity Forms needs a WordPress site.

### 1. Claritia

[Claritia](/) is an agentic marketing platform where forms, email, social posts and campaigns share one workspace. Its multi-step forms are on every plan, and each finished form can start a series of emails.

[![Claritia homepage](/assets/blog/tools/claritia-home.webp)](/)

**How you build one:** you describe the form to Tia, the AI agent, and say how you'd like it divided, such as "company details first, uploads last". She writes the questions and the pages. You can also start from one of more than 1,000 templates, or paste a Typeform or Tally link. In the **Logic** tab, you choose which answers show a question, skip to a later page or end the form early. **Test logic** then shows which pages a given person would see.

**What matters for a long form:**

- **Save and continue later:** people can stop on any form with several pages and come back through a link that works for 30 days.
- **Drop-off by page:** the results show how many people viewed the form, reached each page and submitted it. That's the count you need to spot a page like the uploads one above.
- **Two ways to split it:** you can group questions into pages or show one question at a time.
- **Totals across pages:** a calculation can use answers from earlier pages and show a price at the end. An extra can appear only when someone asks for it, like the onboarding line here.
- **Prefilled answers:** a link can carry what you already know, so a customer doesn't type their company name again.

![A Claritia price summary where the onboarding line is shown only when the answer to Onboarding is Yes](/assets/blog/ui/ui-forms-plan-quote.webp)

**Who benefits most:** teams with onboarding, intake or quote forms, where people need to find a document halfway through. The workflow behind the form sends the confirmation, tells your team, and can ask for a missing file a few days later.

**Limits:**

- Save and continue later is the visitor's choice. Don't count on it as a list of everyone who left, because Typeform and Tally show more of what people typed before they stopped.
- Skips only go forward, so a rule can't return someone to an earlier page.
- Drop-off is counted for each page, so a page with six questions won't tell you which one is the problem.
- There's no A/B test to compare a three-page version with a five-page one.

**Price:** the Free plan takes 100 submissions a month and includes pages, progress bars, logic and saving. Growth costs $59 a month ($47 billed yearly) for 2,500 submissions, and sends answers to your CRM.

**Strong fit:** forms where an email should go out as soon as someone finishes. **Look elsewhere if** you need more than 100 free submissions a month, which Fillout and Tally both offer.

### 2. Typeform

[Typeform](https://www.typeform.com/) is a form builder that shows one question on each screen. Marketing, product, HR and customer teams use it for forms, surveys and quizzes that feel like a conversation.

[![Typeform homepage](/assets/blog/tools/typeform.webp)](https://www.typeform.com/)

It drafts and brands a form from a written prompt, takes video and audio replies, and summarizes themes and sentiment with AI. It connects to Calendly, HubSpot, Google Sheets and Notion, and takes Stripe payments on paid plans.

Logic with branching is on the free plan. Drop-off analysis, which shows the question where people leave, starts on Business at $91 a month billed yearly.

**Strong fit:** short, polished surveys and quizzes. **Look elsewhere if** you expect more than 10 responses a month and want to stay on a free plan.

### 3. Fillout

[Fillout](https://www.fillout.com/) is an online form builder that puts most multi-step features on its free plan. You describe the form for its AI to build, or use drag and drop.

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

- **On the free plan:** multi-page forms, conditional logic, file uploads, payments, PDFs and a way for people to resume a form they've started.
- **From Starter, $15 a month billed yearly:** signatures, and login forms that let people edit past answers.
- **On Business:** partial submissions, drop-off rates and custom domains.

It also has scheduling forms that sync with Google Calendar or Outlook.

**Strong fit:** multi-step forms with payments and logic at no cost. **Look elsewhere if** you need partial answers on a small budget.

### 4. Tally

[Tally](https://tally.so/) is a form builder that works like a document. You type your form and add blocks for contact details, file uploads, ratings, signatures and Stripe payments.

[![Tally homepage](/assets/blog/tools/tally.webp)](https://tally.so/)

The free plan covers multi-page forms, conditional logic, calculations, hidden fields and answer piping, which repeats an earlier answer inside a later question. You can embed a form or show it as a popup, and send submissions to Notion, Slack, Airtable or Google Sheets.

Drop-off analytics come with Pro, alongside partial submissions. Tally is hosted in Europe, with no cookie tracking.

**Strong fit:** small teams that want unlimited forms now and partial answers later. **Look elsewhere if** you want email campaigns in the same tool.

### 5. Gravity Forms

[Gravity Forms](https://www.gravityforms.com/) is a WordPress plugin for building forms, from a short contact form to a long application. The forms live inside your own site.

[![Gravity Forms homepage](/assets/blog/tools/gravity-forms.webp)](https://www.gravityforms.com/)

The parts that matter for multi-step forms:

- **Page breaks and logic:** conditional logic can hide whole pages.
- **Save and continue:** people can finish later.
- **Calculations and payments:** it does sums in the form, and takes payments through Stripe, Square and other processors from the Pro license, at $159 a year.
- **After submit:** it can register users, create posts from entries, send notifications based on answers and pass data to other tools.

Partial Entries, webhooks and one-question-at-a-time Conversational Forms need the Elite license.

**Strong fit:** WordPress sites that want forms and entries in one place. **Look elsewhere if** your site runs on anything else.

## FAQs about multi-step forms

### What's the difference between a multi-step form and a multi-page form?

Most people use the two terms for the same thing: one form split into pages. Some keep "multi-step" for forms that show one question per screen.

### Do multi-step forms get more people to finish?

They often help on long forms, because each page looks short and people can see their progress. On very short forms they usually make little difference. To know for sure, try both versions and compare how many people finish.

### How many steps should a multi-step form have?

As many as the questions need. A 15-question form might have three to five steps. Letting people skip a step that doesn't apply often helps more than cutting a page.

### Can a multi-step form save answers if someone leaves?

Yes, on many builders, usually on a paid plan. Typeform saves partial answers from Basic, Tally from Pro, Fillout on Business, and Gravity Forms with its Partial Entries add-on on Elite. In Claritia, people can save a form and finish it later on every plan.

### Which multi-step form builder is free?

Fillout and Tally both include multi-page forms on their free plans. Claritia's Free plan also has multi-page forms, a progress bar and page skips, but it stops at 100 submissions a month.

## Get started with Claritia

A multi-step form lets you keep the questions you need, show them a few at a time, and let people skip the rest.

Start with your longest form:

1. Move the easy questions to the front and the uploads to the end.
2. Group the rest by topic, three to five to a page.
3. Add a skip rule for each page that some people don't need.
4. Send it to one real person, then watch how many people reach the last page.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build your multi-step form from a sentence, and thank each person who finishes it by email.

For ideas first, browse the [multi-page form templates](/templates/multi-page) or see what [Claritia forms](/products/forms) can do.
