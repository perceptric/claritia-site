"""CRMs."""
from integration_art import *

USES = {}

USES["hubspot"] = dict(
    color="#ff7a59",
    sub="Your website brings people in and HubSpot keeps track of them. Claritia joins the two, so every lead arrives with its details filled in and hears from you within minutes.",
    uses=[
        ("New leads", "Every website lead is in HubSpot with its story attached",
         "Copying leads from an inbox into HubSpot takes time, and details get lost on the way. With Claritia, the contact is created as soon as someone fills in your form, with their company, budget and request already in place. Your team opens the record and knows what to talk about.",
         scene(cap(.1, "HubSpot contact"), rec("hubspot.svg", "woman-curls", "Priya Shah", "Head of Operations at Alder &amp; Co", [("Email", "ps@alder.example"), ("Company size", "50 to 200"), ("Budget", "$20,000"), ("Go-live date", "March")],
               [(IC["users"], "Added to “Demo requests”", "The HubSpot list you picked"), (IC["check"], "Freely given consent", "Ticked the consent box")], right=tag("New")))),
        ("Follow-up", "Keep writing to new leads once they’re in HubSpot",
         "A new contact in HubSpot still has to hear from someone. When a person fills in your Claritia form, they’re added to HubSpot and an email series starts in your brand, so a download or an inquiry is never the last time someone hears from you.",
         scene(flow((lg("hubspot.svg"), "Added to HubSpot", "From your 2027 buyer’s guide form"), (IC["mail"], "The guide, right away", "Subject: Your buyer’s guide is here"), (IC["clock"], "Wait 3 days", "Then check whether they clicked"), (IC["mail"], "A case like theirs", "Subject: How other teams made the switch")),
               said(2, IC["check"], "61 people got the series this month", "Sent automatically"))),
        ("Lists", "Put each lead on the right HubSpot list",
         "A webinar guest and a demo request need different things from your team. Each form can add its people to the HubSpot list you choose, so they’re sorted from the start. You can build your HubSpot views and workflows on lists that fill themselves.",
         scene(win("hubspot.svg", "List: Autumn webinar", rows([(face("man-beard"), "Tom Becker", "Marketing Lead", tag("Added")), (face("woman-notes"), "Ana Ruiz", "Head of Sales", tag("Added")), (face("man-gray"), "Leon Hart", "Operations Manager", tag("Added"))]), right="128 contacts"),
               wire(1.1), mail(1.4, "Northwind", "To Tom, a minute after signing up", "Your webinar seat is saved", "Thursday at 5 PM. Here’s what we’ll cover and how to join.", "Add to calendar"))),
    ],
    band=("Tell Claritia what your next HubSpot lead should hear", "It writes the form, the emails and the timing in your brand. You read it through and switch it on.", ["A demo request form that goes to HubSpot", "Three emails after someone downloads our guide", "A webinar form that fills a HubSpot list"]))

USES["salesforce"] = dict(
    color="#0d9dda",
    sub="Marketing runs the campaigns and sales lives in Salesforce. Claritia keeps both sides looking at the same people, so leads arrive complete and your emails keep up with what sales changes.",
    uses=[
        ("New leads", "Web leads that sales can work without asking around",
         "Web-to-lead forms often hand over a name, an email and little else. Claritia asks the questions your team needs, then creates the Salesforce lead with every answer in its field, including the custom ones. If the person is already in Salesforce, the answers go to the record you have.",
         scene(cap(.1, "Salesforce lead"), rec("salesforce.svg", "man-suit", "Marcus Webb", "VP Finance at Harlow Group", [("Lead status", "Open"), ("Employees", "850"), ("Current system", "NetSuite"), ("Go-live date", "Q2 2027")],
               [(IC["check"], "Form completed: Talk to sales", "Logged as an activity on the lead"), (IC["mail"], "Email sent: Thanks, Marcus", "Logged as an activity on the lead")], crumb="Lead", right=tag("New", "b")))),
        ("Two-way sync", "Your emails know what changed in Salesforce",
         "A “still interested?” email the day after someone signs makes your company look disorganized. Leads, contacts and accounts come into Claritia every five minutes, so when sales updates a status, your lists and emails follow it.",
         scene(win("salesforce.svg", "Marcus Webb, Harlow Group", stats([("Employees", "850"), ("Owner", "Maya Lin"), ("Lead status", "Converted")])), wire(.9),
               win("", "Who gets which email", rows([(IC["mail"], "“Still weighing it up?”", "For open leads", tag("Marcus left", "x")), (IC["mail"], "“Welcome aboard”", "For new customers", tag("Marcus joined"))], d=1.3, gap=.4), right="Updated 2 min ago"))),
        ("Campaigns", "See which event or guide brought each lead",
         "When registrations live in one tool and revenue in another, nobody can say what worked. Each form can add its people to a Salesforce campaign, so your webinar, your guide and your trade show all appear in the reports your leadership already reads.",
         scene(win("salesforce.svg", "Campaign: Autumn webinar", big(.2, "Members from the sign-up form", "186", "in 9 days"), rank([(IC["cal"], "Autumn webinar", "186", 96), (IC["page"], "Buyer’s guide", "121", 63), (IC["users"], "Trade show form", "74", 39)], d=.6), right=tag("Active")),
               said(1.7, IC["chart"], "Three campaigns, one report", "Each person is a member of the campaign that brought them in"))),
    ],
    band=("Give sales leads they’d have written up themselves", "Describe what your team needs to know before a first call. Claritia builds the form and the emails that follow.", ["A talk-to-sales form that asks about team size", "A webinar sign-up that fills our Salesforce campaign", "A welcome series for new customers"]))

