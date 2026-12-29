---
title: AI Marketing Automation: How It Works (2027)
description: How AI marketing automation works: what changes when AI reads, writes and decides, how much data it needs for that, and what a person should still check.
category: AI
kind: workflow
date: 2027-09-16
---

> hi does it work with quickbooks?? theres maybe 40 of us maybe 60 idk yet, its for expenses and we need it running before our audit. its on the 14th. my cofounder HATES paying per seat. also one of our customers is a hospital so do we have to sign something for that?? thanks!!

This is the sort of message that a company selling an expense app gets on a Sunday night. There's a customer in it worth a few hundred dollars a month, a deadline, a strong opinion, and one line that somebody had better take seriously.

Ordinary marketing automation can do one thing with it: "Thanks for getting in touch! We'll be back to you within one business day." It can't do more, because it follows rules, and nobody ever wrote a rule for a hospital.

AI can read it. It can work out that it's a team of 40 or more, with an audit and a date, and it can write an answer that mentions QuickBooks. That's the change, and it's a real one. It also means that something in your marketing is now making guesses, and that's new too. This article is about both.

:::answer
AI marketing automation is marketing software that uses AI inside its automatic workflows. A normal workflow follows fixed rules. With AI in it, a step can also read free text, write a message for one person, or decide who gets what and when. It's quicker and more flexible, and it can be wrong without looking wrong, so a person should approve what it writes and check a sample of what it decides.
:::

## What Stays the Same

If workflows are new to you, start with [what marketing automation is](/blog/what-is-marketing-automation) and come back. The short version is that something happens, such as a form being filled in, and the software then does a few things you've chosen in advance.

All of that is still there. An AI workflow still needs something to start it, it still waits and sends, and it still stops. The AI sits in one or two of the boxes in the middle. In a good one, most of the boxes are as dumb as they ever were, and that's meant as praise. You can trust a dumb box.

So the useful question about any AI automation is which box the AI's in. There are three kinds.

## The Three Jobs AI Can Do in a Workflow

| | The old way | With AI | When it's wrong |
|---|---|---|---|
| **Reading** | People choose from a list, and the list decides | They write what they like, and it pulls out what matters | Something goes in the wrong pile |
| **Writing** | One text for everyone, with a first name in it | A text for this person | A customer reads something untrue |
| **Deciding** | You choose the time, the group and the offer | It chooses, from what people did before | You may never find out |

They're different in how much you can win, and even more in what happens when it goes badly. We'll take them one at a time, using that Sunday message. Say two people at the expense app answer about 30 messages like it every week.

### Reading

The AI turns the message into something the rest of the workflow can use:

:::board
title: What it got from the Sunday message
columns: What | What it found | Sure?
Must work with | QuickBooks | +clear
Team size | 40, perhaps 60 | ~ask
Needed by | The 14th, no month given | ~ask
Pricing | Not per seat | +clear
Something odd | A hospital, and a paper to sign | -a person
:::

From there, ordinary rules can take over. Forty people is a big account, so it goes to the top of the list. There's a date, so a reminder gets set. And there's something odd, so a person gets a message.

This is the best place to begin with AI. It saves the dullest work, no customer sees it, and if it puts something in the wrong pile, you move it.

It also means your forms can get shorter. The old way was to have people choose from 12 boxes so that the software would understand. Now you can ask "What do you need it for?" and let them tell you about their audit.

### Writing

Then it drafts an answer:

:::email
from: Your expense app
subject: Expenses for 40 people before the 14th
Hi, thanks for writing. Yes, we connect to QuickBooks, and setup usually takes a day or two.
Two questions so we can give you a price. Is it the 14th of October? And are you closer to 40 people or to 60?
About the hospital: one of us will check what you'd need to sign and write to you about that separately.
Your cofounder can relax. We charge per company and not per seat.
:::

It's a good draft. It asks the right two things, and it's warm. It would have taken somebody six minutes on a Monday morning.

Now imagine that the draft had said "Don't worry, we meet every hospital's privacy rules!" It's the kind of cheerful sentence that these tools love to write. It'd have been in the same friendly tone, with the same correct spelling, and nobody at the company ever said it.

That's the thing to understand about AI writing. **It doesn't sound any less sure when it's making something up.** So for the writing job, a person reads it before it goes. That takes a minute, and it's still five minutes quicker than writing it.

There's a middle way for messages that many people get. Let the AI write one version, check it properly once, and have a plain workflow send that same text to everybody. You've used AI, and nothing unread ever goes out. For welcome emails, reminders and thank-yous it's what we'd do.

### Deciding

The third job is the one you'll see most in advertisements. The AI chooses when to send, who's likely to buy, who's about to leave, which of two emails wins, or how much to bid for an ad.

It doesn't read anything here. It looks for patterns in what people did before. When there's a lot of "before," it can be better at this than you are. When there isn't, it's guessing, and it won't always say so. How much is a lot? The companies that make these tools publish their own numbers, and hardly anyone reads them.

