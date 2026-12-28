---
title: What Is DMARC? How to Set It Up
description: What DMARC is in plain words, the exact record to copy, where to paste it at GoDaddy, Cloudflare and others, and how to make it stricter without losing email.
category: Email
kind: email
date: 2027-08-23
---

You open your newsletter tool to send something quite ordinary, and there's a warning at the top of the page. Your domain has no DMARC record. Below it is a line of text beginning with `v=DMARC1`, and a suggestion that you add it to your DNS.

You didn't know you had a DNS. And somewhere you've read that if you get this wrong, your email stops.

The first record is harmless, and it's one line long. It can't block anything. The risky part comes later, when you make it stricter, and that goes fine too if you do it in the right order. This guide covers both. You'll see what the record says, where to paste it, how to check that it worked, and when it's safe to turn it up.

:::answer
DMARC is a line of text in your domain's settings. It tells Gmail, Outlook and everyone else what to do with an email that claims to come from you but can't prove it. To set it up, get SPF and DKIM working first, then add a TXT record named `_dmarc` with the value `v=DMARC1; p=none; rua=mailto:dmarc@yourdomain.com`.

- `p=none` only watches. It doesn't stop any email.
- Read the reports for at least a month before you change it to `p=quarantine`.
- You may have only one DMARC record per domain. Two count as none.
:::

## What Is DMARC?

Anybody can write anything in the "From" line of an email. It works like the return address on an envelope: the post office doesn't check whether you live there. So somebody in another country can send an invoice from billing@yourdomain.com, and your customer sees your name on it.

Three records were invented to deal with this. All three live at your domain, and each one does a different job.

| Record | What it says |
|---|---|
| **SPF** | "These services are allowed to send email for my domain." |
| **DKIM** | "Real email from me carries this signature. Here's how to check it." |
| **DMARC** | "If an email with my name on it passes neither check, do this with it, and send me a report." |

DMARC stands for Domain-based Message Authentication, Reporting, and Conformance, and you'll never need to say that out loud.

### What does "alignment" mean?

You'll meet this word in every DMARC tool, so let's get it out of the way.

An email can pass SPF or DKIM with somebody else's domain. Your newsletter tool, for example, might sign your emails with its own name. The signature is real, but it's not yours. DMARC only counts a pass when the domain that passed is the same as the domain in your "From" line. That match is called alignment.

