---
title: Jotform Salesforce Integration: Setup and Field Mapping (2027)
description: Connect Jotform to Salesforce step by step: which fields to match, how to avoid duplicate leads, four tests to run, and what to check when leads go missing.
category: Integrations
kind: integration
date: 2027-04-21
---

Say your company sells cameras and microphones for meeting rooms, and people ask for a quote on your website. A freelance trainer fills in the form, adds three photos of the room she teaches from and presses send. "Thank you! We'll be in touch."

Nobody gets in touch. Salesforce wouldn't save her as a lead, because it wants to know which company she works for. She works for herself. The form didn't ask, so the box was empty, and her request never reached the person who makes the calls.

Connecting Jotform to Salesforce is quick, and it usually looks finished after the first test. The trouble is that when a lead gets lost, neither you nor the customer sees an error. So we'll go a little slower than the setup screen does. We'll get two things from your Salesforce admin, match the questions to the fields, connect the two, and then send four test leads that try to break it.

To connect Jotform to Salesforce, open your form in Form Builder and go to **Settings**, then **Integrations**, then **Salesforce**. Log in, choose what a submission should create, match your questions to Salesforce fields and save. Turn on **Update an Existing Record** and match on email, or people who write twice will show up twice.

- Ask your admin which fields a lead can't be saved without. If one of those is empty, the lead may never arrive.
- Connect with a login that doesn't belong to one employee.
- If your form takes photos, check the storage on your Jotform plan first.

## Two Questions for Your Salesforce Admin

Ask these before you open Jotform. If you are the admin, ask yourself, and be strict.

**"Which fields are required on a lead?"** Every company sets this up differently, and Jotform doesn't know your rules. Get the list and keep it beside you.

**"Can I have a login just for this?"** Jotform connects through a Salesforce user, and from then on it depends on that user. If it's Kevin's, it works for as long as Kevin works there. When he leaves, somebody closes his account, quite rightly, and nobody remembers that the website form was connected through it. A separate user for integrations saves you from that.

While you're talking, check that your Salesforce edition lets outside apps connect. [Salesforce says](https://help.salesforce.com/s/articleView?id=000385436&language=en_US&type=1) that Enterprise, Unlimited, Performance and Developer do. On Professional it's an extra you buy, and that's a phone call you'd rather make before you build the form.