USES["pipedrive"] = dict(
    color="#017737",
    sub="Pipedrive is where your deals move forward. Claritia fills it with people who have asked to hear from you, and keeps them warm until someone calls.",
    uses=[
        ("New leads", "Your reps start with the answers",
         "A name and an email don’t tell a rep whether to call today or next week. Ask about budget, timing and need in your form. Claritia adds the person to Pipedrive and emails every answer to your team, so they can call the best ones first.",
         scene(cap(.1, "Pipedrive person"), rec("pipedrive.png", "man-denim", "Jonas Keller", "Keller Fitouts", [("Phone", "+1 555 0142"), ("Email", "jonas@keller.example")], crumb="People", right=tag("New")), said(1.5, IC["mail"], "Office refit, 40 desks, $35,000, in February", "All of his answers, in your team’s inbox"))),
        ("Repeat buyers", "One history for every buyer, however often they ask",
         "Good customers come back, and often with a different request. Claritia finds the person by email before adding anything, so a second quote request never makes a second Jonas in Pipedrive. Every request he sent is on his page in Claritia.",
         scene(form(.2, "Request a quote", [("Email", "jonas@keller.example"), ("Project", "Second floor, 25 desks")], "Send request"), wire(.8),
               win("", "Jonas Keller", rows([(IC["form"], "Second floor, 25 desks", "Today", tag("New")), (IC["form"], "Office refit, 40 desks", "January", "")], d=1.2), right="2 requests"), said(2, lg("pipedrive.png"), "Still one person in Pipedrive", "Matched by email"))),
        ("Follow-up", "The first reply goes out while your rep is on another call",
         "Buyers usually ask several companies at once, and a quick answer keeps you in the running. Claritia sends a personal email a few minutes after the request, with the information people ask for most. Your rep picks up a conversation that has already begun.",
         scene(flow((IC["form"], "Quote requested", "2:14 PM"), (lg("pipedrive.png"), "Person added to Pipedrive", "2:14 PM"), (IC["mail"], "“Thanks Jonas, here’s how we price a refit”", "2:19 PM"), (IC["mail"], "“Three weekend projects we’ve done”", "Two days later")))),
    ],
    band=("Fill the first column of your pipeline", "Tell Claritia what you sell and what a good lead looks like. It makes the form, the page and the emails.", ["A quote form that asks for budget and start date", "An email for leads who went quiet", "A landing page for our weekend refits"]))

