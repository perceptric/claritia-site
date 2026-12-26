---
title: Marketing Automation for Real Estate: Setup and Examples (2027)
description: Learn how to use marketing automation for real estate to reply to every lead quickly. Covers 5 lead sources, follow-up timing, testing and tools.
category: Workflows
kind: workflow
date: 2027-03-15
---

Marketing automation for real estate is software that sends messages and alerts when a lead does something, such as asking about a home, signing in at an open house or requesting a home value. It sends the first reply, tells the right people on your team, and follows up until someone speaks with the lead.

The reason teams need it is the shape of an agent's day. Agents spend most of it at showings, inspections and meetings, where they can't answer a new inquiry without ignoring the client in front of them. So the inquiry waits, often for hours. The buyer who sent it doesn't know why nobody has answered. They only know that they asked a question, and they can put the same question to another agent in the meantime. If that agent answers first, you may have lost the lead before you've read the message.

Automation closes this gap by separating two things that agents tend to do together: answering and talking. The software answers within a minute with the facts the buyer asked for, and an agent calls later the same day, when there's time for a proper conversation.

This guide explains how to find the lead source where people wait longest, how to set up the first reply, and how to adapt it to 5 lead sources. It then covers the follow-ups, how to stop them at the right time, and how to test everything before a real lead sees it. At the end, it compares two tools for the job.

## Key takeaways

- Record your response times for one week, then automate the slowest lead source first.
- The first reply should name the home, say whether it's available and tell the lead when an agent will call.
- Send an alert to your team at the same time, and name a backup person who calls if nobody responds.
- Stop automatic follow-ups as soon as an agent is in contact with the lead. The software can't hear phone calls, so someone has to tell it.
- To collect leads from listing sites and Facebook lead ads, you need a real estate CRM.

## What can you automate in real estate marketing?

You can automate the tasks that follow the same steps each time. When someone asks about a home, the first reply always contains the address, the availability and the next step. Only the details change, so software can fill them in. A negotiation is different every time, and nobody wants to discuss the largest purchase of their life with a template.

That gives a simple way to divide the work:

| Automate | Keep personal |
|---|---|
| First reply to an inquiry | The first phone call |
| Alerts to your team | Showings and negotiations |
| Property information after an open house | Replies to referrals |
| Follow-up emails to people who haven't answered | Any conversation that has already started |

Everything on the left has a clear starting point and a known answer. Everything on the right depends on what the other person says. The purpose of automating the left side is to give your agents more time for the right side, and to make sure that nobody waits because an agent was busy there.

This also shows how automation differs from a newsletter. A newsletter goes to everyone on your list on the same day, whatever they did last week. The messages in this guide go to one person at a time, and each one is sent because of something that person did. A visitor who signs in at an open house on Sunday hears from you on Sunday, about that house.

## How to find where you lose leads

It's tempting to begin with the lead source you hear most about, which is often the website. But the source that needs help is the one where people wait longest, and few teams know which one that is until they write it down.

For one week, record every inquiry: where it came from, when it arrived, and when a person first replied. A sheet of paper or a spreadsheet is enough. Count only replies from a person, because you want to know how long a lead waits today, before you've set anything up.

We'll use one example through the rest of this guide, a sample team with 2 agents and an office manager. These are five of the entries in their log, one from each source:

| Lead source | Arrived | First personal reply | Response time |
|---|---|---|---|
| Website | Mon 9:10 am | Mon 9:40 am | 30 minutes |
| Listing site | Tue 1:15 pm | Tue 6:15 pm | 5 hours |
| Facebook ad | Wed 8:00 pm | Fri 10:00 am | 38 hours |
| Open house | Sun 2:00 pm | Tue 11:00 am | 45 hours |
| Yard sign call | Sun 4:30 pm | Sun 4:30 pm | Answered right away |

The website and the yard sign are fine, because someone was available when those people got in touch. The listing site took 5 hours, which is slow, but the buyer still heard back the same day. The real delays are with the ad and the open house. The Facebook lead wrote on Wednesday evening, after work, and heard nothing until Friday. The open house visitor signed in on Sunday, and nobody went through the sign-in list until Tuesday. Nobody was careless here. These leads arrive at times when nobody is at a desk.

The chart puts the same five waits side by side:

:::chart
title: Hours before a person replied, by lead source
unit:
pick: Open house
Open house: 45
Facebook ad: 38
Listing site: 5
Website: 0.5
Yard sign call: 0
:::

Open house visitors waited the longest, and they are also the people who had already gone out of their way to stand in the home. By the time an agent called on Tuesday morning, they'd had 45 hours to look at other houses. So this team should automate the open house first, although it might have guessed the website.

Your log may point somewhere else. Whatever it shows, set up that one source, check that it works, and only then move on to the next. If you change all five in the same week and a lead goes missing, you won't know where to look.

## How to set up the first reply to a real estate lead

Although the sources differ, the first 10 minutes look the same for most of them. The lead gets an answer, the team hears about it, and one agent takes responsibility. We'll describe the general version here and adapt it to each source in the next section.

Suppose a buyer named Lena is looking at a listing page on your website and submits the form. This is what should happen:

:::steps
title: The first 10 minutes after an inquiry
form | Lena submits the form | It records which home she viewed
mail | She receives a reply | Within a minute
bell | The team gets an alert | Name, phone number and home
chat | An agent claims the lead | The office calls if nobody does within 10 minutes
:::

Four things have to be in place for this to work, and each one depends on the one before it.

**1. Record the home.** Lena knows which home she's asking about, and she'll assume that you do too. A hidden field on the form can save the address from the page, so she doesn't have to type it and you don't have to ask. Without it, the reply can only say "Thank you for your inquiry", which tells her nothing.

**2. Send the reply.** People who write about a home usually want to know three things: is it still available, when can I see it, and who will call me? If the reply answers all three, Lena has what she needs for the moment and a reason to wait for the call.

**3. Alert the team.** At the same time, send her name, her phone number and the home to a channel that everyone on the team can see. Agree in advance who is on duty each day. An alert that goes to everybody can easily be answered by nobody, because each person expects one of the others to take it.

**4. Assign a backup.** Even the person on duty is sometimes in a meeting. If they haven't responded within 10 minutes, the office manager calls. The backup needs to be a named person for the same reason as before, so that there's never a moment when the responsibility is shared.

The reply itself can be short. You can copy this one and replace the parts in brackets:

:::copy First reply to a property inquiry
**Subject:** [Address] is available

Hi [First name],

Thank you for your interest in [address]. This is an automatic reply. The home is still for sale as of [this morning].

We can show it on [day] after [time] or on [day] in the morning. Here is the property information, including [document buyers ask for]: [link]

[Agent name] will call you before [time] today. If you prefer email, reply with a time that works for you.

[Team name]
:::

Two choices in this template need an explanation. The first is that it says openly that it's automatic. You might worry that this makes it feel cold, but the alternative is worse. If the email appears to come from an agent, Lena may reply with a question and expect an answer within minutes, and the silence that follows does more harm than an honest automatic message would have done. When she knows it's automatic, she also knows that a person comes next.

The second is the promise of a call before a certain time. It only helps if you keep it. A lead who was told "before 5 pm today" and hears nothing by 6 pm has a better reason to call another agent than one who was promised nothing. If your agents might be busy until the evening, write "One of us will call you tomorrow morning" instead. A later time that you keep is better than an early one that you miss.

## How to automate each real estate lead source

Once the first reply works, you can use it again for the other sources. The structure stays the same, and only a few parts change, because each source tells you something different about what the person already knows and where their details are stored.

| Lead source | What to change | What you need |
|---|---|---|
| Open house | Send the property information at sign-in | A sign-in form |
| Listing site | State whether the home is available | A real estate CRM |
| Facebook ad | Remind them what they asked for | A CRM, or an ad that links to your form |
| Yard sign call | Enter the caller's details after the call | A short form |
| Referral | Call them yourself | A reminder to thank the client |

### 1. Open house sign-ins

At an open house, the visitor is standing in the home when they give you their details. That makes it the best moment to send the property information, while the kitchen is in front of them and they can still ask your agent about it. If it arrives two days later, they have to remember which of Sunday's three houses it belongs to.

The difficulty is that not everyone who walks in is a buyer. Some visitors are thinking of selling, and some live across the street and want to see the inside. If they all receive the same follow-ups, the neighbors get emails that make no sense to them. One question on the sign-in form solves this:

:::form
title: Welcome to the open house
text: Sign in and we'll email you the property information.
Your name | Nina Patel
Email | nina@example.com
What brings you here today? | *Buying* / Selling / I live nearby
button: Send me the information
:::

