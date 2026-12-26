---
title: Google Forms Email Notifications: Setup and Follow-Up Replies (2027)
description: Turn on Google Forms email notifications in four clicks, send people a copy of their answers, and set up a real reply. See what Forms can't do alone.
category: Integrations
kind: integration
date: 2027-01-22
---

To get an email each time someone fills in your Google Form, open the form, go to **Responses**, click the three dots and choose **Get email notifications for new responses**. The setting takes four clicks, and you turn it on once for each form.

That solves half of the problem. The alert goes to you, so you know that someone wrote. The person who filled in the form hears nothing. They've pressed the button, and now they don't know whether anyone will read their answers, or when. If they were asking for help or a price, they may contact another company in the meantime. To send them something, whether it's a copy of their answers or a reply in your own words, you need a separate setting or tool.

This guide covers all three emails. It explains how to set up the alert and what to do when it doesn't arrive, how to send people a copy of their answers, and three ways to send an automatic reply, with two emails you can copy.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to import your Google Form and send a reply to everyone who fills it in.

## Key takeaways

- The built-in alert goes to you. It says a response came in and links to it, so you open the form to read the answers.
- Each owner or editor turns the alert on for themselves.
- A copy for the person who filled in the form is called a response receipt, and it's a separate setting.
- To reply in your own words, you need the Form notifications add-on, a script or another form tool.
- Google's help page shows one on-off switch for alerts, with no way to choose which answers trigger one.

## Types of Google Forms email notifications

"Email notification" can mean three different emails, and much of the confusion about Google Forms comes from mixing them up. Someone turns on notifications, expects customers to receive a message, and finds out later that only the owner did. One of the three is for you, and the other two are for the person who filled in the form:

| The email | Who gets it | What's inside | Where it comes from |
|---|---|---|---|
| New response alert | You, and any editor who turns it on | A note and a link | Built into Google Forms |
| Response receipt | The person who filled in the form | A copy of their answers | A setting in Google Forms |
| Follow-up reply | The person who filled in the form | Whatever you write | An add-on, a script or another tool |

To see what each one does, we'll use an example through this guide, with illustrative details. You own a small dog training school. On Sunday night, Kim fills in your form because the new puppy won't stop biting:

:::form
title: Tell us about your dog
text: We reply to every request by the end of the next working day.
Your first name | Kim
Your dog's name | Biscuit
How old is your dog? | *Under 6 months* / 6 to 12 months / Older
What do you need help with? | Biting, mostly in the evening
button: Ask for help
:::

If you haven't changed any settings, Kim's answers are saved in the form and nobody gets an email, including you. You'll find them the next time you open the form, which could be tomorrow or next week.

With the alert on, you hear about Kim on Sunday night. With a receipt, Kim gets her own answers back. With a follow-up reply, Kim gets a message from you. Which of these you need depends on what the form is for:

- **A club sign-up or a team lunch:** the alert, and perhaps the receipt. People know you already, and nobody is waiting for an answer.
- **A registration or an order:** the alert and the receipt, so people can check what they chose.
- **Questions from possible customers:** the alert and the reply. These people are deciding whether to do business with you, and most of them don't know you yet.

If your form brings you customers, the reply is worth the extra setup. It keeps people interested until you can answer them yourself. The alert comes first in every case, though, so we'll start there.

## How to get an email when someone fills in a Google Form

