---
title: UTM Parameters: How to Tag Every Email and Post
description: What UTM parameters are, how to build a tagged link piece by piece, a naming system with tables to copy, and where to find the results in Google Analytics.
category: Campaigns
kind: campaign
date: 2027-09-11
---

Next time you click a link in a newsletter, have a look at the address bar. After the normal address there's often a question mark, and then a long tail of words, equals signs and underscores. It looks like something broke.

It's actually a note, written by whoever sent you the newsletter to their own website. It says: *this person came from the September email, and they clicked the button at the top.*

Those notes are UTM parameters. You can write them yourself, they cost nothing, and they answer a question that's otherwise surprisingly hard: which of the things we did last week brought anybody here?

This guide builds one link from the first letter to the last. Then it gives you a set of names to use, so that your reports still make sense in a year, and shows you where everything turns up in Google Analytics.

:::answer
UTM parameters are small labels you add to the end of a link, so that a tool like Google Analytics can tell where a visitor came from. Three matter most: `utm_source` (which site or list), `utm_medium` (what kind of channel, such as email or social) and `utm_campaign` (what you were promoting). Write them in lowercase and use the same names every time.
:::

## What Are UTM Parameters?

A parameter is a piece of information in a web address, written as `name=value`. UTM parameters are five of them that Google Analytics knows how to read. The letters are left over from Urchin, the company whose software [Google bought in 2005](https://www.google.com/press/pressrel/urchin.html) and turned into Analytics. You'll never need to know that again.

They don't change the page. Someone who clicks on a link with tags sees exactly the same thing as someone who clicks on one without.

### Why you need them

Without tags, Google Analytics has to guess where people came from. It's good at some of it. When somebody clicks on a Google result, it knows.

Email is harder. If a person opens your newsletter in an app on their phone and taps a link, there's often nothing to say where the tap came from. The visit is then filed under **Direct**, along with the people who typed in your address. Google lists [missing tags](https://support.google.com/analytics/answer/15258820) as one of the reasons for it. So you send an email, 300 people click, and your report shows a mysterious good day for Direct.

## The 5 UTM Parameters

| Parameter | The question it answers | Example |
|---|---|---|
| `utm_source` | Where was the link? | `newsletter`, `instagram`, `linkedin` |
| `utm_medium` | What kind of channel is that? | `email`, `social`, `qr` |
| `utm_campaign` | What was it for? | `offline-maps-2027-10` |
| `utm_content` | Which link was it, if there were several? | `top-button`, `photo` |
| `utm_term` | Which keyword was it? (For search ads) | `offline-map-api` |

Google says to [always use the first three](https://support.google.com/analytics/answer/10917952). The fourth is optional and quite handy. The fifth you can forget about, unless you're tagging search ads by hand.

The two that people mix up are source and medium. The source is the particular place, and the medium is the type of place. Instagram is a source, and social is its medium. Your newsletter is a source, and email is its medium.

## Build a Link, Piece by Piece

Northline Maps is a company we've invented for this. It sells an API that puts maps in other people's apps, and in October it opens the beta of a new feature, offline maps. The company will tell people about it in the newsletter, on Instagram, Facebook and LinkedIn, in the Slack group of a mobile developer community, and on a poster at a conference.

We'll make the link for the button at the top of the newsletter.

**1. Start with the page.** Copy the address of the page where people should arrive:

`https://www.northlinemaps.example/offline`

**2. Add a question mark and the source.** The question mark tells the browser that the address is finished and the notes begin:

`https://www.northlinemaps.example/offline?utm_source=newsletter`

**3. Add the medium.** From now on, each new piece starts with an `&`:

`https://www.northlinemaps.example/offline?utm_source=newsletter&utm_medium=email`

**4. Add the campaign.** It's the thing you're promoting, and when:

`https://www.northlinemaps.example/offline?utm_source=newsletter&utm_medium=email&utm_campaign=offline-maps-2027-10`

**5. Add which link it is.** There are three links to the page in this email, so it's worth telling them apart:

`https://www.northlinemaps.example/offline?utm_source=newsletter&utm_medium=email&utm_campaign=offline-maps-2027-10&utm_content=top-button`

That's a finished link. Paste it behind the button in your email. Nobody has to see it.

There are two small traps. If your address already has a question mark in it, such as `/pricing?plan=yearly`, don't add another. Start with `&` instead. And if it ends in something like `#prices`, the tags go **before** the `#`.

If you'd rather not type any of this, Google has a free [Campaign URL Builder](https://ga-dev-tools.google/campaign-url-builder/). You fill in the boxes, and it puts the link together with the right punctuation.

## A Naming System You Can Copy

Building links is easy. The trouble starts in the third month, when your report has `Newsletter`, `newsletter`, `email-newsletter` and `Sept news` in it, and they're all the same thing.

Google Analytics takes your names literally. [`SpringSale` and `Spring_Sale`](https://support.google.com/analytics/answer/10917952) are two different campaigns to it, and capital letters count too. So decide on the names once, write them down, and don't be creative.

### Five rules

1. **Everything in lowercase.** Always. This one rule prevents about half of the mess.
2. **Hyphens between words.** No spaces, no underscores in the values.
3. **Source is the place. Medium is the kind.** Pick both from the tables below, and don't make up new ones on the day.
4. **Campaign is what, then when:** `offline-maps-2027-10`. With the year first and the month after it, this year's launch and last year's don't get mixed up.
5. **Nothing private.** Never put a name or an email address in a link. Google [doesn't allow personal information](https://support.google.com/analytics/answer/6366371) in Analytics, and people forward links.

### Medium: only these

Google sorts visits into channels, such as Email and Organic Social, and it uses your medium to do it. [Its own list of rules](https://support.google.com/analytics/answer/9756891) decides which words count. `email` works. `newsletter` as a medium doesn't, and those visits may end up under Unassigned, which is Google's word for the drawer where everything else goes.

| Use this medium | For | Shows up in Google Analytics as |
|---|---|---|
| `email` | Every email you send | Email |
| `social` | Every normal post | Organic Social |
| `paid-social` | Ads on Facebook, Instagram, LinkedIn or X | Paid Social |
| `qr` | Posters, conference stands, packaging | Unassigned, but you can still find it by name |
| `partner` | Links other people share for you | Unassigned, same again |

### Source and content: pick from the list

| Where the link goes | utm_source | utm_medium | utm_content |
|---|---|---|---|
| Newsletter | `newsletter` | `email` | `top-button`, `photo`, `bottom-button` |
| Automatic welcome email | `welcome` | `email` | `email-1`, `email-2` |
| Your email signature | `signature` | `email` | a team name, such as `support` |
| Instagram bio | `instagram` | `social` | `bio` |
| Instagram story | `instagram` | `social` | `story` |
| Facebook post | `facebook` | `social` | `post` |
| LinkedIn post | `linkedin` | `social` | `post` or `first-comment` |
| X post | `x` | `social` | `post` |
| Facebook or Instagram ad | `facebook` or `instagram` | `paid-social` | the name of the ad |
| Poster or flyer | `poster` | `qr` | the place: `conference`, `office` |
| A community that shares your link | the community's name | `partner` | `group`, `newsletter` |

Change it to suit you, and then leave it alone. A dull list that everybody uses is worth much more than a clever one that only you understand.

### A sheet that builds the links for you

Make a spreadsheet with these columns: **Page**, **Source**, **Medium**, **Campaign**, **Content**, **Link**. Put this in the Link column of row 2, and pull it down:

:::copy Formula for Google Sheets or Excel
=A2&"?utm_source="&B2&"&utm_medium="&C2&"&utm_campaign="&D2&IF(E2="","","&utm_content="&E2)
:::

Then you only ever type the short words, and the sheet does the punctuation. It also remembers every link you've made, which is a relief when somebody asks in spring what you did last October.

Here's Northline Maps' sheet for the offline maps beta. The page and the campaign are the same in every row:

| Where | Source | Medium | Content |
|---|---|---|---|
| Newsletter, button at the top | `newsletter` | `email` | `top-button` |
| Newsletter, the photo | `newsletter` | `email` | `photo` |
| Newsletter, button at the end | `newsletter` | `email` | `bottom-button` |
| Instagram bio | `instagram` | `social` | `bio` |
| Facebook page | `facebook` | `social` | `post` |
| LinkedIn, for engineering leads | `linkedin` | `social` | `post` |
| Mobile developer community's Slack group | `mobile-devs` | `partner` | `group` |
| Poster at the conference | `poster` | `qr` | `conference` |

That's eight links, and it takes about ten minutes.

## Check That It Works

Before you send anything, test one link:

1. Paste it into your browser and press Enter.
2. Make sure the right page opens, and that the tags are **still in the address bar** when it has loaded. If they've disappeared, something on your website is redirecting people and dropping them.
3. In Google Analytics, open **Reports** and look for the [Realtime Traffic Acquisition](https://support.google.com/analytics/answer/19051076) report, next to Realtime overview. It shows where the people on your site right now have come from, and one of them should be you.

If you're not there, the usual reason is an ad blocker or the cookie banner. Accept the cookies and try again, or use your phone.

Don't worry about the normal reports being empty. Google says they can take [24 to 48 hours](https://support.google.com/analytics/answer/11198161) to fill up.

## Where to See UTM Results in Google Analytics

After a couple of days, go and look:

1. Open Google Analytics and click **Reports** on the left.
2. Open **Acquisition**, then [Traffic acquisition](https://support.google.com/analytics/answer/12923437).
3. The table starts with channels: Direct, Organic Search, Email and so on. Click the drop-down at the top of the first column and choose **Session campaign**. There's your `offline-maps-2027-10`.
4. To split it up, click the **plus** next to that drop-down and choose **Session source / medium**. Now each row is a campaign with the place it came from.

To see `utm_content`, there's a [separate report](https://support.google.com/analytics/answer/14264492). Go to **Acquisition**, then **Overview**, find the card called "Sessions by Session manual source" and click **View Manual campaigns** at the bottom. "Manual" is what Google calls tags you've added yourself, and your content labels are under **Session manual ad content**.

If you can't find a report in your menu, someone may have taken it out. Anyone with editing rights on the account can put it back.

### See who did something, as well as who came

Visits are only half of the story. You'd like to know who signed up. In Google Analytics, an action that matters to you is called a **key event**. You choose it under **Admin**, then **Data display**, then **Events**, by [clicking the star](https://support.google.com/analytics/answer/13128484) next to it. After that, the traffic reports have a column for it.

Here's what Northline Maps sees when October is over. These numbers are invented:

| Source / medium | Visits | Beta sign-ups | Share |
|---|---|---|---|
| newsletter / email | 310 | 41 | 13.2% |
| instagram / social | 190 | 9 | 4.7% |
| mobile-devs / partner | 120 | 22 | 18.3% |
| linkedin / social | 40 | 2 | 5% |
| poster / qr | 25 | 1 | 4% |
| **Total** | **685** | **75** | **10.9%** |

(The Facebook page isn't in there, because somebody pasted the plain link into that post, without the tags.)

The newsletter did well, and they expected it to. The surprise is the developer community. One post in a group they don't even run brought in 22 sign-ups, and they'd nearly not asked. So for the next launch, they'll write to two more developer communities as well.

In the other report they can see that, of the newsletter's 41 sign-ups, 26 came from the top button, 4 from the photo and 11 from the bottom button, so the bottom one is worth keeping.

## Do You Need to Tag Every Link?

Nearly every link that points **to** your website from somewhere else, if it's yours to edit: emails, posts, bios, ads, QR codes, your signature.

There are some you should leave alone:

- **Links inside your own website.** If you put tags on a button that leads from your homepage to your pricing page, you're telling Analytics that the visitor came from the button. You'd lose where they really came from.
- **Google Ads,** if auto-tagging is on, which it normally is. Google adds its own tag.
- **Links to other people's websites.** The tags would land in their reports.
- **Links your email tool already tags.** Many can do it for you. In Mailchimp, for example, it's [a setting called Google Analytics link tracking](https://mailchimp.com/help/integrate-google-analytics-with-mailchimp/). Use either the tool's tags or your own. Send yourself a test, click a link, and look at the address bar to see which you've got.

## Common UTM Mistakes

- **Mixed names.** `Facebook`, `facebook` and `fb` are three sources. If it's happened already, you can't fix the old visits. Pick one, write it down and go on from here.
- **Long links in plain sight.** A tagged link in the middle of a post looks like a wire hanging out of a wall. Put it behind a button or words where you can. LinkedIn, Facebook and X show a preview card, so check how it looks before you post.
- **Link shorteners that lose the tags.** They're fine if they pass everything on. Click on your short link and check the address bar.
- **One link for everything.** If the same tagged link goes into the email, the bio and the poster, you're back where you started.
- **Tags and no decision.** It's possible to have beautiful reports and change nothing. Once a month, look at the table and ask what you'd do more of. If there's never an answer, tag fewer things.

And they won't tell you everything. Somebody may see your post on Monday, hear about you from a friend on Tuesday and type in your address on Wednesday. That visit is Direct, and no tag will ever explain it. It's still worth asking new customers how they heard about you, and believing them over the report.

## UTM Tags in Claritia

When you send emails and posts for a campaign with Claritia, [the links carry the campaign's UTM tags](/solutions/growth-teams) already, so there's no sheet to fill in for those. If the link leads to a form you made in Claritia, the form reads the tags too, and you can see which email or post brought in each answer.

![Results of a campaign in Claritia, with a bar for each email and post showing how many sign-ups it brought](/assets/blog/ui/ui-campaigns-results.webp)

It can't read your Google Analytics, though. It can [send form views, starts and answers to it](/integrations/google-analytics), but if you want to know what people did on the rest of your website, you'll look that up in Google Analytics yourself. And it doesn't know about your posters. For those, for your signature and for anything another community shares, you'll still want the sheet. The Free plan covers 500 emails a month and one social account, and after that it costs $59 a month. If tagged links are all you're after, Google's free builder is the better deal.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to send a campaign with its links already tagged. There's no card to enter.

## Conclusion

A UTM link is a normal link with a note at the end. The note takes a minute to write. Agreeing on the words takes a bit longer, and it's the part that pays off.

You can do the first one now. Open your Instagram or LinkedIn profile, take the link to your website, and add `?utm_source=instagram&utm_medium=social&utm_campaign=profile&utm_content=bio` to the end, with `linkedin` if that's where you are. Look at your report in a week. You'll know something you didn't know today, and it took less time than writing a post.

## FAQ

### What does UTM stand for?

Urchin Tracking Module. Urchin was an analytics program that Google bought and turned into Google Analytics. The name stayed in the links.

### Which UTM parameters are required?

Google recommends always using `utm_source`, `utm_medium` and `utm_campaign`. If one is missing, you'll see "(not set)" in its place. `utm_content` and `utm_term` are optional.

### Are UTM parameters case-sensitive?

Yes. `Email` and `email` are counted as two different things. Write everything in lowercase and you'll never have to think about it.

### Do UTM parameters affect SEO?

They're for links you share in emails and posts, so search engines have little to do with them. Don't use them on links between your own pages.

### Can people see my UTM tags?

Yes, anyone can read them in the address bar. Don't put anything in them that you wouldn't say out loud, such as `people-who-never-buy`.

### Do UTM links work without Google Analytics?

The link works anywhere, but something has to read the tags. Most analytics tools do, and many form tools can save them with each answer.
