---
title: "BIMI: How to Show Your Logo in the Inbox"
description: BIMI puts your logo next to your emails in Gmail, Yahoo and Apple Mail. See what it costs a year, who should skip it, and the records and files you need.
category: Email
kind: email
date: 2027-09-13
---

Look at the inbox on your phone. The airline has its logo next to its email. So does the bank, and so does the music app you pay for every month.

Your own company's email may only have a gray circle with the letter P in it.

It's natural to want that fixed, and it seems like something you'd find under Settings, next to "upload picture." It isn't there. The logo comes from a standard called BIMI, and depending on where your customers read their email, it costs either nothing or somewhere around $1,000 to $1,800 a year. Every year.

So before the how-to, there's a short section to help you decide whether to bother. If you're a small company, the answer may well be no, or not yet.

:::answer
BIMI is a DNS record that tells mailbox providers where to find your logo, so they can show it next to your emails. You need DMARC set to `quarantine` or `reject`, a square logo in a special SVG format, and, for Gmail and Apple Mail, a certificate that's renewed each year.

- **Yahoo** can show your logo without a certificate.
- **Gmail and Apple Mail** want a certificate, from about $990 to $1,752 a year.
- **Outlook** doesn't show BIMI logos at all.
:::

## What Is BIMI?

BIMI stands for Brand Indicators for Message Identification. People say it "bimmy."

It's one more line of text in your domain's DNS settings, like SPF, DKIM and DMARC. The line contains the web address of your logo. When your email arrives, the mailbox provider checks that it's really from you, looks up the line, fetches the logo and puts it where the gray circle was.

The checking is the important bit. Nobody wants a criminal to send an email with your bank's logo on it. So the logo only appears if you've already told the world to be strict with email that pretends to be from you, and in most places somebody has to confirm that the logo is yours to use.

## Where Does the Logo Show Up?

