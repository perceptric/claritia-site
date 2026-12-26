---
title: Marketing Automation for Real Estate: Setup and Examples (2027)
description: Use marketing automation in real estate to answer every inquiry fast. See the path for six lead sources, who gets told, when to wait and when to stop.
category: Workflows
kind: workflow
date: 2027-03-15
---

Marketing automation for real estate is a set of messages and alerts that run when someone asks about a home. A good setup gives every lead source its own short path: an instant reply that answers something, an alert to one named person, and a follow-up that stops as soon as the two of you are talking.

The tool depends on where your leads come from. For your own website and open houses, a form tool can run the whole path. For listing sites and Facebook lead ads, you need a real estate CRM such as Follow Up Boss to catch the lead first.

This guide maps the six common lead sources, sets out what should happen in the first ten minutes and the weeks after, and shows how to test the paths and measure your response time.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a showing request form that replies to people while you're out on a viewing.

## Key takeaways

- Organize your setup by lead source. A visitor at your open house and a buyer on a listing site need different first replies.
- The automatic reply buys you time. A person still has to call, so put one name on every path.
- Turn the follow-up off as soon as someone answers. This is the step teams miss most often.
- Claritia has no CRM, lead scores or booking calendar. If you need those, pay for Follow Up Boss first.
- Split people by what they ask for, never by who they seem to be. Fair housing rules cover automated messages too.

## Where real estate leads come from

Most agents get leads from six places, and each one reaches you in a different way. Our example is Marlow & Reyes, an illustrative team that sells homes around a lake. It has two agents, Tess and Ben, and an assistant named June. This is how their inquiries arrive:

| Source | How it arrives | What can catch it | First reply | Who's told |
|---|---|---|---|---|
| Form on your website | Straight into your form tool | Claritia, or a form from your CRM | Answers about that home | The agent on duty |
| Listing sites | An email or a feed | Follow Up Boss | Whether the home is still available | First to claim it |
| Facebook lead ad | Stays with Facebook until a tool collects it | Follow Up Boss | What they asked for in the ad | The agent on duty |
| Open house sign-in | A form on a tablet or a QR code | Claritia | Thanks, plus the info sheet | The host |
| Sign call or text | Your phone | A person, then a form | Spoken | Whoever picks up |
| Referral | A message from a friend | A person | A call, always | The agent who was named |

Read the third column before you buy anything. If most of your leads come from the second and third rows, an email tool can't fix the problem on its own, because it never sees them arrive.

## How does marketing automation for real estate work?

A lead arrives, and the software replies to the person and alerts your team within the same minute. This is the path for a form on your own website, and the other sources borrow from it:

- **Second 1.** The form saves the address of the home the person was looking at. You can pass it in through a **hidden field**, which is a part of the form that visitors don't see.
- **Minute 1.** They get an email that names the home and answers the usual questions: is it available, when can they see it, and who will call.
- **Minute 1.** The agent on duty gets a message with the name, the phone number and the home. June gets a copy.
- **Minute 10.** If nobody has said "mine" in the team chat, June calls.

Here is the reply that Marlow & Reyes sends in the first minute:

:::email
from: Marlow & Reyes
subject: 18 Heron Point is available
Hi Lena, thanks for asking about 18 Heron Point. This is an automatic reply, and the home is still for sale as of this morning.
We can show it on Thursday after 4 or on Saturday morning. The info sheet is below, with the dock survey and last year's heating costs.
Ben will call you before 6 tonight. If you'd rather email, reply with a time that suits you.
button: See the info sheet
pop: chat | One promise, one name | Ben has to keep it
:::

The promise is the line that needs the most care. "Ben will call you before 6 tonight" works when it's true. If you can't be sure, write "one of us will call you tomorrow morning," because a later time you keep is better than an early one you miss.

There is no single response time that suits every team. Aim to call while the person still has the listing open. On a busy Saturday, that may mean June makes the call.

A form answer can also send people down different paths. This Claritia workflow splits on one answer, then either posts to a team channel or sends a second email:

![A Claritia workflow that starts with a form, splits on one answer and sends an alert to Slack or an email to the visitor](/assets/blog/ui/ui-forms-follow-up.webp)

## How to automate follow-up for each real estate lead source

Start each path with the question that source raises most often. The rest of the path stays close to the website version above.

### 1. Listing sites

These leads often ask about a home that's already under contract, so the first message must say whether it's available. That means someone has to keep the status up to date.

Follow Up Boss says it connects with more than 200 lead sources. It can share new leads by turns, by who claims first, or by price and ZIP code. For a team of two, "first to claim" works well as long as you agree on what happens after ten unclaimed minutes.

**Watch for** the same person asking about several homes in one evening. Without a check for duplicates, they get a full introduction every time. This is how one evening should look:

:::board
title: Four inquiries from one buyer
columns: Time | Home | What goes out
7:02 pm | 18 Heron Point | +Introduction and answer
7:09 pm | 4 Dock Lane | #Answer only
7:15 pm | 31 Shore Road | #Answer only
7:31 pm | 9 Mill Cove | #Answer only
pop: users | One person, one introduction | Matched by email address
:::

