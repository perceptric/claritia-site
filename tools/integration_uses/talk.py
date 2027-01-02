"""Chat, email lists, Gmail and texts."""
from integration_art import *

USES = {}

USES["slack"] = dict(
    color="#611f69",
    sub="Your team notices a Slack message long before it opens another dashboard. Claritia posts new leads and customer feedback in a channel people already watch, and messages you when a quiet lead clicks.",
    uses=[
        ("New leads", "Someone on your team sees each lead within seconds",
         "A lead that sits in an inbox until the afternoon has often found another supplier. Claritia posts it in Slack as it arrives, with the answers that matter. Someone replies “mine”, and the lead has an owner before the page is closed.",
         scene(chat("slack.svg", "Northwind", ["customers", "general", "sales", "launch"], 0, [
             (.3, CL, "Claritia", "2:14 PM", line("New demo request from <b>Priya Shah</b>, Alder &amp; Co") + quote(("Team size", "50 to 200"), ("Needs", "Three spreadsheets replaced by March"), ("Budget", "$20,000"))),
             (1.5, face("man-denim"), "Leo Park", "2:14 PM", line("Mine. Calling her now.")), (2.3, face("woman-ponytail"), "Maya Lin", "2:31 PM", line("How did it go?")), (2.9, face("man-denim"), "Leo Park", "2:32 PM", line("Demo tomorrow at 10."))]))),
        ("Buying signals", "Hear about it when a quiet lead comes back",
         "Interest often returns weeks after the first conversation, and nobody notices. When someone clicks the pricing link in one of your emails, Claritia can send you or a teammate a direct message in Slack. You can pick up the phone while the page is still open.",
         scene(mail(.2, "Northwind", "Sent to Rob in March, opened today", "Pricing for teams of 40", "Everything your team asked about, on one page.", "See pricing"), wire(1),
               chat("slack.svg", "Northwind", ["Claritia", "Tara Singh", "Leo Park"], 0, [(1.3, CL, "Claritia", "11:08 AM", line("Clicked “See pricing”: <b>Rob Tilley</b> at Tilley Group")), (2.1, CL, "Claritia", "11:31 AM", line("Clicked “See pricing”: <b>Gwen Adler</b> at Adler Works"))], hash=""))),
        ("Customer feedback", "Share what customers say while it’s fresh",
         "Survey results usually reach the team as a chart at the end of the quarter. Posting each answer in Slack puts real words in front of everyone on the day they’re written. Problems get fixed sooner, and good news travels too.",
         scene(chat("slack.svg", "Northwind", ["customers", "product", "support"], 0, [
             (.3, CL, "Claritia", "9:20 AM", line("New answer to <b>How are we doing?</b>") + quote(("Score", "9 out of 10"), ("In their words", "“Setup took ten minutes. I expected a week.”"))),
             (1.3, CL, "Claritia", "9:47 AM", line("New answer to <b>How are we doing?</b>") + quote(("Score", "4 out of 10"), ("In their words", "“I can’t find where to change my invoice address.”"))),
             (2.2, face("woman-studio"), "Gwen Adler", "9:49 AM", line("I’ll write to them. And let’s move that setting."))]))),
    ],
    band=("Put your customers in the channel, not in a report", "Tell Claritia what your team should hear about. It sets up the form, the emails and the Slack message.", ["Post demo requests in #leads", "Message me when someone clicks our pricing", "A two-question survey that posts to Slack"]))

