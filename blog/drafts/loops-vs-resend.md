---
title: Loops vs Resend for SaaS Email (2027)
description: Loops charges by subscriber and Resend by email sent. See which costs less for your SaaS at 8 sizes, how onboarding emails work in each, and who should pick what.
category: Email API
kind: versus
logos: /assets/logos/loops.png, /assets/logos/resend.svg
date: 2027-05-31
---

Pick Loops if your priority is onboarding: a series of emails that reacts to what new users do, edited by anyone on the team. Pick Resend if your priority is the plumbing: sign-in codes, receipts and incoming mail, all handled in code.

On price, the tipping point is about 1,000 subscribers. Below that, Resend usually costs less. Above it, once your app is sending every day, Loops tends to win. We've filled in a grid so you can find your own spot.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if your launches need posts and sign-up pages as well as emails.

## Key takeaways

- [Loops](https://loops.so/pricing) is $49 a month for up to 5,000 subscribed contacts, with every email included.
- [Resend](https://resend.com/pricing) is $20 for 50,000 app emails, plus $40 if you have between 1,000 and 5,000 newsletter contacts.
- Loops gives you visual workflows, experiments and goals. Resend gives you React emails, SMTP and inboxes that receive mail.
- Both have a lasting free plan, and they run out in different ways.
- Keeping Resend for codes and adding Loops for onboarding is a common-sense setup if you've already built on Resend.

Prices were read on December 22, 2026. Both are month to month.

## How much do Loops and Resend cost?

Choose the row for what your app sends and the column for your newsletter size. The grid assumes two newsletters a month.

| App emails a month | 1,000 subscribers | 5,000 subscribers |
|---|---|---|
| 2,000 | Loops $0 · Resend $0 | Loops $49 · **Resend $40** |
| 20,000 | Loops $49 · **Resend $20** | **Loops $49** · Resend $60 |
| 50,000 | Loops $49 · **Resend $20** | **Loops $49** · Resend $60 |
| 100,000 | Loops $49 · **Resend $35** | **Loops $49** · Resend $75 |

The cheaper one is in bold. The differences are small in most boxes, between $9 and $29. For a company with paying customers, an hour of saved work each month matters more than that. So use the grid as a tie-breaker.

Two details sit behind the numbers. The Loops price in the top-left box works because 2,000 app emails and 2,000 newsletters add up to exactly its free limit of 4,000. And Resend's $0 needs your app to stay under 100 emails on every single day.

## How do onboarding emails work in Loops and Resend?

Say you make a scheduling app for dog walkers. A new user signs up on Monday. You'd like to welcome them, nudge them if they haven't added a dog by Wednesday, and stop nudging as soon as they do.

**In Loops,** you draw this on screen. The series starts when a contact is added. A timer waits two days, then a branch checks whether "dog added" is true. A filter can remove people the moment they stop matching, so nobody gets a nudge for something they've done. Your developer's only job is to send the event.

[![Loops' homepage, showing its workflow builder](/assets/blog/tools/loops.webp)](https://loops.so/)

**In Resend,** automations can start when a contact is created or changed, or when your app sends a custom event. You get 10,000 runs before extra ones cost $0.0015 each. For a short welcome series, that's plenty.

If you plan to test and adjust onboarding every month, Loops is the better home for it. Goals and experiments are included on every plan, even Free.

## How do you create emails in Loops and Resend?

Resend is happiest when emails are code. Developers can build them in React, keep them in the same place as the app and review changes like any other. There's a visual editor in the dashboard for templates and newsletters too.

[![The Resend homepage, showing email sent from code](/assets/blog/tools/resend.webp)](https://resend.com/)

Loops is happiest when emails are words. You set your colors and fonts once as a theme, and each email picks them up. A founder, a support person or a marketer can fix a sentence without asking anyone.

Neither is better in general. A good test is to think about the last three times someone wanted to change an email. If the request went to a developer and sat for a week, that's a point for Loops.

## What are the limits of the Loops and Resend free plans?

| | Loops Free | Resend Free |
|---|---|---|
| App emails | Shares 4,000 in any 30 days | 3,000 a month, 100 a day |
| Newsletters | Shares the same 4,000 | Unlimited, to 1,000 contacts |
| Shown in the email | "Powered by Loops" | Nothing listed |
| Likely to break first | The shared total | The daily cap |

Resend's daily limit resets at midnight UTC. A good launch day could reach it by the afternoon, and any sign-in code after that fails. Loops has no daily cap, though a couple of newsletters eat into the emails your app needs.

If you're about to launch in public, it's worth paying for a month of whichever you choose. That's a small price for everyone being able to log in.

## How do Loops and Resend compare for developers?

- **History:** Resend keeps email data for 30 days on every plan. Loops doesn't give a number on its pricing page, so ask.
- **Speed:** Loops sends up to 1,000 emails a second on paid plans. Resend allows ten requests a second, and one batch request can hold 100 emails.
- **At the limit:** Loops queues anything too fast. Resend returns an error that your code should catch and retry.
- **SMTP:** Resend supports it, which helps with older tools that can't call an API. We didn't see it on the Loops pages.
- **Receiving email:** Resend can take in mail and gives you three inboxes. Those messages count toward your monthly number.
- **Your own IP address:** Resend adds one for $30 on its Scale plan. Loops doesn't list one.
- **Several domains:** Resend allows three on Free, ten on Pro and 1,000 on Scale.

For apps where each customer sends from their own domain, that last point alone makes Resend the one to pick.

## Can you use Loops and Resend together?

Yes, and it's a reasonable halfway step. If your sign-in codes already run through Resend and work well, leave them. Then use Loops for onboarding and product news. At a small size that could be $0 plus $49.

Use two subdomains, and send new sign-ups to both. The part to watch is unsubscribes. Someone who opts out in Loops should never get a product update through Resend, so keep all marketing on the Loops side.

If you haven't written any code yet, start with one. You can always split later.

## Is Claritia an alternative to Loops and Resend?

Loops and Resend both stop at the inbox. A new feature usually needs a bit more: a LinkedIn post, a page with a form for early access, a reminder the day before. In a small company, all of that lands on one person.

[Claritia](/solutions/saas) is built for that person. You describe the launch and it plans the pieces, writes them in your brand and puts them on a calendar. Your app's receipts go out through its API with the same look.

![A launch in Claritia with drafts for an email, posts and a webinar](/assets/blog/ui/ui-app-campaign.webp)

*Drafts for one launch, waiting for review. The company and its report are sample data.*

It charges by the email, so on the grid above it would be $69 for 1,000 subscribers and 20,000 app emails, and $89 for 5,000 and 50,000. That's more than either rival. It also has less to offer for deep in-app behavior than Loops does. We'd suggest it when you're ready to stop paying for a social tool and a form tool, and gently suggest waiting until then.

## FAQs about Loops vs Resend

### Is Loops better than Resend?

For lifecycle email, such as onboarding and win-backs, yes for most teams. For sending from code, receiving mail and using many domains, Resend is stronger.

### Does Loops charge for every user of your app?

It charges for the ones marked as subscribed. If every sign-up joins your newsletter, that's all of them, so think about when you ask people to subscribe.

### Can Loops send password resets?

Yes. App emails are part of every plan and go out with one API call. On Free, they share the monthly total with your newsletters.

### Which is cheaper for a new SaaS, Loops or Resend?

Both can be free at the start. With under 1,000 subscribers and more than 4,000 emails a month, Resend is cheaper at $20.

### How hard is it to move from Resend to Loops?

The code change is small, and Loops publishes a migration skill for AI coding tools. Rebuilding React emails in its editor takes longer, so begin with the two or three you send most.

### Can Loops or Resend send social posts or texts?

We didn't find those on their pricing pages. You'd pair them with another tool.

## How do you get started with Claritia?

Write your onboarding series on paper first: five boxes, with what each email asks the person to do. If you can already picture who'll edit those boxes, you know which tool to open.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** with your next feature launch, and see the emails, posts and page come together.

For more on the numbers, we have full guides to [Loops pricing](/blog/loops-pricing) and [Resend pricing](/blog/resend-pricing). Your first hundred users will forgive a plain email, so send one this week and make it better as you go.
