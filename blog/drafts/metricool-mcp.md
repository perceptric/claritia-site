---
title: Metricool MCP: How to Connect and Use It (2027)
description: Connect Metricool to Claude or ChatGPT, on the free plan too. See the setup steps, which requests only read and which ones post, and how to remove access.
category: Integrations
kind: integration
date: 2027-03-03
---

The Metricool MCP connects your Metricool account to an AI chat app such as Claude or ChatGPT. Once it's set up, you can ask questions about your social media accounts in the chat, and schedule posts from there, without opening Metricool. It works on every Metricool plan, including the free one, and you connect it with one web address: `https://ai.metricool.com/mcp`.

**MCP** is a common standard that lets an AI chat use another app when you ask it to. Without it, the chat knows nothing about your accounts, so you'd have to copy your results into the conversation by hand. With it, the chat can look up the numbers itself. You can compare it to giving someone a key to your office. They can go in when you ask them to, and you can take the key back.

Because it's a key, it's worth understanding what it opens. This guide explains how to connect Metricool to Claude and ChatGPT, which requests only read your data and which ones change your account, and how to schedule posts without publishing something by mistake. It ends with what the connection can access and how to remove it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to add sign-up forms and emails to the same chat.

## Key takeaways

- You need a Metricool account and an AI app that can connect to outside tools. No coding is needed for the web versions.
- Most requests only read. In the tool list that Metricool publishes, two tools change something: one schedules a post, and one edits a post that's already scheduled.
- The access you approve is wider than that list. It covers your inbox, ads, reviews and brands, and Metricool compares it to signing in yourself.
- Your plan's limits still apply. On Free, that means 20 posts a month, 30 days of results, and no LinkedIn or X.
- Ask the chat to show you the text, the network and the time first, and only then tell it to schedule the post.

## What you need to connect the Metricool MCP

The connection itself takes a few steps, but it depends on some things being ready beforehand. Check these four first:

- **Log in to Metricool and make sure your networks are connected.** The chat can only see what Metricool sees. If your Instagram account isn't connected there, the chat can't tell you anything about it.
- **Decide which brand to start with.** In Metricool, a brand is one business and its social profiles. If you manage several, begin with your own, so that a mistake while you're learning doesn't affect a client.
- **Ask the person who owns the account.** If it belongs to a client or an employer, get their agreement in writing before you link it to an AI app.
- **Read the AI app's privacy policy.** Metricool suggests this too, because your results and messages will pass through that app.

The last two are easy to skip, because nothing stops you from connecting without them. They matter because the account may contain other people's information, such as private messages from customers, and the owner should know where it goes.

## How to connect the Metricool MCP

Each AI app connects in its own way. Metricool's [help page](https://help.metricool.com/how-to-connect-metricools-mcp-eqp9h) says that choosing the wrong method is a common reason a connection never finishes, so find your app in this table before you start:

| Your app | How it connects |
|---|---|
| Claude | Through Metricool's official connector |
| ChatGPT | Paste the web address, then sign in |
| Cursor, Mistral Vibe, Make, Zapier | Paste the web address, then sign in |
| Claude Code, Gemini CLI | Add it with a command in the terminal |
| n8n | Use a token in the header |

The first two are the simplest to set up, and we explain them below. The last two rows are for people who already work with developer tools or build their own automations. If you aren't sure whether that's you, use Claude or ChatGPT in your browser.

### 1. Connect the Metricool MCP to Claude

Claude has an official Metricool connector, so there's no address to copy:

1. Open your Claude account settings and find the list of connectors.
2. Look for Metricool in that list and connect it.
3. Sign in to Metricool when the browser window opens.
4. Read the permissions, then approve them.

The sign-in happens on Metricool's side, which means that you type your password there and not into the chat.

If you use the Claude desktop app and the connector doesn't work, the help page describes another method called mcp-remote. It needs some technical setup, so try the connector first.

### 2. Connect the Metricool MCP to ChatGPT

In ChatGPT, you add the connection yourself. Metricool's page says that this works with ChatGPT's **Developer mode**, which despite its name doesn't require you to write any code:

1. Turn on Developer mode in ChatGPT's settings.
2. Add `https://ai.metricool.com/mcp` as the address.
3. Sign in to Metricool and grant access.

The screens in ChatGPT change fairly often, so the buttons may not have the names you expect. Metricool has its own guide for ChatGPT, linked from the help page above. Keep it open while you do this.

### 3. Check that the connection works

Before you ask for anything important, ask a question that can't change your account and whose answer you already know:

> Which Metricool brands can you see, and which networks are connected to each one?

