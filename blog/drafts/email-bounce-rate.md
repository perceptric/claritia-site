---
title: What Is Email Bounce Rate? How to Lower It
description: Email bounce rate explained with a worked example, hard and soft bounces, the averages, the limits that get accounts paused, and how to bring yours down.
category: Email
kind: email
date: 2027-09-26
---

The newsletter went out this morning, and the report has a number in red. *Bounced: 3.4%.*

It doesn't sound like much. Ninety-six and a half people out of a hundred got it. For most numbers in marketing, 96.6% would be a good result.

With email, though, 3.4% is high. Most businesses are under 1%, and some email tools pause an account somewhere between 2% and 5%. So it's good that you looked. The number is one of the easiest in email marketing to bring down, because every bounce comes with a reason attached, and after you've read a few of them you usually know what happened.

:::answer
Email bounce rate is the share of your emails that were refused and came back. Divide the bounced emails by the emails you sent, and multiply by 100. If 4,000 went out and 136 came back, that's 3.4%.

- **Under 1%** is normal.
- **Over 2%**, find out why before you send again.
- **5% or more** can get your account reviewed or paused.
:::

(If you came here about the bounce rate in Google Analytics, that's a different thing with the same name. That one is about visitors who leave a website.)

## How to Calculate Email Bounce Rate

**Bounced emails ÷ sent emails × 100 = bounce rate**

We'll stay with one example. It's a made-up company that sells an AI notetaker for meetings, and its newsletter has 4,000 readers.

136 ÷ 4,000 × 100 = 3.4%

Your tool does this for you. It's still worth doing once by hand, because some tools show hard and soft bounces separately, and a few divide by delivered emails instead of sent ones. The difference is tiny. It only matters if you compare two tools.

## Hard Bounce vs. Soft Bounce

A bounce is an email that comes back with a note. There are two sorts, and you treat them differently.

| | Hard bounce | Soft bounce |
|---|---|---|
| What it means | This won't ever work | This didn't work today |
| Usual reasons | The address doesn't exist, the company's domain is gone, the server refuses you | The mailbox is full, the server is busy, the email is too big |
| The code begins with | 5 | 4 |
| What your tool does | Stops writing to it at once | Tries again |
| What you do | Leave it out for good | Nothing, unless it keeps happening |

The codes come from [an internet standard](https://www.rfc-editor.org/rfc/rfc3463.txt), so they mean the same everywhere. A 5 at the front is permanent and a 4 is temporary.

A soft bounce can turn into a hard one if it goes on long enough. In Mailchimp, for example, that happens [after 7 soft bounces for somebody who's never been active, and up to 15 for somebody who has](https://mailchimp.com/help/soft-vs-hard-bounces/).

In the notetaker company's report, 104 of the 136 were hard and 32 were soft. That's 2.6% and 0.8%. The 32 can wait. The 104 are the ones to look into.

## What Is a Good Email Bounce Rate?

Under 1%, hard and soft together. These are the averages that three email companies have published about their own customers:

| Who measured it | Average bounce rate | Where the number comes from |
|---|---|---|
| [Mailchimp](https://mailchimp.com/resources/email-marketing-benchmarks/) | 0.21% hard and 0.70% soft | Campaigns to 1,000 people or more, data up to December 2023 |
| [MailerLite](https://www.mailerlite.com/blog/understanding-soft-and-hard-bounced-emails) | 0.55% | Its own customers. It doesn't give the period |
| [Brevo](https://www.brevo.com/blog/email-marketing-benchmarks/) | 0.51% | More than 175,000 customers in 2025 |

Your line of work makes a difference. In MailerLite's list, online shops are at 0.39% and non-profits at 0.47%, and construction companies come last with 1.89%. That makes sense when you think about where the addresses come from. Somebody who orders online types the address carefully, because the receipt goes there. An address that's written down by hand, or typed into a phone at a busy event, has more chances to go wrong.

## The Limits That Get You Paused

Here it stops being a matter of taste. Email tools share their sending addresses between customers, so one careless sender makes trouble for all the others. That's why they set limits, and these are published:

| Tool | Its limit |
|---|---|
| [Klaviyo](https://help.klaviyo.com/hc/en-us/articles/115005250408) | Recommends staying under 1% |
| [Brevo](https://help.brevo.com/hc/en-us/articles/360017299259) | More than 2% hard bounces can get you suspended |
| [Resend](https://resend.com/legal/acceptable-use) | Has to stay under 4% |
| [MailerLite](https://www.mailerlite.com/legal/anti-spam-policy) | More than 5% is too many |
| [Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/faqs-enforcement.html) | Aim for under 2%. Your account goes under review at 5% and may be paused at 10% |

With 2.6% hard bounces, the notetaker company would be in trouble at Brevo and fine at Amazon. You don't want to be anywhere near finding out.

There's a second cost that nobody writes to you about. Gmail and the others see those failed deliveries too, and a sender who gets many addresses wrong looks like one who doesn't know the people on the list. That makes it harder for [the rest of your email to reach the inbox](/blog/email-deliverability).

## Why Did Your Emails Bounce?

Open the report, find the list of bounced addresses, and read the first twenty. You're looking for something they have in common. It's nearly always one of these.

**They all came from the same place.** The notetaker company sorted its 104 hard bounces by where each address was collected:

| Where the address came from | People on the list | Hard bounces | Rate |
|---|---|---|---|
| The website form | 2,650 | 9 | 0.3% |
| Paper sign-up sheets at conferences | 880 | 71 | 8.1% |
| People who booked a demo with a work address | 470 | 24 | 5.1% |
| **Total** | **4,000** | **104** | **2.6%** |

So there's nothing wrong with the newsletter. The problem is the paper sheets, where handwriting gets misread. The demo bookings are a different case: people change jobs, and the old address goes with the job.

**They're old.** If you haven't written to a group for a year, all the addresses that died in that year bounce on the same day.

**They're all at one provider.** If fifty addresses at outlook.com bounce at once, those people haven't all closed their accounts. You've been refused. Look at the code, because it's about you and not about them.

**They're all at one company.** Its server may be down, or it may block newsletters. If it happens again next time, write to somebody there.

**They came from a list you bought.** Then you know.

### What the codes say

You don't need to learn these. Copy the code from the report and look here:

| Code | In plain words | What to do |
|---|---|---|
| [5.1.1](https://support.google.com/mail/answer/3726730) | No such person here | Remove the address, or fix the typo if it's obvious |
| [4.2.2](https://support.google.com/mail/answer/3726730) | The mailbox is full | Wait. If it's still full in a few months, let it go |
| [4.7.28](https://support.google.com/mail/answer/3726730) | You're sending an unusual amount | Slow down. [Warm up](/blog/email-warm-up) if the domain is new |
| [5.7.26](https://support.google.com/mail/answer/3726730) | You haven't proved that it's you (Gmail) | Fix SPF, DKIM or [DMARC](/blog/what-is-dmarc) |
| [5.7.515](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com) | The same, for large senders (Outlook.com and Hotmail) | Fix SPF, DKIM or DMARC |

The first two are about the address. The last three are about you, and for those, deleting people from the list is the wrong thing to do. They're real readers.

## How to Lower Your Bounce Rate

### This week

- **Check that hard bounces are blocked.** In most tools it's automatic. Look one up and see whether it says "cleaned," "suppressed" or "blocked."
- **Fix the typos you're sure about.** sam@gmial.com is a person who'd like your newsletter.
- **Look at the codes.** If any of them begins with 5.7, stop here and repair your domain's records first.
- **Take the bad group out.** The notetaker company pauses its conference and demo contacts, and sends to everyone else.

What would that do? The next newsletter goes to 2,641 people from the website, which is 2,650 without the 9. If about as many fail again, that's 0.3%.

### This month

- **Check the group you took out.** For the notetaker company's 1,255 it costs about ten dollars. We've compared the tools and what the results mean in our guide to [email verification](/blog/email-verification).
- **Write to the ones that pass, in a small batch.** Say who you are and where they signed up.

### From now on

- **Get rid of the paper sheet.** Put a QR code on your conference stand that opens the form on people's own phones. They type their own address, and they know how to spell it.
- **Let the form catch mistakes.** A good one notices an address without a dot, or gmial.com, before it's sent.
- **Send a first email immediately.** If the address is wrong, you find out about one person today and not about ninety in the spring. That's one of the jobs of a [welcome email](/blog/welcome-email).
- **Write at least every month or two.** Lists go bad in the dark.
- **Keep old lists out of new tools.** If you move, take the list of blocked addresses with you. Dead addresses love a fresh start.

### Don't delete soft bounces too soon

It's tempting to tidy up everything that's red. But a full mailbox may belong to somebody on a long holiday. Give a soft bounce at least three or four newsletters. The tool is counting for you.

## How Claritia Handles Bounces

[Claritia](/platform/email) checks the addresses on your list and marks them as valid, risky or invalid, and it leaves the invalid ones out when you send. An address that's been blocked stays blocked. On the Pro plan, at $199 a month, you can also see bounces for each mailbox provider, which helps with the "they're all at one provider" question.

It can't tell you that your conference stand still uses paper. If you give each form its own name, though, you'll see which one the bad addresses came from.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to import your list and see what it would leave out before you send. You get 14 days, and we don't want your card.

## Conclusion

A bounce rate is a number about where your addresses come from. The email you wrote this morning has almost nothing to do with it.

So before you do anything else, sort those bounced addresses by source. It takes ten minutes. If most of them come from one place, you've found the cause, and everything on the list above gets easier.

## FAQ

### Is a 2% bounce rate bad?

It's the point where you should do something. Most published averages are around 0.5% to 0.9%, and at least one large tool, Brevo, can suspend accounts over 2% hard bounces.

### What's the difference between a bounce and spam?

A bounce was refused, and you get a message about it. An email in the spam folder was accepted, and nobody tells you. A report can say 0% bounced while a lot of your emails are in spam.

### Should I remove hard bounces from my list?

Yes, or make sure your tool has blocked them, which is even better. If you delete an address completely, it can come back with the next import.

### Why is my bounce rate suddenly high?

Look for what changed. It's usually an old group you haven't written to for a while, an import, or a broken DNS record after somebody moved the website. The codes in the report tell you which.

### Can I send to a bounced address again?

If it was a soft bounce, your tool will. If it was a hard one, only when you know that the address was mistyped and you've corrected it, or when the person tells you it's working again.
