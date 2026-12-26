---
title: Metricool MCP: How to Connect and Use It (2027)
description: Connect Metricool to Claude or ChatGPT, on the free plan too. See the setup steps, which requests only read and which ones post, and how to remove access.
category: Integrations
kind: integration
date: 2027-03-03
---

Metricool's MCP lets you ask Claude or ChatGPT about your social accounts, and schedule posts, without opening Metricool. It works on every Metricool plan, including the free one, and you connect it by adding one web address: `https://ai.metricool.com/mcp`.

**MCP** is a common standard that lets an AI chat work inside another app when you ask it to, a bit like giving the chat a key to one door. This guide shows you how to hand over that key, what the chat can do once it's inside, and how to take the key back.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to add sign-up forms and emails to the same chat.

## Key takeaways

- You'll need a Metricool account and an AI app that can connect to outside tools. No coding is needed for the web versions.
- Most requests only read. In the tool list Metricool publishes, two tools change something: one schedules a post, and one edits a post that's already scheduled.
- The access you approve is wider than that list. It covers your inbox, ads, reviews and brands, and Metricool compares it to signing in yourself.
- Your plan's limits still apply. On Free, that's 20 posts a month, 30 days of results, and no LinkedIn or X.
- A safe habit is to ask for the text, the network and the time first, and only then say "schedule it."

## What do you need to connect the Metricool MCP?

Take two minutes for these, since they prevent most of the trouble people run into.

- **Log in to Metricool and check your networks are connected.** The chat can only see what Metricool sees.
- **Decide which brand you'll start with.** In Metricool, a brand is one business and its social profiles. If you manage several, begin with your own.
- **Ask whoever owns the account.** If it belongs to a client or an employer, get a yes in writing before you link it to an AI app.
- **Read the AI app's privacy policy.** Metricool suggests this too, because your results and messages will pass through that app.

## How to connect the Metricool MCP

