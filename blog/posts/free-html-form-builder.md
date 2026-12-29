---
title: 7 Best Free HTML Form Builders in 2027: Features and Limits
description: Compare the 7 best free HTML form builder tools that give you a form to paste into any site, with free plan limits and a short guide on how to embed one.
category: Forms
kind: form
date: 2026-11-18
updated: 2026-12-26
---

A free HTML form builder is a tool that makes a web form for you and gives you a short piece of code to paste into your site. It also does the work behind the form: saving each answer, emailing you and stopping spam.

For most small sites, [Tally](https://tally.so/) is the best place to start, because its free plan has no cap on answers. If you prefer to write the HTML yourself, [Formspree](https://formspree.io/) can receive what people send.

This guide compares seven tools by their free limits, their branding and what happens after someone submits, then shows how to put a form on your page in four steps.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form, paste one script tag into your site and answer each person by email.

## Key takeaways

- An HTML form needs a service behind it to store answers. A form builder includes one, so you don't need a server.
- Free plans differ most in monthly answer limits, branding and what happens after someone submits.
- If you write your own HTML, a form backend such as [Formspree](https://formspree.io/) stores the answers for you.
- Top picks: [Claritia](/), [Tally](https://tally.so/), [Fillout](https://www.fillout.com/), [Jotform](https://www.jotform.com/), [Cognito Forms](https://www.cognitoforms.com/), [Google Forms](https://www.google.com/forms/about/) and [Formspree](https://formspree.io/).
- [Tally](https://tally.so/) gives you the most free answers. [Claritia](/) fits better if each answer should start a follow-up email, but its Free plan stops at 100 submissions a month.

## What is a free HTML form builder?

A free HTML form builder lets you make a web form without code and place it on any HTML page at no cost. You build the form in the tool, then copy its embed code into your page. That code is usually one of two things:

- **A script tag,** which draws the form directly in your page.
- **An iframe,** which is a small window that shows another page inside yours.

Here is the example used in this guide, with illustrative details. A two-person bike repair shop has a website that a friend coded by hand years ago. It lists a phone number and has no form. The owners want people to describe the problem and ask for a price before they bring the bike in:

:::form
title: What's wrong with your bike?
text: You'll get a price before you bring it in.
Name | Leo Marsh
Email | leo@example.com
What's it doing? | The brakes squeal when I go downhill
How soon do you need it back? | *This week* / No hurry
button: Ask for a price
:::

You could write this form in HTML in an afternoon. The difficult part comes after Leo presses the button, because HTML alone can't store his answer:

:::compare
left: The HTML form on its own
right: The same form with a tool behind it
Leo's answer has nowhere to go | His answer is saved
Nobody at the shop is told | The shop gets an email
Bots can send anything | Spam is filtered out
Leo can't tell if it worked | He sees a thank-you message
:::

Most of these tools give you a shareable link as well as the embed code, a choice of how the form appears, logic that shows or skips questions, and connections to a spreadsheet, a CRM or an email tool. They also work on WordPress, Webflow, Framer, Squarespace and Shopify, which all let you add a piece of HTML.

## How to choose a free HTML form builder

Most free plans look alike until you reach a limit. Run these five checks before the code goes on your site, because changing tools later means replacing the form on every page.

### 1. Check the monthly answer limit against a busy month

The free limits in this guide range from 50 answers a month to unlimited within fair use. Compare them with your busiest month, since that is when a cap costs you customers.

The bike shop is quiet in winter and full in spring. A plan with 100 free answers looks generous in January and fails by April:

:::board
title: Repair requests on a 100-answer plan
columns: Month | Requests | Result
January | 30 | +Fits
March | 80 | +Fits
April | 110 | -10 too many
May | 140 | -40 too many
pop: flag | Plan for May | The busiest month decides the plan
:::

Find out what happens at the limit too. Fillout keeps collecting answers past it, while some pricing pages don't say what happens.

### 2. Find out what it costs to remove the branding

Most free forms show the tool's badge. It rarely matters on a staff survey. On a page where customers decide whether to trust you, it can look unfinished.

If you want it gone, compare the first plan that removes it:

:::chart
title: Cheapest plan without the badge, a month, billed yearly
pick: Claritia Growth
Cognito Forms Pro: 19
Tally Pro: 24
Fillout Pro: 40
Claritia Growth: 47
:::

Jotform's pricing page doesn't make clear which plan removes it. Formspree has no badge to remove from the form, because you write the form yourself.

### 3. Look at how the form sits in your page

A script tag that fits the page usually feels like part of your site. An iframe with a fixed height can force people to scroll inside a small box on their phone.

Open one of the tool's sample forms on your own phone before you decide. Check for:

- Text that is large enough to read without zooming
- One scrollbar, for the page itself
- A submit button within reach of your thumb

### 4. Make sure spam protection is included

A public form without protection fills with junk. On a plan that counts every submission, that junk can also use up your monthly limit.

Tools use three common methods: a check that runs in the background, a hidden field that only bots fill in, and a filter for throwaway email addresses. With all three in place, the shop spends its time on real requests:

:::board
title: Monday morning at the bike shop
columns: Sender | Message | Result
Leo Marsh | Brakes squeal downhill | +Real request
bot-4471 | Cheap website traffic | -Background check failed
John John | Win a prize today | -Hidden field filled in
qwerty | Test test | -Throwaway address
Mia Torres | Flat rear tire, photo added | +Real request
pop: shield | Three junk messages stopped | Two requests left to answer
:::

### 5. Decide what should happen after submit

This check often settles the choice. After someone sends the form, you may want:

- An email to you
- A thank-you page for them
- A new row in a spreadsheet, or a record in your CRM
- A follow-up email that goes out without you
- A link to book a time

If you only need an email alert, nearly every free plan here will do, and you can choose by limits and looks. If the form brings in customers, think about their side as well. Here is what a good follow-up looks like for Leo:

:::week
title: From repair request to repair
Mon | form | Leo asks for a price | 8:10 pm
Mon | mail | An email with your address and hours | 8:11 pm
Tue | send | His price, as promised | Before noon
Thu | check | He brings the bike in | 10:00 am
:::

The second step is the easiest to overlook. Without it, Leo may call the next shop on the list before you see his message.

## The 7 best free HTML form builders in 2027

Two columns are worth reading first. "Free plan" shows whether the tool can handle your busiest month, and "How it embeds" shows whether it suits your site. The prices are from December 22, 2026, except Claritia's, which are from December 29:

| Tool | Best for | Free plan | Paid from | How it embeds |
|---|---|---|---|---|
| [Claritia](/) | Forms that start follow-up | 100 submissions a month, 1 person | $47 a month, billed yearly | One script tag, inline or popup |
| [Tally](https://tally.so/) | Most free answers | Unlimited forms and submissions (fair use) | $24 a month, billed yearly | Standard, popup or full page |
| [Fillout](https://www.fillout.com/) | A big free plan for teams | 1,000 responses a month | $15 a month, billed yearly | Embed on every plan |
| [Jotform](https://www.jotform.com/) | Templates for any form | 5 forms, 100 submissions a month | $34 a month, billed yearly | Copy and paste embed code |
| [Cognito Forms](https://www.cognitoforms.com/) | Forms with prices and totals | 100 entries a month | $19 a month, billed yearly | In-page or iframe code |
| [Google Forms](https://www.google.com/forms/about/) | Quick, simple forms | Free with a Google account | $7 a user a month with Google Workspace | Embed HTML |
| [Formspree](https://formspree.io/) | Your own HTML form | 50 submissions a month | $10 a month, billed yearly | Your form posts to it |

Five of the free plans have a monthly number, and they are far apart:

:::chart
title: Free answers each month
unit:
Fillout: 1,000
Claritia: 100
Jotform: 100
Cognito Forms: 100
Formspree: 50
:::

Tally asks only for fair use. Google Forms allows 500,000 responses per form.

## 1. Claritia

[Claritia](/) is an agentic marketing platform that keeps your forms, emails, social posts and campaigns in one place. It is our own product, and it has a 14-day free trial, then a Free plan with 100 submissions a month for one person. If you need a free form that takes more answers, choose Tally or Fillout.

[![Claritia homepage](/assets/blog/tools/claritia.webp)](/)

It suits small businesses that want the form and the email after it to come from the same tool. You describe the form in a sentence or start from one of 1,000 templates. Then you paste one script tag into your page and choose how the form appears:

![Claritia's Share screen with a form link, a two-line embed code and five display options](/assets/blog/ui/ui-forms-share.webp)

Claritia also drafts the follow-up emails in your brand's voice, and they wait for your approval. Once the bike shop approves this one, a request sent in the evening gets an answer within moments:

:::email
from: Your bike shop
subject: We got your request about the brakes
Hi Leo, thanks for writing. Squealing on downhills is usually a quick fix.
We'll email you a price before noon tomorrow. If you bring the bike in, please bring the key for any lock that is still on the frame.
button: See our address and hours
:::

### Key features

- **One script tag:** It works on any site, on every plan. There are short guides for [WordPress](/integrations/wordpress) and [Webflow](/integrations/webflow).
- **Five ways to show it:** In the page, or as a popup, slide in, corner button or side tab.
- **Spam protection:** Cloudflare Turnstile, a hidden trap for bots and disposable email blocking.
- **Logic on every plan:** Multi-page forms, show-if logic and calculations.
- **Follow-up after submit:** Each answer can start an email workflow that waits or branches, based on what the person told you.
- **CRM connections:** Each lead can also go to HubSpot and other CRMs.

### Pros

- **Light on your page:** The script loads after the page, so your site appears first.
- **Works with forms you already have:** On every plan, answers from Typeform, Tally and Webflow forms can come into Claritia.
- **It stays free for small forms:** When the trial ends, you move to the Free plan.

### Cons

- **Badge on the Free plan:** It comes off on every paid plan.
- **Small free plan:** You get 100 submissions and 500 emails a month, with 1 person and no CRM sync. The bike shop would outgrow it in April.
- **Newer tool:** The app marketplace is smaller than those of older rivals, and there are no listed Zapier or Make apps yet.
- **No meeting booking:** You need a separate scheduling tool.

### Pricing

Plans are priced mainly by monthly email volume, and none of them charges for forms or social posts. Teammates are unlimited on every paid plan:

- **Free trial:** 14 days of the Pro plan for $0, and you don't need a card. You can send 1,000 emails and collect 250 submissions.
- **Free:** $0, for 500 emails and 100 submissions a month, with Claritia's badge on your forms.
- **Growth:** $59 a month, or $47 billed yearly, for 10,000 emails and 2,500 submissions a month. HubSpot and other CRMs, e-signatures, Stripe payments, a redirect after submit and your own wording for follow-up emails start here.
- **Pro:** $199 a month, or $159 billed yearly, for 50,000 emails and 10,000 submissions a month. Partial answers and follow-up emails sent from your own domain are included.
- **Scale:** $499 a month, or $399 billed yearly, for 200,000 emails and unlimited submissions a month. Salesforce and forms on your own domain start here.
- **Enterprise:** Custom.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and give your site a form that replies while you work.

## 2. Tally

[Tally](https://tally.so/) is a form builder that stays free however many people fill in your form. Forms and submissions are both unlimited within fair use, so try it first if you need a form that costs nothing.

[![Tally homepage](/assets/blog/tools/tally.webp)](https://tally.so/)

Building a form feels like typing in a document. You write the questions, then insert blocks for contact details, file uploads, ratings, signatures or Stripe payments. For the bike shop, a file upload lets people add a photo of the problem, up to 10 MB on the free plan.

### Key features

- **Three embed types:** Standard, popup and full page. Tally's help pages say all three are free.
- **Logic and calculations:** Both are on the free plan, with hidden fields and answer piping, which repeats an earlier answer in a later question.
- **Free connections:** Webhooks, Zapier, Make, Google Sheets, Notion and Airtable.
- **Privacy:** It is hosted in Europe and doesn't use cookie tracking.

### Pros

- **No answer cap:** May costs the bike shop the same as January.
- **Easy to learn:** If you can type a note, you can build a form.

### Cons

- **Branding on Free:** You need Pro to remove it.
- **Replies need Pro:** Emails to the person who filled in the form start on that plan.
- **Pro for extras:** So do custom domains, custom CSS and partial submissions.

### Pricing

- **Free:** $0, unlimited within fair use.
- **Pro:** $24 a month with yearly billing, $29 without.
- **Business:** $74 a month with yearly billing, $89 without.

## 3. Fillout

[Fillout](https://www.fillout.com/) is an online form builder with unlimited seats, so several people can build forms without extra cost. Its free plan includes 1,000 responses a month.

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

You can describe a form and let its AI build it, or drag the fields into place. Embedding is on every plan, so the free one is enough to put a form on your site. If you outgrow it, each step up buys a clear amount of room:

:::stats
title: Fillout responses each month
1,000 | on Free
2,000 | on Starter, at $15
5,000 | on Pro, at $40
:::

The bike shop's 140 requests in May would use 14% of the free plan.

### Key features

- **Free plan basics:** Logic, payments, calculations and file uploads up to 20 MB.
- **Scheduling forms:** Bookings sync with Google Calendar or Outlook.
- **PDFs:** Fillout can turn answers into documents.
- **Login forms and signatures:** Both start on Starter.

### Pros

- **Generous free plan:** 1,000 answers a month is enough for most small sites.
- **No sudden stop:** Forms still collect answers past the limit.

### Cons

- **Fillout badge:** Free forms show it, and Starter keeps light branding.
- **No CAPTCHA on Free:** Spam protection of that kind starts on Starter.
- **Custom domains need Business:** That plan costs $75 a month.

### Pricing

- **Free:** $0, for 1,000 responses a month.
- **Starter:** $15 a month, billed yearly, for 2,000.
- **Pro:** $40 a month, billed yearly, for 5,000.
- **Business:** $75 a month, billed yearly, for unlimited responses.

## 4. Jotform

[Jotform](https://www.jotform.com/) is a drag and drop form builder with a very large template library, more than 20,000 when we checked in November 2026. It suits people who would rather edit a finished form than build one.

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

When the form is ready, you copy the embed code and paste it into your page or site builder. The free plan is small, at 100 submissions a month. It works for a form that gets two or three answers a day, and the bike shop would outgrow it in April. Our comparison of [drag and drop form builders](/blog/best-drag-and-drop-form-builders) says more about its editor.

### Key features

- **Drag and drop builder:** Widgets add extra kinds of fields.
- **AI form builder:** Describe a form, and AI creates it.
- **Logic and prefill:** Show or hide questions, fill fields in ahead of time, and translate the form.
- **Payments:** One-time or recurring, through many gateways.
- **Tools around the form:** PDFs, tables, approvals, e-signatures and reports.

### Pros

- **A template for almost any job:** You rarely start from a blank page.
- **Easy embed:** One code works on any page.

### Cons

- **Small free plan:** You get 5 forms and 100 submissions a month, with Jotform's branding.
- **Single user:** Every plan below Enterprise is for one person, so the shop's two owners couldn't each have a login.

### Pricing

- **Starter:** $0, for up to 100 submissions a month on 5 forms.
- **Bronze:** $34 a month, billed yearly, for up to 1,000 submissions on 25 forms.
- **Silver:** $39 a month, billed yearly, for up to 2,500 submissions on 50 forms.
- **Gold:** $99 a month, billed yearly, for up to 10,000 submissions on 100 forms.

## 5. Cognito Forms

[Cognito Forms](https://www.cognitoforms.com/) is an online form builder with strong calculations. Choose it if your form has to add something up, such as a quote or an order. You can take payments on the free plan.

[![Cognito Forms homepage](/assets/blog/tools/cognito-forms.webp)](https://www.cognitoforms.com/)

You drag fields into place and write calculations for prices, totals and dates. The bike shop could let people build their own spring tune-up and see the price before they order:

:::form
title: Book your spring tune-up
Tune-up | Basic, $45 / *Full, $80*
New brake pads | None / Front, $15 / *Front and back, $30*
Your total | $110
button: Send my order
:::

It also gives you two embed codes. One places the form directly in your page. The other keeps it in an iframe, which helps if the first clashes with your site's styles.

### Key features

- **Prefill:** You can pass details from your page into the form.
- **Repeating sections:** A customer can list several items in one form.
- **Payment choices:** Square, Stripe, PayPal or its own Cognito Pay.
- **Approvals and data lookups:** Both start on Team.

### Pros

- **Good at quotes:** Customers see the total before they send the form.
- **Payments for free:** You can take orders before you upgrade.

### Cons

- **Small free plan:** You get 100 entries a month and 1 user.
- **Cognito branding:** It shows on free forms.
- **E-signatures need Pro:** So does letting people save a form and finish later.

### Pricing

- **Individual:** $0, for 100 entries a month and 1 user.
- **Pro:** $19 a month billed yearly, or $24 monthly, for 2,000 entries and 1 user.
- **Team:** $49 a month billed yearly, or $62 monthly, for 10,000 entries and 5 users.
- **Business:** $99 a month billed yearly, or $129 monthly, for 25,000 entries and 10 users.

Enterprise costs $149 a month billed yearly. It is the only plan with HIPAA features.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to turn a short description of your business into a finished form.

## 6. Google Forms

[Google Forms](https://www.google.com/forms/about/) is Google's tool for quick forms, surveys and quizzes, and it is free with a Google account. It suits staff surveys, club sign-ups and other forms where looks don't matter much.

[![Google Forms homepage](/assets/blog/tools/google-forms.webp)](https://www.google.com/forms/about/)

To put one on your site, open the form's More menu, choose Embed HTML, then copy the code into your page. It will still look like a Google Form when it gets there, which may feel out of place on a shop's front page.

### Key features

- **Google Sheets:** Answers can go straight to a spreadsheet.
- **Automatic charts:** Responses appear as graphs as they arrive.
- **Logic:** Later questions can follow from earlier answers.
- **Quizzes:** Grading is built in.

### Pros

- **Free and familiar:** Most visitors have filled one in before.
- **Fast to set up:** A short form takes a few minutes.

### Cons

- **Limited design:** You have few ways to match it to your site.
- **No booking or payments:** You need another tool for either.
- **No reply in your own words:** Follow-up emails to the people who answer need an add-on.

### Pricing

- **Personal:** Free with a Google account.
- **Business:** Included in Google Workspace, from $7 a month for each user with a one-year commitment.

[Google's help page](https://support.google.com/docs/answer/139706) says that from September 2026, Forms allows 500,000 responses per form and 1 GB of storage in total. Forms that collect photos could reach the storage limit first.

## 7. Formspree

[Formspree](https://formspree.io/) is a form backend, which means it receives what people send from a form you wrote yourself. It has no visual editor. It suits developers, and anyone with a friend who can write a little HTML.

[![Formspree homepage](/assets/blog/tools/formspree.webp)](https://formspree.io/)

You write the form and set its action to your Formspree address. The result matches your site exactly, because the form is part of your own code. The bike shop's friend could set it up with one piece of information:

:::chat
You: Could you add a repair form to our site? It should email us.
Kim: Yes. Make a Formspree account and send me the address it gives you.
You: Is that all you need?
Kim: That's all. The address goes in one line, and the form will match the page.
:::

Check the free plan first. Formspree describes it as a plan for testing and development. Its 50 submissions a month would cover the shop in January but not in March, and file uploads need a paid plan, so people couldn't attach photos.

### Key features

- **Your own markup:** Use any HTML, styles or scripts, with a React library if you need one.
- **Alerts:** Email, Slack, Discord, Telegram and WhatsApp on the free plan.
- **Spreadsheets:** Google Sheets, Airtable and Notion, from Personal.
- **Automatic replies, HubSpot and an API:** All three start on Professional.

### Pros

- **Full control:** The form looks exactly the way you code it.
- **Unlimited forms and spam filtering:** Both are on every plan.

### Cons

- **You write the form:** There is no editor to fall back on.
- **Tight free plan:** You get 50 submissions, 1 team member, no custom thank-you page and a 30-day archive.

### Pricing

- **Free:** $0, for 50 submissions a month.
- **Personal:** $10 a month, billed yearly, for 200.
- **Professional:** $20 a month, billed yearly, for 2,000.
- **Business:** $60 a month, billed yearly, for 20,000.

## How to embed a form in HTML

To embed a form, copy a short piece of code from the form tool and paste it into your page where the form should appear. It works the same way as adding a video or a map:

1. **Build and publish the form.** Some tools, including Google Forms, only show a form once it is published.
2. **Copy the embed code.** Look for Share, Embed or Publish. If the tool asks, choose inline or popup.
3. **Paste it where the form should go.** On a hand-coded site, that is in the page's HTML. In WordPress, use a Custom HTML block. In Webflow, use an Embed element.
4. **Test it on a phone.** Send an answer and check that it reaches you.

The bike shop would follow the same path:

:::steps
title: From the form tool to the shop's page
form | Publish the form | "What's wrong with your bike?"
link | Copy the code | One or two lines
page | Paste it in the page | Under "Repairs"
check | Send a test | It arrives in the shop's inbox
:::

A Claritia embed has two lines. The first loads the script, and the second places your form:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

Replace FORM_ID with your form's ID, which is in the Share tab.

If you write your own form, a backend like Formspree only needs the form's action set to your address: `<form action="https://formspree.io/f/{form_id}" method="post">`.

If the form doesn't appear, the cause is usually one of these:

| What you see | Likely cause | Fix |
|---|---|---|
| An empty space | The form is still a draft | Publish it and reload the page |
| The code as plain words | It was pasted into a text block | Use an HTML or embed block |
| The old version of the page | Your browser or host saved a copy | Clear the cache and reload |

***Pro tip:** Send your test from a phone on mobile data, with the Wi-Fi off. You will see the form as a customer does, on a small screen and a slower connection.*

## Which free HTML form builder should you pick?

Choose by what should happen after someone submits, and by how many answers you expect:

- **The most free answers:** [Tally](https://tally.so/).
- **A large free plan for several people:** [Fillout](https://www.fillout.com/).
- **A template that is nearly finished:** [Jotform](https://www.jotform.com/).
- **A form that adds up prices:** [Cognito Forms](https://www.cognitoforms.com/).
- **A quick internal form:** [Google Forms](https://www.google.com/forms/about/).
- **A form you code yourself:** [Formspree](https://formspree.io/).
- **Answers that start a follow-up email:** [Claritia](/), which can also send leads to your CRM.

The bike shop's own needs shorten the list quickly:

:::board
title: The bike shop's needs, on three free plans
columns: Need | Tally | Fillout | Formspree
140 requests in May | +No cap | +1,000 a month | -50 a month
Photo of the problem | +Up to 10 MB | +Up to 20 MB | -Paid plans
No coding | +Yes | +Yes | -Needs HTML
No badge on the form | -From $24 | -From $40 | +Your own design
pop: check | Tally or Fillout | Both cover the busiest month
:::

Tally is the simplest choice if both owners are happy to answer each request by hand. If requests wait for hours while they repair bikes, a tool that sends the first reply can be worth paying for.

***Pro tip:** Before you settle on a tool, check that you can export your answers as a file. That makes it much easier to change tools later.*

If your form asks for a price, as the bike shop's does, you can start from a finished one:

:::banner drawing
title: Do people ask you for a price?
text: This quote form has 9 questions that help you price a job. You can cut it down to the ones you'd use.
button: Open the quote request form
link: /templates/general-quote-request
show: pages
:::

## FAQs about free HTML form builders

### How do I add a form to my HTML website for free?

Build the form in a free tool such as Tally or Fillout, copy its embed code, and paste that into your page's HTML. The tool stores the answers for you. Claritia works the same way, with up to 100 submissions a month on the Free plan.

### Can I make an HTML form without a backend?

Yes, because the form tool acts as your backend. With Formspree, you write the HTML and send it to your Formspree address. With Claritia, the form, its storage and its spam checks all come with the script tag.

### Which free form builder has no submission limit?

Tally has none within fair use, and its forms are unlimited too. Among the free plans with a monthly count, Fillout's is the largest, at 1,000 responses.

### Do embedded forms work on WordPress and Webflow?

Yes. WordPress has a Custom HTML block for this, and Webflow has an Embed element. Claritia embeds work on both, and on Framer, Shopify and Squarespace, on every plan.

### Will an embedded form slow down my site?

It can, depending on the tool. An iframe loads a second page inside yours, so test your page speed after you add one. Claritia's script waits until your page has loaded.

### Can I remove the branding on a free form?

Usually not. Tally, Fillout, Jotform and Cognito Forms are among the tools that show their branding on free forms. Claritia's badge comes off on every paid plan.

## Get started with Claritia

Any of these tools can put a form on your page today, so choose the one that handles what comes after it. If every answer should get a reply, test that part first:

1. Describe the form you need, or pick a template.
2. Read the follow-up email that Claritia drafts.
3. Paste the form into a test page and send yourself an answer.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days with no card, and see what your visitors send you.

For ideas, look through the [1,000 free form templates](/templates), or see how [Claritia forms](/products/forms) work.
