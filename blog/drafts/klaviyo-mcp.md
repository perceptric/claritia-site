---
title: Klaviyo MCP: What It Does and How to Connect It (2027)
description: Set up Klaviyo MCP in Claude or ChatGPT, start in read-only mode, and see how a tea shop checks its welcome flow. Includes a comparison with three others.
category: Integrations
kind: integration
date: 2027-06-30
---

Klaviyo's MCP server connects your Klaviyo account to an AI chat such as Claude or ChatGPT. Once it's connected, you can ask questions about your emails, automations and customers in plain language, and have the chat create campaigns and templates in your account. You connect it by signing in, and you don't need to write any code.

**MCP** stands for Model Context Protocol. It's a standard that lets an AI chat work with another app on your behalf. Without it, you'd have to export a report from Klaviyo, paste it into the chat and repeat that every time the numbers change. With it, the chat can look up the current numbers itself.

The convenience comes with a responsibility. Klaviyo holds your customer list, so the chat can see personal details, and with full access it can also change them. For this reason, we suggest that you begin with the read-only version and use it for a few weeks before you allow any changes.

This guide explains what the connection can do, how to set it up in each app, and how to use it to find a problem in an automated email. It then covers the parts that need care: write access, customer data and how to disconnect it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to do the same with sign-up forms and launch emails.

## Key takeaways

- The server address is `https://mcp.klaviyo.com/mcp`, with no slash at the end. Claude and ChatGPT also have ready-made Klaviyo apps.
- You need to be an Owner, Admin or Manager in Klaviyo, or have a custom role that includes Integrations.
- It can read reports and create campaigns, templates and segments. It can also change customer profiles and unsubscribe people.
- There is a read-only mode, but you only get it by adding Klaviyo as a custom connector.
- Customer emails, phone numbers and order history can pass to the AI company, under your own agreement with it.

