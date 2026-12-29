---
title: "Email Verification: How to Clean a List Before You Send"
seo_title: "Email Verification: How to Clean a List"
description: How to check an old email list before you send to it, what the results mean, what five checking tools charge, and when you can skip the whole thing.
category: Email
kind: email
date: 2027-09-01
---

Somewhere on your computer there's a spreadsheet called something like customers_FINAL_2.xlsx. It has 6,200 email addresses in it. They're real customers, you came by them honestly, and nobody has written to them in three years.

You'd like to write to them now. You've also heard that if too many of those addresses are dead, your email tool may close your account, and that there are websites that will check the whole list for the price of a lunch.

There are, and for a list like that one they're worth it. For a lot of other lists they're a waste of money. This guide shows you how to tell which one you have, how to clean it in an afternoon, and what to do with the addresses where the answer comes back as a shrug.

:::answer
Email verification means asking whether an address exists before you send to it. You upload your list to a checking tool, it tells you which addresses are valid, invalid or uncertain, and you send only to the good ones. Checking 10,000 addresses costs about $39 to $129.

- Check a list if it's old, if it was typed by hand, or if nobody has written to it for a year.
- Don't bother if you email the list every month. Your email tool already removes the dead ones.
- A valid address isn't a permission. If you bought the list, checking doesn't help.
:::

## What Is Email Verification?

It's a way to find dead addresses without sending anything to them.

A checking tool goes through each address and asks three questions, from easy to hard:

:::steps
title: What a checker does with one address
form | Is it written correctly? | anna@gmial and anna@@gmail.com fail right here
globe | Can the domain get email? | If the company closed and its website is gone, so is the mailbox
mail | Does the mailbox exist? | It starts a delivery to the receiving server, hears yes or no, and hangs up before sending
:::

