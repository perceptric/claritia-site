---
title: 7 Best Free HTML Form Builders in 2027: Features and Limits
description: Compare the 7 best free HTML form builder tools that give you a form to paste into any site, with free plan limits and a short guide on how to embed one.
category: Forms
kind: form
date: 2026-11-18
updated: 2027-01-02
---

If you have a website and want a form on it, you could write the HTML yourself in an afternoon. The hard part is what happens when somebody presses the button. HTML can't save an answer, email it to you or stop spam, so you need something behind the form to do that.

A free HTML form builder takes care of both sides. You make the form in the tool, copy a short piece of code and paste it into your page. For most small sites, [Tally](https://tally.so/) is the best place to start, because its free plan has no cap on answers. If you'd rather write the HTML yourself, [Formspree](https://formspree.io/) can receive what people send.

This guide compares seven tools by what you get for free, how they sit in your page, and what happens after someone submits. Further down, you'll find the four steps for putting a form on your page and fixes for the usual problems.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form, paste in one script tag, and reply to people by email.

## What is a free HTML form builder?

It's a tool that lets you design a web form without code and put it on any HTML page at no cost. When the form is ready, the tool gives you embed code to copy. That's usually one of two things:

- **A script tag**, which draws the form directly in your page
- **An iframe**, which is a small window in your page that shows another page

Both work on a site somebody coded by hand, and on WordPress, Webflow, Framer, Squarespace and Shopify, which all let you add a bit of HTML.

The tool is also the part you'd otherwise have to build. Here's what changes when there's a service behind the form:

:::compare
left: The HTML form on its own
right: The same form with a tool behind it
The answer has nowhere to go | The answer is saved
Nobody at your end is told | You get an email
Bots can send anything | Spam is filtered out
The visitor can't tell if it worked | The visitor sees a thank-you message
:::

One tool in this list, Formspree, only does the right-hand side. You write the form and it handles the answers.

## What to look for in a free HTML form builder

Changing tools later means replacing the code on every page, so spend a few minutes on these questions first.

- **Will the free limit survive a busy month?** A plan with 100 answers looks generous in January. For a company with a time tracking app that gets 30 requests in a quiet month and 140 after a big release, it's too small when it matters most.
- **What does it cost to remove the badge?** Most free forms show the tool's name. It rarely matters on an internal form, but it can look unfinished on a page where people decide whether to trust you.
- **How does the form sit in the page?** Open one of the tool's sample forms on your phone. Text should be readable without zooming, and you shouldn't have to scroll inside a small box.
- **Is there spam protection on the free plan?** A public form attracts junk, and on a plan that counts answers the junk can use up your limit.
- **What should happen after someone submits?** An email to you is standard. A reply to the visitor, a row in a spreadsheet or a lead in your CRM may need a paid plan.

If the badge bothers you, this is the cheapest plan that removes it in the four tools that say so clearly:

:::chart
title: Cheapest plan without the badge, a month, billed yearly
pick: Claritia Growth
Cognito Forms Pro: 19
Tally Pro: 24
Fillout Pro: 40
Claritia Growth: 47
:::

Jotform's pricing page doesn't make it clear. Formspree has no badge on the form, because you write the form yourself.

Spam is worth a closer look too. The usual defenses are a background check, a hidden field that only bots fill in, and a filter for throwaway email addresses. Together they can clear up an inbox like this one:

:::board
title: Monday morning at a small app company
columns: Sender | Message | Result
Leo Marsh | The export button does nothing | +Real request
bot-4471 | Cheap website traffic | -Background check failed
John John | Win a prize today | -Hidden field filled in
qwerty | Test test | -Throwaway address
Mia Torres | Timer stops early, screenshot added | +Real request
pop: shield | Three junk messages stopped | Two requests left to answer
:::

## The 7 best free HTML form builders in 2027

"How it embeds" tells you if a tool will suit your site, and "Free plan" tells you if it can handle your busiest month:

| Tool | Best for | Free plan | Paid from, billed yearly | How it embeds |
|---|---|---|---|---|
| [Claritia](/) | Forms that start follow-up | 100 submissions a month, 1 person | $47 a month | One script tag, inline or popup |
| [Tally](https://tally.so/) | The most free answers | Unlimited forms and submissions (fair use) | $24 a month | Standard, popup or full page |
| [Fillout](https://www.fillout.com/) | A big free plan for teams | 1,000 responses a month | $15 a month | Embed on every plan |
| [Jotform](https://www.jotform.com/) | Templates for any form | 5 forms, 100 submissions a month | $34 a month | Copy and paste embed code |
| [Cognito Forms](https://www.cognitoforms.com/) | Forms with prices and totals | 100 entries a month | $19 a month | In-page or iframe code |
| [Google Forms](https://www.google.com/forms/about/) | Quick, simple forms | Free with a Google account | $7 a user a month with Google Workspace | Embed HTML |
| [Formspree](https://formspree.io/) | Your own HTML form | 50 submissions a month | $10 a month | Your form posts to it |

The prices were read on December 22, 2026, and Claritia's on January 2, 2027. Five of the free plans count answers by the month, and there's a big gap between them:

:::chart
title: Free answers each month
unit:
Fillout: 1,000
Claritia: 100
Jotform: 100
Cognito Forms: 100
Formspree: 50
:::

Tally only asks for fair use, and Google Forms allows 500,000 responses per form.

## 1. Claritia

[![Claritia homepage](/assets/blog/tools/claritia-home.webp)](/)

- **Best for:** small businesses that want the form and the reply to come from one place
- **Pricing:** Free plan with 100 submissions a month; paid plans from $59/month, or $47 billed yearly
- **What stands out:** a two-line embed, and an email to each person who submits

[Claritia](/) is an AI marketing platform that has forms, email, workflows and social posts together. For a hand-built website, it does the work behind the form: it hosts the script, saves the answers, checks for bots and sends the emails. You don't get a plain HTML form to host yourself. If you want to write your own `<form>` tag and only need somewhere to send it, Formspree is the better fit.

![Claritia's Share screen with a form link, a two-line embed code and five display options](/assets/blog/ui/ui-forms-share.webp)

### How to put a Claritia form on an HTML page

1. **Create the form.** Describe it to Tia, the AI agent, or start from one of more than 1,000 templates.
2. **Take the style from your site.** Claritia reads your website for colors, fonts, buttons and fields. Custom CSS covers the rest.
3. **Choose how it shows.** It can sit in the page, or open as a popup, slider, floating button, side tab or sticky bar.
4. **Paste two lines.** The first loads the script with `async`, so the browser can go on loading the page. The second is a `<claritia-form>` tag that marks where the form goes.
5. **Send a test answer.** It appears in the Submissions tab, and the form's workflow sends a confirmation to the person and a notice to you.

The code is the same on any site, and there are short guides for [WordPress](/integrations/wordpress) and [Webflow](/integrations/webflow). Here's a confirmation that a time tracking app could send after a bug report:

:::email
from: Your time tracking app
subject: We got your report about the export
Hi Leo, thanks for writing. An export that won't start is usually a quick fix.
We'll email you an answer before noon tomorrow. If you can, reply with the name of your browser and the project you were exporting.
button: See the status page
:::

### Key features

- **Edits without a new upload:** once the code is on the page, you change questions in Claritia and publish. A static site doesn't need to be built and deployed again.
- **Hidden fields:** a value can come from the address, the page, the referrer or a fixed word. One bug report form on ten help pages can record which page each report came from.
- **Prefilled answers:** a link can fill in fields ahead of time, so an email to customers can open the form with their plan already chosen.
- **Spam protection on Free:** there's a Cloudflare bot check, plus settings that refuse disposable or free email addresses.
- **Logic and file uploads on Free:** a "Something's broken" choice can reveal a screenshot upload, up to 20 MB, and skip the sales questions.
- **Webhooks and an API:** answers can go to your own code with a signed webhook. Google Sheets, Slack, Linear and Zendesk have ready connections.
- **Forms from your own AI:** Claude, ChatGPT, Cursor, Claude Code and Codex can connect to Claritia, then make a form, publish it and read its answers.

![ChatGPT connected to Claritia, with a workshop sign-up form it made from one request](/assets/blog/ui/ui-mcp-chatgpt.webp)

### Who benefits most

- **Freelance web developers** can add a working form to a static site without writing a backend.
- **Founders with a hand-coded landing page** collect sign-ups and send the first emails from one account.
- **Support teams at software companies** can sort bug reports from billing questions and alert the right Slack channel.
- **Developers who work in Cursor or Claude Code** can create the form from the editor and paste its embed in the same session.

### Claritia pros and cons

It's a good choice if the form on your site brings in work and you can't always answer right away. The Free plan is enough to learn whether the emails help.

If you only want answers in your inbox, choose Tally or Fillout. Their free plans take many more, and Claritia's 100 a month will be tight for a busy site.

**Where Claritia shines:**
- **People hear back quickly**: Confirmations and later emails work on every plan, in your own words. Tally and Fillout both charge before they'll email the person who answered.
- **The form isn't tied to your code**: Wording, questions and style change in Claritia, and the two lines on your page stay as they are.
- **You can bring forms you already have**: Paste a Google Forms, Typeform or Tally link and the questions come over. Typeform and Tally logic has to be set up again.

**What could be improved:**
- **The Free plan is modest**: You get 100 submissions and 500 emails a month for one person, with a badge on the form.
- **You can't own the markup**: The form runs from Claritia's script, so it needs JavaScript and can't be hosted on your own server.
- **Popups don't target pages**: There's no rule for certain visitors or scroll depth. You decide by choosing which pages get the code.
- **Payments and CRMs need Growth**: So does removing the badge. Zapier and Make aren't available on any plan.

### Claritia pricing

You can have 14 days of the Pro plan for free, with no card, before you decide. [After that](/pricing):

- **Free**: $0. 100 submissions, 500 emails and 100 AI credits.
- **Growth**: $59/month, or $47 billed yearly. 2,500 submissions, 10,000 emails and no badge.
- **Pro**: $199/month, or $159 billed yearly. 10,000 submissions and 50,000 emails, with follow-ups from your own domain.
- **Scale**: $499/month, or $399 billed yearly. Unlimited submissions, 200,000 emails, Salesforce, and forms on your own domain.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and put a form on your site that writes back.

## 2. Tally

[![Tally homepage](/assets/blog/tools/tally.webp)](https://tally.so/)

- **Best for:** a website form that costs nothing, however many people use it
- **Pricing:** Free plan; Pro costs $24/month paid yearly, or $29 paid monthly
- **What stands out:** all three ways of embedding are free

[Tally](https://tally.so/) is where most people should begin. You write the form as if it were a short document, press publish, and copy the code. It can sit in the page like normal content, open as a popup, or fill the whole page, and Tally's help pages say you don't need to pay for any of them.

The free plan doesn't cap forms or submissions within fair use. It also covers logic, calculations, hidden fields, signatures and Stripe payments. File uploads are included up to 10 MB each, which is plenty if you want people to add a screenshot of the thing that's broken.

Answers can go to Google Sheets, Notion or Airtable, or through Zapier, Make and webhooks to nearly anything else. That's useful if you know a developer, because a webhook can pass each answer to your own code.

### Tally pros and cons

If your form needs to be free, look decent and stay up in a busy month, use Tally. It fits side projects and company sites equally well.

If you want it to look like the rest of your website, you'll reach the edge of the free plan sooner. Custom CSS and removing the badge both need Pro, so a developer might be happier with Formspree.

**Where Tally shines:**
- **Volume isn't a problem**: Fillout stops counting at 1,000 a month, and everyone else with a monthly number stops at 100 or less.
- **Popups are included**: You can show a sign-up form over the page without another plugin or script.
- **It's careful with visitor data**: Hosting is in Europe and Tally doesn't track people with cookies.

**What could be improved:**
- **There's a badge on free forms**: It'll cost you $24 a month, billed yearly, to take it off.
- **Visitors don't get an email**: Messages to the person who filled in the form start on Pro.
- **You can't see abandoned forms**: Partial submissions are a Pro feature too.

### Tally pricing

Most websites can stay on the free plan. If you do need more, there are [two upgrades](https://tally.so/pricing):

- **Free**: $0, with unlimited use inside the fair use rules.
- **Pro**: $24/month with yearly billing, $29 without. Custom CSS, custom domains and no badge.
- **Business**: $74/month with yearly billing, $89 without. Email verification, which helps against fake addresses.

## 3. Fillout

[![Fillout homepage](/assets/blog/tools/fillout.webp)](https://www.fillout.com/)

- **Best for:** websites that several people look after
- **Pricing:** Free plan; Starter $15, Pro $40 and Business $75/month when billed yearly
- **What stands out:** 1,000 free responses a month and a login for everyone

[Fillout](https://www.fillout.com/) is the other generous option. You drag fields into place or let its AI build a first version, and then embed the form on your site. Embedding is on every plan, so there's no need to pay just to get it onto your page.

Compared with Tally, you get a number to stay under, but also some things Tally keeps for paying customers. The main one is logins, because the free plan has unlimited seats. You can also add scheduling forms that sync with Google Calendar or Outlook, take payments, and turn answers into PDFs.

If the site gets busier, each upgrade buys a clear amount of room:

:::stats
title: Fillout responses each month
1,000 | on Free
2,000 | on Starter, at $15
5,000 | on Pro, at $40
:::

### Fillout pros and cons

Fillout is a good fit for a small company site where one person writes the pages and another answers the requests. With 1,000 responses, you'd have to be quite busy to outgrow it.

Keep an eye on spam, though. CAPTCHA isn't on the free plan, so a form that attracts bots may push you to Starter. Claritia and Formspree both filter spam for free.

**Where Fillout shines:**
- **Your form stays up**: Past 1,000 responses, it goes on collecting until the count resets on the 1st.
- **You can add booking to your page**: Visitors choose a time while they're on your site.
- **Photos and files can be larger**: Uploads go up to 20 MB each, twice what Tally allows for free.

**What could be improved:**
- **CAPTCHA starts on Starter**: It's $15 a month, which is fair, but it would be nice to have from the beginning.
- **You need Pro for a form without a badge**: Starter only makes the branding lighter.
- **Custom code is on Business**: If you want to add your own scripts to a form, that's $75 a month.

### Fillout pricing

All of these are [monthly prices with yearly billing](https://www.fillout.com/pricing):

- **Free**: $0 for 1,000 responses.
- **Starter**: $15 for 2,000 responses, plus CAPTCHA and redirects.
- **Pro**: $40 for 5,000 responses, plus custom CSS.
- **Business**: $75 for unlimited responses, plus a custom domain.

## 4. Jotform

[![Jotform homepage](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

- **Best for:** people who'd rather edit a finished form than design one
- **Pricing:** Free for 100 submissions a month; Bronze $34/month, billed yearly
- **What stands out:** more than 20,000 templates when we checked in November 2026

[Jotform](https://www.jotform.com/) gives you a head start. Find a template that's close to what you need, change the questions in its drag-and-drop editor, then copy the embed code into your page or site builder. If you can't find one, its AI can make a form from your description.

A lot can happen inside the form. It has logic, translations, prefilled fields, and one-time or recurring payments through many payment companies. After someone submits, you can create a PDF, ask for an e-signature or send the entry for approval.

For a website form, the limit is what counts. The free plan takes 100 submissions a month, or about three a day. For more on how its editor compares, see our guide to [drag-and-drop form builders](/blog/best-drag-and-drop-form-builders).

### Jotform pros and cons

It's a good match if you need an unusual form for your site and don't expect many people to use it, such as a reseller application or a speaker sign-up.

For a main contact form, there's a real risk of reaching 100 in a good month. Tally does the same job without counting.

**Where Jotform shines:**
- **You start with most of the work done**: The questions are already written, so you only correct what doesn't fit.
- **It goes beyond the form**: Tables, approvals and reports are there if a simple form turns into a process.
- **The same code works anywhere**: You can put one form on several pages and only edit it once.

**What could be improved:**
- **The free plan has several limits at once**: You get 5 forms, 100 submissions and 100 MB of storage, with Jotform's branding.
- **It's for one person**: You can't add a login for a business partner until Enterprise.
- **The next step costs $34 a month**: That's the second-highest first upgrade in this guide.

### Jotform pricing

You pay for [higher limits](https://www.jotform.com/pricing/). With yearly billing, the plans are:

- **Starter**: $0 for 5 forms and up to 100 submissions.
- **Bronze**: $34/month for 25 forms and up to 1,000 submissions.
- **Silver**: $39/month for 50 forms and up to 2,500 submissions.
- **Gold**: $99/month for 100 forms and up to 10,000 submissions.

## 5. Cognito Forms

[![Cognito Forms homepage](/assets/blog/tools/cognito-forms.webp)](https://www.cognitoforms.com/)

- **Best for:** quote and order forms on your own website
- **Pricing:** Free plan; Pro at $24/month or $19 billed yearly; Team at $62 or $49
- **What stands out:** calculations, payments and two kinds of embed code, all free

[Cognito Forms](https://www.cognitoforms.com/) is the one to use when your form has to add something up. You write a calculation once, and visitors see the price change as they choose. The time tracking company could let customers put together their own setup help:

:::form
title: Book your setup
Setup | Basic, $45 / *Full, $80*
Import old timesheets | None / One file, $15 / *Up to five files, $30*
Your total | $110
button: Send my order
:::

You can take the payment in the same form, through Square, Stripe, PayPal or Cognito Pay, without upgrading.

It's also thoughtful about embedding. There are two codes to choose from. One puts the form straight into your page, and the other keeps it in an iframe. If the first clashes with your site's styles, you switch to the second instead of spending an evening on CSS. You can pass details from your page into the form as well, such as the product someone was looking at.

### Cognito Forms pros and cons

If people keep emailing to ask what something costs, a form like this can answer them before they write. It works for setup help, training, device rentals and small add-ons.

It's less convincing as a simple contact form. The free plan stops at 100 entries for one user, so Tally or Fillout make more sense there.

**Where Cognito Forms shines:**
- **Visitors get a price straight away**: You get an order in return, not a question.
- **You can sell from a plain HTML page**: There's no need for a full online store if you only have a few things to sell.
- **Removing the badge is cheap**: At $19 a month billed yearly, Pro is the least expensive way in this guide to get a clean form.

**What could be improved:**
- **100 entries a month covers all your forms**: A popular contact form would eat into the allowance for orders.
- **One user until Team**: A second person costs $49 a month, billed yearly.
- **Save and resume isn't free**: Letting people finish a long form later starts on Pro, as do e-signatures.

### Cognito Forms pricing

Every plan [allows unlimited forms](https://www.cognitoforms.com/pricing) and payments:

- **Individual**: $0 for 100 entries.
- **Pro**: $19/month billed yearly, $24 otherwise. 2,000 entries.
- **Team**: $49/month billed yearly, $62 otherwise. 10,000 entries and 5 users.
- **Business**: $99/month billed yearly, $129 otherwise. 25,000 entries and 10 users.
- **Enterprise**: $149/month billed yearly, $199 otherwise. HIPAA features and unlimited entries.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and turn a one-sentence description into a form for your page.

## 6. Google Forms

[![Google Forms homepage](/assets/blog/tools/google-forms.webp)](https://www.google.com/forms/about/)

- **Best for:** meetup sign-ups, staff surveys and other forms where looks don't matter much
- **Pricing:** Free with a Google account; from $7/user a month in Google Workspace
- **What stands out:** you probably know how to use it already

[Google Forms](https://www.google.com/forms/about/) isn't really made for websites, but you can use it on one. Open the More menu, choose Embed HTML, and copy the code. The form appears in a small window on your page.

It will still look like a Google Form when it gets there, with its own spacing and its own scrollbar if the window is too short. On a user group page or an internal site, nobody will mind. On the front page of a product site, it can feel out of place.

Behind the form, everything is as reliable as you'd expect. Answers become charts as they arrive and can go to Google Sheets, quizzes are graded for you, and questions can follow from earlier answers in a simple way.

### Google Forms pros and cons

Use it when you need a form in the next ten minutes and you only care about the answers. It's free, and the limit is so high that you can forget about it.

For customers, any other tool in this guide will look more like part of your website. Tally is just as free.

**Where Google Forms shines:**
- **You don't need a new account**: If you use Gmail, you can start now.
- **Half a million responses per form**: No small website will reach that.
- **The spreadsheet does the rest**: Sorting and sharing answers in Google Sheets is easy for most people.

**What could be improved:**
- **You can't really match your site**: There are only a few design options, and the iframe sets it apart even more.
- **Payments and bookings aren't included**: You'd have to link to other tools for both.
- **Photos can fill your storage**: [Google's help page](https://support.google.com/docs/answer/139706) says Forms allows 1 GB in total from September 2026.

### Google Forms pricing

- **Personal**: free with a Google account.
- **Business**: part of Google Workspace, which starts at $7 a month for each user with a one-year commitment.

## 7. Formspree

[![Formspree homepage](/assets/blog/tools/formspree.webp)](https://formspree.io/)

- **Best for:** developers, and people who know one
- **Pricing:** Free for testing; Personal $10, Professional $20 and Business $60/month, billed yearly
- **What stands out:** the form is your own HTML, so it matches your site exactly

[Formspree](https://formspree.io/) is a form backend, and it's the odd one out in this list. There's no editor and no templates. You write the form in HTML, set its action to the address Formspree gives you, and it receives whatever people send.

If you're comfortable with code, this is the cleanest solution. There's nothing to embed and no style to override, because the form is part of your page. You can use any HTML, CSS or scripts you like, and there's a React library too. If a friend looks after your site, the conversation is a short one:

:::chat
You: Could you add a bug report form to our site? It should email us.
Kim: Yes. Make a Formspree account and send me the address it gives you.
You: Is that all you need?
Kim: That's all. The address goes in one line, and the form will match the page.
:::

Every plan includes spam filtering, unlimited forms, and alerts by email, Slack, Discord, Telegram or WhatsApp. Google Sheets, Airtable and Notion start on Personal. HubSpot, Stripe, webhooks and automatic replies need Professional.

### Formspree pros and cons

For a developer building a portfolio or a client's brochure site, Formspree saves setting up a server just to handle one contact form. The paid plans are cheap as well, with 2,000 submissions for $20 a month.

If the phrase "set its action" means nothing to you, use one of the other six. They'll give you a finished form and ask you to paste it in.

**Where Formspree shines:**
- **You control every pixel**: The form uses your own markup, so there's no badge and no foreign design.
- **You get spam filtering at every price**: Even test forms are protected.
- **The first upgrade is cheap**: Personal costs $10 a month and takes 200 submissions.

**What could be improved:**
- **You have to write the form**: Logic and calculations would be up to your own code.
- **The free plan is meant for testing**: It takes 50 submissions a month, and the dashboard only shows the last 30 days.
- **File uploads are paid**: Your visitors can't attach a photo on the free plan, while Tally and Fillout allow it.

### Formspree pricing

The [plans](https://formspree.io/plans/) differ by volume and by what you can connect. These are yearly-billing prices:

- **Free**: $0 for 50 submissions a month.
- **Personal**: $10/month for 200, with a custom thank-you page and 1 GB for files.
- **Professional**: $20/month for 2,000, with HubSpot, Salesforce, Stripe and an API.
- **Business**: $60/month for 20,000, with rules for routing and your own email templates.

## How to embed a form in HTML

Embedding a form works the same way as adding a video or a map to your page. You copy some code from one place and paste it into another:

1. **Build and publish the form.** Some tools, Google Forms included, won't show a form until it's published.
2. **Copy the embed code.** Look for a button called Share, Embed or Publish. If there's a choice, decide between inline and popup.
3. **Paste it where the form should appear.** On a hand-coded site, that's in the page's HTML. In WordPress, use a Custom HTML block, and in Webflow, an Embed element.
4. **Test it on your phone.** Turn off the Wi-Fi so you see it on a slower connection, send an answer, and check that it arrives.

As an example, a Claritia embed has two lines. The first loads the script and the second places the form. You replace FORM_ID with the ID from your form's Share tab:

- `<script src="https://app.tryclaritia.com/forms/v1.js" async></script>`
- `<claritia-form form-id="FORM_ID"></claritia-form>`

If you write your own form for Formspree, you only need to set the form's action to your address: `<form action="https://formspree.io/f/{form_id}" method="post">`.

When a form doesn't show up, it's nearly always one of these:

| What you see | Likely cause | Fix |
|---|---|---|
| An empty space | The form is still a draft | Publish it and reload the page |
| The code as plain words | It was pasted into a text block | Use an HTML or embed block |
| The old version of the page | Your browser or host saved a copy | Clear the cache and reload |

## Which free HTML form builder should you choose?

Think about how many answers you expect and what should happen to them:

- You want a free form and don't want to think about limits: **Tally**
- A few of you look after the website: **Fillout**
- You'd like a form that's nearly finished when you open it: **Jotform**
- Your form has to show a price: **Cognito Forms**
- It's for a user group or your own staff: **Google Forms**
- You write your own HTML: **Formspree**
- You want visitors to get an email back: **Claritia**

If you can't decide, compare the few things a normal business form needs. This table does it for the time tracking company and its 140 requests in the busiest month:

:::board
title: What a small app company needs, on three free plans
columns: Need | Tally | Fillout | Formspree
140 requests in a month | +No cap | +1,000 a month | -50 a month
Screenshot of the problem | +Up to 10 MB | +Up to 20 MB | -Paid plans
No coding | +Yes | +Yes | -Needs HTML
No badge on the form | -From $24 | -From $40 | +Your own design
pop: check | Tally or Fillout | Both cover the busiest month
:::

Before you settle on one, check that you can export your answers as a file. It makes it much easier to leave if you change your mind.

If the form you need is a request for a price, this one is ready to use:

:::banner drawing
title: Do people ask you for a price?
text: This quote form has 9 questions that help you price a job. You can cut it down to the ones you'd use.
button: Open the quote request form
link: /templates/general-quote-request
show: pages
:::

You can also browse the other [form templates](/templates), or read more about [Claritia's forms](/products/forms).

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, paste the form into a test page, and send yourself an answer.

## Free HTML form builder FAQs

### How do I add a form to my HTML website for free?

Build it in a free tool such as Tally or Fillout, copy the embed code, and paste it into your page's HTML. The tool saves the answers and emails you. Claritia works the same way, for up to 100 submissions a month on the Free plan.

### Can I make an HTML form without a backend?

Yes, since the form tool acts as the backend for you. If you write the HTML yourself, Formspree can receive the answers. If you don't, tools like Tally and Claritia give you the form and the storage together.

### Which free form builder has no submission limit?

Tally doesn't have one, within fair use. Google Forms has a limit of 500,000 responses per form, which is unlikely to bother you. Fillout has the largest monthly allowance of the rest, at 1,000.

### Do embedded forms work on WordPress and Webflow?

Yes. Use a Custom HTML block in WordPress or an Embed element in Webflow. Claritia's embed also works on Framer, Shopify and Squarespace, on every plan.

### Will an embedded form slow down my site?

It can, depending on the tool. An iframe loads a second page inside yours, so check your page speed after adding one. Claritia's script waits until your page has finished loading.

### Can I remove the branding on a free form?

Usually you have to upgrade. Cognito Forms is the cheapest at $19 a month billed yearly, followed by Tally at $24. Formspree is the exception, because the form on your page is your own.