USES["microsoft-teams"] = dict(
    color="#5059c9",
    sub="If your company runs on Microsoft Teams, that’s where a new lead should appear. Claritia posts each one in the channel you choose, with the details your colleagues need to act.",
    uses=[
        ("New inquiries", "Send each inquiry to the team that can answer it",
         "One general inbox means someone has to read and forward every message. Give each form its own Teams channel instead. Sales requests go to Sales and service requests to Service, and people answer from the place they’re already in.",
         scene(chat("teams.png", "Corvane", ["New projects", "Service desk", "General"], 0, [
             (.3, CL, "Claritia", "10:02", line("New inquiry: <b>Helen Marsh</b>, Facilities Director") + quote(("Site", "Leeds, 12,000 sq ft"), ("Timeline", "Open by September"))),
             (1.4, face("man-white-shirt"), "Omar Aly", "10:05", line("I fitted out a similar site last year. I’ll reply to her.")), (2.1, face("woman-long-hair"), "Lucia Mora", "10:06", line("Great, I’ll prepare the drawings."))], skin="teams", hash=""))),
        ("Internal requests", "Handle requests from colleagues without long email threads",
         "Requests for equipment, access or a design often arrive half finished, and it takes three messages to get the facts. A short form asks for everything at once and posts the result in Teams. The person responsible can say yes straight away.",
         scene(form(.2, "Request equipment", [("What do you need?", "Two monitors"), ("Office", "Manchester, floor 3"), ("Needed by", "Monday")], "Send request"), wire(.8),
               chat("teams.png", "Corvane", ["IT requests", "Facilities"], 0, [(1.1, CL, "Claritia", "14:20", line("<b>Owen Clarke</b> needs two monitors in Manchester, by Monday")), (1.9, face("woman-board"), "Mina Park", "14:23", line("Approved. They’ll be on your desk Friday."))], skin="teams", hash=""))),
        ("Events", "Watch sign-ups arrive ahead of an event",
         "The weeks before an event are full of “how many do we have?” messages. Each registration posts in your event channel with the person’s company and session, so the whole group sees the room filling up and can plan for it.",
         scene(win("", "Customer day, May 14", big(.2, "Registered", "148", "of 180 places"), rank([(IC["cal"], "Morning workshop", "72", 90), (IC["cal"], "Factory tour", "48", 60), (IC["cal"], "Roundtable", "28", 35)], d=.5)), wire(1.3),
               chat("teams.png", "Corvane", ["Customer day"], 0, [(1.6, CL, "Claritia", "16:41", line("<b>Tara Singh</b> from Alder registered for the factory tour"))], skin="teams", hash=""))),
    ],
    band=("Bring customers into the conversation your team is already having", "Describe what people should be able to ask for. Claritia builds the form and posts the answers in Teams.", ["An inquiry form for new projects", "An equipment request form for our offices", "A sign-up page for our customer day"]))

USES["discord"] = dict(
    color="#5865f2",
    sub="Your community lives in Discord. Claritia lets you bring in applications, feedback and sign-ups from anywhere, and shows them to your team in the server you already run.",
    uses=[
        ("Applications", "Choose new members and moderators together",
         "Applications sent by direct message are easy to miss and hard to compare. With a form, everyone answers the same questions and each application posts in a private channel. Your moderators can talk it over and decide on the same day.",
         scene(chat("discord.svg", "Pixel Forge", ["mod-applications", "mod-chat", "general"], 0, [
             (.3, CL, "Claritia", "Today at 6:12 PM", line("New application from <b>nightowl_sam</b>") + quote(("Time zone", "UTC+1, evenings"), ("Experience", "Ran a 2,000-member server"), ("Why us?", "“I’ve been here since the first jam.”"))),
             (1.5, face("woman-hoops"), "ines", "Today at 6:15 PM", line("Always helpful in #help. Yes from me.")), (2.2, face("man-beard"), "tom.b", "Today at 6:18 PM", line("Yes from me too."))], skin="discord"))),
        ("Playtests", "Fill your next playtest from one link",
         "Finding testers with the right device or schedule can take longer than the test itself. Share one sign-up link in your server and on your social accounts. Your team sees who’s coming in Discord, and Claritia emails testers the details.",
         scene(form(.2, "Join the March playtest", [("Discord name", "rae#fox"), ("You play on", "Steam Deck"), ("Free on", "Saturday, 7 PM")], "Count me in"), wire(.8),
               chat("discord.svg", "Pixel Forge", ["playtest-team", "builds"], 0, [(1.1, CL, "Claritia", "Today at 3:05 PM", line("<b>rae#fox</b> joined Saturday’s playtest on Steam Deck")), (1.8, CL, "Claritia", "Today at 3:09 PM", line("<b>koda</b> joined Saturday’s playtest on Windows"))], skin="discord"), said(2.5, IC["mail"], "Both have the build link and start time", "By email, from your address"))),
        ("Launches", "Reach your members outside the server too",
         "Announcements in a busy server scroll away within an hour. Collect emails from the members who want them, then send your big news to their inbox as well. They hear about the launch even if they missed Discord that day.",
         scene(mail(.2, "Pixel Forge", "To 3,180 members who asked for emails", "Version 1.0 is out today", "Two years, 14 playtests and a lot of your bug reports later. Thank you for building this with us.", "Play it now", "gold-balloons"), said(1.2, lg("discord.svg"), "640 people came back to the server", "From the button in this email"))),
    ],
    band=("Give your community more ways to take part", "Tell Claritia what you’re planning. It makes the form, the emails and the posts around it.", ["A moderator application form", "A playtest sign-up for Saturday", "A launch email for our members"]))