Ask your CRM how it treats a second inquiry from the same email address before you rely on this.

### 2. Facebook ads

A lead ad collects the name inside Facebook, so your website never sees it. Follow Up Boss lists a connection for this. Claritia has the Meta Pixel for measuring ads, but it doesn't collect answers from that kind of form.

A second route suits small budgets: point the ad at a page with your own form on it. You may get fewer names, because people have to tap twice. In return, they arrive on the same path as everyone else and nobody has to download a list.

**Watch for** people who don't remember filling anything in. Name the ad in your first line, such as "You asked for our list of lake homes with docks."

### 3. Open house sign-ins

Everyone arrives at once, so send the reply right after they sign in, with a link to the info sheet. It's useful while they're still in the kitchen.

Add one question that sorts visitors for you:

:::form
title: Welcome to 18 Heron Point
text: Sign in and we'll send you the info sheet.
Your name | Grace Okafor
Email | grace@example.com
What brings you by today? | *Buying* / Selling / I live nearby
button: Send me the info sheet
:::

Buyers and sellers join a follow-up. Neighbors get the thank-you and nothing else. You can start from our [open house form](/templates/real-estate-open-house).

**Watch for** a house with no signal. Test the tablet in the hallway before the doors open, and bring paper as a backup.

### 4. Calls and yard signs

Automation can't pick up the phone, but it can stop a caller from being forgotten. After each call, whoever answered fills in a short form: name, number, which home and what was promised. That puts the caller on the same path as the others, minus the "thanks for reaching out" email.

A QR code on the sign helps too. Someone outside at 9 p.m. can ask for the details without having to call.

### 5. Referrals

Leave these to a person. Someone sent by a friend expects a call, and an instant template makes the connection feel less personal. The one automatic step worth keeping is a reminder to thank whoever sent them.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to set up an open house sign-in with an info sheet that goes out by itself.

## How to follow up with real estate leads after the first day

Match the pace to what the person said, because most people aren't ready on the day they write. Marlow & Reyes uses four paths:

| They said | Next message | Then | It ends when |
|---|---|---|---|
| "I'd like to see it" | Next morning, two times to choose from | Day 3, one similar home | They reply or a showing is set |
| "Just looking" | Day 5, how to get listings that fit | Once a month | They reply or unsubscribe |
| "What's mine worth?" | Next day, three questions about the home | Day 6, an offer to walk through it | They reply |
| No answer to that question | Day 2, one line: "Buying, selling or curious?" | Nothing | Day 3 |

The last column is the hardest to get right. A form tool can tell when someone fills in a form, clicks a link or joins a list. It can't tell that Tess spoke to them at the hardware store.

The team solves this with one habit. After you talk to someone, you add them to a list called "In conversation," and every follow-up checks that list before it sends:

:::board
title: Follow-ups due on Tuesday
columns: Lead | Last contact | In conversation? | What happens
Lena | Call with Ben, Monday | #Yes | -Stopped
Grace | Website form, Monday | No | +Two times to visit
Marcus | Made an offer today | #Yes | -Stopped
Priya | Website form, Thursday | No | +How to get listings
pop: shield | Marcus made an offer | He won't get "Still looking?"
:::

Adding a name takes ten seconds. If you use a CRM, moving the lead to a new stage can do the same job.

For the words themselves, our guide to [real estate email](/blog/email-marketing-for-real-estate) has six messages written out for buyers and sellers.

### When to send automatic texts to real estate leads

Email can go out at any hour. Hold anything that makes a phone buzz until morning. If your email reply goes out at 11 p.m., it should say when you'll be available: "We're back at 8, and Tess will call you then."

Only text people who have agreed to it. The simplest way is a separate box on the form that isn't ticked for them. In Claritia, texts go through your own Twilio account, and when a text can't be sent, it falls back to email.

## Fair housing rules for marketing automation

