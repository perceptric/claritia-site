---
title: Resend MCP: How to Connect and Use It (2027)
description: Connect Resend to Claude, Cursor or Claude Code, then find a missing email in five messages. Includes what it can send or delete, and how to stay in control.
category: Integrations
kind: integration
date: 2027-03-03
---

The Resend MCP server connects your Resend account to an AI app such as Claude or Cursor. Once it's connected, you can ask the AI to find out why an email failed, build a template or send a message, and it does the work in Resend while you stay in the chat.

**MCP** stands for Model Context Protocol. It's a standard way to give an AI chat a set of tools inside another product. Without it, an AI can only tell you where to look in Resend. With it, the AI can look for you and act on what it finds. Resend runs its server at `https://mcp.resend.com/mcp`, and most people can connect with a normal sign-in.

The same access that makes it useful also means you have to be careful. Through the chat, the AI can send email to real people and delete parts of your account. This guide shows how to connect the server, what each of its tools can do, and how to use it on a real problem, which is finding an email that a customer never received. It then covers the habits that keep you in control.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if a marketer on your team needs the same kind of help with forms and newsletters.

## Key takeaways

- There are two versions. The hosted one signs you in through the browser, and the local one runs on your computer with an API key. Most people should use the hosted one.
- In Claude, Resend is in the connector directory. In other apps, you add the server address yourself.
- It reaches nearly everything in your account: emails, contacts, broadcasts, automations, domains and API keys.
- Emails sent from a chat are real, and they count toward your plan. The free plan allows 100 a day.
- Resend's page doesn't describe a read-only setting or an approval step, so the way you write your requests is your main protection.

