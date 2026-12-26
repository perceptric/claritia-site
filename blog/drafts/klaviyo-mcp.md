---
title: Klaviyo MCP: What It Does and How to Connect It (2027)
description: Set up Klaviyo MCP in Claude or ChatGPT, start in read-only mode, and see how a tea shop checks its welcome flow. Includes a comparison with three others.
category: Integrations
kind: integration
date: 2027-06-30
---

Klaviyo's MCP server lets you ask Claude or ChatGPT about your store's emails, flows and customers, and have it build campaigns and templates in your account. You connect it by signing in, with no code, and there's a read-only version that we'd suggest for your first few weeks.

**MCP** is short for Model Context Protocol. It's a standard that lets an AI chat work with another app on your behalf. In this case the app holds your customer list, so we'll cover what the chat can see and change as carefully as how to plug it in.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to do the same with sign-up forms and launch emails.

## Key takeaways

- The server address is `https://mcp.klaviyo.com/mcp`, with no slash at the end. Claude and ChatGPT also have ready-made Klaviyo apps.
- You need to be an Owner, Admin or Manager in Klaviyo, or have a custom role that includes Integrations.
- It can read reports and build campaigns, templates and segments. It can also change customer profiles and unsubscribe people.
- A read-only mode exists, and you only get it by adding Klaviyo as a custom connector.
- Customer emails, phone numbers and order history can pass to the AI company, under your own agreement with it.