USES["mailchimp"] = dict(
    color="#f5c500",
    sub="Your newsletter grows when signing up is easy and worth it. Claritia makes the forms and pages that win new subscribers, and adds each one to your Mailchimp audience with the right tag.",
    uses=[
        ("List growth", "Grow your audience from every page you have",
         "A plain box in the footer rarely persuades anyone. Claritia builds sign-up forms that explain what people will get, in your own brand, for your website, your shop counter and your social accounts. New subscribers go straight into Mailchimp.",
         scene(site("willowandwick.example", "Willow &amp; Wick", "palm-and-books", "Slow evenings, once a month", "New scents, care tips and first pick of small batches.", mini([("Email", "hana@example.com")], "Sign me up")), wire(1.3),
               said(1.6, lg("mailchimp.svg"), "Hana joined your Mailchimp audience", "Tagged “Website”"))),
        ("Tags", "Know what each subscriber came for",
         "When every sign-up lands in one big audience, everyone gets the same email. Claritia adds a tag for each form, so people who came for a discount, a workshop or a guide can hear about that first. Your Mailchimp segments build themselves.",
         scene(win("mailchimp.svg", "Audience by tag", rank([(IC["star"], "Candle workshop", "428", 92), (IC["page"], "Scent guide", "311", 67), (IC["bag"], "Shop counter", "196", 42), (IC["heart"], "Instagram", "143", 31)], d=.4), right="1,078 new"),
               said(1.5, IC["mail"], "“Two workshop seats left this Friday”", "Sent to 428 people who asked about workshops"))),
        ("Events and offers", "Make each promotion bring in subscribers",
         "A giveaway or a workshop brings a burst of attention, and most of it disappears the next day. Add a short form to the promotion and the people who enjoyed it stay in touch. You have an audience to invite next time.",
         scene(form(.2, "Win a year of candles", [("First name", "Hana"), ("Email", "hana@example.com"), ("Favorite scent", "Cedar")], "Enter the draw"), wire(.8),
               win("mailchimp.svg", "Subscribers this week", big(1.1, "New subscribers", "612", "from the giveaway"), area([6, 9, 12, 18, 52, 78, 96], d=1.3, labels=("Mon", "Wed", "Fri", "Sun"), marks=(6,))))),
    ],
    band=("Give people a reason to join your newsletter", "Tell Claritia what you sell and who you want to reach. It makes the sign-up form and the page around it.", ["A sign-up form that offers our scent guide", "A giveaway page for our spring candles", "A workshop form that tags people in Mailchimp"]))