| Where people read email | Shows BIMI logos? | Needs a certificate? |
|---|---|---|
| [Gmail](https://support.google.com/a/answer/10911320) | Yes | Yes |
| [Apple Mail and iCloud.com](https://support.apple.com/en-us/108340), from iOS 16 and macOS Ventura | Yes, when the mailbox provider supports it | Yes |
| [Yahoo Mail](https://senders.yahooinc.com/bimi/) | Yes, for bulk email from a sender with a good reputation | No |
| [Fastmail, Zoho Mail, La Poste and a few others](https://bimigroup.org/bimi-infographic/) | Yes | It depends on the provider |
| [Outlook and Hotmail](https://learn.microsoft.com/en-us/answers/questions/5569074/) | No | A certificate won't help |

Before you go on, find out where your own readers are. Look at your list and count the addresses that end in gmail.com, yahoo.com, icloud.com and outlook.com. If you write to other companies and most of them use Outlook, you can stop here. You've saved a four-figure sum in about two minutes.

## What Does BIMI Cost?

The record is free. The file is free, or an hour of a designer's time. The money goes to the certificate, and there are two kinds.

**A Verified Mark Certificate (VMC)** is for a logo that's a registered trademark. In Gmail it also gets you [a blue checkmark next to your name](https://support.google.com/a/answer/10911320).

**A Common Mark Certificate (CMC)** is for a logo without a trademark. You have to show that you've used it publicly on your own domain [for at least twelve months](https://www.sectigo.com/faqs/detail/Eligibility-Requirements-for-VMC-and-CMC-Certificates), which is checked in an archive of old web pages. You get the logo in Gmail and no checkmark.

These are the yearly prices we found on December 28, 2026:

| Company | CMC, no trademark | VMC, registered trademark |
|---|---|---|
| [DigiCert](https://www.digicert.com/tls-ssl/verified-mark-certificates) | $1,416 | $1,752 |
| [Sectigo](https://www.sectigo.com/ssl-certificates-tls/verified-mark-certificates) | From $990 | From $1,350 |

Sectigo's "from" prices are for buying several years at once. Each certificate is for one email domain and one logo.

If you don't have a trademark and want the checkmark, there's that to pay as well. In the United States, the [application fee is $350 for each class of goods or services](https://www.uspto.gov/trademarks/trademark-fee-information), before a lawyer. Google says that [registering can take 6 to 12 months](https://support.google.com/a/answer/10911320).

### What that means for one small company

Take a small payroll software company that we've made up. It sends 3,000 emails a month, mostly payday reminders and a newsletter about new features. That's 36,000 a year.

With the $1,416 certificate, the logo adds almost 4 cents to every email. And that's counting all of them. If half its readers use Gmail or Apple Mail, it's nearly 8 cents for each one that can show it.

A larger software company sending 200,000 a month pays the same $1,416 for 2.4 million emails, and that's less than a tenth of a cent each. That's why the logos you see mostly belong to big senders.

## Who Should Skip BIMI?

Skip it, for now, if any of these is you:

- **DMARC isn't strict yet.** You can't have the logo without it, and it's worth more than the logo. Do that first. It's free, and we have a guide to [setting up DMARC](/blog/what-is-dmarc).
- **Your emails land in spam.** A logo doesn't get you out. Start with [why your emails go to spam](/blog/why-are-my-emails-going-to-spam).
- **You send a few thousand emails a month.** The same money buys a lot of better emails, or some of a designer's time.
- **Your readers use Outlook.**
- **You're about to change your logo.** The certificate is for the picture you have now.

And it makes sense to go ahead if you send a lot to private people, if criminals like to pretend to be you, or if your name is hard to recognize in a list. Banks, payment apps, large online stores and software with a lot of private users all fit.

Will it make more people open? Sellers of certificates have numbers that say so. We haven't found a study from anyone who isn't selling something, so we'd treat more opens as a hope and recognition as the reason.

## How to Set Up BIMI in 5 Steps

If you're still here, good. Set aside a few months, because the first step can't be hurried.

### Step 1. Get DMARC to quarantine or reject

BIMI needs a DMARC policy of `quarantine` or `reject` on your main domain, and it has to [apply to all of your email](https://bimigroup.org/faqs-for-senders-esps/). With `p=none` nothing happens. The same goes for a record with `pct=` and a number below 100, or one that sets subdomains to `none`.

A record that works looks like this:

:::copy A DMARC record that BIMI accepts
Type: TXT
Name: _dmarc
Value: v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com
:::

Don't change yours to this today just to get the logo. If one of your own tools fails the check, its emails go to spam from that moment. Going up safely takes a month or more of reading reports.

### Step 2. Get the logo into the right format

It has to be an SVG, which is a drawing made of shapes instead of dots, and a strict kind of it called [SVG Tiny PS](https://bimigroup.org/creating-bimi-svg-logo-files/). A PNG that's been renamed won't do, and neither will the SVG from your website.

If somebody else makes your graphics, send them this:

:::copy What to send your designer
Hi, could you export our logo for BIMI? It has to be:
- SVG Tiny PS (version 1.2, baseProfile "tiny-ps")
- square, with the logo in the middle and a solid background color
- 32 KB or smaller
- no photos inside, no scripts, no animation, no links to outside files
- with our company name in the <title> tag
- without x= or y= in the first <svg> tag
The BIMI Group has free conversion tools: bimigroup.org/svg-conversion-tools-released
:::

When it's right, the file starts like this:

:::copy The first lines of a BIMI logo file
<svg version="1.2" baseProfile="tiny-ps" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
<title>Example Payroll</title>
:::

Look at it very small before you say yes. In an inbox it's about as wide as a fingernail and usually cut into a circle. If your logo is a long word, use the symbol or the first letter, as you would for a profile picture.

### Step 3. Buy the certificate, or don't

For Yahoo alone, skip this step.

For Gmail and Apple Mail, choose a VMC if the logo is trademarked and a CMC if it isn't. The seller will want the SVG file, and it checks that your company exists and that you are who you say. Have your registration papers ready, and expect it to take a while.

At the end you get a file ending in `.pem`. Your logo is inside it.

### Step 4. Put the files online

Upload the SVG to your own website, and the PEM file too if you have one. Both need an address that begins with https and opens without a login. Then open each address in a private browser window. If you can see it there, the mailbox providers can as well.

### Step 5. Add the BIMI record

Go to the place where you manage your domain's DNS and add one TXT record. Use the first version if you have a certificate, and the second if you don't.

:::copy BIMI records
With a certificate
Type: TXT
Name: default._bimi
Value: v=BIMI1; l=https://example.com/bimi/logo.svg; a=https://example.com/bimi/certificate.pem

Without a certificate
Type: TXT
Name: default._bimi
Value: v=BIMI1; l=https://example.com/bimi/logo.svg;
:::

The letter before the first web address is a small L, for location. It's easy to read it as a one or a capital i, and [Google warns about exactly that](https://knowledge.workspace.google.com/admin/security/add-a-bimi-txt-record-to-your-domain-detailed-steps). Copying is safer than typing.

If you follow Google's own page, you'll see that its example leaves the `l=` empty and gives only the certificate. That's fine for Gmail, since the logo is in the certificate. Filling in both, as in [the BIMI Group's guide](https://bimigroup.org/implementation-guide/), covers the providers that look for the SVG.

As with DMARC, type only `default._bimi` as the name. Most companies add your domain to the end.

## How to Check That BIMI Works

First see whether the record is there. Open Terminal on a Mac or Command Prompt on Windows:

:::copy Look up your BIMI record
nslookup -type=txt default._bimi.example.com
:::

Then send one of your normal emails to a Gmail and a Yahoo address, and give it a few days before you worry. If there's still a gray circle, go down this list:

:::checklist When the logo doesn't show
- DMARC passes for this email, and the policy is quarantine or reject
- The SVG and PEM addresses open in a private window
- The SVG is Tiny PS, square, and 32 KB or smaller
- The certificate hasn't run out, and the logo in it is the same as the SVG
- You're looking at a provider that shows logos at all
:::

If all of that is right and it's only Yahoo that won't show it, it may be your sending. [Yahoo wants to see bulk email, a good reputation and people who read it](https://senders.yahooinc.com/bimi/). A quiet domain with 200 emails a month might never qualify.

And put the renewal in your calendar. The certificates [are good for about a year](https://www.sectigo.com/ssl-certificates-tls/verified-mark-certificates), and when yours runs out, the gray circle comes back.

## Is There a Cheaper Way to Get a Logo in the Inbox?

There are two worth trying first.

**Yahoo without a certificate.** If you've got strict DMARC and a designer, the second record above costs you an hour. It's a fair test, and you'll have the file ready if you buy a certificate later.

**Apple Branded Mail.** Apple has its own way to show a logo in its Mail app, separate from BIMI. You sign up with [Apple Business](https://support.apple.com/guide/business/intro-to-branded-mail-abcb761b19d2/web), show that the domain is yours, and Apple checks your company and your logo. Your emails have to be signed with DKIM and meet DMARC. If most of your customers have iPhones, look at this before you spend anything.

With or without a logo, people also look at your name. "Example Payroll" in the "From" line is recognized by everyone, in every inbox, including Outlook. If yours says "info," fix that this afternoon.

## Does Your Email Tool Matter for BIMI?

A little. The record is on your domain, so no email tool can add it for you, and you don't need a special one. What you do need is a tool that sends from your own domain and passes DMARC.

[Claritia](/platform/email) does that on every paid plan, and it shows you whether SPF, DKIM and DMARC pass. It doesn't make the SVG, sell certificates or check your BIMI record.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send from your own domain and get the DMARC part right first. You have 14 days, and we don't ask for a card.

## Conclusion

BIMI is the last thing on the list, and it's nice when you get there. It sits on top of everything that makes email work, and it needs all of it to be in order.

So count your Gmail, Apple and Yahoo addresses today. If they're most of your list and you send a lot, start on DMARC, and the logo will be a pleasant thing to do in the spring. If they aren't, write a better "From" name and keep the $1,416.

## FAQ

### Is BIMI free?

The record is. Yahoo shows logos without a certificate, so there it can cost you nothing. Gmail and Apple Mail need a certificate, and those start at about $990 a year.

### Do I need a trademark for BIMI?

Not anymore. A Common Mark Certificate works for a logo that you've used publicly for at least a year. You need a registered trademark for a Verified Mark Certificate, which is the one that brings the blue checkmark in Gmail.

### Does BIMI work in Outlook?

No. Outlook.com and Hotmail don't show BIMI logos, with a certificate or without.

### Does BIMI help with spam?

The logo itself doesn't. What helps is the strict DMARC policy you need for it, because it keeps other people from sending email in your name.

### How long does it take to set up BIMI?

If DMARC is already strict, allow a few weeks for the logo file and the certificate. If you're starting from `p=none`, add two months or so. If you need a trademark first, it can be a year.