USES["attio"] = dict(
    color="#407ff2",
    sub="Attio lets you shape a CRM around how your company works. Claritia brings the people in: everyone who fills in your form is there by name, and hears from you the same day.",
    uses=[
        ("Waitlists", "Turn a launch waitlist into a list you can work through",
         "A waitlist is only useful if you know who’s on it. Ask two or three good questions when people sign up, and each person arrives in Attio with their name, email and job title. Their answers are in Claritia, so you can invite the best fit first.",
         scene(sheet("", "Waitlist", ["Person", "Team size", "Uses today"], [["Ines Duarte", "11 to 50", "Spreadsheets"], ["Sam Okoro", "2 to 10", "Notion"], ["Yuki Tan", "51 to 200", "HubSpot"], ["Elle Novak", "11 to 50", "Pen and paper"]], new=3, right="412 people"),
               said(2.3, lg("attio.png"), "All 412 are in Attio too", "With their name, email and job title"))),
        ("Every relationship", "One CRM for customers, partners and candidates",
         "Early teams meet investors, partners and future hires as often as customers. Give each group its own form with its own questions, and they all arrive in Attio as people you can find. No one gets lost in a shared inbox.",
         scene(hub((lg("attio.png"), "Attio", "People"), [(face("woman-blue"), "Rosa Lind", "Partner at Lind Studio"), (face("man-laugh"), "Theo Grant", "Head of IT"), (face("woman-board"), "Mina Park", "Product designer"), (face("man-gray"), "Paul Reyes", "Investor")]))),
        ("Onboarding", "New sign-ups hear from a founder on day one",
         "Personal emails win early customers, but they’re hard to keep up once sign-ups grow. Claritia sends a short note from your own address when someone joins, and a second one if they haven’t clicked. Their Attio record is waiting when they write back.",
         scene(mail(.2, "Dana at Fieldnote", "To Ines, 5 minutes after signing up", "Hi Ines, I’m one of the founders", "You mentioned spreadsheets. What’s the one report you’d love to stop making by hand?", "Tell me about it"), wire(1),
               rec("attio.png", "woman-hoops", "Ines Duarte", "Added from your waitlist form", [("Email", "ines@fieldnote.example"), ("Job title", "Finance lead")], d=1.2, crumb="People"))),
    ],
    band=("Bring your next hundred people into Attio", "Describe your launch and who it’s for. Claritia builds the page, the form and the first emails.", ["A waitlist page for our beta", "A partner form for agencies", "A founder’s welcome email for new sign-ups"]))

USES["close"] = dict(
    color="#4463ff",
    sub="Close is built for teams that pick up the phone. Claritia sends it people who asked to be called, with their number, and tells your team what they asked and the best time to reach them.",
    uses=[
        ("Calling", "Call new leads while they still have your page open",
         "The longer a lead waits, the less likely they are to answer. Each request becomes a Close lead in moments, with a phone number to dial, and the reason for the call lands in your team’s Slack. They can open with the right question.",
         scene(form(.2, "Can we call you?", [("Phone", "+1 555 0177"), ("About", "Moving 6 trucks to a new plan"), ("Best time", "This morning")], "Request a call"), wire(.8),
               win("close.png", "Nadia Brooks", at(1.1, two("nadia@brooks.example", "Added 40 seconds ago"), "iv-pad"), at(1.4, f'<span class="iv-btn">{IC["phone"]}Call +1 555 0177</span>', "iv-pad"), right=tag("New lead")), said(1.8, lg("slack.svg"), "Moving 6 trucks to a new plan", "Her answers, in your team’s Slack"))),
        ("Prioritizing", "Start the day with a call list in the right order",
         "Not every lead deserves the first call of the morning. Ask about size and urgency in the form, and send the answers to a Google Sheet while the lead goes to Close. Sort the sheet and your team spends its best hours on the people most ready to buy.",
         scene(sheet("googlesheets.svg", "Leads to call today", ["Lead", "Fleet", "Needs it"], [["Brooks Haulage", "42 trucks", "This week"], ["Pine Street Foods", "18 trucks", "This month"], ["Orchard &amp; Sons", "9 trucks", "This month"], ["Kite Couriers", "4 vans", "Just looking"]], new=4, right="4 leads"))),
        ("Missed calls", "Stay in touch with the people who didn’t pick up",
         "Most first calls go to voicemail, and few leads call back. Claritia keeps the conversation going by email, starting with a short note and following with something useful. When they’re ready, they reply and your team takes over in Close.",
         scene(mail(.2, "Leo at Fleetwise", "To Nadia, the same afternoon", "I tried to reach you today", "You asked about moving 6 trucks. Here’s what the switch looks like, week by week.", "See the plan"), wire(1.1),
               said(1.4, face("woman-ponytail"), "“This is helpful. Can you call at 4?”", "Nadia replied to the email"))),
    ],
    band=("Keep your team on the phone with people who want the call", "Tell Claritia who you want to reach. It writes the form and the emails around it.", ["A call-me-back form for fleet owners", "An email for leads we couldn’t reach", "A page that explains switching in three steps"]))