The answer decides what happens next. Buyers and sellers receive follow-up emails that suit them. Neighbors receive a thank-you and nothing else.

You can start from our [open house sign-in form](/templates/real-estate-open-house). Test it at the property before the event, since a form that works in the office is no use in a basement without a phone signal, and bring a paper list in case that happens.

### 2. Listing sites

Buyers on listing sites look at many homes in a short time, and some of those homes have already sold. Their first question is therefore whether this one is still for sale. Answer it in the first line of the reply. This puts a small duty on your team: someone has to keep the status of each listing up to date, because an automatic email that offers a home you sold last week is worse than a slow one.

There is also a technical difference. These leads never visit your website, so your own form can't collect them. You need a real estate CRM, which receives them from the listing site and starts the reply. Follow Up Boss lists more than 200 lead sources. It can also share new leads between agents by rotation, by who claims them first, or by price and ZIP code, which is useful once a team is too large to agree on it by talking.

Finally, check how your CRM handles someone who asks about several homes in one evening. Each question deserves an answer, but the person should only be introduced to your team once. Four copies of "Thank you for contacting us" in an hour tell the buyer that nobody is reading.

### 3. Facebook ads

Facebook lead ads let people submit their details without leaving Facebook. That is convenient for them, but it means that the details stay in Facebook until another tool collects them. This is the likely cause of the 38-hour wait in our example: the lead was there on Wednesday evening, and nobody looked until Friday.

There are two ways to solve it. The first is a CRM that connects to Facebook lead ads, and Follow Up Boss lists a connection for this. Claritia doesn't collect leads from Facebook lead ads. The second is to use an ordinary ad that links to a page with your own form. This adds a step for the reader, so you may get fewer leads. In exchange, each one goes straight into the process you've already set up, with the same reply and the same alert.

Whichever you choose, begin the reply with what the person asked for, such as "You asked for our list of lake homes with docks." Someone who was scrolling past photos of their friends may not remember which company they gave their details to an hour later.

### 4. Calls from the yard sign

You can't automate the call, and you wouldn't want to, because the caller is already talking to a person. What usually gets lost is everything after it. The agent answers in the car, promises to send the floor plan, and arrives at the next showing.

The fix is a short form that the person who took the call fills in straight afterward, with the caller's name, number, the home and what was promised. It takes a moment, and from then on the caller is treated like any other lead: they get the information, and the team can see who they are. Do it right after the call, while the details are still fresh.

### 5. Referrals

A referral is the exception to everything above. This person comes to you because someone they trust gave them your name, and they expect to be treated accordingly. If the first thing they receive is a template, it weakens the recommendation. So call them yourself.

There is still one thing to automate here, which is easy to forget when the new client keeps you busy: a reminder to thank the person who referred them.

## When to follow up with real estate leads

The first reply and the call take care of people who want to act now. Most people who ask about a home aren't ready to buy or sell that day, however. They may be waiting for a mortgage decision, or they may only have started looking. If you never contact them again, you've done the hard part for the agent who speaks to them in three months. If you contact them too often, they unsubscribe.

What they told you is the best guide to how often that should be:

| What they said | First follow-up | Next follow-up | When to stop |
|---|---|---|---|
| "I'd like to see it" | Next morning: 2 times to choose from | Day 3: one similar home | They reply or a showing is booked |
| "Just looking" | Day 5: how to receive matching listings | Once a month | They reply or unsubscribe |
| "What is my home worth?" | Next day: 3 questions about the home | Day 6: an offer to visit | They reply |
| Nothing | Day 2: "Are you buying, selling or just curious?" | None | Day 3 |

Someone who wants to see the home gets a message the next morning, because the decision is close. Someone who is "just looking" gets one email after five days, about how to receive matching listings, and then one a month. Weekly emails would treat them as if they were about to buy, which they've told you they aren't.

Someone who asked what their home is worth has a specific question that you can't answer without more details, so the first follow-up asks for them. Someone who told you nothing gets one simple question, and you leave them alone if they don't answer it.

This schedule covers when to write. For the text of these emails, see our guide to [email marketing for real estate](/blog/email-marketing-for-real-estate), which includes 6 templates.

### Stop the emails when a conversation starts

