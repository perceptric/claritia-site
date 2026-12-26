---
title: Resend MCP: How to Connect and Use It (2027)
description: Connect Resend to Claude, Cursor or Claude Code, then find a missing email in five messages. Includes what it can send or delete, and how to stay in control.
category: Integrations
kind: integration
date: 2027-03-03
---

With Resend's MCP server connected, you can ask Claude or Cursor to check why an email failed, build a template or send a message, all from the window you're already coding in. It can send to real people and delete real things too, so this guide spends as much time on the safe way in as on the setup.

**MCP** (Model Context Protocol) gives an AI chat a set of tools inside another app, so it can do things there when you ask. Resend runs a server for it at `https://mcp.resend.com/mcp`, and most people can connect with a normal sign-in.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if a marketer on your team needs the same kind of help with forms and newsletters.

## Key takeaways

- There are two versions. The hosted one signs you in through the browser. The local one runs on your computer with an API key.
- In Claude, Resend is in the connector directory. In other apps you add the server address.
- It reaches nearly everything in your account: emails, contacts, broadcasts, automations, domains and API keys.
- Emails sent from a chat are real, and they count toward your plan. Free allows 100 a day.
- Resend's page doesn't describe a read-only setting or an approval step, so your own habits do that job.

We read [Resend's MCP page](https://resend.com/docs/mcp-server) on December 22, 2026.

## Which Resend MCP server should you use, hosted or local?

Start with hosted unless you have a reason not to. There's nothing to install and no key sitting in a file.

| | Hosted | Local |
|---|---|---|
| Address or package | `https://mcp.resend.com/mcp` | `resend-mcp`, run with npx |
| How you sign in | Browser, through OAuth | An API key you create |
| Good for | Claude, Cursor and most everyday use | Running the code yourself |
| You'll also need | A Resend account | Node, and a verified domain |

**OAuth** is the "sign in and approve" screen you've seen on other sites. It lets the AI app in without ever showing it your password.

There's a middle case as well. If your AI tool runs on a server where no browser can open, you can use the hosted address and pass an API key along with it.

## How to connect the Resend MCP

### 1. Claude

The quickest way is the connector directory, where Resend connects in one click. That also installs Resend's **skills**, which are written instructions that teach Claude good email habits.

If you'd like the tools without the skills, add it by hand:

1. Open **Settings**, then **Connectors**.
2. Choose **Add custom connector**.
3. Paste `https://mcp.resend.com/mcp`.
4. Sign in to Resend in the window that opens, and approve the access.

### 2. Claude Code

For a machine without a browser, Resend gives this command. Replace the last part with your own key.

> `claude mcp add --transport http resend https://mcp.resend.com/mcp --header "Authorization: Bearer re_xxxxxxxxx"`

An API key is as good as a password, so keep it out of screenshots and shared projects.

### 3. Cursor

Resend's page has a tab for Cursor, Codex, Copilot, Gemini CLI, Zed, Warp and several more, each with its own steps. Copy from the tab for your app, because the format differs a little between them. Any app that supports remote MCP servers should be able to use the hosted address.

[![Resend's homepage, an email service for developers](/assets/blog/tools/resend.webp)](https://resend.com/)

### 4. Check that the connection works

Choose something that only looks:

> List my Resend domains and tell me whether each one is verified. Don't change anything.

If you get your own domains back, the connection works.

## What can the Resend MCP do?

Resend describes the server as access to its full platform. Here's how we'd sort its tools by risk.

| It can | Examples | How careful to be |
|---|---|---|
| **Look** | Sent and received emails, request logs, domains, contacts, automation runs | Relaxed, though logs can hold customer details |
| **Build** | Templates, broadcasts, segments, automations, contact imports from a CSV | Check the draft before it's used |
| **Send** | Single emails, batches, broadcasts, inbox replies, events | Read every address first |
| **Remove** | Contacts, templates, broadcasts, automations, domains, API keys | Ask for a list, then do it yourself in Resend |

Two of these deserve a second look.

**Events** sound harmless. An event tells Resend that something happened to a contact, such as "trial ended," and that can start an automation that sends email. So "send a test event" might put a real message in someone's inbox.

**Logs** include the full text of requests and answers. That's great for fixing bugs. It also means customer names and addresses may pass through your AI app, so check your company's rules on that.

## How to find a missing email with the Resend MCP

Imagine you built a small app that books squash courts. It's on Resend's free plan. Dana writes in to say she paid for a court on Tuesday and never got a confirmation. Here's how you could work it out from the chat.

**Message 1: find the email.**

> Find emails sent to dana@example.com since Monday. Show the subject, the time and the status of each. Read only.

Suppose it finds her welcome email and nothing for the booking. So the email didn't bounce. It never left.

**Message 2: read the logs.**

> Look at the API request logs for Tuesday evening. Were any send requests refused? Show me the error and how many there were.

Suppose the answer is 14 refused requests after 7 pm, because the account had already sent 100 emails that day. That's the daily limit on the free plan, and [Resend doesn't retry](https://resend.com/docs/knowledge-base/account-quotas-and-limits) what it refuses.

**Message 3: find out who else is affected.**

> From those refused requests, list the booking confirmations and the address each was meant for. Put them in a table. Don't send anything.

This is the message that turns one support ticket into 14 people you can help. Compare the table with your own bookings before you trust it.

**Message 4: send one test to yourself.**

> Send the booking confirmation to me@example.com only, using Tuesday's details for court 2. Show me the final text before you send it.

*This sends a real email, to you.* Look at it on your phone, and press the links.

**Message 5: send the rest, slowly.**

> Send Dana's confirmation now. Then stop, so I can check it before the other 13.

*This one reaches a customer.* Once Dana's looks right, you can approve the others.

You've still got a cause to fix. You could move to a paid plan, which starts at $20 a month and has no daily limit, or teach your app to try again later. Our [Resend pricing guide](/blog/resend-pricing) has the numbers for each step.

## How to use the Resend MCP safely

- **Begin with "read only" or "don't send."** It sets the tone of the chat, and it's quick to type.
- **Name the exact address.** "Send it to me" leaves room for a guess. A full email address doesn't.
- **Ask for a count before anything goes to a group.** "How many contacts are in this segment?" has saved many a red face.
- **Read the request your AI app shows you.** Many apps display the action before it runs. That screen is your last check, so try not to click through it on autopilot.
- **Keep deletions out of the chat.** Removing a domain or an API key can break your app for everyone. It's worth the extra minute to do it by hand.

It also helps to treat incoming email with some suspicion. If you ask the chat to read your inbox, a stranger's message could contain text that tries to give it orders. Ask for a summary, and don't let it act on what a message says.

## How much does the Resend MCP cost?

Resend's page doesn't list a charge for the MCP server. You pay for what you send, the same as always.

- App emails: free up to 3,000 a month and 100 a day.
- Newsletters, which Resend calls broadcasts: free up to 1,000 contacts.
- Each address in To, CC and BCC counts as one email, so a test sent to three teammates uses three.

## How to remove Resend MCP access

The page we read doesn't cover this, so here's the sensible route. If you signed in through the browser, open the connector list in your AI app and disconnect Resend there. If you used an API key, delete that key in Resend. Anything still using it will stop working, so give each tool its own key and you'll know what you're switching off.

If you want to be sure an old connection is gone, ask Resend's support to confirm.

## How do the Resend MCP and Claritia MCP compare?

Resend is at its best with someone technical nearby. A marketer usually wants to ask for different things: a sign-up form, a newsletter, how last week's email did.

[Claritia](/platform/mcp) has an MCP server for that. From Claude, ChatGPT or Cursor you can build a form, read its answers, write an email and see its results.

![Cursor connected to Claritia, answering a question about how Tuesday's email did](/assets/blog/ui/ui-mcp-results.webp)

*Asking for email results from Cursor. The figures are sample data.*

| You want to | Resend MCP | Claritia MCP |
|---|---|---|
| Find out why a receipt failed | Yes | No, check the email log in Claritia |
| Manage domains and API keys | Yes | No |
| Build a form and read answers | No | Yes |
| Write a newsletter | Yes | Yes |
| Make sure a person approves a send | Up to you and your AI app | An owner has to say yes |

The address is `https://app.tryclaritia.com/api/mcp`. Plans begin at $49 a month, so if all you send is receipts and sign-in codes, stay with Resend. It's a lovely fit for that.

## FAQs about the Resend MCP

### Is the Resend MCP server free?

We didn't see a charge for it. Emails you send through it use your plan's allowance.

### Can the Resend MCP send marketing emails?

Yes. It can create, schedule and send broadcasts, and manage the contacts and segments they go to. Ask for the number of people first.

### Do I need a verified domain for the Resend MCP?

The local version asks for one, and you'll want one in any case before you email customers. You can check yours by asking the chat to list your domains.

### Can the Resend MCP receive and answer emails?

Yes, if you use Resend's inboxes. It can read messages, search them, save drafts and send replies.

### What are Resend skills?

They're sets of instructions that go with the tools, covering things such as landing in the inbox and checking webhooks. The one-click connector in Claude installs both.

### Why does the Resend MCP keep asking for a sender address?

On the local version, that happens when no default is set. You can add one with the `--sender` option or the `SENDER_EMAIL_ADDRESS` setting.

## How do you get started with Claritia?

Connect the hosted server, then ask it the domain question from earlier. If something comes back unverified, you've found your first useful job, because emails from that domain may not be going out at all.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and send your marketer the link, so they can build their own forms while you fix the logs.

For social posts from the same chat, have a look at the [Metricool MCP guide](/blog/metricool-mcp). And if today is the day you finally find out where a missing email went, we hope your own Dana gets her court.