USES["zoho-crm"] = dict(
    color="#e42527",
    sub="Zoho CRM runs the sales side of your business. Claritia handles the part before it: the page people land on, the questions you ask and the emails that bring them back.",
    uses=[
        ("Quotes", "Price the job on your website and send the lead to Zoho",
         "Customers want a rough price before they talk to anyone. Let them work it out in your form, and Zoho CRM gets the lead while your team gets everything they chose by email. You talk to people who have seen the price and still want to go ahead.",
         scene(pay(.2, "", "Your solar estimate", [("14 panels", "$9,800"), ("Battery, 10 kWh", "$6,400")], ("Estimate", "$16,200"), "Send me this estimate"), wire(1),
               rec("zoho.svg", "man-red", "Arjun Mehta", "Lead from Solar estimate", [("Phone", "+1 555 0163"), ("Lead Source", "Claritia")], d=1.2, crumb="Leads"), said(2.3, IC["mail"], "14 panels, 10 kWh battery, $16,200", "What he chose, in your team’s inbox"))),
        ("Dealers", "Bring dealer and reseller requests into one place",
         "Partner requests often arrive through email, phone and trade shows, then sit with whoever received them. One dealer form collects the same facts from everyone, and each request becomes a Zoho lead your whole team can see.",
         scene(win("zoho.svg", "Leads: dealer requests", rows([(face("woman-scarf"), "Farah Aziz", "Showroom owner", tag("New")), (face("man-white-shirt"), "Pavel Novak", "Purchasing manager", tag("New")), (face("woman-long-hair"), "Lucia Mora", "Head of retail", tag("New"))], d=.3, gap=.4), right="3 this week"),
               said(1.8, IC["mail"], "Each one got your dealer pack", "Sent a minute after they applied"))),
        ("Nurturing", "Look after leads that aren’t ready yet",
         "A solar system or a new machine can take months to decide on. Claritia sends a helpful email every week or two in the meantime, so you’re the company they remember. Your sales team can keep its attention on this month’s deals.",
         scene(win("", "While they decide", rows([(IC["mail"], "What installation day looks like", "Week 1", tag("Sent")), (IC["mail"], "How the battery pays for itself", "Week 3", tag("Sent")), (IC["mail"], "Questions to ask any installer", "Week 5", tag("Sent")), (IC["mail"], "Is your roof ready for spring?", "Week 8", tag("Next", "b"))], gap=.3), right="Email series"),
               said(1.9, face("man-red"), "Arjun clicked “Book a roof check”", "Eight weeks after his first visit"))),
    ],
    band=("Send Zoho better leads this week", "Describe what you sell and Claritia makes the estimate form, the page and the follow-up emails.", ["An estimate form for solar panels", "A dealer application form", "Emails for people who take months to decide"]))

USES["dynamics-365"] = dict(
    color="#0b53ce",
    sub="In a larger company, a website lead can pass through three teams before anyone replies. Claritia puts it in Dynamics 365 straight away and sends the first answer on your behalf.",
    uses=[
        ("Contact forms", "Replace the shared “info@” inbox",
         "Requests sent to a general address wait for someone to read them, work out what they mean and pass them along. A clear form asks the right questions for each topic, then creates the lead in Dynamics 365 and emails the answers to your team. Nobody has to retype an email.",
         scene(form(.2, "How can we help?", [("Topic", "New facility"), ("Site", "Leeds, 12,000 sq ft"), ("Timeline", "Open by September")], "Send"), wire(.8),
               rec("dynamics.png", "woman-notes", "Helen Marsh", "Facilities Director, Corvane", [("Email", "helen@corvane.example"), ("Phone", "+44 113 555 0110")], d=1.1, crumb="Leads", right=tag("New")), said(2, IC["mail"], "New facility, Leeds, by September", "Her answers, in your team’s inbox"))),
        ("Microsoft 365", "One request reaches everyone who needs it",
         "Sales works in Dynamics 365, project managers in Teams and finance in Excel. Claritia sends the same request to all three, so each group sees it where they already work. Nobody has to forward anything.",
         scene(hub((IC["form"], "Helen’s request", "New facility, Leeds"), [(lg("dynamics.png"), "Dynamics 365", "A new lead for sales"), (lg("teams.png"), "Teams", "A post in New projects"), (lg("excel.png"), "Excel", "A row for the forecast"), (IC["mail"], "Helen’s inbox", "A reply with next steps")]))),
        ("Events", "Bring the people you met at an event back with you",
         "Business cards from a trade show often take a week to type up, and by then the conversation has cooled. Let visitors fill in a short form at your stand. They’re in Dynamics 365 before the hall closes, and your follow-up email is already with them.",
         scene(win("dynamics.png", "Leads: Build Expo", big(.2, "Added at the stand", "94", "in two days"), rows([(face("man-beard"), "Owen Clarke", "Site manager", tag("9:42")), (face("woman-braids"), "Tara Singh", "Project architect", tag("9:47")), (face("man-gray"), "Felix Baum", "Head of procurement", tag("9:51"))], d=.7), right="Today"),
               said(1.8, IC["mail"], "“Good to meet you at Build Expo”", "On its way to all 94"))),
    ],
    band=("Give every inquiry a proper answer on the first day", "Claritia builds the form, routes the details to your tools and writes the reply.", ["A contact form with a question for each department", "A form for our trade show stand", "A thank-you email after an event"]))