USES["klaviyo"] = dict(
    color="#1f1f1f",
    sub="Klaviyo sends your emails. Claritia brings it more shoppers to write to, with quizzes and sign-up forms they enjoy, and adds each one to the list you choose.",
    uses=[
        ("Product quizzes", "Learn what shoppers want, then email them exactly that",
         "Most stores know what people bought, but not what they were looking for. A short quiz asks about skin type, taste or size, and gives shoppers a recommendation in return. Their email joins your Klaviyo list, and you see every answer in Claritia, so your next campaign can be about what people really asked for.",
         scene(form(.2, "Find your routine", [("Your skin feels", "Dry by noon"), ("You’d like", "Fewer steps"), ("Send my match to", "ella@example.com")], "Show my routine"), wire(.8),
               rec("klaviyo.png", "woman-laughing", "Ella Brandt", "Joined from the routine quiz", [("Email", "ella@example.com"), ("List", "Routine quiz")], d=1, crumb="Profile"), said(2.4, IC["chart"], "61% of shoppers say their skin feels dry", "From the quiz answers in Claritia"))),
        ("Welcome offers", "Turn first visits into a list worth emailing",
         "Few people buy on their first visit to a store. A well-timed offer gives them a reason to leave an email before they go. They join your Klaviyo list, your welcome flow begins, and you have a second chance to win the order.",
         scene(site("dewandoak.example", "Dew &amp; Oak", "four-seedlings", "10% off your first order", "And a routine that takes three minutes.", mini([("Email", "ella@example.com")], "Get my code")), wire(1.3), win("klaviyo.png", "Flow: Welcome series", rows([(IC["bolt"], "Ella joined the list", "Popup on the home page", tag("Now")), (IC["mail"], "“Your code is inside”", "Email 1", tag("Sending", "b"))], d=1.6)))),
        ("Restocks", "Find out how many people want it before you reorder",
         "Guessing how much to restock is expensive in both directions. Let shoppers ask to be told when an item returns. You see the demand while you’re deciding, and you have a ready list to email the day it arrives.",
         scene(win("", "Waiting for the restock", rank([(IC["bag"], "Oat cleanser", "384", 96), (IC["bag"], "Night balm", "217", 55), (IC["bag"], "Travel set", "92", 24)], d=.3), right="693 people"), wire(1.2),
               mail(1.5, "Dew &amp; Oak", "To 384 people on your Klaviyo list", "The oat cleanser is back", "You asked us to tell you first. We made 600 this time.", "Get mine"))),
    ],
    band=("Ask your shoppers one good question", "Describe your products and Claritia makes the quiz, the offer and the page. Klaviyo gets the subscribers.", ["A skin quiz with three questions", "A 10% welcome offer for new visitors", "A back-in-stock form for our cleanser"]))

USES["activecampaign"] = dict(
    color="#004cff",
    sub="You’ve put real thought into your ActiveCampaign automations. Claritia brings in more of the right people to run through them, with the tags that send each one down the right path.",
    uses=[
        ("Automations", "Send each new contact down the right path",
         "An automation needs to know who it’s talking to. Claritia adds each person to the list you choose with a tag for the form they used, so a course buyer and a consulting lead start in different places. You don’t have to sort anyone by hand.",
         scene(form(.2, "Your first paid ads", [("Name", "Dev Patel"), ("Email", "dev@example.com"), ("I sell", "Handmade bags")], "Start the beginner course"), wire(.8),
               win("activecampaign.png", "Automation: New contact", rows([(IC["users"], "Dev Patel", "Tag: Beginner course", tag("Added")), (IC["flow"], "Has the tag “Beginner course”?", "Yes", ""), (IC["mail"], "“Your first ad in one evening”", "Lesson 1 of 5", tag("Sent"))], d=1.2, gap=.35)))),
        ("Webinars", "Fill your webinar and keep the people who missed it",
         "Many people who register for a webinar don’t attend it. A separate list for each session makes it easy to remind them before and send the recording after. The registration page and form take a few minutes to make in Claritia.",
         scene(win("", "Webinar: Ads on a small budget", funnel([("Registered", "420", 100), ("Reminded", "420", 100), ("Watched live", "203", 48), ("Got the recording", "217", 52)], d=.4), right="Thursday, 5 PM"), said(2, lg("activecampaign.png"), "All 420 are on the webinar list", "Tagged “Small budget webinar”"))),
        ("Lead magnets", "Get more from the guides you’ve already written",
         "A good guide can bring in contacts for years, as long as people can find it and get it quickly. Claritia gives it a page of its own and sends the download at once. The contact goes to ActiveCampaign, where your automation carries on.",
         scene(site("clearpathads.example/guide", "Clearpath", "typing-above", "The $500 ad plan", "A 12-page guide for your first month of paid ads.", mini([("Email", "dev@example.com")], "Send me the guide")), wire(1.3), said(1.6, IC["mail"], "The guide is in Dev’s inbox", "And Dev is on your ActiveCampaign list"))),
    ],
    band=("Feed your automations better leads", "Tell Claritia what you teach or sell. It makes the page, the form and the first email.", ["A page for our $500 ad plan guide", "A webinar sign-up with two sessions", "A sign-up form for our beginner course"]))

