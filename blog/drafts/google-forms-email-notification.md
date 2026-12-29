---
title: Google Forms Email Notifications: Setup and Follow-Up Replies (2027)
description: Turn on Google Forms email notifications in four clicks, add your teammates, send people a copy of their answers, and set up a reply in your own words.
category: Integrations
kind: integration
date: 2027-01-22
---

It takes four clicks:

1. Open your form in Google Forms.
2. Click **Responses** at the top.
3. Click **More**, the three dots.
4. Click **Get email notifications for new responses**.

That's the whole setup, straight from [Google's help page](https://support.google.com/docs/answer/139706). From now on you get an email whenever somebody fills in your form. If that's all you came for, send yourself a test answer and you're done.

If you're still here, something isn't quite right yet. Maybe the email doesn't arrive. Maybe it does, and it only says that *someone* wrote *something*. Or maybe it has dawned on you that you're the only one who got an email. The person who filled in the form got a purple page that says their response was recorded, and then silence.

This guide covers all of that: alerts for the whole team, what to check when they don't come, how to send people a copy of their answers, and three ways to send a proper reply, with emails to copy.

## The Three Emails People Mean by "Notification"

A lot of the confusion around Google Forms comes from one word doing three jobs.

| The email | Who gets it | What's in it | Where you set it up |
|---|---|---|---|
| The alert | You | A note that someone answered, and a link | Four clicks, above |
| The receipt | The person who filled in the form | A copy of what they wrote | Another setting in Google Forms |
| The reply | The person who filled in the form | Whatever you'd like to say | An add-on, a script or another tool |

Take a small company that makes a checkout app for online stores. When something goes wrong, customers fill in a form called "Something's broken", with a name, an email address, the address of the store and "What do you see?"

On a Sunday afternoon, Dana fills it in. The checkout page in her store has gone blank, so nobody can buy anything.

With no settings changed, her answer sits in the form and nobody knows. With the alert, the support team knows. With the receipt, Dana gets a copy of her own words. With the reply, she hears that somebody is looking at it, and how to switch back to the store's standard checkout in the meantime.

Which ones do you need? For a team lunch or a quick poll at work, the alert is plenty. For a registration, add the receipt, so people can check what they signed up for. For anything where a person is waiting for you, like a question, a quote or a broken checkout, you want the alert and the reply.

## Getting the Alert to the Right People

The alert goes to the Google account you were signed in with when you clicked. That sounds obvious until you've set up the form at home, on your own laptop, in your private account. Then your customers' reports arrive between your cousin's photos and a parcel notice.

So check the account in the corner of the screen before you turn it on. Then open the form's public link, fill it in the way a visitor would, and wait for the email. Do it now, while you're thinking of it.

If you ever want the alerts to stop, click the same option again.

### Send Google Forms alerts to more than one person

Each person has to turn on the alert for themselves, and to do that they need to be able to edit the form.

Say Priya and Tom both answer support questions at the checkout company. The form is shared with both of them as editors. Each one opens it in their own account and does the four clicks. If Tom can't find the **Responses** tab, he probably isn't an editor yet.

Then you get a new problem. Two people get the same alert, and each is sure the other one has answered. Dana waits. Or they both write to her, with two different fixes.

Any rule is better than none. Priya takes weekdays, Tom takes weekends. Or send the answers to a spreadsheet from the **Responses** tab, add a column called "Who's on it?", and whoever sees it first types their name. We like the second one, because an empty box is easy to spot.

### The alert doesn't tell you what they wrote

This surprises people. The email says there's a new response and gives you a link. You have to open the form to find out whether somebody's checkout is down or they'd like to change a button color.

Google's help page shows one switch, on or off. It doesn't mention any way to say "only email me the urgent ones" or "send these to Tom". If you need the answers in the email itself, look at the add-on further down, or at a different form tool.

A small thing that helps: make a filter in Gmail that puts these alerts under their own label. They stop drowning in the rest of your inbox, and you can see which ones you haven't dealt with.

## Google Forms Notifications Not Working?

Most of the time the email was sent, and it's somewhere you aren't looking. Send a fresh test answer and then go down this list:

1. **Is it in another account?** Look in the inbox of whoever turned the alert on. If a colleague built the form, they may be the only one getting anything.
2. **Is it in spam?** If so, mark it as safe.
3. **Did the answer arrive at all?** Open **Responses**. If your test isn't there, the email isn't the problem. The form may have stopped accepting answers.
4. **Is the switch really on?** Turn it off, turn it on, test again.

Still nothing, and it's a work account? Ask the person who runs Google Workspace at your company. They may have restricted something that you can't see from your side.

## Sending People a Copy of Their Answers

Google calls this a response receipt. It's useful whenever somebody might later wonder what they wrote: which webinar session they picked, how many seats they asked for, whether they remembered to mention captions.

It takes two settings, and the order matters:

1. **Collect respondents' email addresses.** Without this, Forms has nowhere to send the copy.
2. **Send response receipts.** This is the copy itself.

Those are the names Google's help page uses. We read it on December 22, 2026, and we could confirm the two topics but not every click inside them, so keep the page open while you do it.

[![Google Forms home page](/assets/blog/tools/google-forms.webp)](https://workspace.google.com/products/forms/)

A receipt only repeats what people wrote, though. Dana already knows her checkout page is blank. She'd like to know what happens next.

You can cover some of that without any settings. Write it at the top of the form: "We check this form until 8 pm every day, weekends included, and we'll email you the same evening." Now everyone knows what to expect before they've typed a word.

## How to Send an Automatic Reply From Google Forms

A reply in your own words isn't part of the basic settings. There are three ways to get one, and they go from small to big.

### 1. The Form notifications add-on

An add-on is a little extra program you install into Google Forms. Google's help page itself points to one called **Form notifications**, for more alert options and for custom follow-up emails to the people who answer. If you like Google Forms and want one friendly thank-you, start here. It would be enough for the checkout company.

It'll work inside your Google account, so read its listing first. Who made it, and when was it last updated? What does it want access to? Does it cost anything? And how many emails will it send in a day? We couldn't confirm the price or the limit, and that last one matters. If your app goes down and a hundred customers fill in the form in an hour, you don't want the last twenty to hear nothing.

### 2. A script, if somebody enjoys that

Google Apps Script lets you write small programs that work with Google's apps, and one of them can send an email when an answer comes in. A script can read the answer first. So if somebody ticks "Billing question" instead of "Something's broken", they can get a different email, one that says where to find their invoices and who to ask about them.

The catch is that you own it. One day someone rewrites a question on the form. The script goes looking for the old one, doesn't find it, and the replies stop. Nobody gets told. If you go this way, put one person in charge of it, and have them send a test answer on the first of every month.

### 3. A form tool that sends email too

Here the form and the reply live in the same place, so when you change a question you can fix the email while you're there. You'll be moving your form, and probably paying, so it's only worth it when an unanswered form costs you something. For a business that gets its customers this way, it does.

There's an example further down, and we've compared others in our list of [Google Forms alternatives](/blog/best-google-forms-alternatives).

## What to Write in the Reply

People tend to set up the tool and then freeze in front of the empty email. A good reply only has to do three things. Say you've got it. Give them something useful to do right now. Say when they'll hear from a person.

This is the one Dana gets. The bits in brackets get filled in from her answers.

:::copy The reply that goes out right away
**Subject:** We've got your report about {store address}

Hi {first name},

Thanks for telling us. Somebody on our support team reads every report, and we'll email you before 8 this evening with what we've found, or in the morning if it's already later than that.

Until then, you can keep selling. Open the app's settings and turn on "Use standard checkout". Your customers will see your store's own checkout page, and nothing in your setup will be lost.

If the page comes back before you hear from us, just reply to this email and tell us roughly when. It helps us find the cause.

Tom
:::

Notice there's no "your submission has been received". You wouldn't say that to a customer on the phone.

The same three parts work for a quote request, for example at a company that builds apps for other businesses:

:::copy The same reply for a quote request
**Subject:** Your quote for {project}

Hi {first name},

Thank you, we've got everything we need to start. You'll have a price from me by the end of tomorrow.

If you have a sketch or a screenshot of what you need, reply with it. A picture usually tells me more than the description does, and it makes the price more exact.

Need it sooner? Call me on {your number}.

{your name}
:::

And because people get busy, a second one two days later, if you haven't spoken:

:::copy Two days later
**Subject:** Any questions about {project}?

Hi {first name},

I wanted to check that my last email reached you. Is there anything you'd like to change, or anything I should explain better?

I'm around on Thursday and Friday if it's easier to talk.

{your name}
:::

Two practical things before you use these. Ask for the first name in its own box, because "Dana Reyes, or ask for Mike in IT" doesn't work after "Hi". And only promise a time you can keep. If you're closed on weekends, write "by Monday evening". People are happy to wait until Monday if you've said Monday.

## How to Do It in Claritia

[Claritia](/) is a marketing platform for email, forms and social posts. It's an example of the third way, and you don't have to rebuild your form to try it, because it can copy the one you have:

1. Go to **Forms** and pick **Import from Google Forms**.
2. Paste the form's edit link. That's the one from your address bar while you're editing, not the one you send people.
3. The first time, sign in with Google.

You get a draft with the same questions. Your Google Form isn't touched, so you can run both until you're happy and then swap the link on your website. The old answers stay in Google. Only new ones come to Claritia.

After that, an answer can start a series of emails: the reply right away, a two-day wait, the second email. It can also send different emails for different answers.

![A Claritia workflow that starts from a form, splits by team size and sends a different follow-up on each side](/assets/blog/ui/ui-forms-follow-up.webp)

The import and follow-up emails are on every plan, including the Free one. To write the emails in your own words and choose the timing, you need Growth, at $59 a month or $47 billed yearly, with 2,500 form answers a month. If you want follow-ups to come from your own domain, that starts on Pro, at $199 or $159 billed yearly.

The Free plan covers 100 form answers and 500 emails a month, but the reply can't be in your own words and the form carries a Claritia badge. The checkout company needs to tell Dana how to switch back to the standard checkout, so the Free plan wouldn't do, and the add-on is a cheaper way to send that one reply. For a business where every form could be a new customer, have a look at the [Google Forms import](/integrations/google-forms).

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to bring your Google Form over and see a reply go out after it.

## One New Limit to Know About

Google's help page says that from September 2026, a form can hold 500,000 responses and Forms has 1 GB of storage in total. You won't reach the first number. You might reach the second if your form asks for photos, because everybody's phone takes enormous ones. If yours does, check every few months how much space they're using.

## Conclusion

If you only want to know when an answer comes in, the four clicks at the top are all you need. If somebody is waiting to hear from you, give them a reply as well, even if it's one line at the top of the form for now.

Turn on the alert if you haven't yet. Then fill in your own form, look at the page that comes up afterwards, and ask yourself what you'd want to know at that moment. That's the first line of your reply.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, with no card, if you'd like the form and the reply in one place.

## FAQ

### Can Google Forms email me the answers themselves?

The built-in alert doesn't. It gives you a link to them. For the answers in the email, try the Form notifications add-on or a different form tool.

### Can Google Forms notify more than one person?

Yes, but each one has to do it themselves. Make them editors of the form, and have them turn on the alert in their own account.

### Does the person who fills in the form get an email?

Only if you turn on response receipts, and then it's a copy of their answers. Your own message needs an add-on, a script or another tool.

### Do I have to pay for Google Forms notifications?

Google's help page doesn't mention a plan for them. If you can't find the option at work, ask your Google Workspace admin.

### How do I turn off Google Forms notifications?

**Responses**, then the three dots, then click the notification option again. It only turns off yours. The other editors keep getting theirs.

### Can the answers go to a spreadsheet as well?

Yes, from the **Responses** tab, and the alerts keep working. If a spreadsheet is where your team lives, we've also compared [form builders for Google Sheets](/blog/best-google-sheets-form-builders).