USES["gohighlevel"] = dict(
    color="#ff9f1c",
    sub="You’ve built the automations in GoHighLevel. Claritia gives them something good to start with: well-designed forms and pages for each client, in that client’s own brand.",
    uses=[
        ("Automations", "Start your GoHighLevel automations the moment a lead arrives",
         "An automation can only be as quick as the form that feeds it. Claritia creates the contact in GoHighLevel right after the form is sent, so your texts, tasks and pipelines begin while the person is still thinking about it.",
         scene(form(.2, "Get your free roof check", [("Name", "Carla Jensen"), ("Phone", "+1 555 0109"), ("Roof age", "18 years")], "Book my check"), wire(.8),
               win("gohighlevel.png", "Automation: New roof lead", rows([(IC["users"], "Contact created", "Carla Jensen", tag("Done")), (IC["chat"], "Text sent", "“Hi Carla, thanks for reaching out”", tag("Done")), (IC["check"], "Task for the crew", "Call before 5 PM", tag("Open", "b"))], d=1.2, gap=.35), right="Running"))),
        ("Client work", "Give every client a form that looks like their own site",
         "Clients notice when a form looks borrowed. Claritia reads each client’s website and matches its colors, fonts and buttons, so you can launch a roofer in the morning and a dentist after lunch. Each client gets a Claritia workspace of its own.",
         scene('<div class="iv-trio">' + at(.3, '<p style="--c:#b4532a">Ridgeline Roofing</p><b>Free roof check</b><span></span><span></span><i>Book my check</i>', "rw-c iv-tri", "div") + at(.6, '<p style="--c:#1f7a8c">Bright Smile Dental</p><b>New patient form</b><span></span><span></span><i>Request a visit</i>', "rw-c iv-tri", "div") + at(.9, '<p style="--c:#5b3f8f">Lotus Yoga</p><b>First class free</b><span></span><span></span><i>Save my spot</i>', "rw-c iv-tri", "div") + "</div>", wire(1.3),
               win("", "Your client workspaces", rows([(IC["users"], "Ridgeline Roofing", "Free roof check", "14"), (IC["users"], "Bright Smile Dental", "New patient form", "9"), (IC["users"], "Lotus Yoga", "First class free", "22")], d=1.6), right="New leads today"))),
        ("Campaigns", "Launch a client’s offer in an afternoon",
         "A seasonal offer needs a page, a form, a few emails and some posts, and that’s usually a week of back and forth. Describe the offer once and Claritia drafts all of it for you to review. The leads go to GoHighLevel as usual.",
         scene(at(.1, IC["spark"] + "<span>Spring gutter cleaning, $99, homeowners in Tulsa</span>", "rw-c iv-ask"), win("", "Ready for your review", rows([(IC["page"], "Landing page", "“$99 to clear every gutter”", tag("Draft", "b")), (IC["form"], "Booking form", "Address, house size, best day", tag("Draft", "b")), (IC["mail"], "3 emails", "Offer, reminder, last call", tag("Draft", "b")), (IC["heart"], "5 posts", "Facebook and Instagram", tag("Draft", "b"))], d=.9, gap=.3)),
               said(2.4, lg("gohighlevel.png"), "Leads go to GoHighLevel", "Into the contacts your automations watch"))),
    ],
    band=("Take on another client without another late night", "Describe the business and the offer. Claritia makes the page, form, emails and posts in that client’s brand.", ["A free roof check campaign for Ridgeline", "A new patient form for a dentist", "A $99 spring offer with three emails"]))