If the answer matches your account, the connection works. If a network is missing, connect it in Metricool and ask again. If the chat says that it can't find Metricool at all, open a new conversation and make sure the connector is switched on there.

[![Metricool's homepage, with its planner and results](/assets/blog/tools/metricool.webp)](https://metricool.com/)

## What to ask the Metricool MCP

You can ask for almost anything in your own words, and the chat decides which of Metricool's tools to use. What matters to you is what happens afterward. Some requests only bring back information, and others change what your followers will see. The examples below are divided in that way.

### 1. Requests that only read data

These requests look something up and show it to you. If the answer is wrong or unclear, you can ask again, and nothing in your account has changed. This makes them the best place to start.

> Which three Instagram reels did best last month? Show me the numbers you used.

> When do our followers respond most on Facebook, by day and hour?

> List everything that's scheduled for the next two weeks.

> How did our last ten posts compare with those of the competitors we've added?

> How are our Meta and Google ad campaigns doing this month?

The first example asks for the numbers as well as the answer. It's a good habit with any AI chat. When you can see the figures behind a conclusion, you can check one or two of them in Metricool and decide how far to trust the rest.

### 2. Requests that change your account

These requests have an effect outside the chat, so read them once more before you send them.

> Schedule this post on Instagram for Thursday at 6 pm.

> Move Saturday's post to Sunday morning and make the caption shorter.

> Publish this now on Facebook.

The first two leave you time to correct a mistake, because the post is still waiting in your calendar. The third doesn't. Metricool says that it's up to you whether a post goes out at once or later, so if you write "post it" when you meant "schedule it," your followers may see an unfinished caption. Always include a day and a time.

To see how much of the connection is about reading, we counted the tools in [the list on Metricool's site](https://metricool.com/metricool-mcp-claude/) on December 22, 2026. There were 27, and 25 of them only fetch information. We didn't see one for deleting a post, so plan to do that in Metricool itself. The list is updated from time to time, and Metricool keeps the newest version in its public GitHub project.

## How to schedule social media posts with the Metricool MCP

The safest way to schedule from a chat is to separate the thinking from the action. First you ask questions, then you write the posts, then you check the details, and only at the end do you let the chat change your calendar.

Here is how that works for a made-up example. You run a small climbing gym, and new routes go up on the big wall on Wednesday, March 10. You want people to come to the evening sessions. You have a free Metricool account with Instagram and Facebook connected. The conversation has five steps:

:::steps
title: From a question to a scheduled post
chart | Look at past posts | Only reads
cal | Find a good time | Only reads
pen | Write the drafts | Stays in the chat
list | Check the plan | Only reads
check | Schedule one post | Changes your calendar
:::

**1. Look at what worked before.** Your past posts show what your followers respond to, so start there.

> Look at our Instagram and Facebook posts from the last 30 days. Which two got the most comments, and what do they have in common? Tell me if there isn't enough data to say.

The last sentence is important. An AI chat tends to find a pattern when you ask for one, even if you've only published six posts. Giving it permission to say that it doesn't know makes the answer more reliable.

**2. Ask for the best time.** Ask about your own results, because general advice about posting times comes from accounts that may be nothing like yours.

> Based on our own numbers, what are the two best times to post on Instagram midweek?

**3. Get drafts in the chat.** Now that you know what works and when, ask for the text. Say clearly that nothing should be scheduled yet.

> Write two Instagram captions about new routes going up on March 10. One is for Tuesday, a sneak peek. One is for Wednesday evening, an invite to try them. Friendly, under 60 words, no hashtags in the middle. Don't schedule anything yet.

At this point, the captions only exist in the conversation. This is the moment to correct the wording and add your photo or video, because changes are still easy and nobody else can see them.

**4. Ask it to repeat the plan.** Before you approve anything, have the chat show you exactly what it's going to do.

> Before you schedule, show me a table with the brand, network, date, time, time zone and full text of each post.

Read every column, and look closely at the time zone. It's easy to miss, and a wrong one can publish a morning post in the middle of the night. If you manage several brands, check that column too.

**5. Approve one post.** Start with a single post, so that if something is wrong, it's wrong only once.

> Schedule the Tuesday one. Leave the other for now.

This is the first step that changes your calendar. Open Metricool and look at the post there. If the text, the picture and the time are right, go back to the chat and approve the second one.

The free plan has enough room for this routine. Two posts leave you 18 of the 20 that you can publish in a month, and two a week would use about eight.

## What the Metricool MCP can access

The tool list describes what the chat can do today. The permissions you approve when you connect are broader, and it's worth reading them before you click. Metricool says that a connected AI app can:

- See and manage your brands and their network connections.
- See and download your results and reports.
- See, create and publish posts.
- See and manage inbox messages, comments and Google reviews.
- See and manage ad campaigns on the accounts you've linked.
- Manage your link pages and repeating post lists.
- See files in a Canva or Drive account that you've connected to Metricool.

The help page describes this as full access, similar to signing in directly, and it doesn't mention a read-only setting. In other words, you can't assume that you're only sharing your results, even if results are all you plan to ask about.

For a small business that uses Metricool to plan posts, this may be acceptable. Think about it more carefully in two cases. The first is when you run paid ads through Metricool, because those involve money. The second is when your inbox holds private messages from customers. If either makes you uncomfortable, talk to the person responsible for the account before you connect it.

## How to remove Metricool MCP access

You remove the connection in the place where you made it. In Claude, that's the same list of connectors. In ChatGPT, it's wherever you added the app. Metricool's page also says that you can revoke access from your settings at any time.

It's sensible to disconnect when a project ends or when someone leaves the team. A connection that nobody uses brings you no benefit, and it still has the access described above. If you need it again, you can repeat the setup steps.

## Metricool plans that include the MCP

The MCP is part of every plan, so you don't need to upgrade to use it. However, the chat works within the limits of the plan you have:

| | Free | Starter | Advanced |
|---|---|---|---|
| Price a month, billed monthly | $0 | From $25 | From $67 |
| Works with MCP | Yes | Yes | Yes |
| Posts | 20 a month | Unlimited, within fair use | Unlimited, within fair use |
| How far back results go | 30 days | No limit, X 30 days | No limit, X 30 days |
| LinkedIn | No | Yes | Yes |
| X | No | $10 a month per account | $10 a month per account |

These limits can look like technical faults when you meet them in a chat. If you're on Free and ask for a post on LinkedIn, it won't work, and you may start checking the connection when the cause is the plan. The same is true if you ask about results from three months ago. When a request fails, compare it with this table first.

## Using the Metricool MCP with email and forms

Metricool covers social media, and an event usually needs more than that. For the evening session, the climbing gym also needs a form where people can sign up, and an email to tell its members about it. You can prepare those in the same conversation if you connect a second tool.

[Claritia](/platform/mcp) is our own marketing platform, and it has an MCP server at `https://app.tryclaritia.com/api/mcp`. With both tools connected, you could continue the conversation above like this:

> In Claritia, build a sign-up form for our new-route evening on March 10. Ask for name, email and climbing level. Then draft an email to our members with a link to it.

:::figure plug
:::

The chat already knows the date and the details from your posts, so you don't have to explain the event a second time. The same care applies here as with scheduling. A form can go live with a link that you can share, so read its questions before you pass it on. An email waits until an owner approves it.

There's one limit to know about. Posts and campaigns inside Claritia can't be reached from a chat yet, so in this setup Metricool does the posting. You can try the forms and emails for 30 days, and Claritia costs $49 a month after that. If you only post to social media and never send email, you don't need it, and Metricool alone is enough.

## FAQs about the Metricool MCP

### Is the Metricool MCP free?

Yes, it's included on every Metricool plan, and that covers the free account. You may need a paid plan for the AI app itself, so check what yours allows.

### Do I need to know how to code to use the Metricool MCP?

No, as long as you use the web version of an AI app. The terminal version for Claude Code uses a command that you copy and paste once.

### Can Claude post to Instagram with the Metricool MCP?

Yes, through Metricool. You can ask it to schedule a post or to publish one straight away. Ask to see the final text, date and account first.

### Which social networks can the Metricool MCP see?

Metricool lists Instagram, TikTok, LinkedIn, Facebook, X, YouTube, Pinterest, Threads, Bluesky and Twitch, plus ad results from Meta, Google and TikTok. You'll see the ones that you've connected and that your plan includes.

### Is the Metricool MCP safe?

Metricool says that the connection uses your account's own permissions and that your data isn't stored in the AI model. The AI company has its own rules as well, so read both.

### What is the difference between the Metricool MCP and the API?

The MCP is for talking to an AI chat, and it comes with every plan. The API is for connecting software such as Zapier and Make, and Metricool lists it from the Advanced plan.

## Get started with Claritia

Connect one brand and spend the first week only asking questions. You'll learn which answers about your accounts are right and where the chat guesses, and you'll know that before you let it change your calendar. After that, schedule one post at a time with the five steps above, and keep asking to see the plan first, even when it has been right every time.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** when you're ready for a form and an email to go with those posts.

If you're still choosing a scheduling tool, read our [Metricool vs Buffer](/blog/metricool-vs-buffer) comparison. If you build your own apps, the [Resend MCP guide](/blog/resend-mcp) explains the same kind of connection for email.