The last column in that table is the one that causes problems in practice. Your software knows when someone submits a form or clicks a link, because both happen on a screen it can see. It doesn't know about a phone call, or about a conversation in the driveway after a showing. As far as the software can tell, the lead hasn't responded, so it carries on.

The result can be embarrassing. A buyer who made an offer in the morning receives an email in the afternoon that asks whether they'd like to visit. They now wonder how closely you're following their offer.

To prevent this, create a list called "In conversation". Agents add each lead as soon as they've spoken with them, and every follow-up checks the list before it sends. Here is how it works for the sample team on a Tuesday, when four follow-ups are due:

:::board
title: Follow-ups due on Tuesday
columns: Lead | Last contact | In conversation? | What happens
Lena | Call with an agent, Monday | #Yes | -Stopped
Grace | Website form, Monday | No | +2 times to visit
Marcus | Made an offer today | #Yes | -Stopped
Priya | Website form, Thursday | No | +How to get listings
pop: shield | Marcus made an offer | He won't receive a follow-up
:::

Lena and Marcus are on the list, so their emails stop. Grace and Priya haven't spoken with anyone yet, so theirs go out. If nobody had added Marcus, he'd have been in Grace's position, and the software would have had no way to know the difference.

This only works when adding a name is quick and everybody does it, so make it the last step of every first call. If you use a CRM, moving the lead to a new stage can do the same thing, and your agents may already be used to that.

### When to send text messages

Some leads prefer texts, but a text interrupts people in a way that an email doesn't. An email that arrives at 11 pm waits quietly until the morning. A text at 11 pm lights up the phone on the nightstand. So emails can go out at any time, and texts should wait until the morning. If someone writes late at night, reply by email and tell them when an agent will call.

Only text people who agreed to it. Add a separate checkbox to the form, and leave it unchecked by default, so that the person makes the choice.