USES["freshsales"] = dict(
    color="#f26722",
    sub="Freshsales ranks your leads by how likely they are to buy. Claritia brings in the people to rank, and keeps every lead interested while your team works from the top.",
    uses=[
        ("Lead scoring", "Give your lead scores more to work with",
         "A contact with only an email address is hard to score. Ask for a job title and a phone number in your form, and Freshsales gets them with the contact. The people most likely to buy are easier to pick out.",
         scene(win("freshsales.png", "Contacts by score", rank([(face("woman-studio"), "Gwen Adler", "92", 92), (face("man-suit"), "Rob Tilley", "78", 78), (face("woman-laughing"), "Bea Santos", "54", 54), (face("man-laugh"), "Kai Lund", "21", 21)], d=.4), right="New this week"),
               said(1.6, IC["form"], "Gwen: Operations Director, with a direct number", "From the demo form she filled in"))),
        ("Trials", "Know what each trial user came to do",
         "Trial sign-ups look alike in a list. One question, such as what they hope to get done first, tells your team how to help. The contact goes to Freshsales, the answer goes to your team’s inbox, and Claritia sends the guide that fits it.",
         scene(form(.2, "Start your trial", [("Work email", "bea@lumen.example"), ("What’s first?", "Move our support team over")], "Start trial"), wire(.8),
               rec("freshsales.png", "woman-laughing", "Bea Santos", "Lumen", [("Email", "bea@lumen.example"), ("Job title", "Support lead")], d=1.1), said(2, IC["mail"], "Sent: Moving a support team in one week", "Chosen by her answer"))),
        ("Quiet leads", "Bring back leads your team had to leave behind",
         "Every pipeline has people who went silent after a good first call. Claritia sends them a useful email from time to time and messages a teammate in Slack when someone clicks. A rep can call at the moment interest returns.",
         scene(mail(.2, "Freya at Lumen Desk", "To 230 quiet leads", "What changed since we last spoke", "You asked about reporting in the spring. It’s here, and it takes about five minutes to set up.", "See the new reports"), wire(1),
               win("slack.svg", "Messages from Claritia", rows([(face("man-suit"), "Rob Tilley clicked “See the new reports”", "At Tilley Group", tag("Today")), (face("woman-studio"), "Gwen Adler clicked “See the new reports”", "At Adler Works", tag("Today"))], d=1.3, gap=.35)))),
    ],
    band=("Spend your calls on the right people", "Claritia writes the form, asks the useful questions and keeps everyone else warm by email.", ["A trial sign-up with one good question", "An email for leads who went quiet in spring", "A demo form for support managers"]))

USES["copper"] = dict(
    color="#f3546a",
    sub="Your team already works in Gmail, with Copper beside it. Claritia keeps that habit intact: new clients arrive in Copper, and your follow-ups go out from your own Gmail address.",
    uses=[
        ("New clients", "See who’s writing before you open the email",
         "When a new client emails, you want to know what they asked for last week. Claritia adds them to Copper, right next to the conversation in Gmail, and emails you their full brief. You can reply with context and skip the search.",
         scene(win("gmail.svg", "Re: Our rebrand", at(.2, f'{face("woman-hoops")}<div><p><b>Clara Voss</b><small>10:12 AM</small></p><p>Hi! Did you get my form? Happy to send more photos of the space.</p></div>', "iv-msg"), right="Inbox"), wire(.8),
               rec("copper.png", "woman-hoops", "Clara Voss", "Owner, Voss Interiors", [("Email", "clara@voss.example"), ("Phone", "+1 555 0128")], d=1, crumb="People"), said(2, lg("gmail.svg"), "Rebrand and new site, $12,000, before May", "Her brief, in your inbox since last week"))),
        ("Follow-up", "Send follow-ups from your own Gmail address",
         "Clients can tell when an email comes from a mailing system. Claritia can send your follow-ups from your own Gmail, in your words, at the right moment. Replies come back to your inbox, where Copper already sees them.",
         scene(mail(.2, "Jules Ferry", "From jules@studioferry.example", "Hi Clara, thank you for the brief", "I read it this morning. Two of our past projects feel close to yours, so I’ve added them below.", "Have a look"), wire(1), said(1.3, lg("gmail.svg"), "Clara replied to your inbox", "“These are exactly what I had in mind”"))),
        ("Referrals", "Ask happy clients for an introduction at the right time",
         "Most agencies grow through referrals, but asking is easy to put off. Send a short email when a project ends, with a form that takes a minute to fill in. Each introduction becomes a new person in Copper.",
         scene(flow((IC["mail"], "“Who else should we meet?”", "To clients, two weeks after launch"), (IC["form"], "Clara fills in the form", "She suggests Ben at Harbor Hotel"), (lg("copper.png"), "Ben Ortiz added to Copper", "With his email and phone number"), (lg("gmail.svg"), "“Clara said we should talk”", "Sent from your Gmail")))),
    ],
    band=("Run your whole client side from the inbox you like", "Describe the clients you want more of. Claritia writes the brief form and the emails that follow.", ["A project brief form for our studio", "A referral email for past clients", "A reply to new inquiries, from my Gmail"]))

