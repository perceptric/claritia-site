---
title: Google Forms Email Notifications: Setup and Follow-Up Replies (2027)
description: Turn on Google Forms email notifications in four clicks, send people a copy of their answers, and set up a real reply. See what Forms can't do alone.
category: Integrations
kind: integration
date: 2027-01-22
---

To get an email each time someone fills in your Google Form, open the form, go to **Responses**, click the three dots and choose **Get email notifications for new responses**. The setting takes four clicks, and you turn it on once for each form.

That alert goes to you. The person who filled in the form hears nothing, so they may wonder whether it worked or contact someone else in the meantime. Sending them a copy of their answers, or a reply in your own words, takes a separate setting or tool.

This guide covers all three emails: how to set up the alert, how to send people a copy of their answers, and three ways to send an automatic reply, with two emails you can copy.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to import your Google Form and send a reply to everyone who fills it in.

## Key takeaways

- The built-in alert goes to you. It says a response came in and links to it, so you open the form to read the answers.
- Each owner or editor turns the alert on for themselves.
- A copy for the person who filled in the form is called a response receipt, and it's a separate setting.
- To reply in your own words, you need the Form notifications add-on, a script or another form tool.
- Google's help page shows one on-off switch for alerts, with no way to choose which answers trigger one.

## Types of Google Forms email notifications

There are three types. One is for you, and the other two are for the person who filled in the form:

| The email | Who gets it | What's inside | Where it comes from |
|---|---|---|---|
| New response alert | You, and any editor who turns it on | A note and a link | Built into Google Forms |
| Response receipt | The person who filled in the form | A copy of their answers | A setting in Google Forms |
| Follow-up reply | The person who filled in the form | Whatever you write | An add-on, a script or another tool |

Here is an example that runs through this guide, with illustrative details. You own a small dog training school. On Sunday night, Kim fills in your form because the new puppy won't stop biting:

:::form
title: Tell us about your dog
text: We reply to every request by the end of the next working day.
Your first name | Kim
Your dog's name | Biscuit
How old is your dog? | *Under 6 months* / 6 to 12 months / Older
What do you need help with? | Biting, mostly in the evening
button: Ask for help
:::

If no settings have been changed, the answer is saved in the form and nobody gets an email, including you.

The emails you need depend on what the form is for:

- **A club sign-up or a team lunch:** the alert, and perhaps the receipt.
- **A registration or an order:** the alert and the receipt, so people can check what they chose.
- **Questions from possible customers:** the alert and the reply.

If the form brings you customers, the reply is worth the extra setup. It keeps people interested until you can answer them yourself.

## How to get an email when someone fills in a Google Form