:::note Fair housing rules apply to automation
When your workflow sends different messages to different people, base the choice on what they asked for: price, area, number of bedrooms or moving date. Never base it on an assumption about who they are or where they would fit in. Read the [federal rule](https://www.law.cornell.edu/cfr/text/24/100.75), and take any questions to your broker or a lawyer.
:::

## How to test your real estate automation

A workflow can look correct on the screen and still fail for the lead. The form saves the wrong address, or the alert arrives without a phone number, and nobody notices because no error appears. The only way to find out is to go through it as a lead would. Do this with your whole team before you use it with real people. It takes about 20 minutes.

:::checklist Real estate automation test
- Submit the website form as a buyer, and check that the reply names the right home
- Check that the alert includes a phone number the agent can tap to call
- Add the test lead to "In conversation", and check that the follow-ups stop
- Remove them from the list and ask about a second home. They should get an answer without a second introduction
- Sign in at a test open house as a neighbor, and check that only one email arrives
- Decide who responds when the agent on duty is unavailable
:::

Each step checks one of the problems described earlier in this guide: the wrong home, the alert nobody can act on, the follow-up after a conversation, the second introduction. The third step is easy to skip, because you have to wait and see that nothing arrives. It's also the one that protects you from writing to a buyer who has already made an offer.

Do the test on phones. An alert that looks complete on the office computer may cut off the phone number on a small screen, and your agents will read it in a parked car between two showings. Ask an agent to open each message there and tell you whether they could act on it.

After a month, record your response times for another week in the same way as before, and put the two logs next to each other. If the slowest source has improved, set up the next one. If it hasn't, look at what happens after the alert, because the email is probably going out on time and the call isn't.

## Best marketing automation tools for real estate

The choice depends on where your leads come from, because no tool can reply to a lead that it never receives. That's the main difference between the two tools we compare here. [Follow Up Boss](https://www.followupboss.com/) is a CRM for real estate teams, built to collect leads from many outside sources and manage them. [Claritia](/solutions/real-estate), our product, creates the forms, landing pages, emails and social posts that bring people to you directly, and replies to them.

We read these prices on December 22, 2026:

| | [Follow Up Boss](https://www.followupboss.com/pricing) | [Claritia](/pricing) |
|---|---|---|
| Main use | Managing leads and conversations | Forms, pages, emails and social posts |
| Listing sites and Facebook lead ads | Yes | No |
| Open house and website forms | Lists 200+ lead sources | Yes, with templates |
| Sharing leads between agents | By rotation, first to claim, or price and ZIP code | No, alerts go to a shared channel |
| Calling | $33 a month per person on Grow | No |
| Social posts | Not mentioned on its pricing page | Yes |
| Price for 3 people | $174 a month, billed yearly | $39 a month, billed yearly |

The two companies also charge in different ways, and this matters if your team is growing. Follow Up Boss charges per person. Its Grow plan costs $58 per person a month when billed yearly, so 3 people cost $174 and a fourth would add another $58. Plans start at $69 a month without yearly billing. Claritia charges one price for the whole team. The Growth plan costs $49 a month without yearly billing, and adding a person doesn't change it.

The lower price doesn't make Claritia the better choice, though, because it does a different part of the job. If most of your leads come from listing sites, it won't see them.

### Choose Follow Up Boss if

- Your leads come from listing sites, Facebook lead ads and other outside sources.
- You need to divide leads between several agents.
- You need a CRM to track each lead and conversation.

### Choose Claritia if

- Most of your leads come from your own website, yard signs and open houses.
- You need help writing emails, property pages and social posts.
- You want to approve each message before it goes out.

Some teams need both sides, and they can use the two tools together. For a team of 3, that costs $213 a month, or $2,556 a year, with yearly billing. There is no ready-made connection between them, so someone with technical skills has to set up a webhook, which sends each form answer to the CRM. If you'd rather have a CRM that already connects to Claritia, look at HubSpot or Pipedrive.

## How to automate real estate follow-ups with Claritia

[Claritia](/) is an agentic marketing platform, which means that you describe the process in ordinary words, and it builds the form, the emails and the workflow. For the process in this guide, it goes like this:

1. **Describe what you need.** For example: "Create a tour form for 18 Heron Point. Reply with the property information, post the lead in our Slack channel and follow up after 3 days."
2. **Review the draft.** Check the address, the availability and the wording of each email. These are the facts that a buyer will act on, and you know them better than the software does.
3. **Approve it.** Nothing is sent until you do.

A workflow can also send different emails based on an answer, which is what the open house form needs: one path for buyers and one for sellers. The example below comes from a company that sends quotes, but the structure is the same. It starts with a form, looks at one answer, and continues in two directions:

![A Claritia workflow that starts with a form, splits based on one answer, and sends an email and a Slack alert or a series of emails](/assets/blog/ui/ui-forms-follow-up.webp)

Before you decide, compare your needs with these limits:

- Claritia doesn't decide which agent receives a lead, so your team needs a schedule for the shared channel.
- It doesn't include a CRM or a booking calendar.
- Slack alerts start on the Growth plan and aren't part of the trial.
- Text messages need your own Twilio account.
- Automatic replies to form answers are only sent from your own domain on the Pro plan, at $149 a month.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to create the sign-in form and draft the follow-up email for your next open house.

## Conclusion

A lead who contacts you wants to know that someone has seen the message and will help. Agents can't always give them that at the moment they write, and software can. It works when three parts fit together: a first reply that answers the lead's question, an agent who calls at the promised time, and follow-ups that stop when a conversation begins. If one of them is missing, the other two lose most of their value.

You don't have to build all of it now. Record your response times for a week, and let the log tell you which source comes first. You'll also have a number to compare with in a month, when you want to know whether it helped.

## FAQs about marketing automation for real estate

### What should you automate first in real estate?

Start with the lead source that has the longest response time in your one-week log. It's often open houses or ads, because those leads arrive when agents are busy or off work.

### Should you tell leads that the first reply is automatic?

Yes. A lead who thinks that an agent wrote the email will expect an immediate answer to their next question. Say that it's automatic, answer the main question, and tell them who will call and when.

### How many times should you follow up with a real estate lead?

For someone who asked about a specific home, send 2 or 3 short messages in the first week. After that, send one a month if they agreed to hear from you. Stop the automatic messages when they reply.

### Do solo agents need marketing automation?

It can help solo agents even more than teams, because nobody else can answer while they're at a showing. Start with one form, one automatic reply and an alert to your phone.

### Can Claritia book showings?

No, it doesn't include a booking calendar. A form can ask for 2 times that suit the buyer, and you confirm one of them. If you already use a scheduling tool, add its link to the first reply.

### How fast should you reply to a real estate lead?

Send an automatic reply within a minute, and have an agent call the same day. If nobody can call that day, tell the lead when to expect the call.