USES["keap"] = dict(
    color="#36a635",
    sub="When you run a small business, nobody has time to chase every inquiry. Claritia collects the details, adds the contact to Keap and sends the first answer for you.",
    uses=[
        ("Inquiries", "Answer every inquiry, even when you’re on a job",
         "You can’t answer messages while you’re working on site. When someone fills in your form, they’re added to Keap and Claritia replies by email. They get a proper answer in minutes, and you get a tidy list at the end of the day.",
         scene(form(.2, "Get a painting quote", [("Name", "Ruth Ellison"), ("Rooms", "Living room and hall"), ("When", "Next month")], "Get my quote"), wire(.8),
               win("", "New quote request", rows([(lg("keap.png"), "Ruth Ellison added to Keap", "With her email and phone", tag("Now")), (IC["mail"], "“Thanks Ruth, here’s what happens next”", "Sent from your address", tag("1 min")), (IC["bell"], "Her answers, in your inbox", "Living room and hall, next month", tag("1 min"))], d=1.2, gap=.35)))),
        ("Deposits", "Take the deposit when they say yes",
         "The gap between a yes and a payment is where small jobs get lost. Put the deposit in the same form as the booking, so the customer confirms and pays in one go. The money goes to your Stripe account and the contact goes to Keap.",
         scene(pay(.2, "stripe.svg", "Confirm your booking", [("Living room and hall", "$1,150"), ("Paint and materials", "$240")], ("Deposit today", "$280"), "Pay $280"), wire(1),
               rec("keap.png", "woman-laughing", "Ruth Ellison", "Added from your booking form", [("Phone", "+1 555 0134"), ("Email", "ruth@ellison.example")], d=1.2, crumb="Contacts"))),
        ("Repeat work", "Bring past customers back when it’s time again",
         "Regular customers are the easiest work to win, and the easiest to forget. Claritia writes a seasonal email in your voice for you to send, with a short form to book again. Each booking is matched to the contact you already have in Keap.",
         scene(mail(.2, "Ellis Painting", "To 340 past customers", "Is your front door ready for spring?", "We have six open days in April. Tell us what needs a fresh coat and we’ll hold one for you.", "Save me a day", "window-light"), said(1.2, lg("keap.png"), "11 past customers booked again", "Each matched to their Keap contact"))),
    ],
    band=("Let the office run while you’re out working", "Tell Claritia about your business. It makes the quote form, the replies and the seasonal emails.", ["A painting quote form with photos", "A spring email for past customers", "A booking form that takes a deposit"]))

