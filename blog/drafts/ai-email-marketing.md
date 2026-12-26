---
title: AI Email Marketing: Uses, Prompts and Tools (2027)
description: Learn how to use AI for email marketing, which tasks to give it and how to check its drafts. Includes a prompt to copy, 12 checks and a comparison of 6 tools.
category: Email
kind: email
date: 2027-05-10
---

AI email marketing is the use of artificial intelligence to draft, edit, plan and test marketing emails. It's most useful for first drafts, subject lines and shorter versions of emails you've already written.

The main problem is accuracy. When a prompt leaves out a detail, the AI often fills the gap with something that sounds likely, such as a customer count or a delivery promise. The email reads well, so these errors are easy to miss, and your business is responsible for every claim it sends.

This guide explains which email tasks to give to AI, how to write a prompt with the right facts, and how to check the draft before you send it. It also compares 6 email tools that include AI writing.

## Key takeaways

- Use AI for drafts, subject lines, editing and planning. Provide prices, dates and customer quotes yourself.
- Include every fact in the prompt, and tell the AI to ask you when something is missing.
- Check each draft for invented claims, wrong dates and promises you can't keep.
- Compare AI emails with your own for a month, and measure both the clicks and the time saved.
- Check which plan includes AI. Some tools leave it out of their cheapest plan.

## What can you use AI for in email marketing?

AI works well for wording. It's less reliable for anything that has to be true.

| Task | Use AI? | Why |
|---|---|---|
| Writing a first draft from your notes | Yes | Editing a draft is faster than starting from nothing |
| Suggesting subject lines | Yes | You can ask for ten and choose the best one |
| Shortening an email or changing its tone | Yes | The facts are already in the text |
| Planning a series of emails | Yes, then edit | It suggests a logical order, but you know which steps your customers need |
| Choosing the audience | Yes, then check | Describe the group, then review some of the contacts |
| Explaining campaign results | With care | Compare every number with the report |
| Prices, dates and stock | No | It only knows what you tell it |
| Customer quotes and stories | No | It can invent them |
| Apologies and bad news | No | These need a personal message from someone responsible |

If you're new to AI, start with editing. Paste in an email you've already written and ask the AI to cut it by a third without removing any facts. You can compare both versions and see how well it works.

## Common mistakes in AI-written emails

To show what can go wrong, here is a draft for a sample flower shop. The prompt was only "Write an email about our peonies":

:::email
from: Your flower shop
subject: Re: your flower order
Dear {{first_name}},
In a world of ordinary flowers, our peonies stand out. Loved by over 10,000 customers, they last up to three weeks in a vase and make the perfect gift.
Order by Friday, June 12 for free delivery anywhere in the city.
button: Shop now
:::

The draft has 6 problems:

| Text in the draft | Problem | How to fix it |
|---|---|---|
| "Re: your flower order" | It looks like a reply to an earlier email. US law requires honest subject lines | Describe what's in the email |
| "Dear {{first_name}}" | Contacts without a name see a gap or the code | Set a default, such as "there" |
| "Over 10,000 customers" | The number is invented | Use a number you can prove, or remove it |
| "Up to three weeks" | The shop's peonies last about a week | Ask the person who knows the product |
| "Friday, June 12" | June 12, 2027 is a Saturday | Check the calendar |
| "Anywhere in the city" | The shop delivers within five miles | State the actual area |

Most of these errors have the same cause. The prompt didn't include the facts, so the AI had to guess. The next section shows how to prevent this.

## How to write an AI prompt for a marketing email

A good prompt includes the audience, one main message, all the facts and an example of your style. It also tells the AI what to do when information is missing. You can use this template:

:::copy AI prompt for a marketing email
Write one marketing email.

**Audience:** [who will receive it, such as people who bought from us last spring]
**Main message:** [the one thing they should know]
**Facts you can use:** [product details, price, dates, delivery area, order deadline]
**Button:** [the text on the button]
**Style:** [friendly, short sentences]. Never use the words [list].
**Length:** under [120] words.

Use only the facts above. If you need information I haven't given you, ask me before you write. Suggest five subject lines that describe what's in the email.
:::