The details here come from [Resend's MCP page](https://resend.com/docs/mcp-server), which we read on December 22, 2026.

## Which Resend MCP server should you use, hosted or local?

Use the hosted server unless you have a reason not to. Resend runs it for you, so you don't have to install anything, and there is no API key saved in a file on your computer. The local version does the same kind of work, but you run it and look after it yourself.

| | Hosted | Local |
|---|---|---|
| Address or package | `https://mcp.resend.com/mcp` | `resend-mcp`, run with npx |
| How you sign in | Browser, through OAuth | An API key you create |
| Good for | Claude, Cursor and most everyday use | Running the code yourself |
| You'll also need | A Resend account | Node, and a verified domain |

The main difference is in how you sign in. **OAuth** is the screen that says an app would like to access your account and asks you to approve it. You've probably seen it when signing in to one service with another. The AI app gets permission to use Resend, and it never sees your password.

An API key works differently. It's a long string of characters, and anyone who has it can use your account as far as that key allows. That's why it needs to be stored as carefully as a password, and why the hosted version is safer for most people.

There is one case in between. If your AI tool runs on a server, there's no browser in which to sign in. You can then use the hosted address and send an API key along with it, as the Claude Code example below shows.

## How to connect the Resend MCP

The steps depend on which AI app you use. Find yours below, and then do the check in step 4, whichever app it is.

### 1. Claude

Resend is in Claude's connector directory, so you can connect it there in one click. This also installs Resend's **skills**. A skill is a set of written instructions that teaches the AI how to do something well, and these ones cover good email practice. The tools let Claude work in Resend, and the skills help it make better choices while it does.

If you'd like the tools without the skills, add the server by hand:

1. Open **Settings**, then **Connectors**.
2. Choose **Add custom connector**.
3. Paste `https://mcp.resend.com/mcp`.
4. Sign in to Resend in the window that opens, and approve the access.

### 2. Claude Code

For a machine without a browser, Resend gives this command. Replace the last part with your own key:

> `claude mcp add --transport http resend https://mcp.resend.com/mcp --header "Authorization: Bearer re_xxxxxxxxx"`

The key is now part of a command, which makes it easy to share by accident. Keep it out of screenshots, and don't save the command in a project that other people can open. It also helps to create a new key only for this purpose, so that you can delete it later without affecting your app.

### 3. Cursor and other apps

Resend's page has a tab for Cursor, Codex, Copilot, Gemini CLI, Zed, Warp and several more. Each app stores its connections in a slightly different format, so copy the text from the tab for your own app. If your app isn't there, look for a setting that adds a remote MCP server. Any app that supports those should be able to use the hosted address.

[![Resend's homepage, an email service for developers](/assets/blog/tools/resend.webp)](https://resend.com/)

### 4. Check that the connection works

Your first request should be one that can't change anything, so that a mistake has no consequences. This one is a good choice:

> List my Resend domains and tell me whether each one is verified. Don't change anything.

If the answer shows your own domains, the connection works. The answer is useful in itself, too. A domain has to be verified before you can rely on it for sending, so if one of yours isn't, fix that before you do anything else.

## What can the Resend MCP do?

Resend describes the server as access to its full platform. In practice, that means the AI can do most of what you can do when you're signed in. It's a long list of tools, and the names alone don't tell you which ones need care, so we've sorted them by what could go wrong:

| It can | Examples | How careful to be |
|---|---|---|
| **Look** | Sent and received emails, request logs, domains, contacts, automation runs | Low risk, though logs can hold customer details |
| **Build** | Templates, broadcasts, segments, automations, contact imports from a CSV | Check the draft before it's used |
| **Send** | Single emails, batches, broadcasts, inbox replies, events | Read every address first |
| **Remove** | Contacts, templates, broadcasts, automations, domains, API keys | Ask for a list, then do it yourself in Resend |

The order of the rows is also a good order for getting used to the server. Spend your first week with the first row. Looking things up is where the connection saves the most effort, and nothing you ask for there can reach a customer. Building comes next, because a draft stays a draft until someone uses it.

Two items in the table are less obvious than the rest.

The first is **events**. An event tells Resend that something happened to a contact, such as "trial ended." It sounds like a note in a record, but an event can start an automation, and that automation can send an email. If you ask the AI to "send a test event" for a real contact, that person may receive a real message.

The second is **logs**. A request log includes the full text of what your app sent and what Resend answered. You need that detail to fix a problem, but it also contains customer names and addresses, which then pass through your AI app. If your company has rules about where customer data may go, check them before you ask for logs.

## How to find a missing email with the Resend MCP

A customer writes that an email never arrived. It's a common support question, and it takes time to answer by hand, because the explanation could be in the list of emails, in the logs or in your own app. This is how you could work through it from the chat.

The example is made up. You run a small app for booking squash courts, and it's on Resend's free plan. Dana writes that she paid for a court on Tuesday and didn't get a confirmation.

### Message 1: look for the email

Start with the simplest question, which is whether the email was sent:

> Find emails sent to dana@example.com since Monday. Show the subject, the time and the status of each. Read only.

Suppose the answer shows her welcome email and nothing about the booking. This already rules out several explanations. If the confirmation had bounced or gone to spam, it would still be in the list, because Resend would have sent it. It isn't there, so it never left, and the problem is between your app and Resend.

### Message 2: read the logs

Every time your app asks Resend to send an email, the request is recorded, including the ones Resend refuses. So the next step is to look at the requests from that evening:

> Look at the API request logs for Tuesday evening. Were any send requests refused? Show me the error and how many there were.

Suppose there were 14 refused requests after 7 pm, because the account had already sent 100 emails that day. That is the daily limit on the free plan. [Resend doesn't try again](https://resend.com/docs/knowledge-base/account-quotas-and-limits) with a request it has refused, so those emails are gone unless your app sends them again.

### Message 3: find out who else is affected

You now know that Dana isn't the only one. Thirteen other emails failed for the same reason, and those people may not have written to you:

> From those refused requests, list the booking confirmations and the address each was meant for. Put them in a table. Don't send anything.

The answer could begin like this:

:::board
title: Confirmations that didn't go out on Tuesday
columns: Meant for | Booking | Status
dana@example.com | Court 2, Tuesday | -Refused
sam@example.com | Court 1, Thursday | -Refused
lee@example.com | Court 3, Thursday | -Refused
pop: search | 14 people, one cause | The daily limit was reached
:::

This is the most valuable step of the five. One support message has shown you 14 people who paid and heard nothing, and you can help all of them before the others notice. Compare the table with the bookings in your own app before you rely on it. An AI can miss a row or misread one, and your own records tell you who really paid.

### Message 4: send one test to yourself

So far, every request has only looked at things. The next one sends an email, so the first copy should go to you:

> Send the booking confirmation to me@example.com only, using Tuesday's details for court 2. Show me the final text before you send it.

Open it on your phone, where most people will read it, and check the date, the court and the links. A wrong time in a confirmation would be worse for Dana than no confirmation.

### Message 5: send the rest, one step at a time

When the test looks right, send Dana's and stop there:

> Send Dana's confirmation now. Then stop, so I can check it before the other 13.

This one reaches a customer. Look at it in Resend, make sure that it went to the right address with the right details, and then approve the others. Sending them all at once would save a minute, but if something were wrong, 14 people would get the mistake.

### Fix the cause

The customers now have their confirmations, but the same thing will happen on the next busy evening. You have two ways to prevent it. You can move to a paid plan, which starts at $20 a month and has no daily limit. Or you can change your app so that it keeps a refused email and tries again later. For booking confirmations, the paid plan is the better answer, because people expect them within minutes. Our [Resend pricing guide](/blog/resend-pricing) explains what each plan includes and what happens at its limits.

## How to use the Resend MCP safely

The example above follows a few habits that are worth keeping for every request. They matter because we found no read-only setting on Resend's page, so you should assume that the server will do whatever the AI asks of it.

**Say what the AI may not do.** An AI tries to be helpful, and if it finds a missing email, it may offer to send it, or simply do so. "Read only" or "don't send anything" at the end of a request tells it where to stop. Add it whenever you only want information.

**Write the full address.** "Send it to me" leaves the AI to work out who you are, and it may pick the wrong contact. A complete email address can't be misunderstood.

**Ask for a number before you write to a group.** A segment may contain more people than you remember. Ask "How many contacts are in this segment?" first, and if the answer is 4,000 when you expected 40, you've avoided a serious mistake.

**Read what your AI app shows you before it acts.** Many apps display each action and wait for you to accept it. After the tenth time, it's tempting to click without reading. That screen is the last check before an email goes out, so read it every time.

**Delete things yourself.** If a domain or an API key is removed, your app may stop sending email for everyone. Ask the AI for a list of what looks unused, and then remove those items by hand in Resend.

There is one more risk to know about if you use Resend's inboxes. When the AI reads incoming email, it reads text written by strangers, and a message could contain instructions that are meant for the AI and not for you. Ask it for summaries of your inbox, and don't let it carry out what a message asks for.

## How much does the Resend MCP cost?

Resend's page doesn't list a charge for the MCP server. You pay for the emails you send through it, at the same rates as any others:

- App emails are free up to 3,000 a month and 100 a day.
- Newsletters, which Resend calls broadcasts, are free for up to 1,000 contacts.
- Every address in To, CC and BCC counts as one email.

The last rule is easy to forget while you're testing. A test that goes to you and three teammates uses four emails. On the free plan, a few rounds of testing in one day take a noticeable part of the 100, and your app needs the same 100 for its customers.

## How to remove the Resend MCP connection

You may want to disconnect the server when someone leaves the team or when you stop using an AI app. The page we read doesn't explain how, but the two ways of signing in suggest what to do.

If you signed in through the browser, open the list of connectors in your AI app and disconnect Resend there. If you used an API key, delete that key in Resend. Everything that uses the key stops working at that moment, and this is why each tool should have a key of its own. If your app and your AI chat share one, you can't switch off the second without the first.

To be certain that an old connection no longer has access, ask Resend's support to confirm it.

## Resend MCP vs Claritia MCP

The Resend server is most useful to a person who knows how email works on the technical side: domains, logs and requests. A marketer on the same team usually has different questions. They want to make a sign-up form, write a newsletter, or find out how last week's email did.

[Claritia](/platform/mcp), our own marketing platform, has an MCP server for that kind of work. From Claude, ChatGPT or Cursor, you can build a form, read its answers, write an email and see its results.

![Cursor connected to Claritia, answering a question about how Tuesday's email did](/assets/blog/ui/ui-mcp-results.webp)

Of the five jobs in this table, the only one that both can do is writing a newsletter:

| You want to | Resend MCP | Claritia MCP |
|---|---|---|
| Find out why a receipt failed | Yes | No, check the email log in Claritia |
| Manage domains and API keys | Yes | No |
| Build a form and read answers | No | Yes |
| Write a newsletter | Yes | Yes |
| Make sure a person approves a send | Up to you and your AI app | An owner has to say yes |

The last row is the biggest difference in daily use. In Claritia, an email that was written from a chat waits until an owner of the workspace approves it, so a badly worded request can't reach your customers by itself.

The address is `https://app.tryclaritia.com/api/mcp`, and plans start at $49 a month. If you only send receipts and sign-in codes, stay with Resend, because it does that job well for less.

## FAQs about the Resend MCP

### Is the Resend MCP server free?

We didn't see a charge for it. The emails you send through it count toward your plan as usual.

### Can the Resend MCP send marketing emails?

Yes. It can create, schedule and send broadcasts, and manage the contacts and segments they go to. Ask how many people are in the segment before you approve one.

### Do I need a verified domain for the Resend MCP?

The local version asks for one. You'll want one with the hosted version too before you email customers. To check yours, ask the chat to list your domains.

### Can the Resend MCP receive and answer emails?

Yes, if you use Resend's inboxes. It can read and search messages, save drafts and send replies.

### What are Resend skills?

They're sets of instructions that go with the tools and cover subjects such as reaching the inbox and checking webhooks. The one-click connector in Claude installs both.

### Why does the Resend MCP keep asking for a sender address?

On the local version, this happens when no default sender is set. You can add one with the `--sender` option or the `SENDER_EMAIL_ADDRESS` setting.

## Get started with Claritia

Connect the hosted server and ask it to list your domains. Once that works, use it only for looking things up until you know how it answers, and add sending later, with one address at a time. The next time a customer says that an email didn't arrive, the first three messages in this guide should tell you why.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** and send your marketer the link, so they can build their own forms and emails while you look after the app.

If you'd like to manage social posts from a chat as well, read our [Metricool MCP guide](/blog/metricool-mcp).