USES["monday-crm"] = dict(
    color="#ff3d57",
    sub="Your sales board only helps if it’s up to date. Claritia adds every new lead to it with their contact details filled in, so the team can look at one board and trust it.",
    uses=[
        ("Leads board", "A leads board that fills itself in",
         "When people add leads by hand, the board is always a day behind. Claritia creates an item for each new lead, with job title, email and phone in their columns. Monday’s meeting starts from a board everyone believes.",
         scene(sheet("monday.png", "Leads", ["Lead", "Job title", "Phone", "Status"], [["Ivy Chen", "Sales lead", "555 0142", tag("Working", "b")], ["Omar Aly", "IT manager", "555 0117", tag("New")], ["Kate Moss", "Founder", "555 0163", tag("New")], ["Luis Prado", "Owner", "555 0128", tag("New")]], new=3, right="4 new today", w="1.1fr 1fr 1fr 1fr"))),
        ("Events", "Add event leads from the floor, on a phone",
         "At an event, leads end up on business cards and badge scans that someone has to type up later. Open your form on a phone or tablet and let visitors enter their own details. By the time you’re back at your desk, the board has them all.",
         scene(form(.2, "Meet us at SaaS Week", [("Name", "Nora Finch"), ("Job title", "Office manager"), ("Interested in", "Team plan")], "Stay in touch"), wire(.8),
               board("monday.png", "SaaS Week leads", [("Met today", [("Hugo Lang", "Owner")]), ("Follow up", [("Sia Rao", "IT manager")]), ("Meeting set", [("Dan Cole", "Sales lead")])], 0, ("Nora Finch", "Office manager"), d=1.2))),
        ("Follow-up", "Leads hear from you before anyone picks them up",
         "A new item on the board still has to wait for someone to notice it. Claritia sends the first email on its own, answers the common questions and invites a reply. Your team steps in once the person writes back.",
         scene(win("monday.png", "Omar Aly", stats([("Job title", "IT manager"), ("Status", "New"), ("Added", "9:02 AM")])), wire(.8),
               mail(1, "Northwind", "To Omar, 9:06 AM", "Plans for a team of 60", "Here’s what teams your size usually choose, and what it costs per seat.", "Compare plans"), said(1.9, face("man-white-shirt"), "“Great, can we try it with 10 people?”", "Omar replied at 9:31 AM"))),
    ],
    band=("Open your board on Monday and find it full", "Claritia makes the form, sends the first email and puts every lead in its place.", ["A lead form for our team plan", "A form for our stand at SaaS Week", "A first email with prices per seat"]))

USES["omniscient"] = dict(
    color="#5b5bd6",
    sub="Omniscient gives you and your buyer a shared deal room. Claritia brings buyers to the door, with their answers already on their record. Both are made by the same team.",
    uses=[
        ("New buyers", "Open your deal room already knowing the buyer",
         "The first questions in a deal room are often ones the buyer has already answered on your website. Their form answers are on the Omniscient record when you open it, so your room can start with their goals.",
         scene(form(.2, "Tell us about your project", [("Company", "Marlow Hotels"), ("Goal", "One system for 6 sites"), ("Decide by", "End of March")], "Send"), wire(.8),
               rec("omniscient.svg", "woman-board", "Grace Lowe", "Operations, Marlow Hotels", [("Goal", "One system for 6 sites"), ("Decide by", "End of March"), ("Email", "grace@marlow.example"), ("Company", "Marlow Hotels")], d=1.1, crumb="Person", right=tag("New")))),
        ("Buyer interest", "See what your buyer clicked before you call",
         "It helps to know whether someone clicked the pricing link or the security one. Claritia shows what each person clicked in your emails, so you can lead with the subject they care about.",
         scene(rec("", "woman-board", "Grace Lowe", "Operations, Marlow Hotels", [("Goal", "One system for 6 sites"), ("Decide by", "End of March")], [(IC["link"], "Clicked “What six sites would cost”", "Today, 8:40 AM"), (IC["link"], "Clicked “Security overview”", "Today, 8:43 AM"), (IC["link"], "Clicked “Security overview” again", "Today, 11:15 AM")]),
               said(2.6, IC["spark"], "Lead with security", "She clicked that link twice"))),
        ("Returning buyers", "Keep one record for every buyer",
         "Buyers rarely ask only once. They download a guide in spring and want a price in autumn. Claritia finds the person in Omniscient by email and adds the new answers to the same record, so your team never works from two copies.",
         scene(form(.2, "Get a price", [("Email", "alan@pike.example"), ("Sites", "3 warehouses"), ("Start", "October")], "Send"), wire(.8),
               rec("omniscient.svg", "man-gray", "Alan Pike", "Pike Logistics", [("Sites", "3 warehouses"), ("Start", "October")], d=1.1, crumb="Person", right=tag("Updated")), said(2, IC["check"], "Same Alan, no second record", "Matched by email"))),
    ],
    band=("Two tools, one team behind them", "Claritia finds the buyers and keeps them reading. Omniscient takes the deal from there.", ["A project form for hotel groups", "Three emails for buyers who are comparing", "A monthly note for our customers"]))