USES["brevo"] = dict(
    color="#0b996e",
    sub="Brevo sends your campaigns. Claritia helps you find the people to send them to, with forms in your brand that ask for consent clearly and fill your lists on their own.",
    uses=[
        ("Consent", "Build a list you’re allowed to email",
         "In Europe and many other places, you need a clear yes before you send marketing. Claritia puts the question in your form in plain words, and only people who tick the box join your Brevo list. You have a clear yes from everyone on it.",
         scene(form(.2, "Reserve a tasting", [("Email", "luc@example.com"), ("Guests", "4"), ("News by email", "Yes, once a month")], "Reserve"), wire(.8),
               win("brevo.svg", "Contacts: Newsletter", rows([(face("man-laugh"), "Luc Moreau", "Said yes to news", tag("Joined")), (face("woman-blue"), "Anke Vogel", "Said yes to news", tag("Joined")), (face("man-gray"), "Pieter Bos", "Tasting only", tag("Not added", "x"))], d=1.1, gap=.35)))),
        ("Local business", "Turn walk-in customers into regulars",
         "People who enjoy your place are happy to hear from you, but few will look up your newsletter. Print your form’s QR code on the menu or the counter. They join in ten seconds, and Brevo has them for your next evening event.",
         scene('<div class="rw-c iv-table">' + shot("bright-cafe") + at(.4, f'<i class="iv-qr"></i>{two("Know when the new wines arrive", "Scan to join our list")}', "iv-tent") + "</div>", wire(1), win("brevo.svg", "List: Regulars", big(1.2, "Joined at the table", "86", "this month"), area([12, 18, 22, 35, 48, 60, 82], d=1.4, labels=("Week 1", "Week 2", "Week 3", "Week 4"), marks=(6,))))),
        ("Bookings and orders", "Invite customers while they’re already saying yes",
         "The best time to ask for a newsletter sign-up is when someone is already booking or ordering. One extra line in the form is enough. Your list grows with real customers rather than people who only wanted a discount.",
         scene(win("", "Where new subscribers came from", rank([(IC["cal"], "Tasting reservations", "164", 94), (IC["bag"], "Case orders", "118", 68), (IC["form"], "Newsletter page", "41", 24)], d=.3), right="Last 30 days"), said(1.4, lg("brevo.svg"), "282 of 323 are paying customers", "All on your Brevo list, all with consent"))),
    ],
    band=("Grow a list of people who said yes", "Describe your business and Claritia makes a form your customers will fill in, with consent asked properly.", ["A tasting reservation form with a newsletter box", "A QR code sign-up for our tables", "An order form for wine by the case"]))

USES["kit"] = dict(
    color="#fb6970",
    sub="Readers follow you on social, but they stay because of your emails. Claritia gives your newsletter a page people want to join, and adds each new reader to Kit.",
    uses=[
        ("Newsletter page", "Turn followers into readers you can reach",
         "An algorithm decides who sees your posts, but an email goes to everyone who asked for it. Claritia makes a page that shows what you write about and why it’s worth reading. Share the link in your bio and new readers go to Kit.",
         scene(site("rosalind.example", "Rosa Lind", "full-notebook", "One essay, every Sunday", "On making things slowly. Read by 8,400 people.", mini([("Email", "noah@example.com")], "Send me Sunday’s")), wire(1.3), said(1.6, lg("kit.svg"), "Noah is a Kit subscriber", "Tagged “Link in bio”"))),
        ("Reader interests", "Find out what your readers want next",
         "It’s hard to know whether people came for the essays or the course. Make a form for each, and Kit gets a tag for the one they used. You can offer the workshop to the people who want it without emailing everyone else about it.",
         scene(win("kit.svg", "Subscribers by tag", rank([(IC["pen"], "Sunday essays", "5,210", 96), (IC["star"], "Writing course", "1,940", 38), (IC["heart"], "Ceramics", "1,250", 25)], d=.3), right="8,400 readers"), wire(1.2),
               mail(1.4, "Rosa Lind", "To 1,940 people who asked about the course", "The writing course opens Monday", "Six weeks, 20 people, one finished essay each.", "Save my seat"))),
        ("Products", "Launch your next course to a list that’s waiting",
         "Selling to people who asked to be told is much easier than announcing to strangers. Open a waitlist while you’re still making the course. On launch day you’ll know how many people are interested, and all of them are in Kit.",
         scene(win("", "Waitlist: The slow essay", big(.2, "People waiting", "612", "before launch day"), area([4, 10, 14, 26, 41, 58, 90], d=.5, labels=("6 weeks to go", "3 weeks", "Launch"), marks=(6,))), said(1.9, lg("kit.svg"), "They’re all in Kit, ready for launch day", "The course has 20 seats"))),
    ],
    band=("Your next thousand readers are already following you", "Tell Claritia what you write about. It makes the page, the form and the posts that point to it.", ["A page for my Sunday essay", "A waitlist for my writing course", "Five posts that invite people to subscribe"]))