As for Jotform, we read its pricing page and its [Salesforce guide](https://www.jotform.com/help/1063-how-to-integrate-jotform-with-salesforce/) on December 22, 2026, and neither says which plan you need. The free plan is labeled "All Features Included", which is promising. Open a free account and see whether Salesforce lets you connect before you pay for anything.

## Match the Questions to Salesforce Fields First

Do this on paper, or in a document. During the setup you'll be picking fields from long lists, and it goes much better when you already know the answers.

Here's how it could look for the meeting-room company. It's our invention, and so are its numbers.

| Question on the form | Salesforce field | Watch out for |
|---|---|---|
| First name, last name | First Name, Last Name | Use two boxes, because Salesforce does |
| Company name (write "Independent" if you work for yourself) | Company | Leads can fail without it |
| Email | Email | Make it required. You'll use it to spot people you know |
| Phone | Phone | Decide whether you want the country code |
| Where's the room? | Street, City, State, Zip | Match each part to its own field |
| What do you need? | A custom field, like Job_Type__c | Use exactly the same words as Salesforce |
| How did you find us? | Lead Source | Same here |
| Photos | None | These go through a switch called Attachments |

The second row is the one that lost the freelancer. A reader under Jotform's guide found out the hard way that leads weren't created when Company was missing. Asking a freelancer for a company name feels odd, so tell them what to put. "Write Independent if you work for yourself" gives Salesforce something to hold on to, and nobody has to wonder.

Then the two dropdown rows. If Salesforce has a fixed list with "New installation" on it, and your form says "Set up a room", those are two different things as far as Salesforce is concerned. Copy the options over word for word.

And if you're wondering about the `__c`, Salesforce puts it at the end of fields your own company made. It's a handy way to recognize them.

### Photos fill up a Jotform plan faster than people do

Every Jotform plan has a limit on submissions and another on storage. If your form takes photos, look at the storage.

Say the company gets 120 requests a month with four photos each, about 3 MB a photo. That's 480 photos and 1,440 MB, or around 1.4 GB every month.

| Jotform plan | Price a month, billed yearly | Submissions a month | Storage | Full after |
|---|---|---|---|---|
| Starter | Free | 100 | 100 MB | 2 days |
| Bronze | $34 | 1,000 | 1 GB | 3 weeks |
| Silver | $39 | 2,500 | 10 GB | 7 months |
| Gold | $99 | 10,000 | 100 GB | More than 5 years |

Going by submissions, the free plan is a little too small and [Bronze](https://www.jotform.com/pricing/) looks like plenty. It'd be full before the end of the first month. Silver is $5 more and lasts about seven months.

Even then you'd have to clear out old files now and again. Before you delete any, open a few leads in Salesforce and check the photos really are there.

## How to Connect Jotform to Salesforce

These steps follow Jotform's guide, which was last updated on August 7, 2026.

1. Open the form in Form Builder and click **Settings** in the orange bar.
2. Click **Integrations** on the left, then **Salesforce**.
3. Choose **Production**, which is your live Salesforce, or **Sandbox**, which is a practice copy.
4. Click **Continue** and log in with the integration user.
5. Pick an action. There are two, and we'll come to them.
6. Click **Next** and use the arrow to choose a Salesforce object. For new requests, that's Lead.
7. Match each Salesforce field to a question, using your table. **Add Field** at the bottom gives you another row.
8. Turn on **Update an Existing Record** and **Attachments** if you want them, and click **Save**.

If you have a Sandbox, use it in step 3. You're about to invent some customers, and in the live system a keen salesperson may well phone one of them.

When you've saved, the action appears in a list with a gear to edit it, a trash can to delete it and a link called **Action Logs**. Remember that link. When a lead goes missing, the logs are where you'll find out why.

[![Jotform home page](/assets/blog/tools/jotform.webp)](https://www.jotform.com/)

### Which action should you pick?

**Create or Update a Record** is for forms filled in by people you mostly don't know yet. New people become leads. If you've turned on the update switch, people who are already there get their details refreshed. It's the right one for quote requests, and you probably want it too.

**Find Existing Record** is for forms filled in by people you should already know. Think of a warranty claim. If someone is claiming, they've bought something, so the form should look them up. You can switch on **Create a Record** as a backup for the ones it can't find.

## How to Avoid Duplicate Leads

When **Update an Existing Record** is on, Jotform takes the field you chose and looks for the same thing in Salesforce. Found it? It updates that record. Not found? It makes a new one. So everything depends on which field you choose.

Choose email. People spell their names three ways and write their phone number with and without the zero, but they nearly always type their email address the same.

It's tempting to add a second field to be on the safe side, but that makes doubles more likely. If you match on email *and* last name, "Jo Marsh" and "Jo Marsh-Lee" may come out as two people with one email address between them. Every field you add is one more thing that can differ.

People who've already done this left some good advice in the comments under Jotform's guide. One found that matching failed when visitors picked their address from a list, so use a normal email question. Another had Salesforce's own duplicate rules switched on and still got second copies. Don't lean on those alone.

There's one gap you can't close from here. As we read the guide, Jotform only looks inside the object you picked. If somebody bought a camera from you three years ago, they're probably saved as a *contact*. The form makes *leads*. It'll look through the leads, not find them, and add a new one. That's no disaster, since it is a new request. But search for the email before you call, or you'll be introducing yourself to an existing customer.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** to build a request form and the email that thanks people for it.

## Send Four Test Leads

One test with every box filled in tells you that it works for someone careful. Your customers are standing in a meeting room, filling it in on a phone, with five minutes until the next call.

1. **The perfect one.** Fill in everything and add a photo. Compare every field in Salesforce with what you typed.
2. **The one who comes back.** Same email, different phone number. You want one lead with the new number.
3. **The one in a hurry.** Skip everything that isn't required. If no lead appears, there's a field Salesforce insists on and your form doesn't.
4. **The awkward one.** Use a name with an accent and write a very long message. Check that the name is right and the message isn't cut short.

The third test is the one that would have caught the freelancer's empty box. If you only have time for two, do that one and the first.

If you tested in a Sandbox, you'll need to connect again to Production afterwards. Readers have asked Jotform for a way to carry the matching across, so expect to do it twice. This is when you'll be glad you wrote it down.

## Jotform Leads Not Showing Up in Salesforce?

Start with the **Action Logs**, then look for your problem here.

| What you see | What probably happened | What to do |
|---|---|---|
| Leads stopped and nobody touched the form | The Salesforce user behind it was closed | Reconnect with the integration user |
| Some people never arrive | A field Salesforce requires was empty | Make that question required |
| The same person twice | The update switch is off, or it's matching on the wrong field | Match on email |
| The lead came without photos | Attachments is off | Edit the action and turn it on |
| A copied form uses an old login | The connection was copied too | Delete it and connect again |

About that first row: in November 2025, a reader wrote that there was no way to swap the user on an existing connection, so they had to build it again from scratch. It may have changed since. With a separate login from the start, you'll never need to know.

The requests themselves should still be in Jotform the whole time. Once it's fixed, compare the dates in both, find the gap, and add the missing ones by hand. Then call them first.

## When One Direction Isn't Enough

Jotform sends things to Salesforce, and that's where it ends. If your team does everything from Salesforce after that, wonderful, you're done.

It gets awkward when a different tool sends your emails. A customer says yes on the phone, and the salesperson marks it in Salesforce. The email tool has no idea, so on Friday it writes to ask whether they're still thinking about it, when the cameras have already been installed.

[Claritia](/) is an AI marketing platform with a two-way Salesforce sync for that situation. Its form creates the lead or contact, matched by email, and changes in Salesforce come back to it every five minutes, so the emails know what sales knows. The owner and the lead status stay as Salesforce has them. Every form answer and email appears on the record as a completed task.

It costs a lot more. The [Salesforce sync](/integrations/salesforce) is only on Claritia's Scale plan, at $499 a month or $399 billed yearly, and you'd have to rebuild your form, because it doesn't take answers from Jotform. If it replaces an email tool and a social media tool you already pay for, do the sum. If you only want form answers in Salesforce, stay with Jotform. Silver at $39 does that.

## Conclusion

The connection takes a few minutes. The two questions for your admin and the four test leads take an hour, and they're the difference between a form that works and one that seems to.

If your form is already live, do test number three today. Leave every optional box empty, press send, and go and see whether you exist.

> **[Try Claritia free](https://app.tryclaritia.com/signup)** for 14 days, no card needed, to see a form and its follow-up emails working together.

## FAQ

### Does Jotform integrate with Salesforce?

Yes, it's built in. A submission can create, update or find a record, and it can send along uploaded files and a PDF of the answers.

### Is the Jotform Salesforce integration free?

Jotform doesn't say it costs extra, and it doesn't name a plan either. Try it with a free account, which takes 100 submissions a month. If you'd like to compare the plans, we've written about [Jotform's pricing](/blog/jotform-pricing).

### Can Jotform update a contact that's already in Salesforce?

Yes. Pick **Create or Update a Record**, choose Contact as the object, and turn on **Update an Existing Record** with email as the match.

### Does it work with custom objects?

You choose the object from a list, so look for yours there. If it's missing, your admin should check what the integration user is allowed to see.

### Can Jotform add people to a Salesforce campaign?

We couldn't confirm it. A reader said in 2023 that the newer version had lost this. Check the list in your own account before you plan an event around it.

### Do I need Zapier for this?

Not for the normal cases. It's handy when one submission should set off several things in different apps.
