---
title: Metricool MCP: How to Connect and Use It (2027)
description: Connect the Metricool MCP to Claude or ChatGPT, on the free plan too. Setup steps, what to ask, how to schedule a post safely and how to remove access.
category: Integrations
kind: integration
date: 2027-03-03
---

Most people open Metricool to schedule a post. They mean to look at the charts as well. The charts are good. There's just always something else to do, and a chart doesn't tell you what it wants from you.

It's easier to ask. "Which of our posts did best last month?" is a question you'd happily put to a colleague, and with the Metricool MCP you can put it to Claude or ChatGPT. It looks in your account, gives you an answer in a sentence or two, and lets you ask the next thing. It can also put posts on your calendar.

It works on every Metricool plan, the free one included, and you can set it up without writing any code. This guide goes through the setup, what to ask first, and how to schedule from a chat without publishing something you didn't mean to.

:::answer
To connect the Metricool MCP to Claude, find Metricool in Claude's list of connectors, connect it and sign in. For ChatGPT, turn on Developer mode in the settings, add `https://ai.metricool.com/mcp` as the address and sign in to Metricool. Most requests only read your data. A few can schedule, edit or publish a post, so ask to see the text, the network and the time first.
:::

## What the Metricool MCP Is

MCP is a shared standard that lets an AI chat use another app when you ask it to. On its own, Claude has no idea how your last Reel did. You'd have to copy the numbers over. With the MCP connected, it goes and looks.

Think of it as giving somebody a key to your office. It's very convenient. They can go in and look something up while you're at home. And since it's a key, you'd want to know which doors it opens, and you'd want to be able to get it back. We'll do both of those further down.

## Before You Connect It

Four small things, and the setup goes much more smoothly:

- **Log in to Metricool and look at your networks.** The chat only sees what Metricool sees. If Instagram isn't connected there, it isn't connected anywhere.
- **Choose a brand to start with.** Metricool calls each business a brand. If you look after several, practice on your own and not on a client.
- **Ask whoever owns the account.** If it's a client's or your employer's, get a yes in writing.
- **Read the AI app's privacy policy.** Metricool suggests this too. Your numbers and possibly your customers' messages are going to pass through it.

Nothing stops you from skipping the last two. But there may be private messages from customers in that account, and the owner should get to decide who reads them.

## How to Connect It

Each app does it a little differently, and Metricool's [help page](https://help.metricool.com/how-to-connect-metricools-mcp-eqp9h) says that using the wrong method is a common reason for a connection that never finishes. So find yours first:

| Your app | How it connects |
|---|---|
| Claude | Metricool's official connector |
| ChatGPT | Paste the address, then sign in |
| Cursor, Mistral Vibe, Make, Zapier | Paste the address, then sign in |
| Claude Code, Gemini CLI | A command in the terminal |
| n8n | A token in the header |

The address to paste is `https://ai.metricool.com/mcp`.

If you don't recognize the last two rows, they're not for you, and you're not missing anything. Use Claude or ChatGPT in your browser. If you do recognize them, copy the command or the token setup from the help page.

### Claude

There's nothing to paste here, because Claude already has a Metricool connector.

1. Open your settings in Claude and go to the list of connectors.
2. Find Metricool and connect it.
3. A browser window opens. Sign in to Metricool there.
4. Read the permissions, then approve them.

You type your password on Metricool's own page and never in the chat.

If you use the Claude desktop app and the connector won't work, the help page describes another way, called mcp-remote. It takes some technical setup, so try the connector first.

### ChatGPT

In ChatGPT you add it yourself. Metricool says it works with **Developer mode**, which sounds like something you need a degree for. It's a switch.

1. Turn on Developer mode in ChatGPT's settings.
2. Add a new connection with `https://ai.metricool.com/mcp` as the address.
3. Sign in to Metricool and grant access.

ChatGPT moves its menus around a lot, so the buttons may have other names by the time you get there. Metricool has a separate guide for ChatGPT, linked from the help page above. Keep it open next to you. If you can't find Developer mode at all, your ChatGPT plan may not include it.

