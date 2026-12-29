---
title: "Email Deliverability: How to Reach the Inbox"
description: What email deliverability is, how it differs from delivery, the four things that decide where your email lands, and a 15-minute check to do each month.
category: Email
kind: email
date: 2027-09-14
---

Your report says that 98.5% of your emails were delivered. That sounds like nearly everybody.

It means the other side's server took the email. What the server did with it afterwards, the report doesn't say. It might have gone to the inbox. It might have gone to spam, where it's still counted as delivered, in the same way that a letter is delivered when it lands behind the radiator.

The part in between, from "accepted" to "somebody can see it," is called deliverability. There's no switch for it, and no single number that shows it. But only four things decide it, and you can check all four in about a quarter of an hour. This guide shows you what they are, what the large mailbox providers ask for, and which to fix first.

:::answer
Email deliverability is how much of your email reaches the inbox instead of the spam folder. It depends on four things: proof that the email is from you, how people reacted to your earlier emails, how clean your list is, and how steadily you send.

- Set up SPF, DKIM and DMARC. That's the entry ticket.
- Keep spam reports under 0.1% and bounces under 2%.
- Send to people who asked and still read you. Nothing else helps as much.
:::

## Email Delivery vs. Email Deliverability

The two words look like twins, and tools mix them up.

| | Delivery | Deliverability |
|---|---|---|
| The question | Did the server accept it? | Did it reach the inbox? |
| Where you see it | In every report | You have to piece it together |
| A good number | 98% or more | Close to 90% |
| When it's bad | You get bounces, with a reason | You get silence |

A bounce is almost polite. Something was wrong and you're told what. Bad deliverability is quieter: fewer opens this month, fewer again next month, and a feeling that people have lost interest.

## How Much Email Reaches the Inbox?

Not all of it, even for companies with a person whose job this is.