Metricool supports a few ways of connecting, and [its help page](https://help.metricool.com/how-to-connect-metricools-mcp-eqp9h) says that picking the wrong one is a common reason a connection never finishes. This table should point you to the right one.

| Your app | How it connects |
|---|---|
| Claude | Through Metricool's official connector |
| ChatGPT | Paste the web address, then sign in |
| Cursor, Mistral Vibe, Make, Zapier | Paste the web address, then sign in |
| Claude Code, Gemini CLI | Add it with a command in the terminal |
| n8n | Use a token in the header |

### 1. Connect the Metricool MCP to Claude

1. Open your Claude account settings and find the list of connectors.
2. Look for Metricool in that list and connect it.
3. Sign in to Metricool when the browser window opens.
4. Read the permissions, then approve them.

If you use the Claude desktop app and the connector doesn't work there, the help page describes a workaround called mcp-remote. It involves a bit of technical setup, so try the connector first.

### 2. Connect the Metricool MCP to ChatGPT

Metricool's page says this works with ChatGPT's **Developer mode**. You turn that on in ChatGPT's settings, add `https://ai.metricool.com/mcp` as the address, sign in to Metricool and grant access. Screens in ChatGPT change fairly often, so keep Metricool's own ChatGPT guide open beside you. It's linked from the help page above.

### 3. Check that the connection works

Start with a question that can't break anything:

> Which Metricool brands can you see, and which networks are connected to each one?

If the answer matches your account, you're ready. If the chat says it can't find Metricool, open a new conversation and make sure the connector is switched on there.

[![Metricool's homepage, with its planner and results](/assets/blog/tools/metricool.webp)](https://metricool.com/)

## What can you ask the Metricool MCP?

We sorted these by what happens afterward, because that's what you'll want to know in the moment.

### 1. Requests that only read data

You can try these freely. The worst outcome is an answer that isn't helpful.

> Which three Instagram reels did best last month? Show me the numbers you used.

> When do our followers respond most on Facebook, by day and hour?

> List everything that's scheduled for the next two weeks.

> How did our last ten posts compare with those of the competitors we've added?

> How are our Meta and Google ad campaigns doing this month?

### 2. Requests that change your account

These have a real effect, so slow down for a moment before each one.

> Schedule this post on Instagram for Thursday at 6 pm.

> Move Saturday's post to Sunday morning and make the caption shorter.

> Publish this now on Facebook.

The last one deserves the most care. Metricool says it's up to you whether a post goes out at once or later, so a hasty "post it" can mean exactly that.

We counted 27 tools in [the list on Metricool's site](https://metricool.com/metricool-mcp-claude/) on December 22, 2026. Twenty-five of them fetch information. We didn't see one for deleting a post, so plan to do that in Metricool itself. The list gets updated, and Metricool keeps the newest version in its public GitHub project.

## How to schedule social media posts with the Metricool MCP

Say you run a small climbing gym. New routes go up on the big wall on Wednesday, March 10, and you want the evening sessions to fill. You have a free Metricool account with Instagram and Facebook connected. Here's a conversation that takes you from question to calendar.

**1. Look back.**

> Look at our Instagram and Facebook posts from the last 30 days. Which two got the most comments, and what do they have in common? Tell me if there isn't enough data to say.

*Reads only.* That last sentence helps, because an AI chat likes to find a pattern even when there are only six posts.

**2. Ask for the best time.**

> Based on our own numbers, what are the two best times to post on Instagram midweek?

*Reads only.*

**3. Get drafts in the chat.**

> Write two Instagram captions about new routes going up on March 10. One is for Tuesday, a sneak peek. One is for Wednesday evening, an invite to try them. Friendly, under 60 words, no hashtags in the middle. Don't schedule anything yet.

*Nothing has happened in Metricool so far.* This is the moment to fix the wording and add your photo or video.

**4. Ask it to repeat back the plan.**

> Before you schedule, show me a table with the brand, network, date, time, time zone and full text of each post.

*Still reads only.* Check the time zone. It's an easy thing to miss, and it can put a morning post in the middle of the night.

**5. Approve one.**

> Schedule the Tuesday one. Leave the other for now.

*This changes your calendar.* Open Metricool and look at the post. If it's right, go back and approve the second.

Two posts leave you 18 of the 20 that Free allows in a month. If you do this every week, you'd use about eight, so there's plenty of room.

## What can the Metricool MCP access?

More than posting, so it's worth reading the list before you click approve. Metricool says a connected AI app can:

- See and manage your brands and their network connections.
- See and download your results and reports.
- See, create and publish posts.
- See and manage inbox messages, comments and Google reviews.
- See and manage ad campaigns on the accounts you've linked.
- Manage your link pages and repeating post lists.
- See files in a Canva or Drive account that you've connected to Metricool.

The help page describes this as full access, similar to signing in directly. It also doesn't mention a read-only setting. If you run paid ads through Metricool, or your inbox holds private customer messages, think about whether you're comfortable with that before you start.

## How to remove Metricool MCP access

Go to the place where you made the connection. In Claude, that's the same connectors list, and in ChatGPT it's wherever you added the app. Metricool's page also says you can revoke access from your settings at any time.

A good rule is to disconnect when a project ends or when someone leaves the team. You can always reconnect in a few minutes.

## Which Metricool plan do you need for the MCP?

| | Free | Starter | Advanced |
|---|---|---|---|
| Price a month, billed monthly | $0 | From $25 | From $67 |
| Works with MCP | Yes | Yes | Yes |
| Posts | 20 a month | Unlimited, within fair use | Unlimited, within fair use |
| How far back results go | 30 days | No limit, X 30 days | No limit, X 30 days |
| LinkedIn | No | Yes | Yes |
| X | No | $10 a month per account | $10 a month per account |

So if the chat tells you it can't post to LinkedIn, your plan may be the reason. It can look like a connection problem, and people sometimes spend an hour fixing something that isn't broken.

## Can you use the Metricool MCP with email and forms?

Yes, and this is where it starts to feel useful for a whole launch. Metricool covers social, so the gym would still need somewhere for people to sign up and an email to tell members about it.

[Claritia](/platform/mcp) has its own MCP server at `https://app.tryclaritia.com/api/mcp`. With both connected, you could follow the conversation above with this:

> In Claritia, build a sign-up form for our new-route evening on March 10. Ask for name, email and climbing level. Then draft an email to our members with a link to it.

:::figure plug
One chat, with a separate connection for each app you approve.
:::

A form can go live with a link you can share, so read its questions before you pass it on. An email waits until an owner approves it. One limit to know: posts and campaigns inside Claritia can't be reached from a chat yet, so in this setup Metricool does the posting. You can try all of this for 30 days, and Claritia is $49 a month from then on.

If you only post to social and never send email, Metricool alone will do nicely.

## FAQs about the Metricool MCP

### Is the Metricool MCP free?

It's included on every plan, and that covers the free account. You may need a paid plan for the AI app itself, so check what yours allows.

### Do I need to know how to code to use the Metricool MCP?

No, as long as you use the web version of an AI app. The terminal version for Claude Code uses a command you copy and paste once.

### Can Claude post to Instagram with the Metricool MCP?

Through Metricool, yes. You can ask it to schedule a post or publish one straight away. Ask to see the final text, date and account first.

### Which social networks can the Metricool MCP see?

Metricool lists Instagram, TikTok, LinkedIn, Facebook, X, YouTube, Pinterest, Threads, Bluesky and Twitch, plus ad results from Meta, Google and TikTok. You'll see the ones you've connected and your plan includes.

### Is the Metricool MCP safe?

Metricool says the connection uses your account's own permissions and that your data isn't stored in the AI model. The AI company has its own rules as well, so read both.

### What is the difference between the Metricool MCP and the API?

The MCP is for talking to an AI chat, and it comes with every plan. The API is for connecting software such as Zapier and Make, and Metricool lists it from the Advanced plan.

## How do you get started with Claritia?

Connect one brand today and spend the first week asking questions only. You'll learn what the chat gets right about your accounts, and where it guesses, before it's allowed to touch your calendar.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** when you're ready for a form and an email to go with those posts.

Still choosing a scheduler? Our [Metricool vs Buffer](/blog/metricool-vs-buffer) comparison may help. And if you build your own apps, the [Resend MCP guide](/blog/resend-mcp) does the same job for email. Go at your own pace, and keep that "show me first" habit even once it all feels easy.