The third one is the clever part. [The server is asked about the mailbox, and no email ever arrives](https://hunter.io/email-verification-guide/how-email-verification-works/), so the person never knows.

### Why do email addresses go bad?

People change jobs, mostly. They also get married, switch providers, or give up an inbox that has 40,000 unread newsletters in it.

ZeroBounce, which sells checking, looks at this every year. In the more than 11 billion addresses it checked in 2025, [at least 23% of an average list went bad within a year](https://www.zerobounce.net/email-list-decay). The year before, it was 28%. People who pay for checking probably have worse lists than most, so take it as a warning and not as a forecast for yours. Business addresses go faster than private ones, because they belong to a job.

## Do You Need to Verify Your List?

Probably not as often as the people who sell it suggest.

| Your list | Check it? |
|---|---|
| You haven't written to it for a year or more | Yes, before the first send |
| Addresses copied from business cards or a sign-up sheet at a conference | Yes. Handwriting has a lot to answer for |
| You're moving to a new email tool and don't have the old bounces | Yes |
| Your last email had more than 2% bounces | Yes, and then find out where they came from |
| You email it at least once a month | No. Dead addresses bounce once and your tool removes them |
| 200 people, and you know most of them | No. Read it yourself with a coffee |
| New sign-ups who had to confirm by email | No. They've just proved it works |
| You bought it, or a friend gave it to you | No. Delete it |

About that last row. A checker can tell you that an address exists. It can't tell you that the person wants to hear from you, and that's what the trouble is about. [Spamhaus](https://www.spamhaus.org/news/article/722/on-the-dubious-merits-of-email-verification-services), whose blocklists many mail servers use, says that checking an address does nothing to confirm permission. It also says that checking won't reliably remove spam traps, which are addresses kept only to catch senders with bad lists. And most email tools don't accept bought lists at all. [Mailchimp's rules](https://mailchimp.com/legal/acceptable_use/) are one example.

If that's your list, the slower way is the quicker one. We've written about [how to build an email list](/blog/how-to-build-an-email-list) from nothing.

## How to Clean an Email List in 6 Steps

Our example is a company that sells backup software. It's invented, and so are its numbers. The spreadsheet with 6,200 customers is theirs.

### Step 1. Make a copy and keep the original

Export the list as a CSV file, which is a plain spreadsheet that every tool can read. Save it, make a copy, and work on the copy. You'll want to look something up in the old one later.

If the people on it are in more than one place, such as your billing tool, your help desk and an old Mailchimp account, put them all in one file now. Paying to check the same address three times is no fun.

### Step 2. Do the free part yourself

Sort by the email column and spend twenty minutes on it. You'll catch things that you'd otherwise pay for:

- Remove duplicates. Excel has a button for it under Data. In Google Sheets it's under Data, then Data cleanup.
- Fix the obvious typos: gmial.com, hotmial.com, .con at the end. Only fix what's certain. Don't guess at names.
- Take out rows without an @.
- Take out your own staff and your test entries.

And take out everybody who ever unsubscribed. If you have an old email tool, export the unsubscribed people from there and remove them from this file. A checker won't know about them. They'll come back as perfectly valid, and they'll be right to be angry.

### Step 3. Decide who's too old to write to

A checked address can still belong to someone who's forgotten you. If you have a date for the last purchase, use it. The backup company keeps everyone who bought or renewed a license in the last three years and leaves the rest in the old file.

There's a legal side to this too. In some countries, permission runs out or has to be proved, and in others you need it in writing from the start. If your customers are in Canada or the EU, look at how you got each address before you send anything.

### Step 4. Upload the list

Create an account with one of the tools in the table further down. Most give you 100 checks for nothing, so try it with a hundred first and see whether you understand the results.

Then upload the file. Leave out names, phone numbers and notes. The tool needs one column, and your customers didn't agree to have the rest passed around. If you're in the EU or the UK, the company is handling personal data for you, so accept its data processing agreement before you upload.

A list of a few thousand usually doesn't take long.

### Step 5. Read the results

Every tool has its own words for these. They come down to the same five groups:

| Result | What it means | What to do |
|---|---|---|
| **Valid** | The server said yes to this mailbox | Send |
| **Invalid** | The server said no, or there is no server | Never send |
| **Catch-all**, or accept-all | The server says yes to every address, real or not | Send later, in small groups |
| **Unknown** | The server didn't answer, or didn't want to | Check again in a day or two, then decide |
| **Disposable** | An inbox made to last ten minutes | Don't send |

You may also see a note saying **role** next to addresses such as info@ and office@. Those work, but nobody in particular reads them, and nobody in particular signed up. Keep the ones you know.

For the backup company, it looked like this:

| Result | Addresses |
|---|---|
| Valid | 4,650 |
| Invalid | 720 |
| Catch-all | 610 |
| Unknown | 130 |
| Disposable | 90 |
| **Total** | **6,200** |

If they'd sent to everyone without checking, those 720 alone would have come back. That's a bounce rate of nearly 12%. [Amazon's email service](https://docs.aws.amazon.com/ses/latest/dg/faqs-enforcement.html), to name one that publishes its limits, puts an account under review at 5% and may stop it at 10%.

So the check paid for itself before the first email left.

### Step 6. Put the good ones in, and keep the bad ones out

Download the results. Import only the valid addresses into your email tool. Then find the place where your tool keeps blocked or suppressed addresses, and add the invalid ones there. Otherwise somebody will find the old spreadsheet next year, import it with the best intentions, and you'll be back at Step 1.

Now don't send to all 4,650 at once. They haven't heard from you for years. Begin with the people who bought most recently, and add more over the next few weeks. The first email should say who you are and why they're hearing from you, with an easy way out. Our guide to the [re-engagement email](/blog/re-engagement-email) has a few that you can borrow.

## What to Do With Catch-All Addresses

This is where most people get stuck, because 610 is too many to throw away and the tool won't say yes.

Some companies set up their mail so that anything sent to their domain is accepted. Write to jane@, to jayne@ or to thelampintheoffice@, and the server says "thank you" to all of them. What happens next, nobody outside can see. That's why no honest tool can give you a certain answer.

How risky are they? [Hunter tested it](https://hunter.io/email-verification-guide/accept-all-catch-all/) by sending to a group of them, and 27% bounced, compared with 1% of the addresses it had marked as valid. Those were addresses for cold outreach, so customers who once gave you theirs should do better.

Take the 27% anyway, to be careful:

| If the backup company sends to | Expected bounces | Bounce rate |
|---|---|---|
| All 4,650 valid and all 610 catch-all | 165 | 3.1% |
| All 4,650 valid and 200 catch-all | 54 | 1.1% |

(We've counted only the catch-all bounces. A few valid ones will come back too.)

So add them in groups of 200, one group with each send, and stop if a group goes badly. In three or four emails you'll know about every one of them, and you'll have kept the customers in there.

## What Email Verification Tools Cost

You pay per address, usually by buying credits. These are the prices we found on December 28, 2026, for a list of 10,000. They change often, so click through before you decide.

| Tool | 10,000 checks | Free to try | Good to know |
|---|---|---|---|
| [MillionVerifier](https://www.millionverifier.com/) | $39 | 100 checks | Doesn't charge for catch-all and unknown. Credits don't run out |
| [NeverBounce](https://www.neverbounce.com/pricing) | $80 one time, or $49 on its monthly plan | – | Credits run out after 12 months |
| [Bouncer](https://www.usebouncer.com/pricing/) | $60 | 100 checks | 1,000 checks are $8, so it suits small lists |
| [ZeroBounce](https://www.zerobounce.net/pricing) | About $129 | 100 a month with a business address | You buy at least 2,000, for $39. Doesn't charge for unknown |
| [Hunter](https://hunter.io/pricing) | A monthly plan, from $49 | 100 a month | Made for finding addresses. Handy if you only want to look up a few |

For the backup company's 6,200, the cheapest here is $39. If you have 1,000 addresses, Bouncer and NeverBounce are both $8, and the difference between them is not worth an evening of your life.

We haven't run the same list through all five, so we can't tell you which is most accurate, and we'd be wary of anyone who can. Each of them publishes its own accuracy, and each of them is, by its own account, excellent.

### Can your email tool do it?

Sometimes. Look before you pay somewhere else.

[Claritia](/platform/email) marks addresses as valid, risky or invalid, leaves the invalid ones out when you send, and looks for duplicates every night. An address that's been blocked stays blocked. It isn't a separate cleaning service, though. You can't drop in a file and download a cleaned one to use somewhere else, so if that's what you need, use one of the five above.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to import your list and see which addresses it would leave out. The 14-day trial includes 1,000 emails and doesn't ask for a card.

## How to Keep the List Clean

You don't want to do this every year. Most dead addresses can be stopped at the door.

- **Ask people to type carefully, and check it for them.** Good forms notice gmial.com and ask "did you mean gmail.com?"
- **Block throwaway addresses** on your sign-up form, if your [form builder](/blog/best-form-builder) can do it.
- **Read addresses back** when you take them over the phone. "P as in Paul?"
- **Write regularly.** An address that dies in May bounces in June and it's gone. If you write once every two years, they all bounce on the same day.
- **Let quiet people go.** Somebody who hasn't opened anything for a year costs you more than an empty chair, because their silence teaches Gmail that [your emails belong in spam](/blog/why-are-my-emails-going-to-spam).

## What Verification Can't Tell You

It's worth having these in one place, since the sales pages tend to whisper them.

- **Whether anyone reads it.** A mailbox can exist for years after its owner has left.
- **Whether they want your email.** Only they know.
- **Whether you'll land in the inbox.** That depends on [your domain's records](/blog/what-is-dmarc) and on how people treat your emails.
- **Whether it'll still be true next month.** A valid address [can be closed the day after you check it](https://help.hunter.io/en/articles/6103281-what-are-the-possible-verification-statuses-for-an-email). Check the week you send.

## Conclusion

Verification is a very good answer to one question: does this address exist? For a list that's been asleep, that's the question to ask first, and it isn't expensive to ask.

So open the spreadsheet and look at the last date in it. If it's older than a year, do the free twenty minutes in Step 2 today, and check what's left tomorrow. If you wrote to these people last month, close the file. You're fine.

## FAQ

### How do I verify an email address for free?

For a few addresses, use the free checks at Hunter, MillionVerifier, Bouncer or ZeroBounce. Each gives you around 100. For one address, you could also just write to the person and see.

### How accurate is email verification?

Very good for addresses at Gmail, Outlook and other large providers, and for finding dead domains. It gets weaker with company domains, because many of them accept everything or refuse to answer. Those come back as catch-all or unknown.

### How often should I clean my email list?

If you send every month, your tool does most of it for you. Check by hand before you write to any group that's been quiet for a year, and whenever your bounce rate goes over 2%.

### Is it legal to upload my list to a verification tool?

Generally yes, if you're allowed to have the addresses in the first place. In the EU and the UK you need an agreement with the tool about how it handles personal data. Most have one ready to accept. Upload only the email column.

### Will verifying my list improve my open rate?

Hardly. Most tools work out the open rate from emails that were delivered, so the dead addresses weren't in it. What improves is your bounce rate, and over time that helps more of your email reach the inbox.