Validity, a company that sells deliverability tools, measures it every year. [Its 2026 report](https://www.validity.com/wp-content/uploads/2026/03/2026-Benchmark-Report.pdf), which covers 2025, found that out of every 1,000 marketing emails around the world, 872 reached the inbox, 61 went to spam, and 66 didn't turn up in either place. (One got lost in the rounding.)

And it depends on who's receiving:

:::chart
title: Marketing emails that reached the inbox in 2025
unit: %
Gmail: 89.8
Yahoo: 87.3
Microsoft: 77.4
:::

If a lot of your readers use Outlook or Hotmail, that last one is worth remembering before you blame your subject line. About 15 in 100 went to spam there.

It can turn quickly, too. Validity reported later that [Gmail's share had dropped to about 82% by the third quarter of 2026](https://www.validity.com/blog/email-radar-the-great-gmail-inbox-placement-crash/). So when your opens fall, it isn't always something you did.

## The Four Things That Decide Where Your Email Lands

Imagine that you're the mailbox provider. Billions of emails arrive, much of it is junk, and you've got a moment for each. You'd want to know roughly this.

### 1. Is it really from them?

This is what SPF, DKIM and DMARC are for. They're three records in your domain's settings, and they let the provider check that an email with your name on it came from you.

They don't earn you a place in the inbox. They let your good behavior be written down under your own name, and not somebody else's. Without them, nothing further down this page counts for much.

You set them up once, in an hour or so. The step-by-step version is in [what is DMARC](/blog/what-is-dmarc).

### 2. What happened the last time they sent something?

This is reputation, and it weighs the most.

Each provider keeps its own memory of your domain. It fills up with what people do: whether they open and reply, or ignore you, or press the spam button. A reputation is slow to build and quick to spoil, and it follows the domain. If you change email tools, it comes along.

There's no way to talk it up. You get a better one by sending emails that people open to people who open emails, for long enough that it's noticed.

### 3. Do they know who they're writing to?

A sender who hits a lot of dead addresses looks like one who found the list on the street.

So the list matters twice. Dead addresses hurt you now, and people who never asked will hurt you a little later, when they press the button. For an old list, [check the addresses first](/blog/email-verification). For a bought one, there's no repair.

### 4. Is this normal for them?

Say a company that makes a video captioning tool sends 3,000 emails on the first Tuesday of the month. Everybody's used to it. In November it finds an old list from a conference prize draw and sends 30,000 on a Friday night.

To a mailbox provider, that looks like a break-in. Even if every address is fine, the email slows down, or goes to spam, until the provider has worked out what's going on. A new domain has the same trouble with any amount, because nobody has seen it before.

Regular and dull is good here.

### And the words?

They count, but less than people think, and mostly when they pretend. Fake replies, hidden text, a subject line about a prize that doesn't exist. If your email says what it is and links to your own website, you can leave the lists of forbidden words to somebody with more time.

## What Gmail, Yahoo and Outlook Ask For

The big three have written their rules down. They're nearly the same, which is a relief.

| | [Gmail](https://support.google.com/mail/answer/81126) | [Yahoo](https://senders.yahooinc.com/best-practices/) | [Outlook.com and Hotmail](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com) |
|---|---|---|---|
| Counts as a large sender | About 5,000 a day to personal accounts | It doesn't give a number | 5,000 a day |
| SPF and DKIM | Both | Both | Both |
| DMARC | Yes, `p=none` is enough | Yes, `p=none` is enough | Yes, `p=none` is enough |
| Spam reports | Under 0.1%, never 0.3% | Under 0.3% | No number given |
| Unsubscribe | One click, done within 48 hours | An unsubscribe header, done within 2 days | [A visible link is recommended](https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730) |

At Gmail, smaller senders need only SPF or DKIM. Do the whole left column anyway. It's the same work, and [once you've counted as a large sender at Gmail, you stay one](https://support.google.com/mail/answer/14229414), even if it was only that one Black Friday.

The unsubscribe header is something your email tool adds. It's what puts the "Unsubscribe" link next to your name at the top of the email. Ask your tool if you don't see one.

## How to Check Your Deliverability Each Month

You can't see the inbox directly, so you look at four things around it. Do it on the same day each month and write the numbers down, because the change tells you more than the number.

:::copy Monthly deliverability check
1. Records: Send yourself a real campaign in Gmail. Three dots, Show original. SPF, DKIM and DMARC all say PASS?   Yes / No
2. Spam reports: Google Postmaster Tools, spam rate.   ____ %  (keep under 0.1)
3. Bounces: From your last report.   ____ %  (keep under 2)
4. Opens by provider: Gmail ____ %   Outlook ____ %   Yahoo ____ %   (is one far below the others?)
5. Quiet people: How many haven't opened in 6 months?   ____ of ____
:::

[Google Postmaster Tools](https://support.google.com/mail/answer/9981691) is free. You add your domain, prove it's yours with one record, and after that it shows you what Gmail users do with your email. If you send only a little, [some days will be blank](https://support.google.com/mail/answer/14668346).

Number 4 is the most useful of the five. Here's what the captioning company might see over three months:

| | September | October | November |
|---|---|---|---|
| Opens, Gmail | 34% | 33% | 14% |
| Opens, Outlook and Hotmail | 31% | 32% | 30% |
| Opens, Yahoo | 33% | 31% | 32% |
| Bounces | 0.4% | 0.5% | 3.8% |
| Spam reports at Gmail | 0.05% | 0.06% | 0.4% |

You could have told them without the table that the prize draw list was a bad idea. The table tells them where it hurt and how badly, and next month it'll tell them if it's healing.

There are paid tools that send your email to a set of test inboxes and report where it landed. For a business with a few thousand readers, the five lines above are enough.

## What to Fix First

If more than one thing is wrong, go from the top. Each one makes the next one easier.

| If this is wrong | Do this | You'll see a difference in |
|---|---|---|
| SPF, DKIM or DMARC fails | [Fix the records](/blog/what-is-dmarc) | Days |
| Bounces over 2% | Remove the dead addresses, [check the rest](/blog/email-verification) | The next send |
| Spam reports over 0.1% | Easier unsubscribe, fewer emails, no more people who didn't ask | Weeks |
| One provider's opens collapsed | Send only to active readers there, then widen slowly | Weeks |
| Lots of quiet people | One [re-engagement email](/blog/re-engagement-email), then let them go | A month or two |

If you've just found your last email in the spam folder and you're here in a hurry, go to [why your emails go to spam](/blog/why-are-my-emails-going-to-spam). It's the same knowledge, arranged for emergencies.

The captioning company would take the prize draw list out again and send its December email only to people who opened in the last 60 days. In January it would add those who opened in the last six months. It wouldn't apologize to anyone, because the people who got that email in spam don't know about it.

## Habits That Keep You in the Inbox

Most of deliverability is housekeeping, and it's done in small bits.

- **Send on a rhythm.** Every other week is better than silence followed by a flood.
- **Say what people are signing up for**, right on the form. "Two emails a month about making better videos" gets fewer spam reports than "Subscribe."
- **Send the first email straight away.** People remember you for about a day. A [welcome email](/blog/welcome-email) uses that.
- **Make leaving easy.** An unsubscribe costs you one reader. A spam report costs you a bit of everybody.
- **Keep receipts and promotions apart.** [Google advises against mixing them](https://support.google.com/mail/answer/81126), and you don't want a password reset to suffer for a promotion. Some companies use a separate address or subdomain for each.
- **Raise the amount slowly** when you grow, and before the holidays most of all.

What about the logo you sometimes see next to an email? That's called [BIMI](/blog/bimi). It's a nice extra for later, and it doesn't move anything out of spam.

## Do You Need a Dedicated IP Address?

Probably not, though somebody may offer you one.

Email tools send from numbered addresses, and normally you share one with other customers. A dedicated one is yours alone. That sounds better, but it starts without any reputation, and you have to send a lot, all the time, to give it one. With 3,000 emails a month, you'd be a stranger every month.

Stay on the shared one, and choose an email tool that's strict about who it lets in.

## Where Claritia Fits In

[Claritia](/platform/email) is an AI marketing platform with email built in. Campaigns go out from your own domain, and you can see that SPF, DKIM and DMARC pass. From the Pro plan, at $199 a month, it also shows bounces and spam complaints for each mailbox provider, so number 4 on the monthly check has some company. Opens and clicks made by software aren't counted. A new domain starts at 500 emails a day, and the limit doubles each week.

It has limits. It can't promise you the inbox, and it can't show you which folder an email landed in. If you want test inboxes, you'll need a separate tool. You'd still set up Google Postmaster Tools yourself, too.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send your next campaign and see your bounces and complaints by provider. It's 14 days, no card.

## Conclusion

Deliverability is what your past emails say about you. The records make sure that it's really you they're talking about.

So do the monthly check once, now, with your last campaign. Five lines on a piece of paper. If they all look fine, you can go back to thinking about what to write, and that's the better use of your afternoon anyway.

## FAQ

### What is a good email deliverability rate?

Around 87% of marketing email reached the inbox in 2025, according to Validity. If you're near 90%, you're doing well. You can't read this number in your email tool, because the "delivered" figure there includes the spam folder.

### What's the difference between deliverability and a bounce rate?

A bounce is an email that was refused. Deliverability is about where the accepted ones went. A high bounce rate harms deliverability, because it makes you look careless.

### Does changing my email tool improve deliverability?

Sometimes, if your current tool can't send from your own domain or lets junk senders in. Usually your reputation moves with your domain, and so does your list, so the problem moves too.

### How long does it take to improve deliverability?

Records take days. A reputation takes weeks, sometimes two or three months, of regular emails to people who open them.

### Can I pay to get into the inbox?

No. No mailbox provider sells a place in it. Services that promise you one are selling something else.