A fork decides who gets which message, so fair housing rules apply to it. Under the US Fair Housing Act, an ad can't show a preference or a limit based on a protected trait, and you shouldn't pick who receives a listing that way either. [The federal rule](https://www.law.cornell.edu/cfr/text/24/100.75) is short and worth reading in full.

Build every fork on something the person asked for:

:::compare
left: Leave these out of a fork
right: Use these
A guess about who they are | The price range they gave
Where you think they'd "fit in" | The area they asked about
Who a home is "perfect for" | The number of bedrooms they need
Anything about a protected trait | When they'd like to move
:::

If someone asks about the north shore, send the north shore. When you're not sure about a question on your form, ask your broker or a lawyer before it goes live.

## How to measure your real estate lead response time

Write down every inquiry for one week before you automate anything. A sheet of paper is enough. These are illustrative entries from Marlow & Reyes:

| Came from | Arrived | First human reply | Gap |
|---|---|---|---|
| Website | Mon 9:10 am | Mon 9:40 am | 30 minutes |
| Listing site | Tue 1:15 pm | Tue 6:15 pm | 5 hours |
| Facebook ad | Wed 8:00 pm | Fri 10:00 am | 38 hours |
| Open house | Sun 2:00 pm | Tue 11:00 am | 45 hours |
| Sign call | Sun 4:30 pm | Sun 4:30 pm | None |

Put the gaps next to each other, and the first path to build is clear:

:::chart
title: Hours before a person replied, by lead source
unit:
pick: Open house
Open house: 45
Facebook ad: 38
Listing site: 5
Website: 0.5
Sign call: 0
:::

Tess had assumed the website was the problem. The log shows the website is fine, and open house visitors wait almost two days. The team built that path first, and it was also the easiest one to fix.

Keep the log again a month later. A shorter gap means the path is working.

## How to test marketing automation for real estate

Run the test with everyone on the team, because each person sees a different part.

1. June fills in the website form as a buyer, using her own email address. The reply should name the right home.
2. Ben checks his phone. The alert should reach him, and he should be able to call from it with one tap.
3. June adds herself to "In conversation." Nothing more should arrive.
4. June takes herself off the list and fills in the form again for another home. She should get an answer about the second home, without a second introduction.
5. Tess signs in at a practice open house and says she's a neighbor. She should get one email in total.

Write down what arrived, and fix one thing at a time:

:::board
title: Test results for Marlow & Reyes
columns: Test | What arrived | Result
Website form | Reply about 18 Heron Point | +Pass
Alert to Ben | Name and home, no phone number | -Fix
"In conversation" | Nothing more | +Pass
Second home | One short answer | +Pass
Neighbor at an open house | One thank-you | +Pass
pop: bell | Add the phone number | Ben can't call without it
:::

Finish with one more question: what happens when Ben is on a plane? If nobody has an answer, name a backup before you go live.

## Best marketing automation software for real estate

Choose by the place your leads get lost. Follow Up Boss is a CRM for real estate agents and teams. Claritia, our own product, is an agentic marketing platform for forms, pages, emails and social posts.

| | [Follow Up Boss](https://www.followupboss.com/pricing) | [Claritia](/solutions/real-estate) |
|---|---|---|
| What it's for | Tracking every lead and conversation | Forms, pages, emails and posts |
| Listing sites and Facebook lead ads | Yes | No |
| Website forms and open house sign-ins | It lists 200+ lead sources | Yes, with templates |
| Sharing leads between agents | By turns, first to claim, or price and ZIP | No, alerts go to a shared channel |
| Calls | $33 a month per person on Grow | No |
| Writing listing emails and social posts | Emails; no social posting on the pages we read | Yes, both |
| Three people | $174 a month, billed yearly | $39 a month, billed yearly |

We read both price pages on December 22, 2026. Follow Up Boss Grow is $58 a month for each person when you pay for the year, and its plans start at $69 a month if you don't. Claritia is $49 when paid monthly, and teammates are free.

[![The Follow Up Boss homepage, a CRM made for real estate teams](/assets/blog/tools/follow-up-boss.webp)](https://www.followupboss.com/)

**Choose Follow Up Boss** if leads come from many places and you lose track of them. That is a more urgent problem than better emails, and this tool is made for it.

**Choose Claritia** if most leads come through your own site, signs and open houses, and nobody has time to write. You could type "Tour form for 18 Heron Point, reply with the info sheet, post it in our leads channel, and check in after three days." It builds the form and drafts the emails, and an owner approves them before they're switched on.

Know two limits before you decide. Claritia doesn't assign leads to agents, so your team agrees on who takes each one from the shared channel. Automatic replies from your own domain start on Pro, at $149 a month.

**Use both** if the budget allows. Billed yearly, that's $213 a month for Marlow & Reyes. Our integrations page has no ready-made connection between the two, so plan on a **webhook**, which passes each form answer along on its own. You'd want someone technical to set that up. If you'd like a CRM that Claritia already connects to, look at HubSpot or Pipedrive.

## FAQs about marketing automation for real estate

### What is marketing automation in real estate?

It's a set of messages and alerts that run when someone asks about a home, signs in at an open house or wants a home value. It replies at once and makes sure a person follows up.

### What should I automate first in real estate marketing?

Automate the path with the longest wait in your one-week log. For many small teams that is open houses or ads, because those leads arrive when you're busiest.

### Will real estate leads know the first reply is automatic?

Often, and that's fine. They mind less when it answers their question and says who will call. Say that it's automatic, and don't pretend you typed it yourself.

### How many times should I follow up with a real estate lead?

Two or three short messages in the first week is plenty for someone who asked about a certain home. After that, once a month works if they've agreed to hear from you.

### Can Claritia book real estate showings?

No, it has no booking calendar. A form can ask for two times that suit the person, and you confirm one. If you already use a scheduling tool, put its link in the first reply.

### Do solo real estate agents need marketing automation?

Solo agents may need it most, because nobody covers for them. Start with one form, one honest reply and an alert to your phone.

## Get started with Claritia

Good real estate automation comes down to three things for each lead source: a reply that answers the question, one person who calls, and a follow-up that knows when to stop.

Start with the one-week log. It costs nothing, and by Sunday you'll know which source to fix first.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days when you're ready to build that first path, and test it on your own team.

Then build one path at a time, and repeat the log after a month to see whether the wait got shorter.