## How Much Data Does AI Need to Decide?

We looked these up on the companies' help pages in December 2026:

| What it decides | Where | What it needs |
|---|---|---|
| The best hour to send, for the whole list | [Klaviyo](https://help.klaviyo.com/hc/en-us/articles/360029794371) | A test needs at least 12,000 people |
| What a customer will spend, and whether they'll leave | [Klaviyo](https://help.klaviyo.com/hc/en-us/articles/360020919731) | 500 customers who've ordered, 180 days of orders, some people with three or more |
| The best hour for each person | [ActiveCampaign](https://help.activecampaign.com/hc/en-us/articles/360000030839-How-to-use-predictive-sending-to-automate-send-times) | Opens from that person. If there aren't any, the hour is random |
| Who to show a Facebook or Instagram ad | [Meta](https://www.facebook.com/business/help/942374239243867) | About 50 results in a week for each ad set |
| How much to bid for a search | [Google Ads](https://support.google.com/google-ads/answer/6268632) | It can start with none, but Google says to judge it on at least 30 sales or leads in 30 days |

Now put your own numbers next to those. Say the expense app has 1,400 people on its list and gets perhaps ten new customers a week. It's too small for the first row. The second counts orders in a store, and somebody with a subscription doesn't place many of those. In the third it'd get a good hour for the regulars and a coin toss for everyone else. And an ad that brings in ten customers a week won't teach Meta much.

None of this makes it bad software. It's built for stores with 50,000 customers, and sold to people with 1,400. If you're nearer to the second number, don't pay extra for predictions yet. Send on Tuesday morning, see what happens, try Thursday. A person can learn quite a lot from 1,400 people.

There's one more catch with send times. Apple's Mail app loads pictures in advance, so an email can count as opened [when nobody has looked at it](https://mailchimp.com/help/apple-privacy-faq/). ActiveCampaign says it leaves those out. If a tool can't tell you what it does about them, judge it by clicks.

## What a Person Should Still Check

You can't read everything, or there'd be no point. So sort the jobs by what a mistake would cost, and treat the piles differently.

| Pile | What's in it | What you do |
|---|---|---|
| **Let it run** | Sorting messages, adding tags, suggesting a time, summing up the week | Look at ten of them every Friday |
| **It drafts, you approve** | Replies, campaigns, posts, anything a customer reads | Read each one before it goes |
| **Not for AI** | Prices it worked out itself, refunds, legal and security questions, complaints, bad news | A person does it, start to finish |

The hospital question is in the third pile. So is anyone who's angry, and anything that you'd be legally bound to keep.

### What to look for when you approve

Reading a draft for spelling is a waste of a person, since the spelling's always right. Look for these:

1. **Facts that came from nowhere.** Point at each number, date and claim, and ask where it got that.
2. **Promises.** "Always," "guaranteed," "by Friday," "free."
3. **The part it left out.** If it didn't know what to do with the hospital, it may simply not have mentioned it.
4. **Whether it's the right person.** A lovely email about plans for big teams is no good if it goes to a freelancer.

We've got a longer guide to checking drafts, with who should be the one to say yes, in [AI marketing assistant](/blog/ai-marketing-assistant).

### The Friday ten

For the things that run by themselves, pick ten at random once a week and look at what the AI did with them. It takes about 15 minutes.

Suppose it reads 95 out of 100 messages correctly. That's good. With 30 messages a week, it's still one or two that land in the wrong pile **every week**, and if one of those is a company that wanted 200 accounts, you'd like to find it on Friday and not in March. When the same mistake turns up twice, change the instructions, or take that kind of message away from it.

### What happens when nobody checks

In April 2025, some users of Cursor, a tool for programmers, were being logged out when they changed computers. They wrote to support and were told that this was a new rule, with one device for each subscription. There was no such rule. An AI was answering the emails, and it [had made it up](https://www.theregister.com/2025/04/18/cursor_ai_support_bot_lies/). By the time the company had explained and apologized, some said they had already canceled.

The bot wasn't broken. It got a question, it didn't have the answer, and nothing in the workflow said what to do in that case. So build that box first: *if you're not sure, don't answer, and tell a person.*

## Is It Worth It? The Sums for a Small Team

Here's a week for the two people at the expense app, with 30 messages:

| | By hand | With AI, and a person checking |
|---|---|---|
| Read it and sort it | 2 minutes | 0 |
| Answer it | 6 minutes | 1.5 minutes to read and fix |
| 30 messages | 4 hours | 45 minutes |
| The Friday ten | | 15 minutes |
| **The week** | **4 hours** | **1 hour** |

Three hours a week is a lot for two people. These are our own guesses, though, so time yourself for a week before you believe them. And if you get three messages a week, it's 24 minutes against about 20, and you should go on answering them yourself.

There may be something worth more than the hours. That first message came in on a Sunday night. If there's a draft waiting on Monday at eight, it can go out at 8:05, before the sender has booked demos with two of your competitors.

## How to Add AI to Your Automation

Do it in this order. Each step is only worth doing once the one before it works.

**1. Get the plain version running.** Form in, confirmation out, a note to the team. If that isn't reliable, AI will only make the mess faster.

**2. Write down what's true.** One page with your prices, times, what you do and don't do, and what you'd never promise. The AI will fill any hole in that page with a guess.

**3. Let it read.** Sorting and summing up only, with nothing going to customers. Do that for two weeks, and check all of it, not just ten.

**4. Let it draft.** Keep every draft waiting for a yes. Count how many you send without changing anything. If it's fewer than half, the page from step 2 is missing something.

**5. Decide what can go alone.** Perhaps nothing. If you do let something go out by itself, choose a question with one correct answer, like whether you connect to QuickBooks, and look at it every Friday.

**6. Leave the deciding for last,** when you've got the numbers from the table above.

You'll hear about software that skips all this and runs the whole show from a goal. Those are agents, and they're a step further on. What they can and can't do is in our guide to [agentic marketing](/blog/agentic-marketing).

## Which Tools Do This?

Most email tools have some AI in their workflows by now. What matters is where they stop to ask you. The prices were read on December 22, 2026, and Claritia's on December 29.

| Tool | What its AI does | Does it wait for a yes? | From |
|---|---|---|---|
| [Mailchimp](https://mailchimp.com/pricing/marketing/) | Builds [ready-made workflows](https://mailchimp.com/help/create-pre-built-journey-emails-intuit-ai/) with the emails written, picks send times for campaigns | You can edit the workflow or turn it on right away | $20 a month, Standard, 500 contacts |
| [Klaviyo](https://www.klaviyo.com/pricing) | Drafts campaigns and workflows from store data, and predicts what customers will spend | [Yes](https://help.klaviyo.com/hc/en-us/articles/52230280693403), for what customers will see | $20 a month, 500 people |
| [ActiveCampaign](https://www.activecampaign.com/pricing) | Builds campaigns and automations, picks an hour for each person | You turn on each automation. The hour is picked for you | $15 a month for 1,000 contacts, billed yearly. The hours need Pro, $79 |
| [Claritia](/pricing) | Writes the emails, posts and forms, builds the workflow from a sentence | Yes, always | $59 a month, with 10,000 emails |

For a store with thousands of orders, Klaviyo makes the best use of its data. The expense app wants something else, though. It'd like its Sunday messages read and sorted, and that isn't mainly what these four are for. A general automation tool such as [Zapier](https://zapier.com/pricing) can put an AI step between your form and your inbox. Multi-step workflows there start at $19.99 a month, billed yearly.

### What Claritia does, and doesn't

The AI in [Claritia](/platform/ai) does its work before the workflow starts. You say "When someone asks for a quote, thank them, post it in Slack, and if they haven't replied after three days, send a reminder," and it builds that and writes the emails in your tone. You read them once and turn it on. From then on the workflow does exactly what you approved, in the same words, every time.

![A question in Claritia asking whether to send an email, with the subject, who it goes to and when, and a button to approve it](/assets/blog/ui/ui-ai-approval.webp)

Campaigns and social posts wait for the owner's yes each time. What it won't do is read each message as it comes in and write back on its own, score your leads or predict who's going to buy. If you need that, it's the wrong tool.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and describe a workflow in a sentence. You'll see every step and every email before any of it runs.

## Conclusion

Next time something calls itself AI automation, ask which box the AI's in. If it reads, that's a good place to start. If it writes, find out where it stops for you. If it decides, ask how many customers it needs before it knows anything.

And whatever you build, start with the box that says "not sure, ask a person." It's the cheapest one to make. It's also the one that gets the hospital question to somebody who can answer it.

## FAQ

### What is AI marketing automation?

It's marketing automation in which some steps are done by AI. A step can read a message, write one, or choose who gets something and when, where older software could only follow a fixed rule.

### What's the difference between marketing automation and AI marketing automation?

Normal automation does the same thing every time, so you check it once. AI can do something different each time, so it can handle things you didn't plan for, and you have to keep checking.

### What is an example of AI marketing automation?

Someone writes a long, messy message through your contact form. AI picks out what they want and by when, puts it at the top of the list because it's urgent, and drafts a reply. A person reads the reply and sends it.

### Does AI marketing automation work for small businesses?

Reading and writing do, whatever your size. Predictions are another matter, since most of them need hundreds or thousands of customers before they're better than a guess.

### Is it safe to let AI send emails by itself?

If a person has approved the text and the AI only decides the hour, there's little risk. If the AI writes something new to each customer and nobody reads it, sooner or later it will promise something you don't do.

### Will AI replace marketing automation software?

It's becoming part of it. You still need something that keeps the list, respects the people who've unsubscribed, waits three days and sends the email. AI doesn't do those jobs any better than a rule does.
