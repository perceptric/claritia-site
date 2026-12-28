---
title: Why Are My Emails Going to Spam?
description: Find out why your emails go to spam in about ten minutes, with the nine usual reasons in order, how to check each one, and what to do about it this week.
category: Email
kind: email
date: 2027-08-24
---

You sent yourself a test first, like a sensible person. It didn't arrive. You waited, you refreshed, you checked that you'd typed your own address correctly. Then you looked in the spam folder and there it was, between a lottery win and somebody selling roof tiles.

Your own email. In your own spam folder. And you've just sent it to 1,900 people.

It's a horrible feeling, and the first thing most people do is go back and take out the word "free." That's hardly ever the reason. Spam filters stopped being that simple a long time ago. They care much more about who's sending, whether that can be proved, and what people did with your last few emails.

So we'll go through this the way you'd look for a leak, starting where the water usually comes from.

:::answer
Emails usually go to spam for one of three reasons: your domain isn't set up to prove the email is yours, you're sending to people who don't open or didn't ask, or you suddenly sent far more than usual. Check them in that order.

- Open the email in Gmail, choose **Show original** and look for three times PASS. That takes a minute.
- If all three pass, the problem is the list or the amount, and the wording comes much later.
- A technical fix can work within days. A bad reputation takes weeks of sending less, to people who open.
:::

## First, Find Out How Big the Problem Is

One person telling you "it was in my spam" and half your list getting nothing are two different problems. Before you change anything, spend ten minutes on these.

### Send it to three places

Send the same email, from the same tool, to a Gmail address, an Outlook.com or Hotmail address, and a Yahoo address. If you don't have all three, you have friends.

Write down where it lands. If it's only one of the three, you're looking for something that provider dislikes. If it's all three, start with reason 1.

Remember that it's a small test. Your own inbox knows you, and it treats your email differently from a stranger's.

### Read what Gmail tells you

Open the email inside the spam folder. Gmail often puts a line at the top about why it's there: it's similar to messages that were caught by its filters, or it couldn't verify the sender, or you've marked this sender as spam before. That line has solved many a mystery.

### Look at your last report, one provider at a time

If your email tool can show opens by provider, or lets you filter by addresses that end in gmail.com, compare them.

Say a kite shop we've made up sent its spring email to 1,900 people:

| Where they read email | Got the email | Opened | Open rate |
|---|---|---|---|
| Gmail | 1,060 | 74 | 7% |
| Outlook and Hotmail | 420 | 151 | 36% |
| Yahoo | 210 | 71 | 34% |
| Everyone else | 210 | 72 | 34% |