### See If It Worked

Ask something that you already know the answer to:

> Which Metricool brands can you see, and which networks are connected to each one?

If it gets that right, you're in. If a network is missing, connect it in Metricool and ask again. If it says it's never heard of Metricool, start a new chat and check that the connector is switched on in there.

[![Metricool's homepage, with its planner and results](/assets/blog/tools/metricool.webp)](https://metricool.com/)

## What to Ask It First

Start with questions. The worst a question can do is get you a wrong answer.

> Which three Instagram Reels did best last month? Show me the numbers you used.

> When do our followers respond most on Facebook, by day and hour?

> What's scheduled for the next two weeks?

> How did our last ten posts do compared with the competitors we've added?

> How are our Meta and Google ads doing this month?

See the end of the first one? "Show me the numbers you used" is worth adding to nearly everything. An AI sounds exactly as sure when it's wrong. With the numbers in front of you, you can check two of them in Metricool and decide how far to believe the rest.

Then there are requests that do something:

> Schedule this post on Instagram for Thursday at 6 pm.

> Move Saturday's post to Sunday morning and make the caption shorter.

> Publish this now on Facebook.

The first two leave you time to change your mind, because the post is sitting in your calendar. The third one doesn't. Metricool leaves it up to you whether something goes out now or later, so a casual "ok, post it" can do more than you meant. Always give it a day and a time.

If you're wondering what's reading and what isn't, it's nearly all reading. On December 22, 2026, [the list on Metricool's site](https://metricool.com/metricool-mcp-claude/) had 27 tools in it. We counted 25 that only fetch information, one that schedules a post and one that edits a scheduled post. We didn't see one for deleting, so do that in Metricool. The list changes now and then, and the newest version is in Metricool's public GitHub project.

## How to Schedule a Post From the Chat

The trick is to keep the talking and the doing apart. Ask, write, look at the plan, and only then let it touch the calendar.

Say you're the founder of a small photo editing app. You've posted very little all winter, because the team was rebuilding it. The new version comes out on Wednesday, March 10, with a tool that removes backgrounds, and you have a free Metricool account with Instagram and Facebook on it.

### 1. Ask What Worked

> Look at our Instagram and Facebook posts from the last 30 days. Which two got the most comments, and what do they have in common? If there isn't enough to go on, say so.

The last sentence is there because it's been a quiet winter, and you've posted about six times. If you ask an AI for a pattern, it'll find you one, even in six posts. You have to tell it that "I don't know" is allowed.

### 2. Ask When

> Based on our own numbers, what are the two best times to post on Instagram in the middle of the week?

Ask for your own numbers, because the general advice on the internet is about other people's followers.

### 3. Get the Words

> Write two Instagram captions about the new version of our app, out on March 10, with a tool that removes backgrounds. One for Tuesday, a peek at the new tool. One for Wednesday, it's here, come and try it. Friendly, under 50 words. Don't schedule anything yet.

For now, the captions only exist in the chat. This is the cheap moment to be fussy. If it's written "your photos, reimagined," and it probably has, take it out here.

### 4. Make It Show You the Plan

> Before you schedule, show me a table with the brand, network, date, time, time zone and full text of each post.

Read every column. The one that gets people is the time zone. It's a few letters at the end of a row, and if they're wrong, your followers hear about the launch at four in the morning.

### 5. Schedule One

> Schedule the Tuesday one. Leave the other for now.

Go to Metricool and look at it on the calendar. Is it the right text, the right picture, the right time? Then go back and do Wednesday's.

After a few weeks you'll be tempted to skip step 4, because it's been right every time. Keep it. It takes ten seconds, and it's the only step where somebody is checking.

As for the free plan, there's room. It allows 20 posts a month, and two posts leave you 18.

## What You're Giving It Access To

The list of tools tells you what the chat can do today. The permissions you agree to are wider. Metricool says a connected AI app can:

- See and manage your brands and the networks connected to them
- See and download your results and reports
- See, create and publish posts
- See and manage inbox messages, comments and Google reviews
- See and manage ad campaigns on the accounts you've linked
- Manage your link pages and your lists of repeating posts
- See files in a Canva or Drive account you've connected to Metricool

The help page compares it to signing in yourself, and it doesn't mention a read-only setting. So even if you only ever plan to ask about Reels, that's the key you're handing over.

For a small company that uses Metricool to plan its posts, that may be perfectly all right. I'd think twice in two cases: when your ads run through it, because that's money, and when your inbox is full of private messages from customers. Talk to whoever's responsible for the account before you connect either of those.

## How to Take the Key Back

Go to where you connected it. In Claude, that's the list of connectors. In ChatGPT, it's wherever you added the app. Metricool also says you can revoke access from your settings at any time.

Do it when a project ends or when somebody leaves. Setting it up again takes a few minutes, and a connection nobody uses still opens all the doors on that list.

## Your Plan Still Counts

The MCP comes with every plan, but the chat can't do more than your plan can:

| | Free | Starter | Advanced |
|---|---|---|---|
| Price a month, billed monthly | $0 | From $25 | From $67 |
| Works with MCP | Yes | Yes | Yes |
| Posts | 20 a month | Unlimited, within fair use | Unlimited, within fair use |
| How far back results go | 30 days | No limit, X 30 days | No limit, X 30 days |
| LinkedIn | No | Yes | Yes |
| X | No | $10 a month per account | $10 a month per account |

Those are the prices on [Metricool's pricing page](https://metricool.com/pricing/) on December 22, 2026.

It's worth remembering when something fails. If you're on Free and you ask for a LinkedIn post, or for results from last spring, it won't work, and you can lose half an hour looking for a fault in the connection. There isn't one. You're just on Free.

## When a Post Isn't Enough

A week after the launch, you might want to run a live session that shows users how the new tool works. For that you need a sign-up form and an email, and Metricool doesn't do those.

[Claritia](/platform/mcp) does. It has an MCP server too, at `https://app.tryclaritia.com/api/mcp/workspace`, where you sign in to your Claritia account, and you can have both connected in the same chat. Then you could simply carry on:

> In Claritia, make a sign-up form for our live session on removing backgrounds. Ask for name, email and what kind of photos they edit. Then draft an email to our users with a link to it.

The chat already knows about the launch. The form gets a link you can share, so read the questions before you do. The email waits until an owner of the workspace approves it.

Two honest limits. You can't reach Claritia's own posts and campaigns from a chat yet, so Metricool does the posting here. And after the 14-day trial, Claritia is free only up to 500 emails and 100 form answers a month. The next plan is $59. If you never send email, you don't need it. Metricool on its own is plenty.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to add a sign-up form and an email to the same chat.

## Conclusion

Connect one brand and only ask questions for a week. You'll find out where its answers are good and where it's guessing, and you'll finally have looked at your charts.

After that, let it schedule one post. Then look at your calendar, just to see it there.

If somebody on your team builds the app or the website, there's a similar server for email. Our [Resend MCP guide](/blog/resend-mcp) shows how to set it up.

## FAQ

### Is the Metricool MCP free?

Yes, it's on every Metricool plan, including Free. The AI app is separate, and you may need a paid plan there, so check what yours allows.

### Do I need to know how to code?

Not for Claude or ChatGPT in the browser. Claude Code and Gemini CLI use a command that you copy and paste.

### Can Claude post to Instagram with it?

Yes, through Metricool. It can schedule a post or publish one right away. Ask to see the final text, date and account first.

### Which social networks does it cover?

Metricool lists Instagram, TikTok, LinkedIn, Facebook, X, YouTube, Pinterest, Threads, Bluesky and Twitch, plus ad results from Meta, Google and TikTok. You'll see the ones you've connected and your plan includes.

### Is the Metricool MCP safe?

Metricool says the connection uses your account's own permissions and that your data isn't stored in the AI model. The AI company has its own rules on top, so read those as well.

### What's the difference between the MCP and the API?

The MCP is for talking to an AI chat, and every plan has it. The API is for connecting software to Metricool, and it starts on the Advanced plan.