The last paragraph is the most important part. It gives the AI an alternative to guessing. For the flower shop, it might ask what to tell customers who live outside the delivery area, and the shop can add that they can collect their order.

Here is the peony email again, written with the facts included:

:::copy Example email with facts from the shop
**Subject:** The first peonies of the year are here

Hi [First name],

Our first peonies arrived this morning from a grower twenty minutes away. They're still in bud. Put them in cool water, and they'll open over a couple of days and last most of a week.

Five stems cost $24. Order by 8 pm on Thursday, June 10, and we'll deliver on Friday. Delivery is free within five miles of the shop.

We expect to have them for about three weeks.

**[Order five stems]**

[Your name]
[Shop name]
:::

This version is more useful to the reader, because every detail comes from the shop: the price, the deadline, the delivery area and how to care for the flowers.

To improve your results over time:

- **Add two emails you've already sent.** Examples show your style more clearly than a description such as "friendly but professional".
- **List the words you don't use.** "Never say stunning" is easier to follow than "sound natural".
- **Save the prompt.** Next time, you only need to change the facts.

## How to check an AI email before you send it

Review every draft before it goes to customers. The first review takes about 10 minutes. Check the facts before you edit the wording, so you don't spend time on sentences that need to be removed.

:::checklist 12 checks for AI emails
- Every price, percentage and number has a source
- Every date matches its weekday
- You can prove each claim, including "best" and "loved by"
- Quotes come from real customers who gave permission
- You can keep every promise, especially "free", "always" and "anywhere"
- You've opened the audience and checked ten contacts
- The audience leaves out people who just bought the product or have an open complaint
- A test email to a contact without a first name reads correctly
- Every link and button works on a phone
- You've read the email aloud and changed anything that doesn't sound like your business
- The email delivers what the subject line promises
- The email has a working unsubscribe link and your postal address
:::

