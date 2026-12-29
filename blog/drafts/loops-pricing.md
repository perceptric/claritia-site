---
title: Loops Pricing 2027: Plans, Limits and Costs for SaaS
description: Loops is free for 1,000 contacts, then $49 a month for 5,000 with unlimited emails. See what counts, how overage works and the total at three company sizes.
category: Email API
kind: price
logos: /assets/logos/loops.png
logo: /assets/logos/loops.png
name: Loops
date: 2027-03-09
---

Loops is an email platform for software companies. It sends newsletters, onboarding emails and the emails an app sends by itself, such as receipts and sign-in codes. It's free for your first 1,000 subscribed contacts. After that it costs $49 a month for up to 5,000, with no limit on the number of emails.

This makes the paid plan easy to predict, because sending more doesn't change the price. The free plan needs more attention. It includes 4,000 emails in any 30 days, and your newsletters and your app share them. A company can therefore reach the limit while its list is still small, and the emails competing for the last of that allowance may include the sign-in codes that let people into the product.

This guide explains what each plan costs, who counts as a contact, how quickly the free plan runs out, and what happens to the price as you grow. It then compares the cost with Resend and with our own product, and shows how to keep the bill low.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to compare Loops with a plan that covers email, social posts and forms.

## Key takeaways

- [Loops](https://loops.so/pricing) charges by subscribed contact. People who unsubscribe don't count, and there is no limit on how many contacts you store.
- The free plan sends 4,000 emails in any 30 days, with marketing and app email added together. A weekly newsletter to 1,000 people uses all of them.
- The paid plan, Growth, starts at $49 a month and has no fee for extra emails or for teammates.
- Prices above 5,000 contacts weren't in the page text we read, so find out what they are before you build on Loops.
- If your app sends email and you have no newsletter, a service that charges by the email can cost less.

We read the pricing page on December 22, 2026. It lists monthly prices in US dollars and doesn't mention a yearly discount.

## How much does Loops cost?

Loops has one free plan, one paid plan and a custom plan for very large lists. You don't choose between sets of features, as you do with most email tools. All three plans include the same ones, and the size of your list decides which plan you need.

| | Free | Growth | Enterprise |
|---|---|---|---|
| Price | $0 | From $49 a month | Custom |
| Subscribed contacts | First 1,000 | 5,000 to 1.5 million | Over 1.5 million |
| Emails | 4,000 in any 30 days | Unlimited | Custom |
| Sending speed | 10 a second | 1,000 a second | 1,000 a second |
| Loops footer on emails | Yes | No | No |
| Teammates | Unlimited | Unlimited | Unlimited |
| Features | All of them | All of them | All, plus priority support |

The last row is unusual. Many email tools keep automation or testing for their more expensive plans, so a company starts on the cheap plan, builds its first emails, and then finds that the next thing it wants costs extra. In Loops, workflows, experiments and the API are there from the first day. You can build your whole onboarding series on the free plan and find out whether the tool suits you before you pay anything.

It also means that the price can only go up for one reason on the paid plan, which is more subscribed contacts. To estimate your bill, you need to know exactly who that includes.

[![The Loops homepage, an email platform for software companies](/assets/blog/tools/loops.webp)](https://loops.so/)

## What counts as a subscribed contact in Loops

A subscribed contact is any email address in your account that is marked as subscribed. If someone unsubscribes, they stop counting, and you can keep their record without paying for it. This is a fairer rule than some email tools have, because you never pay for a person you're no longer allowed to email.

The rule does have a side effect for software companies. Many apps are set up to add every new user to the email tool automatically, and to mark each one as subscribed. When that happens, your bill follows the number of people who have ever signed up, and most apps have far more of those than they have active users.

Suppose you run an app that helps gyms schedule their classes. The app is made up, but the situation is common. Since launch, 6,000 people have tried it, and 5,200 of them haven't been back for months:

:::board
title: Who counts toward the gym app's Loops bill
columns: Group | People | Counts?
Use the app now | 800 | +Yes
Tried it and left, still subscribed | 5,200 | -Yes
Unsubscribed | Any number | #No
pop: users | 6,000 counted | Only 800 of them are active
:::

The company pays for all 6,000. That puts it above the 5,000 that $49 covers, although only 800 people use the product. The other 5,200 cost money every month and probably don't read what they're sent.

You can fix this with a cleanup about twice a year. Send the inactive group one short email that asks whether they still want to hear from you, wait a week or two, and unsubscribe everyone who doesn't answer. For the gym app, this could bring the count from 6,000 down to not much more than 800.

There is one question to ask Loops before you do it. Some of those people may come back to the app one day and need a sign-in code or a receipt. The pricing page doesn't say whether an unsubscribed contact can still receive that kind of email, so get an answer first, and then unsubscribe them.

## What the Loops free plan includes

The free plan covers 1,000 subscribed contacts and 4,000 emails. For most new companies, the emails run out first, and there are two reasons for that.

The first is that both kinds of email share the same total. A newsletter to 1,000 people takes 1,000 emails at once. Every sign-in code, receipt and notification your app sends comes out of what remains. This is how it works out in four different months:

| Your month | Emails used | Fits on Free? |
|---|---|---|
| 300 people, 2 newsletters, 900 app emails | 1,500 | Yes, easily |
| 800 people, 2 newsletters, 1,500 app emails | 3,100 | Yes |
| 1,000 people, 4 newsletters, no app email | 4,000 | Only just |
| 1,000 people, 4 newsletters, 1,000 app emails | 5,000 | No |

The first two companies have room to grow. The third is within the limit only because its app sends nothing. As soon as it does, as in the last row, the company needs the paid plan, even though its list is still at 1,000.

The second reason is that the limit applies to a **rolling** 30 days. A normal monthly limit starts again on the first of the month, so you always know when you'll have room. A rolling limit looks back over the last 30 days from today, whatever today is. If you send a newsletter to 1,000 people on March 10, those 1,000 emails stay in your total until 30 days have passed, and the start of April changes nothing.

This matters most when you launch something. In a launch week you send more announcements than usual, and more people sign up, so your app sends more codes at the same time. Check the total before you send a large announcement, and leave enough room for the emails that people need to log in. The announcement can wait a day, but a person at the sign-in screen can't.

The free plan also adds a small "Powered by Loops" line to the bottom of each email. While you're testing a product with early users, few people will mind. Once customers pay you and receive receipts, you may prefer emails that show only your own name, and that is another reason to move to Growth.

## Does Loops charge overage fees?

Not for emails on Growth. You could write to 5,000 people every day of the month, and the price would still be $49. If you send faster than your plan allows, the extra emails wait in a queue and go out when there's room, so a large newsletter takes a little longer and costs the same.

The price changes when your list grows past 5,000 subscribed contacts. You then move to a higher price, and we can't tell you how much higher, because the steps weren't in the page text we read.

This is worth solving early. Once your onboarding, newsletters and receipts all run in one tool, moving them to another one is a lot of work, and many companies would accept a price they don't like to avoid it. So before you build your workflows, ask Loops what it costs at twice your current list. If that price is acceptable, you can build with confidence. If it isn't, you've found out while changing your mind is still easy.

## Loops vs Claritia pricing

[Claritia](/) is our agentic marketing platform for email, social posts, forms and campaigns, so read this comparison with that in mind. It charges for the emails you send and has no limit on contacts. Loops does the opposite: it charges for contacts and has no limit on emails.

To compare the two, we counted everything a company sends. Each of the three below writes four newsletters a month to its whole list, and the rest of its emails come from the app:

:::chart
title: Monthly cost for newsletters and app email together
unit: $
series: Loops | Claritia
800 people, 5,000 emails: 49 | 59
2,500 people, 15,000 emails: 49 | 74
5,000 people, 50,000 emails: 49 | 199
:::

The Loops prices are from December 22, 2026. The Claritia prices are from December 29. The two smaller companies are on the Growth plan, at $59 a month with 10,000 emails, and the middle one adds a pack of 10,000 for $15. The largest needs the Pro plan, at $199 with 50,000 emails. The smallest company pays for Loops because its 5,000 emails are more than the free plan allows. If it kept to 4,000, it would pay nothing.

For email alone, Loops costs less at every size we could price. The difference also grows with the number of emails, because more sending adds to our price and leaves theirs unchanged. At 50,000 emails, a Loops customer pays about a dollar for each thousand, and ours pays about four. If all you need is email for a software product, Loops is the better value of the two.

### Loops vs Resend pricing

[Resend](https://resend.com/pricing) is the other service that software companies often consider, and it has a separate price for each kind of email. The company with 5,000 subscribers is a useful test. If its app sent 50,000 emails a month, Resend would charge $20 for those and $40 for the newsletter list, which makes $60 in total. Loops covers both for $49.

The result is different for a company without a newsletter. It would pay Resend only the $20 for its app emails, and Loops would cost more than twice as much. So the question is whether you have a list you write to. Our [Resend pricing guide](/blog/resend-pricing) has the full tables for both of its plans.

## Hidden costs of Loops

The price on the page is close to the price you'll pay, but four things around it can still surprise you.

- **There is nothing between $0 and $49.** A company with 1,050 subscribers pays the same as one with 5,000. If you're just over the free limit, look for test accounts and inactive people first, because removing 50 of them could give you a few more months for free.
- **Other channels are separate.** The site doesn't mention text messages, social posts or landing pages. If your marketing needs those, add the price of a second tool to your budget.
- **Setup takes a developer's time.** Workflows can react to what people do in your product, but only after your app has been set up to send those events to Loops. Plan that work before the week you want the emails to go out.
- **Moving in takes some work.** If your app already sends email through another service, the code that does it has to change. Loops publishes a guided "migrate" skill for AI coding tools, which can do part of it for you.

## How to pay less for Loops

Because Loops charges for subscribed contacts, most of the savings come from the list. The first two steps below help you stay on the free plan for longer, and the last two reduce what you pay after that.

### 1. Send the newsletter to people who read it

On the free plan, a newsletter to all 1,000 contacts uses a quarter of your 30-day total. If only 600 of them open your emails, write to those 600. That leaves 400 more emails for your app every time you send, and the people you left out weren't reading anyway.

### 2. Combine small app emails

Look at what your app sends to one person in one day. Many products send a separate email for every comment, booking or change. If three of those became one summary in the evening, you'd use a third of the emails. Keep sign-in codes and receipts as they are, because people are waiting for those.

### 3. Remove test accounts before you upgrade

Young apps collect addresses that don't belong to anyone: accounts the team made while testing, and addresses with a typing mistake. They can be a large share of a small list. Go through it before you cross 1,000 contacts, and again before you cross 5,000, since the price changes at both points.

### 4. Apply for the open-source program

If your product is open source, you may not need to pay at all. Approved open-source projects use Loops for free with up to 50,000 subscribed contacts, and their emails don't carry the footer.

## Is Loops worth it?

For most software companies that send both newsletters and app emails, yes. The value is in having all of it in one place for one price. When onboarding, product news and receipts share one tool and one design, a small team has fewer things to look after, and nobody has to check whether there are enough emails left before writing to customers.

It suits you less in three situations. If you only send app emails, a service that charges by the email is cheaper, as the Resend example showed. If you run an online store, you'll probably want text messages and emails based on orders, and those are better served by a tool made for stores. And if your marketing includes social posts and sign-up pages, Loops handles one part of the work, so its $49 isn't the whole cost.

## When to use Claritia instead of Loops

[Claritia](/solutions/saas) is for the third situation. Think of what happens when the gym app releases a new feature. The company needs an email to its customers, a few LinkedIn posts, a page where people can sign up, and follow-up emails for the ones who do. In a small company one person makes all of that, often with a different tool for each part.

In Claritia, that person types what they're launching. Claritia plans the campaign and drafts the pieces, and the person edits them. Nothing is sent or published until someone approves it.

![A follow-up sequence in Claritia that waits for approval before it starts](/assets/blog/ui/ui-app-email.webp)

Your app can also send its receipts through the same account, in the same design. As the chart shows, you'd pay more for the email part than you would with Loops. It makes sense when Claritia replaces other tools you pay for, such as a social media scheduler or a form builder. If you only write emails and you're happy with Loops, stay there.

## FAQs about Loops pricing

### Is Loops free?

Yes, with no end date, for up to 1,000 subscribed contacts and 4,000 emails in any 30 days. Every feature is included, and the emails show a small Loops footer.

### How much does Loops cost for 10,000 contacts?

We couldn't find that price in the page text we read. The paid plan starts at $49 for up to 5,000 contacts and rises with your list, so check the exact step on the Loops site or ask them.

### Does Loops charge for transactional emails?

The paid plan includes them at no extra cost and without a limit. On the free plan, they share the 4,000 emails with your newsletters.

### Does Loops charge for extra users?

No. You can invite your whole team on any plan, including the free one.

### Is Loops the same as Viral Loops?

No. This guide is about Loops at loops.so, which is an email platform. Viral Loops is a different company with a product for referral campaigns, so check its own site for prices.

## Get started with Claritia

To find out what Loops will cost you, multiply your subscribers by the newsletters you send in a month, and add the emails your app sends. If the total is under 4,000 and you have fewer than 1,000 contacts, you can start for free today. If it's higher, the price is $49 up to 5,000 contacts. You can then decide whether that money should cover only email or the rest of your launches too.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days if your next launch needs posts and a sign-up page along with the emails.

If you're still deciding what to send new users, read our guide to [marketing automation for SaaS](/blog/marketing-automation-for-saas).