USES["mailerlite"] = dict(
    color="#09c269",
    sub="MailerLite keeps your newsletter simple. Claritia keeps the rest simple too: describe what you’re offering, get a finished page and form, and see new subscribers join the right group.",
    uses=[
        ("Groups", "Each sign-up goes to the right group",
         "A parent who wants class times and a teacher who wants a job need different emails. Give each form its own MailerLite group and they’re separated from the start. You can write to one without bothering the other.",
         scene(hub((lg("mailerlite.png"), "MailerLite", "Your groups"), [(IC["star"], "Parents", "From the trial class form"), (IC["users"], "Teachers", "From the jobs form"), (IC["cal"], "Summer camp", "From the camp page"), (IC["heart"], "Friends of the studio", "From the donation form")]), said(1.6, IC["check"], "214 people joined this month", "Each in the group for the form they used"))),
        ("Welcome emails", "Make a good first impression while you’re teaching",
         "New subscribers are most interested in the first few minutes, when you’re probably busy with something else. As soon as they join the group, your MailerLite welcome email can go out. They hear from you the same minute they sign up.",
         scene(form(.2, "Try a class for free", [("Child’s age", "7"), ("Day", "Wednesday"), ("Email", "marta@example.com")], "Save our spot"), wire(.8), mail(1.1, "Little Feet Dance", "To Marta, one minute later", "See you on Wednesday", "Bring soft shoes and a water bottle. Here’s where to park and who you’ll meet.", "Get directions", "hands-in-the-air"))),
        ("Seasonal offers", "Open sign-ups for a new season in one sitting",
         "Every term means a new page, a new form and another round of emails. Tell Claritia about the new season and it drafts them together, in your colors. You check the dates, publish and watch the group fill.",
         scene(at(.1, IC["spark"] + "<span>Summer camp, ages 6 to 10, July 6 to 17, 24 places</span>", "rw-c iv-ask"), site("littlefeet.example/camp", "Little Feet Dance", "gold-balloons", "Two weeks of dancing", "July 6 to 17, ages 6 to 10. 24 places.", mini([("Email", "marta@example.com")], "Save a place"), d=.9), said(2.2, lg("mailerlite.png"), "19 families joined the Summer camp group", "In the first two days"))),
    ],
    band=("Fill your next season", "Describe your classes, camp or course. Claritia makes the page and the form, and MailerLite gets the families.", ["A free trial class form", "A page for our summer camp", "A jobs form for new teachers"]))