The details in this guide come from [Klaviyo's setup guide](https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server) and its [help page for Claude](https://help.klaviyo.com/hc/en-us/articles/51798102561435), read on December 22, 2026.

## What you can do with Klaviyo MCP

The tasks fall into two groups. Some only read information, so nothing in your account changes. Others create or edit something. Keep the two apart in your mind, because a mistake in the first group costs you a wrong answer, and a mistake in the second can affect your customers.

| Job | Something you could ask | Changes your account? |
|---|---|---|
| Campaign results | "Compare our last five campaigns by revenue" | No |
| Flow results | "How is our abandoned cart flow doing this month?" | No |
| Segments | "What are the rules behind our VIP segment?" | No |
| Look someone up | "Is this customer subscribed to email?" | No |
| Templates | "Build a template for our autumn blends" | Yes, adds a template |
| Campaigns | "Create a campaign using that template" | Yes, adds a campaign |
| Profiles | "Set the favorite tea to oolong for this person" | Yes, edits a customer |
| Subscriptions | "Unsubscribe these four people" | Yes, and it affects who hears from you |

Two of Klaviyo's own terms appear in the table. A **flow** is a series of emails that sends itself after something happens, such as a welcome series or a cart reminder. A **profile** is the record of one person.

The first four rows are where most people will get the most use from it. A question like "How is our abandoned cart flow doing this month?" normally means opening the right report, choosing the dates and comparing the columns. In the chat, you ask it in one sentence and can follow up with another question about the answer.

One thing isn't in the table, which is sending. The two pages describe creating campaigns that people then "review and ship," and they don't say that the chat can send one. Plan to do that last step in Klaviyo. It's a good place for it in any case, because you see the finished email and the audience before it goes out.

## What you need to connect Klaviyo MCP

Most problems with the connection come from permissions, so check these points before you start:

- **Your role in Klaviyo.** If you can't open Integrations in your account, you won't be able to connect. Ask an Admin for help.
- **Whether your company has connected before.** If this is the first time, an Admin may need to approve the app in Integrations before anyone else can sign in.
- **Your custom profile fields.** Some stores save sensitive details in these, such as health notes or birthdays, and forget about them. The chat may be able to read them, so look through the list and remove what you don't need.
- **When you last connected.** On December 17, 2026, Klaviyo moved to a separate sign-in for each person, and older connections stopped working. If yours is from before that date, you'll have to reconnect once.

## How to connect Klaviyo to Claude

There are two ways to do it. The first gives read-only access and takes about two minutes longer. The second is faster and gives full access. We suggest the first, because it lets you learn how reliable the answers are while nothing can go wrong in your account.

### 1. Connect with read-only access

In this mode, every tool that could change your account is switched off. You get it by adding a short setting to the end of the server address.

1. In Claude, open **Settings**, then **Connectors**.
2. Choose **Add custom connector** and name it "Klaviyo read-only."
3. Paste this address:

> `https://mcp.klaviyo.com/mcp?read-only=true`

4. Select **Add**, then **Connect**.
5. Approve the request, sign in to Klaviyo and check that the right account is showing.
6. Read the permissions and choose **Allow**.
7. In a new chat, open the **+** menu, go to **Connectors**, and switch on this one.

The last step is easy to miss. Adding a connector doesn't turn it on in every conversation, so if Claude says it can't see your Klaviyo account, check the **+** menu first.

Klaviyo's guide lists custom connectors for Claude's Pro, Max, Team and Enterprise plans.

### 2. Connect with full access

Go to **Settings**, then **Connectors**, then **Browse Connectors**. Search for Klaviyo, connect, sign in and allow access.

There's no address to paste here, and that is also the drawback. The read-only setting is part of the address, so you can't add it to the listed version. If you connect this way, the chat can make changes from the first day.

[![Klaviyo's homepage](/assets/blog/tools/klaviyo.webp)](https://www.klaviyo.com/)

## How to connect Klaviyo to ChatGPT

ChatGPT offers the same choice. If you have one store and don't need the read-only mode, use the Klaviyo app inside ChatGPT, which is the simplest way.

For read-only access or for several stores, add the server yourself. In ChatGPT, open **Settings**, then **Apps**, and turn on **Developer mode** under **Advanced settings**. Then choose **Create app** and fill in the form:

- **Name:** Klaviyo, plus the store's name if you have more than one.
- **MCP Server URL:** the read-only address from the Claude section above.
- **Authentication:** OAuth, which means that you sign in to Klaviyo and approve the connection.

Tick the box to say that you understand, select **Create**, then approve and allow. When you start a new chat, press **+**, then **More**, and choose Klaviyo.

## How to connect Klaviyo MCP to Claude Code and Cursor

This part is for people who work in a code editor or a terminal. For Claude Code, run the following line once in your terminal, start Claude Code, then type `/mcp` to sign in:

> `claude mcp add --transport http klaviyo https://mcp.klaviyo.com/mcp`

This address gives full access. The read-only version is the longer one from the Claude section above, which ends in `?read-only=true`.

Klaviyo's guide also covers Cursor, VS Code and Codex, each with a short piece of text to paste. An AI chat has to choose from all the tools a server offers, and a long list can lead it to the wrong one. If that happens, add `core-tools-only=true` to the address, which reduces the number of tools to about 30.

## How to check a Klaviyo flow with MCP

The setup is only useful if you know what to ask. This example shows how to go from a vague concern to a specific cause, using an online tea shop with illustrative details.

The shop has 2,500 active profiles, and new subscribers get three welcome emails over ten days. Sales from the flow seem lower than they were in April. The owner's first idea is to rewrite all three emails, but that would be a lot of work, and she doesn't know yet whether the text is the problem. She connects Claude in read-only mode and looks for the cause first.

### Step 1. Get the facts

The first question asks for numbers and nothing else:

> Pull the report for our Welcome Series flow for April, May and June. For each email, show how many people received it, the open rate, click rate and revenue. Name the flow and the exact dates you used.

The last sentence is Klaviyo's own advice. An account can contain several flows with similar names, and "last month" can be read in more than one way. When the answer includes the name and the dates, she can open the same report in Klaviyo and compare two of the numbers. If they match, she can use the rest with more confidence.

### Step 2. Look for the drop

Next, she asks where the change happened:

> Which of the three emails changed most between April and June? Tell me what you can see in the data, and separately, what you're guessing.

An AI chat tends to offer an explanation even when the data doesn't contain one, and it can sound equally sure of both. Asking it to separate the two keeps them apart. Suppose it reports that the click rate of email two went from 5% to 2%, and guesses that the discount code is the reason. The first part can be checked in the report. The second is only an idea, and acting on it now would be too early.

### Step 3. Read the email

She now knows which of the three emails to look at, so she asks for its content:

> Show me the template for email two. List every link and where it goes.

Suppose one of the links points to a summer sampler that the shop stopped selling in May. That is a likely cause. The email offers something customers can no longer buy, so they have less reason to click, and the ones who do can't order. A rewrite of all three emails could easily have kept the same link.

### Step 4. Make the fix

In read-only mode the chat can't change the template, so she opens Klaviyo and replaces the link by hand. It's a small change, and she knows exactly what was changed and when.

:::figure measure
:::

Two weeks later, she can ask the first question again for the days since the fix, and see whether the click rate has recovered. If you do want to rewrite your own series at some point, our [welcome email examples](/blog/welcome-email) are a good starting point.

## How to give Klaviyo MCP write access

After a few weeks you'll have a sense of when the answers are reliable. You may then want the chat to do some of the work as well, such as creating a draft campaign from an existing template.

Add a second connector without `read-only=true` in the address, and keep the first one. In each chat, you then choose which of the two to switch on. For questions, use the read-only one, so that a badly worded request can't change anything. Use the other only when you intend to make a change.

With write access, the way you ask becomes more important. The most useful habit is to have the chat describe the change and wait for your answer before it acts:

> Create a draft campaign for our autumn blends using the "Seasonal" template. Before you make it, tell me the audience, the subject line and the template name. Wait for my yes.

For changes to customers, ask how many people are affected. If you expected 12 and the chat says 1,200, you've found the mistake in time:

> Before you update any profiles, tell me how many will change and show me three examples.

Finally, add this line to every request in which the chat could touch your list:

> Don't subscribe anyone to anything.

Adding someone to marketing without their agreement can annoy them, and it may break the law where they live. It's also hard to undo once the first email has been sent, so subscribe people by hand.

## Data AI can see through Klaviyo MCP

When you approve the connection, you see a long list of permissions. It includes reading and changing campaigns, flows, profiles, lists, segments and subscriptions. Klaviyo explains that a permission doesn't mean that the chat has a tool for every matching action. It's still safer to treat the connection as wide access, because the list describes what you've agreed to.

The answers can contain personal details. If you ask about one customer, their email address, phone number and orders may be part of the reply, and at that point the data has left Klaviyo. Klaviyo says that once data reaches Claude, it's covered by your agreement with Anthropic, the company behind Claude. Check the privacy terms of the plan you use. If you sell to people in Europe, also ask the person who is responsible for your privacy policy, because it may need to mention this.

You can limit what the chat has access to by adding settings to the address:

| Add this to the address | What it does |
|---|---|
| `read-only=true` | Turns off tools that change anything |
| `disable-tools-with-user-generated-content=true` | Turns off certain tools that read text written by customers |
| `toolsets=campaigns:read` | Keeps only the tools for the areas you list |

Put `?` before the first setting and `&` between the others.

The second setting protects you from a risk that is less obvious. A product review or a profile field contains text that a stranger wrote. Someone could write a sentence there that looks like an instruction, and an AI that reads it might follow it. If you don't need the chat to read reviews, there's no reason to take that risk.

## How to check Klaviyo MCP activity and disconnect it

If several people use the connection, or if something in the account has changed and nobody knows why, you'll want to see what the connected app did. In Klaviyo, select your account name, then go to **Settings**, **General**, **API keys**, **View developer tools** and **Logs**. The Source filter lets you choose the connected app.

Klaviyo says that these logs aren't complete and that they don't show which person connected. They can tell you that a change came from the app, but not who asked for it. In a team, it helps to agree that anyone who makes a change through the chat writes it down.

The pages we read don't explain how to disconnect. In most AI apps, you can remove a connector on the same screen where you added it. For the Klaviyo side, look in Integrations, or ask its support team to confirm that access has ended. Do this whenever someone who had the connection leaves the company.

## Klaviyo MCP vs other MCP servers

An MCP server gives a chat access to one product, so the choice between them is really a choice of what you want to work on. These are the four we've read about in detail:

| | Klaviyo | Metricool | Resend | Claritia |
|---|---|---|---|---|
| Mostly for | Store emails and customer data | Social posts and results | App emails, run by a developer | Forms and marketing emails |
| Read results | Yes | Yes | Yes | Yes |
| Build emails | Yes | No | Yes | Yes |
| Build forms | Not described | No | No | Yes |
| Schedule social posts | Not described | Yes | No | No, posts stay in Claritia |
| Send from the chat | Not described | Publishes posts | Yes | Schedules, once an owner approves |
| Read-only setting | Yes, custom connector | Not described | Not described | Not described |

You can connect more than one at a time, so a store could ask about its emails through Klaviyo and its posts through Metricool in the same conversation. Klaviyo stands out for its read-only setting, which none of the other three describe, and that includes our own. For a tool that holds customer data, it's the most useful row in the table.

We have separate guides to [Metricool's MCP](/blog/metricool-mcp) and [Resend's MCP](/blog/resend-mcp).

## When to use Claritia instead of Klaviyo

If your store depends on Klaviyo's flows and predictions, stay with it. It knows what each shopper bought, and that is hard to replace.

Some of a store's marketing doesn't start from an order, however. When the tea shop hosts a tasting, it needs a sign-up form, a confirmation and an email to the guests, and the people who come may never have bought anything online. [Claritia](/platform/mcp), our own product, is made for this kind of work. From Claude, the shop could ask for the form, and then for an email to the people who filled it in. The email waits until an owner has checked the audience and the send time and approved it:

![Claritia asking an owner to approve an email, with the audience and send time listed](/assets/blog/ui/ui-ai-approval.webp)

The two can also work together. On the Growth plan, a Claritia form can [pass new sign-ups to Klaviyo](/integrations/klaviyo), so the guests from the tasting join the welcome flow from the example above. Claritia costs $49 a month in addition to what you pay for Klaviyo. It's worth that if you hold events or launches regularly, and probably not for one tasting a year.

## FAQs about Klaviyo MCP

### Is Klaviyo's MCP server free?

We didn't see a separate charge on the pages we read. You need a Klaviyo account and an AI app that allows connectors. Our [Klaviyo pricing guide](/blog/klaviyo-pricing) covers the plans.

### Can Claude send a Klaviyo campaign?

The pages describe creating campaigns and assigning templates, with a person reviewing them afterward. They don't mention sending, so do that step in Klaviyo.

### Why won't Klaviyo MCP connect?

Check whether there's a slash at the end of the address, and remove it. Then check your role in Klaviyo. If your company hasn't used the connection before, ask an Admin to approve the app.

### Can you connect more than one Klaviyo store to MCP?

Yes. Add one custom connector for each store and give each a clear name, so that you never edit the wrong one. In Claude, Klaviyo also asks you to put the store's name in the address, such as `?company=tea-shop`.

### Is Klaviyo MCP accurate?

It reads from your account, but the AI can still misread a question or a number. Klaviyo says so itself, and suggests that a person reviews anything you plan to act on. Compare a figure or two with the report in Klaviyo before you make a decision.

### Can you choose which AI apps connect to Klaviyo?

Klaviyo says there's no setting for that at the moment. Agree on a short list of apps as a team and write it down.

## Get started with Claritia

Begin with the read-only connector and ask about one flow that you already know well. Because you know what the numbers should look like, you can tell at once whether the answer is right, and you'll learn how much to rely on the chat before you ask about something you can't check so easily.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** when your next tasting, launch or sale needs its own form.

To see how this fits into the rest of your work, read what changes when [ChatGPT is connected to your marketing tools](/blog/chatgpt-for-marketing).