In the total, that's 368 opens out of 1,900, or 19%, and it looks like a slow week. Split up, it's plain that Gmail has put them in spam and nobody else has. (Opens are never exact, because some mail apps open emails on their own. But a gap that size isn't a counting error.)

## The Nine Usual Reasons, Most Likely First

Nobody publishes a ranking of these. Google and the others say what they look at, and don't say what weighs most. This is the order we'd check them in, because it goes from common and quick to rare and slow.

| What you see | Start with |
|---|---|
| It lands in spam everywhere, even in your test | Reason 1 |
| You recently changed tools or bought a new domain | Reasons 1 and 4 |
| It used to be fine, and got worse over months | Reasons 2 and 3 |
| It went wrong right after one big send | Reasons 3 and 4 |
| Only this one email has the problem | Reasons 6 and 7 |
| Only one company never gets your email | Reason 9 |

### 1. Your domain doesn't prove the email is yours

There are three records in your domain's settings, called SPF, DKIM and DMARC. Together they show that an email with your name on it really came from you. When they're missing or broken, [Gmail may send your message to spam or refuse it](https://support.google.com/mail/answer/81126).

**How to check:** open your test email in Gmail on a computer, click the three dots next to Reply, then [Show original](https://support.google.com/mail/answer/29436). You want PASS next to SPF, DKIM and DMARC.

**How to fix it:** go to your email tool's settings, look for "domain" or "authentication," and copy the records it shows you to the company where you manage your domain. DMARC is one more line that you add yourself. We explain it step by step in [what is DMARC](/blog/what-is-dmarc).

There's a common version of this that's easy to miss. If your "From" address ends in gmail.com or yahoo.com and you send through a newsletter tool, you can't pass, because you don't own gmail.com. Get your own domain and send from that. [Mailchimp says so too](https://mailchimp.com/help/about-spam-filters/): free addresses are often filtered harder.

### 2. You're sending to people who stopped reading

This is the one nobody likes to hear.

Mailbox providers watch what people do with your emails. When a few hundred of them leave you unopened for a year, that looks like email nobody wants, and the provider starts helping them by putting it out of sight. Then your good readers get it in spam as well.

**How to check:** count how many people on your list haven't opened or clicked anything in six months. If it's more than half, you've probably found it.

**How to fix it:** stop sending to them for now. Send your next few emails only to people who opened something in the last 30 to 60 days. Then write once to the quiet ones and ask if they'd like to stay, and take out whoever doesn't answer. There are examples in our guide to the [re-engagement email](/blog/re-engagement-email).

Your list will be smaller. For the kite shop, that's 800 people who read instead of 1,900 who mostly don't, and the 800 were the ones buying kites.

### 3. People are pressing "Report spam"

It takes fewer than you'd think. Google asks senders to stay [below 0.1% and never to reach 0.3%](https://support.google.com/mail/answer/14229414). If 1,000 of your emails reach Gmail inboxes, that's one complaint, or three. [Yahoo's limit is 0.3%](https://senders.yahooinc.com/best-practices/) as well.

People press that button for ordinary reasons. They don't remember signing up. They can't find the unsubscribe link. You've written four times this week.

**How to check:** set up [Google Postmaster Tools](https://support.google.com/mail/answer/9981691). It's free, you prove that you own the domain with one more DNS record, and it shows the share of people at Gmail who reported you. If you send very little, [some days will be empty](https://support.google.com/mail/answer/14668346).

Be careful with a number that looks too good. When most of your email is already in spam, few people see it, so few people report it.

**How to fix it:**

- Put the unsubscribe link where people can find it, and make it one click. If you send around 5,000 a day or more to Gmail, [that's a rule, and so is stopping within 48 hours](https://support.google.com/mail/answer/81126).
- Say in the first line why they're getting this. "You're on our list because you bought a kite from us last summer."
- Keep your name the same every time. If they signed up with Tailwind Kites, don't write to them as "Jess."

### 4. You sent much more than usual

A domain that has sent 200 emails a month and suddenly sends 20,000 looks exactly like a domain that's been stolen. So does a brand-new domain that sends anything at all.

[Google's advice](https://support.google.com/mail/answer/81126) is to begin with a small amount to people who read your emails, and increase it slowly. It warns against doubling your volume from one day to the next.

**How to check:** compare your last send with the ones before. Did you import an old list? Change tools? Write to everyone for the first time since Christmas?

**How to fix it:** go back to the amount that worked, send to your most active readers, and add more people every few days.

### 5. The list has addresses that shouldn't be there

If you bought the list, borrowed it, or collected it from websites, this is your reason and you can skip the others. The people on it never asked. Some of the addresses don't exist anymore, and a few may exist only to catch people who buy lists.

Honest lists have a gentler version of the problem. An address dies when somebody changes jobs. Somebody types gmial.com into your form. When you send to many addresses that don't work, you look like someone who doesn't know the people they're writing to.

**How to check:** look at the bounces in your last report. Under 1% is normal. Over 2%, do something.

**How to fix it:** remove the ones that bounced for good. Most tools do this by themselves. Don't put them back in when you change tools, which is how a lot of dead addresses come back to life. If the list is bought, don't clean it. Delete it and [build one of your own](/blog/how-to-build-an-email-list).

### 6. A link in the email has a bad name

Filters follow the links. If one of them goes to a site that spammers like, you're judged by it.

Short links are the usual culprit. You share the address with everybody who's ever used that service, and some of them weren't sending kites. [Postmark once watched its Gmail delivery drop](https://postmarkapp.com/blog/url-shorteners-hurt-gmail-deliverability-quite-a-bit) and come back to normal after it replaced short links with the real ones.

**How to check:** send the email to yourself without any links. If that version arrives, put them back one at a time.

**How to fix it:** link to your own website with its full address.

### 7. The email looks like something it isn't

Now we get to the words, and it's the overall impression that matters.

- **Fake replies.** "Re: your order" when there was no order. It's also [against the law in the United States](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) to use a misleading subject line.
- **One big picture and no text.** People who don't load pictures see an empty email.
- **Hidden text**, such as white words on a white background. [Google names it](https://support.google.com/mail/answer/81126) as something that can get you marked as spam.
- **A display name that isn't your name.** "Urgent notice" isn't who you are.

Here's the kite shop's spring email before and after:

| | Before | After |
|---|---|---|
| From | Info | Tailwind Kites |
| Subject | RE: DON'T MISS OUT!!! | The spring kites are in, and one is a pelican |
| First line | Click the image below | It's 6 feet wide and it flies better than it looks |
| Link | A short link | The product page on their own website |

You may have seen lists of 400 forbidden words. You can say "free" if something is free. A shop with good readers and a proper domain can say it in the subject line and arrive.

### 8. You're sharing a sending address with bad company

Email tools send from numbered addresses, called IP addresses, and on most plans you share one with other customers. If somebody else on it sends junk, it can rub off on you. Good tools throw those people out quickly.

**How to check:** ask your tool's support whether there's a problem with the shared address you're on. If you send from your own web server or through your website's hosting, that's a likelier suspect, because hosting companies aren't built for this.

**How to fix it:** support can move you. If you're sending a newsletter from your web host, move to a proper email tool.

### 9. It's their settings

If only one company never gets your email, its IT department may have strict rules, and nothing you do to your domain will change them. Ask your contact to look in quarantine and to have your address allowed. If it's one person, ask them to click **Not spam** and add you to their contacts. That helps you with that person, and a little with everybody else.

## If Your Emails Come Back Instead

Sometimes the email doesn't go to spam. It's refused, and you get a message with a code. That's better news, because the code tells you what's wrong.

| Code | Who sends it | What it means |
|---|---|---|
| [550 5.7.26](https://support.google.com/mail/answer/3726730) | Gmail | SPF, DKIM or DMARC isn't passing. Reason 1 |
| [421 4.7.28](https://support.google.com/mail/answer/3726730) | Gmail | An unusual amount of email from you. Reason 4 |
| [550 5.7.515](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com) | Outlook.com and Hotmail | You send 5,000 or more a day and don't meet its rules. Reason 1 |

Google has been [turning away more of the email that doesn't follow its rules since November 2025](https://support.google.com/mail/answer/14229414), so you may see these more often than you used to.

## What to Do This Week

If you're not sure which of the nine it is, and often it's two, this order does no harm:

:::copy A week to get out of the spam folder
Monday: Send a test to Gmail, Outlook and Yahoo. Check Show original for three times PASS.
Tuesday: Fix whatever didn't pass. Set up Google Postmaster Tools.
Wednesday: Make a group of people who opened or clicked in the last 30 days.
Thursday: Write a plain, useful email for that group. Full links, clear name, easy unsubscribe.
Friday: Send it to them only. Don't send to anyone else this week.
Next week: Check opens by provider. If they're up, widen the group to 60 days.
:::

Then keep going like that. If your setup was broken, you may see a difference with the next email. If your reputation was damaged, give it several weeks. There's no form you can fill in to skip the wait. [Google won't step in](https://support.google.com/mail/answer/14229414) for large senders who don't meet its rules, and for small ones the cure is the same: people opening your emails.

What you shouldn't do is buy a second domain and start again from there. It arrives with no reputation at all, and you'd bring the same list with you.

### Can a tool tell you what's wrong?

Partly. [Mail-tester](https://mail-tester.com/) gives you an address to send your email to and then a score out of ten, three times a day for free. It's good at finding a missing record or a broken link.

It can't see your readers, though. You can score ten out of ten and land in spam, because the site has no idea that half your list stopped opening in March. [It says itself](https://mail-tester.com/faq) that a pass there doesn't promise one in a real inbox.

## How Claritia Helps With This

[Claritia](/platform/email) is ours, so weigh this accordingly. It sends your campaigns from your own domain and shows whether SPF, DKIM and DMARC pass, which is reason 1. It has ready-made groups for people who opened in the last 30 days and people who've gone quiet, which is reason 2. And a new domain starts at 500 emails a day, with the limit doubling each week, so reason 4 is harder to do by accident.

It doesn't have a button that gets you out of spam, and neither does anybody else. It won't tell you which folder an email landed in, either. For that, you still need three addresses and a friend with Hotmail.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send your next email from your own domain to the people who still open. The trial is 30 days, without a card.

## Conclusion

Most emails in spam folders were put there because of the sender, and a different subject line wouldn't have saved them. So look at your domain first, your list second and your words last.

If you only do one thing now, open that test email and click Show original. One minute, three words. Either you'll know what to fix by lunch, or you can stop worrying about the technical part for good.

## FAQ

### Why are my emails suddenly going to spam?

Something usually changed: a new tool, a new domain, an imported list, a much bigger send, or a DNS record that somebody deleted while moving the website. Check Show original in Gmail first, because a broken record is the quickest to find and to fix.

### Why do my emails go to spam in Gmail but not in Outlook?

Each provider keeps its own opinion of you. If your Gmail readers rarely open or have reported you, only Gmail will move you to spam. Send to active Gmail readers only for a few weeks.

### Do words like "free" send my email to spam?

Not by themselves. Filters look at the sender, the reputation, the links and the whole message. Write what's true, and leave out the capital letters and the three exclamation marks.

### How long does it take to get out of spam?

If it's a missing record, often a few days. If it's your reputation, expect several weeks of regular, smaller sends to people who open.

### Should I ask people to check their spam folder?

Yes, right after they sign up. Put it on the thank-you page: "Your first email is on its way. If it isn't there in five minutes, look in spam and click Not spam." It's the moment they're most willing to go looking.