The last two are also part of the rules for commercial email. In the US, [CAN-SPAM](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) requires an honest sender and subject line, a postal address and a clear way to unsubscribe. Google asks senders to keep spam reports [below 0.1%](https://support.google.com/a/answer/14229414), which is 2 people on a list of 2,000.

### Ask the AI to list its own claims

This prompt helps with the first five checks. Paste it in after the draft:

:::copy Prompt to list the claims in a draft
List every fact, number, date, promise and claim in this email. Beside each one, write "you told me" or "I added this."
:::

For another draft of the flower shop email, the result could look like this:

:::board
title: Claims in the peony email
columns: Claim | Source | Action
Five stems for $24 | You told me | +Keep
Friday, June 11 | You told me | +Keep
Free within five miles | You told me | +Keep
Our most popular flower | I added this | -Remove
Same-day replacements | I added this | -Remove
:::

"Same-day replacements" is a promise the shop never made, and it would be easy to miss in a well-written email. The AI can also overlook its own mistakes, so use this list in addition to your own review.

## How to measure whether AI saves you time

Test AI on your own emails for a month before you change how you work. Track two numbers for each email: the time from idea to sending, and the number of people who clicked.

To compare the clicks, run an A/B test. Send your version to one part of the list and the AI version to another part of the same size. This is an A/B test in Claritia with two subject lines, where the better one goes to the rest of the list:

![An A/B test in Claritia comparing the clicks on two subject lines](/assets/blog/ui/ui-email-ab-test.webp)

Here is a sample month for the flower shop, with 200 people in each group:

:::board
title: Clicks and time saved in one month (example)
columns: Email | Shop's version | AI version | Time saved
Peonies are in | 14 of 200 | 18 of 200 | 35 min
Father's Day orders | 22 of 200 | 20 of 200 | 25 min
Summer opening hours | 9 of 200 | 10 of 200 | 30 min
:::

The shop's emails received 45 clicks in total and the AI versions received 48. A difference of 3 clicks is too small to show that one is better. The AI did save 90 minutes, so in this example it makes sense to keep using it for first drafts.

Watch the number of replies too. If fewer people reply than before, your emails may have become too general. Add more details from your own business.

## Best AI email marketing tools

You don't need a dedicated tool to begin. For one newsletter a month, you can write the draft in ChatGPT or Claude and copy it into your current email tool. A tool with built-in AI saves you that step.

This table shows the lowest paid plan where each company lists AI writing. We read the prices on December 22, 2026:

| Tool | Plan | Price a month | Details |
|---|---|---|---|
| [Brevo](https://www.brevo.com/pricing/) | Starter | $9, from 5,000 emails | Automation starts on the next plan |
| [GetResponse](https://www.getresponse.com/pricing) | Starter | $19 at 1,000 contacts | Unlimited emails, one automation |
| [Mailchimp](https://mailchimp.com/pricing/marketing/) | Standard | $20 at 500 contacts | The cheaper Essentials plan has no generative AI |
| [Klaviyo](https://www.klaviyo.com/pricing) | Email | $20 at 500 profiles | Includes $10 of AI use a month |
| [ActiveCampaign](https://www.activecampaign.com/pricing) | Plus | $49 at 1,000 contacts, billed yearly | 50 AI credits |
| [Claritia](/pricing) | Growth | $49 for 10,000 emails | 1,000 AI credits a month |

The prices aren't directly comparable. Brevo and Claritia charge by the number of emails you send, and the others charge by the size of your list. ActiveCampaign's price is for yearly billing, while the rest are monthly. Calculate the cost for your own list before you choose.

- **If your current tool includes AI,** use that first.
- **For a simple newsletter at a low price,** choose Brevo or GetResponse.
- **For an online store,** choose Klaviyo, which is built around customer data.
- **For emails, social posts and forms from one plan,** choose Claritia, our own product.

For other types of tools, see our list of [AI marketing tools](/blog/ai-marketing-tools).

## How to use Claritia for AI email marketing

[Claritia](/platform/ai) is our agentic marketing platform for email, social posts and forms. Its AI can make mistakes too, so it's designed to give the AI more context before it writes and to give you a review step before anything is sent.

Here is how it works:

1. **It learns about your business.** Claritia reads your website and saves notes on your tone, your colors and your audience. You can open the notes and correct them.
2. **You describe the email.** Include the facts, as in the prompt above.
3. **You review the draft.** You can edit it yourself or ask for changes.
4. **An owner approves it.** The approval shows the subject, the audience and the send time. Without it, the email isn't sent.

These are the notes for a coffee company:

![Claritia's notes page, listing how a brand sounds, who it writes for and its plans for spring](/assets/blog/ui/ui-ai-notes.webp)

There are some limits to know about:

- Claritia can't confirm facts about your products, so you still need to run the 12 checks.
- You can write emails and see results from Claude or ChatGPT, but the approval happens in Claritia.
- There's no free plan. If you send one newsletter a month and a chat tool works for you, you may not need Claritia yet.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** with the prompt from this guide, then check the draft with the 12-point list.

## Conclusion

AI can reduce the time you spend on marketing emails, as long as you supply the facts and review the result. Use it for drafts and editing, and keep prices, dates, quotes and final approval with a person.

A welcome email is a good first project, because it goes to every new subscriber and rarely changes. See our [welcome email examples](/blog/welcome-email) for text you can add to the prompt.

## FAQs about AI email marketing

### How do I use AI for email marketing?

Choose one email you send regularly, such as a newsletter. Give the AI your facts and an example of a past email, ask for a draft and five subject lines, and check the draft before you send it.

### Can AI send marketing emails on its own?

Some tools can be set up to do this. We recommend having a person approve each email, because you can't correct an email after it's sent.

### Do AI-written emails go to spam?

Inbox providers look mainly at the sender's reputation, the number of spam reports and how easy it is to unsubscribe. Misleading or irrelevant emails receive more reports, whether a person or an AI wrote them.

### Is it safe to put customer data into an AI tool?

Read the tool's data terms first, and share as little as possible. A description such as "people who bought twice last year" is enough to write an email. The AI doesn't need names or addresses.

### Can AI write in my brand's voice?

It can get close if you provide past emails and a list of words you don't use. Expect to edit the first few drafts more than the later ones.

### What is the best AI tool for email marketing?

If your current email tool includes AI writing, start there. Klaviyo suits online stores, and Claritia suits small teams that want to create emails, posts and forms together.
