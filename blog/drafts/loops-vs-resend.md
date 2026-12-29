---
title: Loops vs Resend for SaaS Email (2027)
description: Loops charges by subscriber and Resend by email sent. See which costs less for your SaaS at 8 sizes, how onboarding emails work in each, and who should pick what.
category: Email API
kind: versus
logos: /assets/logos/loops.png, /assets/logos/resend.svg
date: 2027-05-31
---

Loops and Resend both send email for software companies, and both can handle newsletters as well as the emails an app sends by itself. They were built for different people, though. Loops is made for a team that wants to write and adjust its emails on screen. Resend is made for developers who want email to be part of their code.

Choose Loops if your priority is onboarding, meaning a series of emails that reacts to what new users do and that anyone on the team can edit. Choose Resend if your priority is dependable app email, such as sign-in codes, receipts and incoming mail, all controlled from code.

The price depends mostly on your list. With about 1,000 newsletter subscribers or fewer, Resend usually costs less. With more than that, and an app that sends email every day, Loops usually does. This guide compares the two at eight sizes, then looks at onboarding, writing emails, the free plans and the developer features, so you can see which differences matter for your product.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** if your launches need social posts and sign-up pages as well as emails.

## Key takeaways

- [Loops](https://loops.so/pricing) costs $49 a month for up to 5,000 subscribed contacts, with every email included.
- [Resend](https://resend.com/pricing) costs $20 a month for 50,000 app emails, plus $40 if you have between 1,000 and 5,000 newsletter contacts.
- Loops has visual workflows, experiments and goals. Resend has emails built in React, SMTP and inboxes that receive mail.
- Both have a free plan with no end date. On Loops, the shared email total usually runs out first. On Resend, the daily limit does.
- If you already send app email with Resend, you can keep it there and add Loops for onboarding.

We read the prices on December 22, 2026. Both are billed monthly.

## How much do Loops and Resend cost?

The two companies charge for different things. Loops counts the people who are subscribed and doesn't count emails on its paid plan. Resend has one price for app emails, based on how many you send, and another for newsletters, based on how many contacts you have. A company that needs both adds the two together.

So you need two numbers to compare them: how many emails your app sends in a month, and how many people get your newsletter. Find your app emails on the left of this table and your list size at the top. We've assumed two newsletters a month, and the cheaper tool is in bold:

| App emails a month | 1,000 subscribers | 5,000 subscribers |
|---|---|---|
| 2,000 | Loops $0 · Resend $0 | Loops $49 · **Resend $40** |
| 20,000 | Loops $49 · **Resend $20** | **Loops $49** · Resend $60 |
| 50,000 | Loops $49 · **Resend $20** | **Loops $49** · Resend $60 |
| 100,000 | Loops $49 · **Resend $35** | **Loops $49** · Resend $75 |

In the left column, Resend wins or draws every time, because its newsletter plan is free for up to 1,000 contacts and you pay only for the app emails. In the right column, the $40 newsletter plan is added to every row, and Loops becomes cheaper as soon as the app sends more than the free plan allows.

The two free prices in the top row have conditions. Loops costs nothing there because 2,000 app emails and two newsletters to 1,000 people make exactly 4,000 emails, which is its free limit. One more email would be too many. Resend costs nothing only if your app sends fewer than 100 emails on every day of the month.

Apart from that first box, the difference is between $9 and $29 a month. For a company with paying customers, a tool that saves someone an hour of work each month is worth more than that. So use the price to decide only when both tools suit you equally, and look first at how you'd work with each of them.

## How do onboarding emails work in Loops and Resend?

Onboarding is where the two differ most, and an example makes it easier to see. Suppose you make a scheduling app for dog walkers. New users get value from it once they've added their first dog, and many sign up without doing so. You'd like to welcome each person on the day they join, remind them two days later if they haven't added a dog, and leave them alone if they have:

:::steps
title: What the dog-walking app wants to send
form | Someone signs up | Monday
mail | They get a welcome email | A few minutes later
search | The app checks for a dog | Wednesday
mail | They get a reminder | Only if there's no dog yet
:::

**In Loops,** you draw this series on screen. It starts when a contact is added. A timer waits two days, and a branch then checks whether the person has added a dog. You can also set a filter that removes people from the series as soon as they no longer match it, so a user who adds a dog on Tuesday doesn't get a reminder on Wednesday. The developer has one task, which is to make the app tell Loops when a dog is added. After that, anyone on the team can change the timing or the wording.

[![Loops' homepage, showing its workflow builder](/assets/blog/tools/loops.webp)](https://loops.so/)

**In Resend,** automations can start when a contact is created or changed, or when your app sends an event of its own. You get 10,000 runs before extra ones cost $0.0015 each. That is enough for a short welcome series in most young companies.

The difference shows after the first version is live. Onboarding rarely works well the first time, and you learn what to change by watching where people stop. Loops includes goals and experiments on every plan, even the free one, so you can test two versions of the reminder and see which one gets more people to add a dog. If you expect to adjust your onboarding every month, choose Loops. If you want three emails that will stay the same for a year, both tools can do it.

## How do you create emails in Loops and Resend?

In Resend, an email can be a piece of code. Developers build it in React, keep it in the same place as the rest of the app, and review a change to it the way they review any other change. This is useful for a receipt, where the prices, names and dates come from the app and a mistake would be serious. Resend also has a visual editor in its dashboard for templates and newsletters.

[![The Resend homepage, showing email sent from code](/assets/blog/tools/resend.webp)](https://resend.com/)

In Loops, an email is closer to a document. You set your colors and fonts once as a theme, and every email uses them. After that, a founder, a marketer or a person in customer support can open an email, correct a sentence and save it, without touching the app.

Neither way is better for every company. To find out which suits yours, think about the last three times someone wanted to change an email. If a developer noticed the problem and fixed it the same day, the emails can stay in code. If the request came from someone else and waited a week until a developer had time, Loops would remove that wait.

## Which free plan is better, Loops or Resend?

Both free plans have no end date, and both are enough to build and test a product. They run out in different ways, so the better one depends on what your app does:

| | Loops Free | Resend Free |
|---|---|---|
| App emails | Shares 4,000 in any 30 days | 3,000 a month, 100 a day |
| Newsletters | Shares the same 4,000 | Unlimited, to 1,000 contacts |
| Shown in the email | "Powered by Loops" | Nothing listed |
| Likely to run out first | The shared total | The daily limit |

With Resend, the risk is one busy day. The limit of 100 emails starts again at midnight UTC. If your product gets attention on launch day and 100 people have signed up by the afternoon, the next person who asks for a sign-in code won't get one, and they can't use your app until they do.

With Loops there is no daily limit, so a busy day by itself isn't a problem. The risk is a busy month. Two newsletters to 1,000 people use half of the 4,000 emails, and everything your app sends has to fit in the other half.

If you're planning a public launch, pay for one month of whichever tool you choose. Both are billed monthly, so it's one payment of $49 for Loops or $20 for Resend's app emails. Neither paid plan has a daily limit, so a good launch day won't lock new users out.

## Which has better developer features?

Resend, in most cases. It's built around code, and it covers several technical needs that we didn't find on the Loops pages. These are the differences to check against your own product:

- **Sending for many domains:** Resend allows 3 domains on Free, 10 on Pro and 1,000 on Scale.
- **Receiving email:** Resend can take in mail and gives you three inboxes. Received messages count toward your monthly number. This matters if customers reply to your app's emails and you want the replies to go somewhere useful.
- **SMTP:** Resend supports this older way of sending, which helps with software that can't call an API. We didn't see it on the Loops pages.
- **Your own IP address:** Resend adds one for $30 a month on its Scale plan. Loops doesn't list one.
- **Speed:** Loops sends up to 1,000 emails a second on its paid plan. Resend allows ten requests a second, and one batch request can hold 100 emails.
- **What happens when you send too fast:** Loops puts the extra emails in a queue. Resend returns an error, and your code has to catch it and try again.
- **History:** Resend keeps email data for 30 days on every plan. Loops doesn't give a number on its pricing page, so ask before you depend on it.

The first point settles the question for some products. If each of your customers sends email from their own domain, for example because you make booking software for hotels, you'll need many domains in one account. Resend is the clear choice for that.

The point about speed is worth discussing with your developer too. With Loops, there is less to build. With Resend, someone has to write the code that tries again, and if they forget, emails are lost during the busiest moments.

## Can you use Loops and Resend together?

Yes, and it's a sensible arrangement if your app already sends its codes and receipts through Resend. That code works, and replacing it wouldn't improve anything for your customers. You can leave it alone and use Loops only for onboarding and product news. For a small company, this could cost $0 for Resend and $49 for Loops.

You'll need to do two things to set it up. Send from two different subdomains, so that a problem with your marketing emails is less likely to affect your sign-in codes. And have your app add each new user to both services.

The part that needs care is unsubscribing. Each tool keeps its own list, so a person who opts out in Loops is still an ordinary contact in Resend. If someone on your team later sends a product update from Resend, that person receives an email they asked not to get. To prevent it, make a rule that all marketing email goes out through Loops.

If you haven't written any code yet, start with one tool. Two accounts mean two lists to keep correct, and you can always split them later if you have a reason.

## Claritia as an alternative to Loops and Resend

Loops and Resend both do email and nothing else in your marketing. When the dog-walking app adds a new feature, the email is only one of the things it needs. There may also be a LinkedIn post, a page with a form for early access, and a reminder the day before. In a small company, one person makes all of these.

[![Claritia's homepage](/assets/blog/tools/claritia-home.webp)](/)

[Claritia](/solutions/saas) is our agentic marketing platform, and it's made for that person. You describe the launch, and it plans the pieces, writes them in your brand's voice and puts them on one calendar for you to approve. Your app can send its receipts through Claritia's API in the same design.

![A launch in Claritia with drafts for an email, posts and a webinar](/assets/blog/ui/ui-app-campaign.webp)

It costs more than the other two for email alone. Claritia charges by the email, so for 1,000 subscribers and 20,000 app emails it would be $89 a month, and for 5,000 subscribers and 50,000 app emails it would be $209. In the same two boxes of the table, the cheaper of Loops and Resend costs $20 and $49. Loops also does more with what people do inside your product.

Claritia is worth considering when you already pay for a social media tool and a form builder and would like to replace them. Until you're in that position, choose Loops or Resend.

## FAQs about Loops vs Resend

### Is Loops better than Resend?

For onboarding, win-back emails and other series that a marketing team edits, yes for most companies. For sending from code, receiving mail and using many domains, Resend is stronger.

### Does Loops charge for every user of your app?

It charges for the ones marked as subscribed. If your app subscribes every person who signs up, that means all of them, so decide carefully when you ask people to join the newsletter.

### Can Loops send password resets?

Yes. App emails are part of every plan and go out with one API call. On the free plan, each reset email counts toward the same 4,000 as your newsletters.

### Which is cheaper for a new SaaS, Loops or Resend?

Both can be free at the start. When a company with fewer than 1,000 subscribers outgrows the free plans, Resend is cheaper, at $20 a month for up to 50,000 app emails. Loops costs $49.

### How hard is it to move from Resend to Loops?

The change in your code is small, and Loops publishes a migration skill for AI coding tools. Rebuilding React emails in the Loops editor takes longer, so begin with the two or three you send most.

### Can Loops or Resend send social posts or texts?

We didn't find either on their pricing pages. You'd need another tool for them.

## Get started with Claritia

Before you decide, write your onboarding series on paper: each email, when it goes out, and what it asks the person to do. Then think about who will change it in three months. If that person isn't a developer, start with Loops. If it is, and the emails depend on data from your app, start with Resend.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** with your next feature launch, and see the emails, posts and page planned together.

For the full price tables and limits, read our guides to [Loops pricing](/blog/loops-pricing) and [Resend pricing](/blog/resend-pricing).