A subdomain is close enough. If you write from hello@example.com and the signature belongs to news.example.com, [it normally counts as the same family](https://datatracker.ietf.org/doc/html/rfc9989).

And you only need one of the two. An email passes DMARC when SPF passes and matches, **or** when DKIM passes and matches.

## Do You Need DMARC?

If you send email from your own domain, yes, put the first record in. It's free, and there are two good reasons for it.

The first is that the big mailbox providers ask for it. [Google](https://support.google.com/mail/answer/81126) and [Microsoft](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com) want SPF, DKIM and DMARC from anyone who sends around 5,000 emails a day or more to their personal accounts. [Yahoo](https://senders.yahooinc.com/best-practices/) wants the same from bulk senders and doesn't give a number. All three accept `p=none`.

You may never send 5,000 emails in a day. But the second reason applies to a business of any size: without DMARC, you can't see who's sending email in your name. You find out when a customer calls about an invoice you didn't write.

If you send from a gmail.com or outlook.com address, there's nothing to set up, because it isn't your domain. You'd need [your own domain first](/blog/email-marketing-for-small-business).

## What a DMARC Record Looks Like

Here's the one to start with. Swap example.com for your own domain.

:::copy Your first DMARC record
Type: TXT
Name: _dmarc
Value: v=DMARC1; p=none; rua=mailto:dmarc@example.com
TTL: leave it as it is
:::

It has three parts, with a semicolon after each one:

- **`v=DMARC1`** says what kind of record this is. It has to come first, with those capital letters.
- **`p=none`** is the policy, which means what you'd like to happen to email that fails. There are three to choose from, and they're in the next table.
- **`rua=mailto:dmarc@example.com`** is where the reports go. If you leave it out, you get no reports, and then you're not watching anything.

| Policy | What you're asking for |
|---|---|
| `p=none` | Deliver it as you normally would, and tell me about it |
| `p=quarantine` | Treat it as suspicious, which usually means the spam folder |
| `p=reject` | Turn it away |

You're asking, by the way. The receiving side makes the final decision, and it can be kinder or stricter than your record.

There are more parts you can add. For a small business these three are enough, and every extra one is something to mistype.

## How to Set Up DMARC in 6 Steps

Our example is a mini-golf course. It's made up. It has eighteen holes, one windmill and the domain example.com, and it sends email from more places than its owner thinks.

### Step 1. Check whether you already have one

Somebody may have added it for you. GoDaddy, for instance, [has given newly bought domains a DMARC record since April 2025](https://www.godaddy.com/help/add-a-dmarc-record-to-my-domain-for-microsoft-365-42204).

On a Mac, open Terminal. On Windows, open Command Prompt. Type this with your own domain:

:::copy Look up your DMARC record
nslookup -type=txt _dmarc.example.com
:::

If you see a line with `v=DMARC1` in it, you have a record. Edit that one in the steps below and don't add another. If the answer says it can't find anything, you're starting fresh.

If you'd rather not type commands, Google's free [Admin Toolbox](https://toolbox.googleapps.com/apps/main/) looks up the same thing in a browser.

### Step 2. Write down everything that sends email as you

This is the step people skip, and it's the one that causes the trouble later. Go through a normal month and note each tool that sends something with your domain in the "From" line.

For the mini-golf course, the list turned out like this:

| What gets sent | Which tool sends it |
|---|---|
| Everyday email | Google Workspace |
| The monthly newsletter | A newsletter tool |
| Booking confirmations for birthday parties | The booking system |
| Invoices to schools and companies | The accounting software |

The owner would have said "Gmail and the newsletter." The other two had been sending quietly for years. Think about your website's contact form, your shop, your online calendar and your help desk, too.

### Step 3. Get SPF and DKIM working for each of them

DMARC has nothing to check until these two exist.

**SPF** is one TXT record for the whole domain, with every service in it. If you use only Google Workspace, [Google's version](https://knowledge.workspace.google.com/admin/security/set-up-spf) looks like the first line below. If you use only Microsoft 365, [Microsoft's](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-spf-configure) looks like the second.

:::copy SPF records
Google Workspace only
Type: TXT
Name: @
Value: v=spf1 include:_spf.google.com ~all

Microsoft 365 only
Type: TXT
Name: @
Value: v=spf1 include:spf.protection.outlook.com -all
:::

When another tool gives you an SPF line, don't paste in a second record. A domain can have only one. Put the new `include:` inside the record you already have, before the last word, like this: `v=spf1 include:_spf.google.com include:spf.sometool.com ~all`. And don't collect too many, because SPF stops working [after ten lookups](https://knowledge.workspace.google.com/admin/security/troubleshoot-spf-issues), including the ones hidden inside other people's records.

**DKIM** is different for every tool. Look in each one's settings for "domain," "sending domain" or "authentication." It'll show you one or more records to copy to your DNS, and a button to check them. In Google Workspace [it's in the Admin console](https://knowledge.workspace.google.com/admin/security/set-up-dkim), and you have to press the button that starts it after you've added the record.

If a tool offers only one of the two, take DKIM. It survives when somebody forwards your email, and SPF often doesn't.

Then wait. Google asks you to have both running [for at least 48 hours](https://support.google.com/a/answer/2466580) before you add DMARC.

### Step 4. Make a mailbox for the reports

Create an address such as dmarc@example.com, or a group. Don't use your own inbox. The reports are files full of code, and they come from everybody who receives your email, usually once a day each.

Keep the address on your own domain. If you want reports sent to a different one, [that domain has to publish a small record saying it agrees](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure). Companies that read reports for you take care of that part on their side.

### Step 5. Add the record

DNS is the list of settings that tells the internet where your website and your email live. You change it wherever your domain is managed. That's usually the company you bought it from, unless somebody pointed the domain to another service such as Cloudflare.

Log in there, add a new record, choose **TXT**, and fill in the name and value from the box above. Here's where to click:

| Where your domain is | Where to add it |
|---|---|
| [GoDaddy](https://www.godaddy.com/help/add-a-txt-record-19232) | Domain Portfolio, pick the domain, DNS, Add New Record |
| [Namecheap](https://www.namecheap.com/support/knowledgebase/article.aspx/317/2237/how-do-i-add-txtspfdkimdmarc-records-for-my-domain/) | Domain List, Manage, Advanced DNS, Add New Record |
| [Cloudflare](https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/) | Pick the domain, DNS, Records, Add record |
| [Squarespace](https://support.squarespace.com/hc/en-us/articles/31120985010957-Add-DNS-records-for-email) | Domains, pick the domain, DNS, DNS Settings, Custom Records |
| [Wix](https://support.wix.com/en/article/adding-or-updating-txt-records-in-your-wix-account) | Domains, Domain Actions, Manage DNS Records, Add Record under TXT |
| [Shopify](https://help.shopify.com/en/manual/intro-to-shopify/initial-setup/setup-your-email) | Settings, Domains, DNS settings, Manage |

Three things to watch:

- **Type only `_dmarc` as the name.** Most of these companies add your domain to the end by themselves. If you type the whole thing, you can end up with `_dmarc.example.com.example.com`, which nobody will ever look at.
- **On Squarespace, look for the Email Security preset first.** It contains a DMARC record of its own. Delete the preset before you add yours, or you'll have two.
- **Leave every other record alone.** The ones marked MX are how email reaches you. Nothing in this guide touches them.

### Step 6. Check that it works

It may take a few minutes, and at some companies up to 48 hours. Run the lookup from Step 1 again. You want to see your line exactly once.

Then send an email from each tool on your list to a Gmail address. Open it on a computer, click the three dots next to Reply, and choose [**Show original**](https://support.google.com/mail/answer/29436). Near the top there are three lines:

:::checklist What you want to see in Gmail
- SPF: PASS
- DKIM: PASS, with your own domain next to it
- DMARC: PASS
:::

If DMARC says FAIL for one of your tools, you've just found something out for free. With `p=none`, that email still arrived. Go back to that tool's settings and set up DKIM for your domain.

## How to Read DMARC Reports

After a day or two, the first files arrive. They're compressed, and inside is XML, which looks like a web page turned inside out. You can open one, and most people do that once.

It's easier to let a tool turn them into a table. Two are free at the time of writing: [Postmark sends a weekly summary by email](https://dmarc.postmarkapp.com/), and [Valimail Monitor](https://www.valimail.com/products/monitor/) shows the senders on a page. Each gives you an address to put after `rua=mailto:` in your record. If you want to keep your own mailbox as well, put a comma between them:

`rua=mailto:dmarc@example.com,mailto:address-they-give-you@example.net`

After a week, the mini-golf course might be looking at this:

| Who sent it | Emails | DMARC | What to do |
|---|---|---|---|
| Google Workspace | 412 | Pass | Nothing |
| The newsletter tool | 1,840 | Pass | Nothing |
| The booking system | 148 | Pass | Nothing |
| The accounting software | 96 | Fail | It's theirs. Set up DKIM there |
| A server nobody recognizes | 37 | Fail | Not theirs. This is what DMARC is for |

That's 2,533 emails, and 133 of them failed. So the only question worth asking about a failure is *do I know this sender?* If yes, fix it. If not, leave it, and it'll be dealt with when you turn the policy up.

Look again after invoice day, and after anything else that happens once a month. A tool that sends on the 30th won't be in a report from the 12th.

## How to Move to Quarantine and Reject Safely

`p=none` lets you see the strangers. It doesn't stop them. For that you need one of the other two, and now the order matters, because if you turn it up while the accounting software still fails, your own invoices go to spam.

The current standard says how long to wait. Before you ask for `reject`, [stay on `none` for at least a month, then on `quarantine` for at least as long](https://datatracker.ietf.org/doc/html/rfc9989). Google's guide [starts with a week of watching](https://support.google.com/a/answer/10032473), which is enough to see most senders. We'd take the month. It includes an invoice day.

| When | Your record | Move on when |
|---|---|---|
| Month 1, or longer | `v=DMARC1; p=none; rua=mailto:dmarc@example.com` | Every sender you know passes |
| Month 2, or longer | `v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com` | A full month without one of yours failing |
| Month 3, if you want it | `v=DMARC1; p=reject; rua=mailto:dmarc@example.com` | Keep reading the reports |

Each move is one word in the same record. Edit it, save it, check it again.

If something of yours goes missing after a change, set the word back to `none`. The record takes effect again as soon as the old copy runs out, which depends on the TTL next to it. An hour is common. If you can, lower the TTL a day before you change the policy.

### Do you have to go all the way to reject?

No. Plenty of small businesses are well looked after with `quarantine`. A fake invoice in a spam folder does much less harm than one in an inbox.

And there's a group that should stay away from `reject`: if people at your company write to mailing lists or discussion groups from this domain, those lists often change the message on its way through, and then it fails. [The standard itself says such domains shouldn't use `reject`](https://datatracker.ietf.org/doc/html/rfc9989).

If you do go there, make sure your senders pass with DKIM and not only with SPF. A forwarded email usually loses the SPF pass, and you don't want an invoice turned away because your customer's office forwards its mail.

### What about pct?

Older guides tell you to add `pct=10`, so that only a tenth of the failing email is treated strictly. You'll still find it in help pages from Google and Microsoft.

The new standard has dropped it, because [mailbox providers didn't apply it evenly](https://dmarc.org/2025/12/summary-of-changes-in-dmarcbis/). A provider that follows the new version ignores the word, and then `p=quarantine; pct=10` means quarantine for everything. So don't count on it as a brake.

Its replacement is `t=y`, for testing. It asks for the policy one step below the one you wrote, so `p=quarantine; t=y` is treated like `none`. It's new, and a provider that hasn't learned it yet will skip it and apply the full policy. Use it only when you'd be fine without it.

## DMARC Mistakes That Lose Email

- **Starting with `p=reject`** because a checker gave you a red mark for `none`. The checker doesn't know about your accounting software.
- **Two DMARC records.** Then receivers ignore both. The same goes for SPF, where two records mean an error.
- **No `rua`.** You'll be on `p=none` for years, watching nothing.
- **A new tool added later.** In six months somebody signs up for a survey tool and sends from your domain. Put "set up DKIM" on the list of things to do whenever you add a tool.
- **Forgetting the spare domains.** If you own a domain that never sends email, you can go strict on day one. Microsoft suggests [`v=DMARC1; p=reject;`](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure) as its DMARC record and [`v=spf1 -all`](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-spf-configure) as its SPF record. That says nobody ever sends from here.

## Did the DMARC Rules Change?

Yes, in May 2026. The rules were rewritten and put on the internet's official standards track as [RFC 9989, with two more documents for the reports](https://dmarc.org/2026/05/ietf-publishes-updated-dmarc-specification/). They replace RFC 7489, the one from 2015 that most articles still mention.

For you, little changes. Records written the old way still work, and `v=DMARC1` stays. The `pct` part is gone, `t` is new, and so is `np`, which sets a policy for subdomains that don't exist. You can live a full life without `np`.

## Sending From Your Own Domain in Claritia

Claritia is our product. It writes and sends marketing email, and every plan sends your campaigns from your own domain. When you add the domain, [Claritia](/platform/email) gives you the records to copy into your settings and shows whether SPF, DKIM and DMARC pass, so the newsletter line in your table is taken care of.

It only sees the email it sends itself. It doesn't read your DMARC reports, and it can't tell you about the accounting software. For that, use one of the free report readers above.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to write your next newsletter and send it from your own domain. It's a 14-day trial with 1,000 emails, and you don't need a card.

## Conclusion

DMARC has a frightening name for something that's mostly a list. The record takes five minutes. The useful part is finding out who sends email as you, and most businesses have one they'd forgotten.

So do Step 2 today, on paper, before you log in anywhere. Then add the `p=none` record and put a note in your calendar for a month from now.

## FAQ

### Can a DMARC record stop my email from being delivered?

`p=none` can't. `p=quarantine` and `p=reject` can, if one of your own tools fails the check. That's why you read the reports before you change the policy.

### Is DMARC free?

Yes. It's a line of text at the company that manages your domain, and adding it costs nothing. You only pay if you choose a paid service to read the reports for you.

### Does DMARC keep my emails out of spam?

By itself, no. It proves who you are, and the large providers want to see that. Whether people want your emails is judged separately, by how many of them open, ignore or report what you send.

### Do I need DMARC for a subdomain?

Not usually. The record on example.com also covers news.example.com, unless you give the subdomain its own.

### How long does DMARC take to work?

The record is normally visible within an hour, and it can take up to 48. The first reports come a day or two later. Moving safely from `none` to `reject` takes two months or more.