These steps come from [Google's help page](https://support.google.com/docs/answer/139706), read on December 22, 2026:

1. Open your form in Google Forms.
2. Click **Responses** at the top.
3. Click **More**, the three dots.
4. Click **Get email notifications for new responses**.

To stop the emails later, open the same menu and click the option again.

The alert is sent to the Google account you were signed in with when you turned it on. This is easy to overlook if you have a work account and a personal one. Someone who sets up the form at home may be signed in to the personal account, and the alerts then go to an inbox that they rarely open during the day. Make sure that you're using the account you check every day.

Then send yourself a test answer right away. Open the form through its public link, fill it in as a visitor would, and wait for the email. Without a test, you might assume that nobody is writing to you when the alerts are just going somewhere else.

This is the path a new answer takes to reach you:

:::steps
title: Where the alert goes
form | Someone sends an answer | It's saved in your form
mail | Google emails you | At the account that turned it on
link | You click the link | The alert has no answers in it
list | You read the answer | In the Responses tab
:::

The third step surprises many people. The alert tells you that something came in, but it doesn't say who wrote or what they asked. You have to open the form to find out whether it's urgent.

***Pro tip:** Create a Gmail filter that gives these alerts their own label. New answers then stand out from newsletters, and you can see which ones still need a reply.*

### How to send Google Forms notifications to multiple people

Each person who can edit the form turns on alerts for their own inbox, and you can't do it for them. This means that a colleague who should get the alerts has to open the form at least once.

At the dog training school, Priya and Tom both answer requests. Each of them opens the form while signed in to their own account and follows the four steps above. If Tom can't see the **Responses** tab, he probably doesn't have edit access yet, so share the form with him as an editor first.

Once several people get the same alert, you may meet a new problem. Everyone sees the same request, and each person assumes that someone else is answering it. The opposite also happens, and a customer gets two replies that don't agree. Choose a simple rule before this comes up, such as:

- Priya takes mornings, and Tom takes afternoons.
- Priya answers new customers, and Tom answers people you already know.
- Whoever opens a request first writes their name beside it in the response spreadsheet.

The third rule is the easiest to check, because the others depend on everyone remembering them. Link the form to a spreadsheet and add a column for the name:

:::board
title: Training requests in the spreadsheet
columns: Name | What they need | Answered by
Leo | Pulling on the lead | +Tom
Ana | Barking at the door | +Priya
Kim | Biting, mostly in the evening | -Nobody yet
pop: users | One column you add yourself | Kim still needs an answer
:::

An empty cell in the last column means that a customer is still waiting, and anyone on the team can see it.

### Why are my Google Forms email notifications not working?

In most cases, the alert is being sent and you're not seeing it, because it goes to a different account or sits in spam. Send a new test answer first, so you have something to look for. Then check these in order:

- **The account.** The alert goes to the person who turned it on, so check that inbox. If a colleague set up the form, their account may be the only one with alerts.
- **The spam folder.** If the alert is there, mark it as safe so the next ones reach your inbox.
- **The Responses tab.** If your test answer isn't there either, the problem isn't the email. The form may be closed to new responses.
- **The switch itself.** Turn the alert off and on again, then send another test.

If none of these helps and it's a work account, ask whoever manages your company's Google settings. They may have limited something you can't see.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a form that replies to people for you, including on weekends.

## How to send people a copy of their Google Forms answers

The second email is for the person who filled in the form. Google calls it a response receipt, and it contains a copy of what they wrote. Receipts suit registrations and orders, where people want proof of what they chose. A parent who signs up two children for a class can check that both names are there, and they have something to look at if they forget the date.

Google's help page covers this in two topics that belong together:

1. **Collect respondents' email addresses.** Set this up first, because Forms needs to know where to send the copy.
2. **Send response receipts.** This sends the copy itself.

We could only confirm the topic names, so keep [Google's page](https://support.google.com/docs/answer/139706) open for the exact clicks. The labels in your form's settings may differ a little.

[![Google Forms home page](/assets/blog/tools/google-forms.webp)](https://workspace.google.com/products/forms/)

A receipt has one job, which is to repeat people's answers back to them. It doesn't answer their question or say what happens next. For Kim, who wrote because a puppy is biting, it would confirm only that the form knows about the biting.

You can cover part of that gap in the form itself. Add a line above the first question, such as "We reply to every request by the end of the next working day." It costs nothing, it needs no add-on, and people know what to expect before they start. It can't respond to what they write, however, and that takes the third kind of email.

## How to send an automatic reply from Google Forms

A follow-up reply is an email in your own words that goes out as soon as someone sends the form. It matters most when that person needs help, because it's the first thing they hear from you. Compare what Kim would receive on Sunday night:

:::compare
left: Kim gets a receipt
right: Kim gets a reply from you
Her own answers, repeated back | "Thanks for telling us about Biscuit"
No advice | One thing to try tonight
No idea when you'll be in touch | "You'll hear from us by the end of the next working day"
:::

Both emails arrive automatically while you're asleep. After the first, Kim may keep looking for another trainer. After the second, she has something to do and a reason to wait until Monday.

The basic settings of Google Forms don't include a reply like this. There are three ways to add one. They're in order of how much they change: the first two keep your Google Form as it is, and the third replaces it.

### 1. Use the Form notifications add-on for one thank-you note

An add-on is a small extra program that you install into Google Forms. Google's own help page points to one called **Form notifications** for more alert options and customized follow-up emails to the people who fill in your form. Start here if you're happy with Google Forms and want one thank-you note.

An add-on works inside your Google account, so read its listing before you install it, and check four things:

- What access to your Google account it asks for, and whether you're comfortable with that
- How many emails it sends a day, and what happens after that
- Who made it and when it was last updated
- Whether it costs anything

We couldn't confirm prices or limits for this add-on, so check them on the listing. The daily number matters more than it may seem. If your form is shared widely and gets many answers in one day, you want to know whether the last people still get their email.

### 2. Use Google Apps Script if you enjoy a bit of code

Google Apps Script is Google's tool for writing small programs that work with its apps, and it can send an email when a response arrives. It's more flexible than one fixed note, because the program can read the answers before it decides what to write. The dog school's script could mention the dog by name and choose the email by age:

:::board
title: Which reply each owner gets
columns: Answer to "How old is your dog?" | Subject line | What it suggests
#Under 6 months | We got your note about Biscuit | Puppy class
#6 to 12 months | We got your note about Rex | Group class
#Older | We got your note about Molly | One-to-one session
pop: flow | One question picks the email | Kim gets the puppy version
:::

The drawback is upkeep. A script is a program that you own, and nobody else looks after it. Someone may rename a question in the form, the script no longer finds the answer it needs, and the replies stop without anyone being told. If this is the route you choose, make the script one person's job, and have them send a test answer every month.

### 3. Use another form tool when replies matter to your business

The first two ways add the reply from outside the form. The third is to use a form tool with email built in, so that the form and the reply sit in the same place. This is easier to maintain. When you change a question, you can change the email at the same time, and there's no separate piece that can break.

The cost is that you move your form to another tool, and you'll probably pay for it. That's reasonable for some forms and not for others:

- **Strong fit:** forms where each answer could be a new customer.
- **Consider staying with Google Forms:** class quizzes, team polls and anything that only needs an alert.

[Claritia](/) is one option, covered further down. Our list of [Google Forms alternatives](/blog/best-google-forms-alternatives) compares others.

## Examples of Google Forms reply emails

Whichever way you choose, you have to write the email. A good reply does three things: it confirms that you've read the message, it gives the person something useful now, and it says when they'll hear more. The two emails below are written for the puppy form. Change the details and they work for most service businesses.

The first goes out right away. The parts in brackets are filled in from the person's answers:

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

With the blanks filled in, this is how Kim sees it on Sunday night:

:::email
from: Sam at your dog training school
subject: We got your note about Biscuit
Hi Kim, thanks for telling us about Biscuit. A real person reads every form, and you'll hear from us by the end of the next working day.
Something to try tonight: when the biting starts, stop playing, stand still for ten seconds, then offer a toy.
If it's urgent, reply to this email and it comes straight to me.
pop: pen | Two blanks, filled in | Kim and Biscuit come from her answers
:::

The subject line mentions the dog, so Kim knows at once what the email is about. The advice in the middle is short, and she can use it before anyone from the school has called. Giving it away doesn't cost the school a customer. If the tip helps a little, Kim has a reason to believe that the class would help more.

The second email goes out two days later, if you haven't spoken yet:

> **Subject:** Is {dog's name} any calmer?
>
> Hi {first name},
>
> I wanted to check how the last two days went. If you're still getting nipped, our puppy class covers this in week one, and I'm happy to talk it through first.
>
> Would a short call on Thursday or Friday suit you?
>
> Sam

This one waits because it asks for something. On Sunday, Kim wanted help with the biting and wasn't ready to think about a class. By now she has tried the tip and knows whether the problem is still there. The question at the end is easy to answer in a few words, and it moves the conversation forward.

Get these details right before you use the emails:

- **Separate questions.** Ask for the first name and the dog's name in their own fields. If they share one field, the blanks can't be filled in automatically.
- **A promise you can keep.** A late answer is worse when you've named a time. If you're closed on weekends, say "by Monday evening."
- **Wording for people you've already called.** If the second email goes out automatically, some people will receive it after you've spoken to them, so it still needs to make sense.

***Pro tip:** Read the reply out loud before you switch it on. If you wouldn't say "Your submission has been received" to a customer in person, replace it with what you would say.*

## Limits of Google Forms email notifications

[Google Forms](https://workspace.google.com/products/forms/) is Google's tool for forms, surveys and quizzes. It's quick to learn and easy to share, and it's a very good choice for a class quiz or a team lunch. It tells you that something arrived and leaves the follow-up to you.

That's fine when nobody is waiting. For customer requests, the built-in alert has four limits:

- **It doesn't show the answers.** You get a link, so there's always one more click before you know whether a request is urgent.
- **It can't alert a person by answer.** The help page shows a single switch, with nothing like "send wedding requests to Ana." Everyone with alerts on gets all of them.
- **It doesn't reply in your own words.** That takes the add-on or another tool.
- **It doesn't follow up later.** We found nothing on the page about a second email after a wait.

The first three are manageable, at the price of an extra click, a rule for the team or an add-on. The last one costs the dog school the most, because it depends on people remembering. A worried owner who doesn't book on Sunday may still book on Wednesday, but only if someone writes to them, and in a busy week nobody does.

There's also a newer limit on size. The same help page says that starting in September 2026, Forms allows:

:::stats
title: Google Forms limits from September 2026
1 GB | of total storage
500,000 | responses per form
:::

A small team is unlikely to reach the response limit. The storage is easier to fill, for example with a form that asks people to upload photos. If yours does that, check how much space the uploads use.

## How to import a Google Form into Claritia

[Claritia](/) is an agentic marketing platform for forms, emails, social posts and campaigns. It's our product, and it's an example of the third way described above, with the form and the replies in one place.

The usual reason not to change form tools is the work of building everything again. Claritia copies your form from its link, so you don't have to:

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

Claritia only reads the original, so your Google Form stays exactly as it was. You can keep using it while you try the copy, and change the link on your website once you're satisfied.

Each new answer can then start an email workflow, which is a set of emails that go out on their own. For the dog school, that would be the reply on Sunday night, a wait of two days, and then the second email. You can also split the path by an answer, so a biting puppy and a boarding request get different emails. The workflow in this picture does the same for a company that gives quotes:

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

An alert makes sure you hear about each person. A reply makes sure they hear from you. If your form is how customers find you, set up both.

Turn on your alert now and send yourself one test answer. Then read your form again as a visitor who has just sent it, and write down what you'd want to hear in the next hour. That's the first draft of your reply, and you can use it with any of the three methods above.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 30 days to import your form from its link and see a follow-up email go out, with no card needed.