USES["gmail"] = dict(
    color="#ea4335",
    sub="People reply to people. Claritia sends your follow-ups from your own Gmail address, at the right moment, and every answer comes back to the inbox you use every day.",
    uses=[
        ("Personal follow-up", "Follow up with everyone as if you wrote each one yourself",
         "You mean to write back to every new contact, and by Thursday you’ve reached half of them. Claritia writes in your voice and sends from your Gmail, so each person gets a note that looks and sounds like you. You spend your time on the replies.",
         scene(mail(.2, "Jamie Cole", "From jamie@colestudio.example", "Hi Nora, good to hear from you", "You mentioned the café opens in June. I’d start with the menu boards, since those take longest to print.", "See a few examples"), wire(1), win("gmail.svg", "Inbox", rows([(face("woman-long-hair"), "Nora Finch", "“June is right! Could we talk this week?”", tag("New"))], d=1.3), right="1 unread"))),
        ("Reminders", "Remind people politely, without keeping a list",
         "Quotes, contracts and questions often go unanswered because people are busy. Claritia sends a short reminder after a few days, from your address. When someone fills in the form you’re waiting for, the reminders end.",
         scene(flow((lg("gmail.svg"), "“Here’s your quote, Nora”", "Monday, from you"), (IC["clock"], "Wait 3 days", "For her to approve it"), (lg("gmail.svg"), "“Any questions about the quote?”", "Thursday, from you"), (IC["check"], "Nora approved the quote", "Friday, no more reminders")))),
        ("Small teams", "Everyone on the team writes from their own address",
         "Customers want to know who they’re dealing with. Each person on your team can connect their own Gmail, so a customer hears from the same colleague every time and replies to that person directly.",
         scene(win("", "Follow-ups sent today", rows([(face("man-denim"), "Leo Park", "leo@northwind.example", tag("12 sent")), (face("woman-ponytail"), "Maya Lin", "maya@northwind.example", tag("9 sent")), (face("man-white-shirt"), "Omar Aly", "omar@northwind.example", tag("15 sent"))], gap=.3)), said(1.4, lg("gmail.svg"), "Replies go to the person who wrote", "Each colleague answers from their own inbox"))),
    ],
    band=("Write once, and sound like yourself every time", "Tell Claritia who you’re writing to and why. It drafts the emails in your voice and sends them from your Gmail.", ["A personal reply to new café inquiries", "A gentle reminder about an open quote", "A check-in two weeks after we finish"]))

USES["twilio"] = dict(
    color="#f22f46",
    sub="Some messages can’t wait for someone to open an email. Claritia sends texts and WhatsApp messages from your own Twilio number, to customers who asked to get them.",
    uses=[
        ("Quick replies", "Text people back while they’re still holding their phone",
         "Someone asking for a plumber or a table wants an answer now. A text arrives a few seconds after they send your form, tells them you’ve got it and says what happens next. They can stop looking elsewhere.",
         scene(phone("Hudson Plumbing", "Text message", [(.4, "in", "Hi Ruth, we’ve got your request about the kitchen leak. Sam will call you within 20 minutes."), (1.4, "out", "Thank you! Should I turn the water off?"), (2, "out", "Good to know someone’s on it 👍")]), said(2.9, IC["clock"], "Sent 8 seconds after her request", "From your own Twilio number"))),
        ("Reminders", "Fewer empty seats at your classes and events",
         "People sign up weeks ahead and forget, and an email reminder is easy to overlook. A text the day before gets read. Add it to your workflow once, and everyone who agreed to texts gets the time and the address.",
         scene(flow((IC["form"], "Ruth signed up", "Home repair class, Saturday"), (IC["clock"], "Wait until Friday, 10 AM", "The day before the class"), (lg("twilio.svg"), "“See you tomorrow at 9, Ruth”", "Text message to 24 people")), said(1.8, IC["check"], "No mobile number? They get it by email", "So nobody is left out"))),
        ("WhatsApp", "Reach customers where they already chat",
         "In many countries, customers use WhatsApp more than email or texts. Send order updates and invitations there from the same workflow, in a message template you’ve had approved. They can answer in the app they use all day.",
         scene(phone("Casa Verde", "WhatsApp Business", [(.4, "in", "Hola Lucía! Your olive trees are ready to collect. We’re open until 7 PM."), (1.4, "out", "Perfect, I’ll come at 6 🌿")], skin="wa"), said(2.8, IC["users"], "142 customers got their pickup message", "All of them agreed to WhatsApp messages"))),
    ],
    band=("Send the message people will read", "Describe the moment and Claritia sets up the form, the wording and the timing. Twilio delivers it.", ["Text new plumbing requests right away", "A reminder the day before our class", "A WhatsApp note when an order is ready"]))