These details come from [Klaviyo's setup guide](https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server) and its [help page for Claude](https://help.klaviyo.com/hc/en-us/articles/51798102561435), read on December 22, 2026.

## What can you do with Klaviyo MCP?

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

A **flow** is Klaviyo's word for a series that sends itself, such as a welcome or a cart reminder. A **profile** is one person's record.

You might be wondering whether it can press send. The two pages describe creating campaigns that people then "review and ship," and they don't say the chat can send one. We'd plan on doing that last step in Klaviyo, which is a sensible place for it anyway.

## What do you need to connect Klaviyo MCP?

- **Check your role.** If you can't open Integrations in Klaviyo, ask an Admin for help.
- **Is your company connecting for the first time?** An Admin may need to approve the app in Integrations before anyone else can sign in.
- **Look through your custom profile fields.** Some stores keep surprising things there, such as health notes or a birthday. The chat may be able to read them.
- **Did you connect before December 17, 2026?** Klaviyo moved to a separate sign-in for each person that day, so older connections stopped. You'll need to reconnect once.

## How to connect Klaviyo to Claude

There are two ways, and they suit different moods.

### 1. Connect with read-only access

This takes about two extra minutes. It switches off every tool that could change your account.

1. In Claude, open **Settings**, then **Connectors**.
2. Choose **Add custom connector** and name it "Klaviyo read-only."
3. Paste this address:

> `https://mcp.klaviyo.com/mcp?read-only=true`

4. Select **Add**, then **Connect**.
5. Approve the request, sign in to Klaviyo and check that the right account is showing.
6. Read the permissions and choose **Allow**.
7. In a new chat, open the **+** menu, go to **Connectors**, and switch on this one.

Klaviyo's guide lists custom connectors for Claude's Pro, Max, Team and Enterprise plans.

### 2. Connect with full access

Go to **Settings**, then **Connectors**, then **Browse Connectors**. Search for Klaviyo, connect, sign in and allow access. It's faster, and it comes with full access, because the read-only setting can't be added to the listed version.

[![Klaviyo's homepage](/assets/blog/tools/klaviyo.webp)](https://www.klaviyo.com/)

## How to connect Klaviyo to ChatGPT

If you have one store, use the Klaviyo app inside ChatGPT. It's the simplest route.

For read-only access or several stores, add it yourself. In ChatGPT, open **Settings**, then **Apps**, and turn on **Developer mode** under **Advanced settings**. Then choose **Create app** and fill in the form:

- **Name:** Klaviyo, plus the store's name if you have more than one.
- **MCP Server URL:** the read-only address from above.
- **Authentication:** OAuth, which is the "sign in and approve" kind.

Tick the box to say you understand, select **Create**, then approve and allow. When you start a new chat, press **+**, then **More**, and choose Klaviyo.

## How to connect Klaviyo MCP to Claude Code and Cursor

For Claude Code, run this once in your terminal, start Claude Code, then type `/mcp` to sign in:

> `claude mcp add --transport http klaviyo https://mcp.klaviyo.com/mcp`

Cursor, VS Code and Codex are covered in Klaviyo's guide, each with a short piece of text to paste. If the chat gets muddled by too many tools, adding `core-tools-only=true` to the address cuts them to about 30.

## How to check a Klaviyo flow with MCP

Let's say you run an online tea shop with 2,500 active profiles. New subscribers get three emails over ten days. Sales from the flow feel lower than they did in April, and you'd like to know why before you rewrite anything. You're connected in read-only mode.

**First, get the facts.**

> Pull the report for our Welcome Series flow for April, May and June. For each email, show how many people received it, the open rate, click rate and revenue. Name the flow and the exact dates you used.

Asking for names and dates is Klaviyo's own advice, and it's good advice. It lets you open the same report in Klaviyo and check two of the numbers.

**Next, look for the drop.**

> Which of the three emails changed most between April and June? Tell me what you can see in the data, and separately, what you're guessing.

That second sentence earns its keep. Suppose the chat says email two went from a 5% click rate to 2%, and guesses that the discount code is to blame. The first part is something you can confirm. The second is only a lead.

**Then read the email yourself.**

> Show me the template for email two. List every link and where it goes.

Suppose one of them points to a summer sampler you stopped selling in May. That explains a lot, and no rewrite was needed.

**Finally, make the fix.** In read-only mode the chat can't change the template, so you'd open Klaviyo and swap the link by hand. It takes a minute, and you know precisely what changed.

:::figure measure
Look at the numbers first, then change one thing, so you can tell what helped.
:::

In two weeks, ask the first question again for the days since your fix. If you do decide to refresh the whole series later, our [welcome email examples](/blog/welcome-email) are a good place to borrow from.

## How to give Klaviyo MCP write access

After a few weeks of reading, you may want the chat to save you some clicking. Add a second connector without `read-only=true`, and keep the first. Then you can choose which one to switch on in each chat.

Try these habits with the second one:

> Create a draft campaign for our autumn blends using the "Seasonal" template. Before you make it, tell me the audience, the subject line and the template name. Wait for my yes.

> Before you update any profiles, tell me how many will change and show me three examples.

> Don't subscribe anyone to anything.

Keep that last line in every time. Adding someone to marketing without their agreement can annoy them and may break the law where they live, so it's a job to do by hand.

## What data can AI see through Klaviyo MCP?

When you approve the connection, the list of permissions is long. It includes reading and changing campaigns, flows, profiles, lists, segments and subscriptions. Klaviyo explains that a permission doesn't mean every matching action exists in the chat, but it's still wise to treat it as wide access.

Personal details can be part of the answers. Klaviyo says that once data reaches Claude, it's covered by your agreement with Anthropic, the company behind Claude. So check the privacy terms on your plan. If you sell to people in Europe, ask whoever looks after your privacy policy, too.

You can narrow things in the address you paste:

| Add this to the address | What it does |
|---|---|
| `read-only=true` | Turns off tools that change anything |
| `disable-tools-with-user-generated-content=true` | Turns off certain tools that read text written by customers |
| `toolsets=campaigns:read` | Keeps only the tools for the areas you list |

The middle one guards against a sneaky problem. A review or a profile field could contain words meant to trick the AI into doing something. Put `?` before the first setting and `&` between the others.

## How to check Klaviyo MCP activity and disconnect it

In Klaviyo, select your account name, then go to **Settings**, **General**, **API keys**, **View developer tools** and **Logs**. The Source filter lets you pick the connected app. Klaviyo is upfront that these logs aren't complete, and that they don't show which person connected.

The pages we read don't spell out how to disconnect. In most AI apps you can remove a connector from the same screen where you added it. For the Klaviyo side, look in Integrations, or ask its support team to confirm that access has ended.

## How does Klaviyo MCP compare with other MCP servers?

Each one opens a different door, so the right choice depends on the job. Here are the four we've read up on.

| | Klaviyo | Metricool | Resend | Claritia |
|---|---|---|---|---|
| Mostly for | Store emails and customer data | Social posts and results | App emails, run by a developer | Forms and marketing emails |
| Read results | Yes | Yes | Yes | Yes |
| Build emails | Yes | No | Yes | Yes |
| Build forms | Not described | No | No | Yes |
| Schedule social posts | Not described | Yes | No | No, posts stay in Claritia |
| Send from the chat | Not described | Publishes posts | Yes | Schedules, once an owner approves |
| Read-only setting | Yes, custom connector | Not described | Not described | Not described |

Klaviyo's read-only setting is the best thing in this table, and we'd like to see it everywhere. For the other two, we have separate guides to [Metricool's MCP](/blog/metricool-mcp) and [Resend's MCP](/blog/resend-mcp).

## When should you use Claritia instead of Klaviyo?

If your store runs on Klaviyo's flows and predictions, stay there. Its knowledge of what each shopper bought is hard to match.

[Claritia](/platform/mcp) suits the moments around a launch. Say the tea shop hosts a tasting. From Claude, you could ask Claritia for a sign-up form, then an email to the people who filled it in.

![Claritia asking an owner to approve an email, with the audience and send time listed](/assets/blog/ui/ui-ai-approval.webp)

*Before an email goes out, an owner sees who gets it and when. The café is sample data.*

The two can share the work as well. A Claritia form can [pass new sign-ups to Klaviyo](/integrations/klaviyo), so the people from your tasting land in the welcome flow you've just fixed. Claritia is $49 a month, which is on top of what you pay Klaviyo, so it's worth it only if you hold events or launches often enough.

## FAQs about Klaviyo MCP

### Is Klaviyo's MCP server free?

We didn't see a separate charge on the pages we read. You'll need a Klaviyo account and an AI app that allows connectors. Our [Klaviyo pricing guide](/blog/klaviyo-pricing) covers the plans.

### Can Claude send a Klaviyo campaign?

The pages describe creating campaigns and assigning templates, with a person reviewing them. They don't mention sending, so finish that step in Klaviyo.

### Why won't Klaviyo MCP connect?

Check for a slash at the end of the address and remove it. Then check your role. If your company is new to it, ask an Admin to approve the app.

### Can you connect more than one Klaviyo store to MCP?

Yes. Add one custom connector for each store and give each a clear name, so you never edit the wrong one. In Claude, Klaviyo also asks you to put the store's name in the address, such as `?company=tea-shop`.

### Is Klaviyo MCP accurate?

Trust them after a check. Klaviyo itself says the AI can be wrong, and suggests having a person review anything you'll act on.

### Can you choose which AI apps connect to Klaviyo?

Klaviyo says there's no setting for that at the moment. Agree on a short list as a team, and write it down.

## How do you get started with Claritia?

Set up the read-only connector and ask about one flow that you already know well. You'll be able to tell at once whether the answer is right, and that's a comfortable way to learn how much to rely on it.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** when your next tasting, drop or sale needs its own form.

If you'd like the bigger picture first, read what changes when [ChatGPT is connected to your marketing tools](/blog/chatgpt-for-marketing). Then put the kettle on and ask your first question. You may find a broken link before the tea is ready.