These steps come from [Google's help page](https://support.google.com/docs/answer/139706), read on December 22, 2026:

1. Open your form in Google Forms.
2. Click **Responses** at the top.
3. Click **More**, the three dots.
4. Click **Get email notifications for new responses**.

To stop the emails later, open the same menu and click the option again.

Send yourself a test answer right away. Fill in the form as a visitor would, then check the inbox of the Google account you were signed in with. If you have a work account and a personal one, make sure you turned the alert on in the account you check every day.

This is the path a new answer takes to reach you:

:::steps
title: Where the alert goes
form | Someone sends an answer | It's saved in your form
mail | Google emails you | At the account that turned it on
link | You click the link | The alert has no answers in it
list | You read the answer | In the Responses tab
:::

***Pro tip:** Create a Gmail filter that gives these alerts their own label. New answers then stand out from newsletters, and you can see which ones still need a reply.*

### How to send Google Forms notifications to multiple people

Each person who can edit the form can turn on alerts for their own inbox. You can't do it for them.

If Priya and Tom both answer requests at the school, each of them follows the four steps while signed in to their own account. If Tom can't see the **Responses** tab, he probably doesn't have edit access yet.

Shared alerts create one problem: everyone sees the same request, and each person assumes someone else is answering it. Agree on a simple rule, such as:

- Priya takes mornings, and Tom takes afternoons.
- Priya answers new customers, and Tom answers people you already know.
- Whoever opens a request first writes their name beside it in the response spreadsheet.

The third rule is the easiest to check. Link the form to a spreadsheet and add a column for the name:

:::board
title: Training requests in the spreadsheet
columns: Name | What they need | Answered by
Leo | Pulling on the lead | +Tom
Ana | Barking at the door | +Priya
Kim | Biting, mostly in the evening | -Nobody yet
pop: users | One column you add yourself | Kim still needs an answer
:::

### Why are my Google Forms email notifications not working?

In most cases, the alert is going to a different account or sitting in spam. Check these in order, starting with the two fastest:

- **The account.** The alert goes to the person who turned it on, so check that inbox.
- **The spam folder.** If the alert is there, mark it as safe so the next ones reach your inbox.
- **The Responses tab.** If your test answer isn't there either, the form may be closed to new responses.
- **The switch itself.** Turn the alert off and on again, then send another test.

If none of these helps and it's a work account, ask whoever manages your company's Google settings. They may have limited something you can't see.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that replies to people for you, including on weekends.

## How to send people a copy of their Google Forms answers

Use response receipts, which is Google's name for the copy. They suit registrations and orders, where people want proof of what they chose.

Google's help page covers this in two topics that belong together:

1. **Collect respondents' email addresses.** Set this up first, because Forms needs to know where to send the copy.
2. **Send response receipts.** This sends the copy itself.

We could only confirm the topic names, so keep [Google's page](https://support.google.com/docs/answer/139706) open for the exact clicks. The labels in your form's settings may differ a little.

[![Google Forms home page](/assets/blog/tools/google-forms.webp)](https://workspace.google.com/products/forms/)

A receipt has one job: it repeats people's answers back to them. It doesn't answer their question or say what happens next.

You can cover part of that gap in the form itself. Add a line above the first question, such as "We reply to every request by the end of the next working day," so people know what to expect before they start.

## How to send an automatic reply from Google Forms

The basic settings don't include a reply in your own words, so this takes an add-on, a script or another form tool.

The difference matters most when someone needs help. Compare what Kim would receive on Sunday night:

:::compare
left: Kim gets a receipt
right: Kim gets a reply from you
Her own answers, repeated back | "Thanks for telling us about Biscuit"
No advice | One thing to try tonight
No idea when you'll be in touch | "You'll hear from us by the end of the next working day"
:::

There are three ways to send the second kind.

### 1. Use the Form notifications add-on for one thank-you note

Google's own help page points to the **Form notifications** add-on for more alert options and customized follow-up emails to the people who fill in your form. Start here if you're happy with Google Forms and want one thank-you note.

Before you install any add-on, check four things on its listing:

- What access to your Google account it asks for, and whether you're comfortable with that
- How many emails it sends a day, and what happens after that
- Who made it and when it was last updated
- Whether it costs anything

We couldn't confirm prices or limits for this add-on, so check them on the listing.

### 2. Use Google Apps Script if you enjoy a bit of code

Google Apps Script is Google's tool for writing small programs that work with its apps, and it can send an email when a response arrives. It's flexible. The dog school's script could mention the dog by name and choose the email by age:

:::board
title: Which reply each owner gets
columns: Answer to "How old is your dog?" | Subject line | What it suggests
#Under 6 months | We got your note about Biscuit | Puppy class
#6 to 12 months | We got your note about Rex | Group class
#Older | We got your note about Molly | One-to-one session
pop: flow | One question picks the email | Kim gets the puppy version
:::

The drawback is upkeep. If the script stops working in six months, someone has to notice and fix it. Make that one person's job, and have them send a test answer every month.

### 3. Use another form tool when replies matter to your business

A form tool with email built in is easier to maintain, because the form and the reply sit in the same place. When you change a question, you can change the email at the same time.

- **Strong fit:** forms where each answer could be a new customer.
- **Consider staying with Google Forms:** class quizzes, team polls and anything that only needs an alert.

[Claritia](/) is one option, covered further down. Our list of [Google Forms alternatives](/blog/best-google-forms-alternatives) compares others.

## Examples of Google Forms reply emails

A good reply confirms you've read the message, gives the person something useful now, and says when they'll hear more. These two emails are written for the puppy form. Change the details and they work for most service businesses.

**Sent right away**

> **Subject:** We got your note about {dog's name}
>
> Hi {first name},
>
> Thanks for telling us about {dog's name}. A real person reads every form, and you'll hear from us by the end of the next working day.
>
> In the meantime, here's something to try tonight. When the biting starts, stop playing, stand still for ten seconds, then offer a toy. It takes a few days, so don't worry if nothing changes at first.
>
> If it's urgent, reply to this email and it comes straight to me.
>
> Sam

**Sent two days later, if you haven't spoken yet**

> **Subject:** Is {dog's name} any calmer?
>
> Hi {first name},
>
> I wanted to check how the last two days went. If you're still getting nipped, our puppy class covers this in week one, and I'm happy to talk it through first.
>
> Would a short call on Thursday or Friday suit you?
>
> Sam

With the blanks filled in, this is the first email as Kim sees it on Sunday night:

:::email
from: Sam at your dog training school
subject: We got your note about Biscuit
Hi Kim, thanks for telling us about Biscuit. A real person reads every form, and you'll hear from us by the end of the next working day.
Something to try tonight: when the biting starts, stop playing, stand still for ten seconds, then offer a toy.
If it's urgent, reply to this email and it comes straight to me.
pop: pen | Two blanks, filled in | Kim and Biscuit come from her answers
:::

The first email works because it tells Kim when to expect an answer. The second works because it asks a question that's easy to reply to.

Get these details right before you use them:

- **Separate questions.** Ask for the first name and the dog's name in their own fields, so the blanks can be filled in automatically.
- **A promise you can keep.** If you're closed on weekends, say "by Monday evening."
- **Wording for people you've already called.** If the second email goes out automatically, it still needs to make sense to them.

***Pro tip:** Read the reply out loud before you switch it on. If you wouldn't say "Your submission has been received" to a customer in person, replace it with what you would say.*

## Limits of Google Forms email notifications

[Google Forms](https://workspace.google.com/products/forms/) is Google's tool for forms, surveys and quizzes. It tells you that something arrived and leaves the follow-up to you. It's quick to learn and easy to share, and it's a very good choice for a class quiz or a team lunch.

For customer requests, the built-in alert has four limits:

- **It doesn't show the answers.** You get a link, so there's always one more click.
- **It can't alert a person by answer.** The help page shows a single switch, with nothing like "send wedding requests to Ana."
- **It doesn't reply in your own words.** That takes the add-on or another tool.
- **It doesn't follow up later.** We found nothing on the page about a second email after a wait.

The last limit costs the dog school the most. A worried owner who doesn't book on Sunday may still book on Wednesday, if someone remembers to ask.

There's also a newer limit on size. The same help page says that starting in September 2026, Forms allows:

:::stats
title: Google Forms limits from September 2026
1 GB | of total storage
500,000 | responses per form
:::

A small team is unlikely to reach the response limit. A form that collects photos could fill the storage, so check how much space your uploads use.

## How to import a Google Form into Claritia

[Claritia](/) is an agentic marketing platform for forms, emails, social posts and campaigns. It's our product, and it suits you if you want the form and the replies in one place. It copies your form from its link, so you don't rebuild it by hand:

1. Go to **Forms** and pick **Import from Google Forms**.
2. Paste the form's edit link.
3. Sign in with Google. You only do this the first time.

The form arrives as a draft for you to edit. This is what comes across for the dog school:

:::board
title: What moves from the puppy form
columns: In Google Forms | In the Claritia draft
4 questions and their help text | +Copied
3 age options | +Copied
Required fields | +Copied
Past answers | -Stay in Google
pop: save | Keep the old form | Or keep its spreadsheet, for your records
:::

Claritia only reads the original, so your Google Form stays exactly as it was.

Each new answer can then start an email workflow, which is a set of emails that go out on their own. You can add a wait and split the path by an answer, so a biting puppy and a boarding request get different emails. This workflow does the same for a company that gives quotes:

![A Claritia workflow that starts from a form, splits by team size and sends a different follow-up on each side](/assets/blog/ui/ui-forms-follow-up.webp)

What you can do depends on your plan:

- **Every plan, including the 30-day trial:** the import and follow-up emails.
- **Growth, at $49 a month or $39 billed yearly:** your own wording and timing, Slack alerts, and 2,000 form answers a month.
- **Pro, at $149 a month or $119 billed yearly:** follow-ups sent from your own domain.

The two emails above use your own wording, so they need Growth. There's no lasting free plan, and if you only need alerts to yourself, staying with Google Forms is the sensible choice. Our [Google Forms integration page](/integrations/google-forms) shows the import step by step.

If you don't have a form yet, you can start from a finished one:

:::banner picture
title: Start from a finished call request form
text: Change the questions to fit your business, then share the link or add it to your site.
button: Open the call request form
link: /templates/general-book-a-call
show: /assets/blog/ui/tpl-general-book-a-call-cover.webp
:::

## FAQs about Google Forms email notifications

### Can Google Forms send an email notification with the answers in it?

The built-in alert doesn't include them. It says something arrived and gives you a link. To get the answers in the email itself, look at the Form notifications add-on or a form tool that writes them into the alert.

### Can I send Google Forms notifications to more than one person?

Yes, if each person can edit the form. They each open it, go to **Responses** and turn alerts on for themselves.

### Does the person who fills in my Google Form get an email automatically?

Only if you turn on response receipts, and a receipt is a copy of their answers. A message written by you needs an add-on, a script or a different tool.

### Do I need a paid Google plan for Google Forms notifications?

Google's help page doesn't list a plan for them. Forms is part of Google Workspace, and you can also sign in to it with a Google account. If you can't find a setting at work, your admin may have limited it.

### How do I turn Google Forms notifications off?

Open the form, click **Responses**, then **More**, and click the notification option again. This only changes your own alerts, so other editors keep theirs.

### Can Google Forms send answers to a spreadsheet as well?

Yes. You can send everything to a spreadsheet from the **Responses** tab, and alerts work alongside it. For other tools that fill a sheet for you, see our guide to [form builders for Google Sheets](/blog/google-sheets-form-builder).

## Get started with Claritia

An alert makes sure you hear about each person. A reply makes sure they hear from you.

Turn on your alert now and send yourself one test answer. Then read your form as a visitor and write down what you'd want to hear in the next hour. That's the first draft of your reply.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days to import your form from its link and see a follow-up email go out, with no card needed.
