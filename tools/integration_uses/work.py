"""Work tools, documents, files, payments, websites and webhooks."""
from integration_art import *

USES = {}

USES["linear"] = dict(
    color="#5e6ad2",
    sub="Engineers fix things faster when the report is clear. Claritia asks customers the right questions and creates a Linear issue your team can start on without writing back.",
    uses=[
        ("Bug reports", "Bug reports your engineers can act on",
         "“It doesn’t work” costs an engineer an hour of questions. A short form asks what happened, where and on which device, then creates the Linear issue with every answer in it. The person who picks it up has what they need.",
         scene(form(.2, "Report a problem", [("What happened?", "Export stops at 50%"), ("Where?", "Reports page"), ("Browser", "Safari 18 on a Mac")], "Send report"), wire(.8), win("linear.svg", "WEB-482", at(1.1, "<h4>Report a problem: Helen Marsh</h4><p>Export stops at 50%. It worked yesterday. Every report over 20 pages stops halfway, and I have a board meeting on Thursday.</p>", "iv-pad"), rows([(IC["globe"], "Reports page", "Safari 18 on a Mac", tag("Bug", "x")), (face("woman-notes"), "Helen Marsh", "Corvane, 60 seats", "")], d=1.5), right="Triage"))),
        ("Feature requests", "Hear every request without interrupting engineers",
         "Requests that go straight to engineers break their focus, and requests that don’t get lost. A public form gives customers a place to ask, and your Linear team gets a tidy backlog. You can go through it once a week.",
         scene(board("linear.svg", "Customer requests", [("Triage", [("Shared templates", "Mori Studio")]), ("Planned", [("PDF export options", "Alder &amp; Co")]), ("Shipped", [("Faster search", "Marlow Hotels")])], 0, ("Request: Alan Pike", "Change many dates at once"), d=.6, right="Product"), said(1.6, IC["cal"], "Reviewed every Tuesday", "11 new requests since last week"))),
        ("Internal tools", "Let sales and support ask engineering properly",
         "Colleagues need things from engineering too, and a chat message is easy to forget. A form for internal requests makes each one a Linear issue with a reason and a date. Everyone can see where theirs stands.",
         scene(form(.2, "Ask engineering", [("We need", "A CSV of Q1 accounts"), ("Because", "Renewal calls start Monday"), ("Asked by", "Leo, sales")], "Create request"), wire(.8), win("linear.svg", "OPS-119", rows([(IC["flag"], "Ask engineering: Leo Park", "A CSV of Q1 accounts, for Monday", tag("Todo", "x")), (face("woman-studio"), "Gwen took it", "Due Friday", tag("In progress", "b"))], d=1.2, gap=.6)))),
    ],
    band=("Close the gap between customers and your engineers", "Tell Claritia what a good report looks like for your product. It makes the form that asks for it.", ["A bug report form that asks for the browser", "A public feature request form", "A request form for our sales team"]))

USES["trello"] = dict(
    color="#0c66e4",
    sub="Your Trello board shows what the team is working on. Claritia puts new requests on it as cards, so nothing starts life as a message someone has to remember.",
    uses=[
        ("Client requests", "Every request starts as a card on your board",
         "Clients ask for things by email, text and phone, and someone has to write it all down. Give them one form. Their request becomes a card in your first list with everything they said, and your team moves it along as usual.",
         scene(board("trello.svg", "Garden projects", [("Requests", [("Hedge trim", "Mrs. Lowe")]), ("This week", [("New patio", "Voss family"), ("Lawn repair", "14 Mill St")]), ("Done", [("Rose beds", "Elm House")])], 0, ("Garden request: Hana", "Two raised beds, April"), d=.6), said(1.7, IC["mail"], "“Thanks Hana, we’ll come by to measure”", "Sent when the card was made"))),
        ("Content ideas", "Collect ideas from the whole company",
         "Good ideas for posts and events come from everyone, but only a few people have the board open. Share a short form, and each idea becomes a card with a name on it. Your planning meeting starts with a full list.",
         scene(form(.2, "Got an idea for a post?", [("Idea", "How we pick plants for shade"), ("From", "Tom, the nursery")], "Add my idea"), wire(.8), board("trello.svg", "Content", [("Ideas", [("Before and after: patio", "Ada")]), ("Writing", [("Spring checklist", "Maya")]), ("Posted", [("Meet the team", "Leo")])], 0, ("Post idea: Tom", "How we pick plants for shade"), d=1.2))),
        ("Applications", "Review applicants as a team, card by card",
         "Small teams don’t need hiring software to hire well. Each application becomes a card, and moving it from one list to the next shows everyone where that person is. Comments stay on the card, so you can decide together.",
         scene(win("trello.svg", "Gardener job: Kai Lund", at(.2, f'{face("man-laugh")}<div><p><b>Kai Lund</b><small>Applied today</small></p><p>Three years in a plant nursery. Can start in March and has a driving license.</p></div>', "iv-msg"), at(.9, "<small>Comments</small>", "iv-pad"), at(1, f'{face("woman-scarf")}<div><p><b>Farah</b><small>2 min ago</small></p><p>The nursery work is a big plus. Shall we meet him?</p></div>', "iv-msg"), at(1.7, f'{face("man-beard")}<div><p><b>Tom</b><small>Just now</small></p><p>Yes, moving him to Trial day.</p></div>', "iv-msg"), right="In: Applications"))),
    ],
    band=("Fill the first list without typing a card", "Describe what people ask you for. Claritia makes the form, and Trello gets a card each time.", ["A garden project request form", "A form for post ideas from the team", "A gardener application form"]))

USES["clickup"] = dict(
    color="#7b68ee",
    sub="Work goes smoothly in ClickUp once it’s set up as a task. Claritia takes care of that first step, so requests come in complete and your team can start.",
    uses=[
        ("Agency intake", "Turn client requests into tasks that are ready to start",
         "Project managers spend a lot of time turning emails into tasks. Clients fill in a form made for your services, and a ClickUp task appears with the format, size, text and deadline. Your designers can begin without a meeting.",
         scene(form(.2, "Request a design", [("I need", "Banner for the spring sale"), ("Sizes", "1200 × 628 and square"), ("Deadline", "Thursday noon")], "Send request"), wire(.8), win("clickup.svg", "Design request: Hana Wick", '<div class="iv-kvs">' + "".join(at(1.2 + n * .18, f"<small>{a}</small><b>{b}</b>", "iv-kv") for n, (a, b) in enumerate([("I need", "Spring sale banner"), ("Sizes", "1200 × 628, square"), ("Deadline", "Thursday noon"), ("Status", tag("To do", "x"))])) + "</div>", right="Design"))),
        ("Workload", "See next week’s work before it lands on you",
         "When every request is a task with its deadline written in it, your team can set the dates and tell on Friday whether next week is too full. You have time to move something or say so early. Your clients would rather hear that now than on the deadline.",
         scene(sheet("clickup.svg", "Next week", ["Task", "Client", "Due", "Hours"], [["Spring banner", "Willow", "Thu", "3"], ["Menu redesign", "Fig &amp; Co", "Wed", "8"], ["Event posters", "Alder", "Fri", "6"], ["Photo edits", "Hearth", "Tue", "4"]], new=2, w="1.5fr 1fr .6fr .7fr"), said(1.8, IC["clock"], "21 of 30 hours planned", "There’s room for one more"))),
        ("Onboarding", "Start every new client the same way",
         "The first week sets the tone, and small things get missed when each project starts differently. One onboarding form collects brand details, contacts and dates, and becomes the task your checklist hangs from. Claritia sends the client a welcome at the same time.",
         scene(win("clickup.svg", "Onboard: Fig &amp; Co", rows([(IC["check"], "Brand details received", "Colors, fonts and tone", tag("Done")), (IC["check"], "Contacts added", "Dana, owner. Idris, kitchen", tag("Done")), (IC["cal"], "Kickoff call", "Tuesday, 10 AM", tag("Next", "b"))], gap=.35)), wire(1.4), mail(1.6, "Studio Ferry", "To Dana, right after the form", "Welcome! Here’s your first week", "Who you’ll meet, what we need from you and when you’ll see the first draft.", "See the plan"))),
    ],
    band=("Start the work instead of sorting the inbox", "Describe your services. Claritia builds the request form, and ClickUp gets tasks your team can pick up.", ["A design request form for clients", "A client onboarding form", "A brief for event posters"]))

USES["monday"] = dict(
    color="#6161ff",
    sub="monday.com gives every team a board. Claritia gives everyone outside those teams a simple way to add to it, with the details already in place.",
    uses=[
        ("Project requests", "One front door for work from every department",
         "Marketing, HR and sales all need things from the same few people. A single request form puts them all on one monday.com board with a reason and a date. You can compare them side by side and explain what comes first.",
         scene(win("monday.png", "Marketing requests", rows([(IC["pen"], "Request: Mina, HR", "Careers page photos, April 2", tag("Working", "b")), (IC["page"], "Request: Leo, Sales", "One-pager for retail, March 20", tag("New")), (IC["cal"], "Request: Tara, Events", "Banner for the open day, May 8", tag("New")), (IC["mail"], "Request: Rob, CEO’s office", "Newsletter on the move, Friday", tag("New"))], gap=.35), right="4 departments"))),
        ("Field reports", "Get reports from the field on the same day",
         "Crews used to bring paper sheets back at the end of the week. Now they fill in a form on a phone before they leave the site. The board in the office shows what’s finished and what needs another visit.",
         scene(form(.2, "Site report", [("Site", "Dock Road, unit 4"), ("Done today", "Wiring, floor 2"), ("Needs", "Two more junction boxes")], "Send report"), wire(.8), board("monday.png", "Sites", [("Today", [("Mill Street", "Inspection passed")]), ("Needs parts", [("Oak Avenue", "Panel cover")]), ("Finished", [("Elm House", "Signed off")])], 0, ("Site report: Ada", "Dock Road, 2 junction boxes"), d=1.2))),
        ("Event planning", "Keep speakers, stands and volunteers on one board",
         "Events have many small groups of people, and each one owes you something. Give speakers, exhibitors and volunteers their own forms, and let all of them fill the same board. You can see what’s missing a month before it matters.",
         scene(win("monday.png", "Spring fair", rank([(IC["users"], "Exhibitors", "42 of 45", 93), (IC["star"], "Speakers", "9 of 12", 75), (IC["heart"], "Volunteers", "31 of 60", 52)], d=.3), right="28 days to go"), said(1.3, IC["bell"], "29 more volunteers needed", "Claritia can write the email that asks for them"))),
    ],
    band=("Let everyone add to the board without opening it", "Tell Claritia who needs to send you what. It makes the forms, and monday.com stays in order.", ["A marketing request form", "A site report for our electricians", "A volunteer form for the spring fair"]))

USES["smartsuite"] = dict(
    color="#0c41f3",
    sub="SmartSuite keeps your processes in order. Claritia makes sure each one starts with complete information, whether it comes from a customer, a supplier or a colleague.",
    uses=[
        ("Suppliers", "Approve new suppliers with nothing missing",
         "Supplier approvals stall on missing bank details and expired certificates. A form that asks for everything creates a full record in SmartSuite, so purchasing can review it once and decide. New suppliers can start sooner.",
         scene(win("smartsuite.png", "Supplier application: Pavel Novak", at(.2, f'{face("man-white-shirt")}<div><p><b>Pavel Novak</b><small>Novak Packaging</small></p><p>Products: recycled boxes. Lead time: 9 days. Insurance: valid to 2028. Certificate: FSC.</p></div>', "iv-msg"), rows([(IC["check"], "Everything needed is here", "Ready for purchasing to review", tag("New", "b"))], d=1.2)))),
        ("Safety", "Report a hazard in 30 seconds",
         "People don’t report small hazards when the form is a pain to find. Put a QR code on the wall that opens a three-question form. Each report becomes a SmartSuite record with the place and the problem, and things get fixed before anyone is hurt.",
         scene('<div class="rw-c iv-table">' + shot("working-hands") + at(.4, f'<i class="iv-qr"></i>{two("Seen something unsafe?", "Scan and tell us, it takes 30 seconds")}', "iv-tent") + "</div>", wire(1), win("smartsuite.png", "Hazards", rows([(IC["flag"], "Loose rail, stairwell B", "Reported at 7:52 AM", tag("New")), (IC["flag"], "Wet floor, dock 3", "Fixed in 20 minutes", tag("Closed", "x"))], d=1.2, gap=.35)))),
        ("Grants", "Run a fair application round from start to finish",
         "Grant and award programs need every applicant treated the same way. Claritia asks everyone the same questions and writes to them when they apply. Your reviewers score complete records in SmartSuite instead of a folder of attachments.",
         scene(win("smartsuite.png", "Community grants 2027", funnel([("Applied", "186", 100), ("Complete", "171", 92), ("Shortlist", "40", 30), ("Funded", "12", 12)], d=.3), right="Round 1"), said(1.9, IC["mail"], "Every applicant knows where they stand", "Claritia writes to each group when you’re ready"))),
    ],
    band=("Start each process with the full picture", "Describe your process. Claritia makes the form that begins it and writes to the people who fill it in.", ["A supplier application form", "A hazard report with a QR code", "A grant application in four pages"]))

USES["zendesk"] = dict(
    color="#03363d",
    sub="A clear question gets a quick answer. Claritia asks customers for the details up front, so your agents open a Zendesk ticket and solve it in the first reply.",
    uses=[
        ("Faster answers", "Solve more tickets with the first reply",
         "Support often begins with “could you send your order number?” and a day of waiting. A good form asks for it at the start, along with what went wrong and what the customer would like. Your agent reads the ticket once and replies with the solution.",
         scene(ticket("zendesk.svg", "Ticket #4821", "woman-blue", "Anke Vogel", "2 minutes ago", "The lamp arrived with a crack in the shade.", [("Order", "10482"), ("Problem", "Arrived damaged"), ("She’d like", "A replacement"), ("Bought", "February 20")], ("man-laugh", "Kai, support", "Just now", "I’m so sorry, Anke. A new shade is on its way and arrives on Thursday. Please keep the old one."), right=tag("Solved")))),
        ("Right team", "Send each problem to someone who can fix it",
         "When billing questions reach the technical team, customers are passed around and have to repeat themselves. Use one form for each kind of problem, and each opens a ticket in the matching Zendesk group. The first person to answer is the right one.",
         scene(hub((IC["form"], "“How can we help?”", "Your support page"), [(IC["card"], "Billing", "Invoices and refunds"), (IC["bag"], "Orders", "Damaged or late"), (IC["bolt"], "Technical", "Something isn’t working"), (IC["star"], "Partners", "Shops that sell our lamps")]), said(1.7, lg("zendesk.svg"), "Each one opens in its own Zendesk group", "With the questions that group needs answered"))),
        ("Complaints", "Take care of an unhappy customer before they post about it",
         "People complain in public when they feel nobody is listening. After each order, ask how it went. A low score becomes a Zendesk ticket at once, and someone can put it right that day.",
         scene(form(.2, "How did we do?", [("Your score", "3 out of 10"), ("What went wrong?", "Waited two weeks, no news")], "Send"), wire(.8), ticket("zendesk.svg", "Ticket #4830", "man-gray", "Pieter Bos", "1 minute ago", "Waited two weeks, no news.", [("Score", "3 out of 10"), ("Order", "10391")], ("woman-hoops", "Clara, support", "6 min later", "You’re right, and I’ve found your parcel. It’s with you tomorrow, and the shipping is on us."), d=1))),
    ],
    band=("Give your agents tickets they can solve", "Tell Claritia what your team always has to ask. It puts those questions in the form.", ["A support form that asks for the order number", "A feedback form after each delivery", "A separate form for billing questions"]))

USES["freshdesk"] = dict(
    color="#25c16f",
    sub="Small support teams win by staying organized. Claritia gives customers a proper way to ask for help, and Freshdesk gets one clear ticket for each of them.",
    uses=[
        ("Support page", "Replace the support email address with a form that helps",
         "An email address invites long messages with the important part missing. A form guides people through it in under a minute and works on a phone. Freshdesk gets the ticket, and the customer gets a note that says when to expect an answer.",
         scene(form(.2, "Need a hand with your bike?", [("Model", "Trail 29, 2025"), ("What’s wrong?", "Gears skip uphill"), ("Bought", "Less than a year ago")], "Get help"), wire(.8), win("freshdesk.png", "Bike help: Jonas Keller", '<div class="iv-kvs">' + "".join(at(1.2 + n * .18, f"<small>{a}</small><b>{b}</b>", "iv-kv") for n, (a, b) in enumerate([("From", "Jonas Keller"), ("Warranty", "Yes"), ("Model", "Trail 29, 2025"), ("Status", tag("Open", "b"))])) + "</div>"), said(2.2, IC["mail"], "“We’ll reply by 5 PM today”", "Sent to Jonas straight away"))),
        ("Warranty claims", "Handle warranty claims without the back and forth",
         "A warranty claim needs a serial number, a purchase date and a clear description, and they usually arrive in three emails. One form asks for them all, and the claim becomes a single Freshdesk ticket. Your team can approve it in one sitting.",
         scene(ticket("freshdesk.png", "Warranty claim", "woman-laughing", "Bea Santos", "10 minutes ago", "The left pedal came loose on my second ride.", [("Serial", "T29-55103"), ("Bought", "January 9"), ("Shop", "Elm Street"), ("Ridden", "Twice")], ("man-denim", "Leo, workshop", "Just now", "That’s covered. New pedals ship today, free of charge."), right=tag("Approved")))),
        ("Repairs", "Take repair requests while the shop is closed",
         "People notice a flat tire on Sunday evening. Your form takes the request then, and it’s in Freshdesk when you open on Monday. You start the week with a list instead of voicemail.",
         scene(win("freshdesk.png", "Monday, 9:00 AM", rows([(face("man-beard"), "Tom Becker", "Flat rear tire, Sunday 8:14 PM", tag("New")), (face("woman-braids"), "Tara Singh", "Brake squeal, Sunday 9:02 PM", tag("New")), (face("man-red"), "Arjun Mehta", "Yearly service, Sunday 10:47 PM", tag("New"))], gap=.35), right="3 overnight"), said(1.6, IC["check"], "All three already have a reply", "With your prices and opening hours"))),
    ],
    band=("Offer better support with the team you have", "Describe what customers contact you about. Claritia makes the form and the first reply.", ["A bike support form with a warranty question", "A warranty claim form with a serial number", "A repair request form for weekends"]))

USES["intercom"] = dict(
    color="#1f8ded",
    sub="Intercom is where your team talks to customers. Claritia starts those conversations with context, so the first message from your side can already be useful.",
    uses=[
        ("Conversations", "Start the conversation with the facts in hand",
         "A chat that opens with “hi” takes ten messages to reach the point. When someone fills in your form, the conversation begins in Intercom with what they need and how soon. Your reply can go straight to the answer.",
         scene(chat("intercom.svg", "Inbox", ["Suki Mori", "Alan Pike", "Rosa Lind"], 0, [(.3, face("woman-blue"), "Suki Mori", "10:20", line("Moving from another tool") + quote(("Team", "14 people"), ("Moving", "3 years of projects"), ("By", "End of the month"))), (1.5, face("man-white-shirt"), "Omar", "10:22", line("Hi Suki! Three years of projects takes about an hour to bring over. Want me to do it with you on Thursday?")), (2.4, face("woman-blue"), "Suki Mori", "10:23", line("Yes please, that’s a relief."))], skin="teams", hash=""))),
        ("After hours", "Let people reach you when nobody’s online",
         "Leads from other time zones find an empty chat at 3 AM. A form on your contact page takes their question, and Claritia replies by email with something helpful. The conversation is at the top of your Intercom inbox in the morning.",
         scene(win("", "While you were asleep", rows([(face("man-gray"), "Alan Pike", "“Do you ship to Norway?”, 2:41 AM", tag("Answered")), (face("woman-long-hair"), "Lucia Mora", "“Can I pay yearly?”, 4:15 AM", tag("Answered"))], gap=.35), right="By email"), wire(1.1), win("intercom.svg", "Inbox, 9:00 AM", rows([(face("man-gray"), "Alan Pike", "Shipping to Norway", tag("Open", "b")), (face("woman-long-hair"), "Lucia Mora", "Yearly payment", tag("Open", "b"))], d=1.3, gap=.35)))),
        ("Beta programs", "Talk to beta testers one at a time",
         "Beta feedback in a survey is easy to collect and hard to follow up. Each answer opens an Intercom conversation with the person who wrote it. You can ask what they meant and tell them when it’s fixed.",
         scene(form(.2, "How’s the beta going?", [("Best part", "Shared calendars"), ("Most annoying", "It logs me out every day")], "Send feedback"), wire(.8), chat("intercom.svg", "Beta", ["Kate Moss"], 0, [(1.1, face("woman-ponytail"), "Kate Moss", "14:02", line("Most annoying: it logs me out every day")), (1.9, face("woman-studio"), "Gwen", "14:10", line("Found it, thank you. You’ll have the fix tonight."))], skin="teams", hash=""))),
    ],
    band=("Have better conversations with fewer messages", "Tell Claritia what you need to know before you can help. It asks, and Intercom gets the answer.", ["A form for teams moving from another tool", "A contact form for nights and weekends", "A feedback form for beta testers"]))

USES["google-docs"] = dict(
    color="#4285f4",
    sub="You write the same documents again and again with different names in them. Claritia fills in your Google Docs template from a form, and a finished document is waiting in your Drive.",
    uses=[
        ("Proposals", "Have a proposal ready before you hang up",
         "A proposal that arrives the same day beats a better one next week. Fill in a short form after the call, or let your client do it. Claritia creates a new Google Doc from your template with their name, goals and price in place.",
         scene(paper("googledocs.svg", "Proposal: Voss Interiors", "Proposal for [Voss Interiors]", ["Prepared for [Clara Voss] on [March 4].", "You asked for [a rebrand and a new website], ready by [May 3]. We’ll deliver it in three stages, starting with [the logo and signs].", "Total: [$12,000]"], right="Made just now"))),
        ("Meeting notes", "Walk into every first meeting prepared",
         "Reading form answers on a small screen while the client talks isn’t a good start. Claritia turns each intake form into a neat page in your own layout. Your whole team can read it, comment on it and bring it along.",
         scene(form(.2, "Before we meet", [("Business", "Hotel, 24 rooms"), ("Biggest problem", "Empty midweek"), ("Tried so far", "Discount sites")], "Send"), wire(.8), paper("googledocs.svg", "Meeting brief", "Meeting: [Harbor Hotel]", ["[24 rooms], owner [Ben Ortiz]. Biggest problem: [empty midweek].", "Tried so far: [discount sites]."], d=1))),
        ("Letters", "Write a hundred personal letters from one template",
         "Offer letters, confirmations and certificates differ only in a few words, and those are the words you can’t get wrong. The answers go exactly where you put them in the template. Each person gets their own document.",
         scene(files("googledocs.svg", "Course certificates", (), [("Certificate: Marta Silva", "Watercolor", ""), ("Certificate: Ben Ortiz", "Watercolor", ""), ("Certificate: Sia Rao", "Ceramics", ""), ("Certificate: Hugo Lang", "Ceramics", "")], right="64 documents"), wire(1.5), paper("googledocs.svg", "Marta Silva", "Certificate for [Marta Silva]", ["completed [Watercolor for beginners], [6 weeks], with Rosa Lind."], d=1.6))),
    ],
    band=("Stop retyping the same document", "Tell Claritia what goes in your proposal or letter. It makes the form that collects it.", ["A proposal form for new design clients", "An intake form before the first meeting", "A certificate form for our courses"]))

USES["docusign"] = dict(
    color="#4c00ff",
    sub="The best time to sign is right after someone says yes. Claritia sends your DocuSign agreement with their details filled in, as soon as they finish your form.",
    uses=[
        ("Contracts", "Send the contract while they’re still excited",
         "Contracts often go out days after the decision, because someone has to fill in the names and dates. Your customer fills in a form, and DocuSign sends them your agreement with their details in place. They can sign it the same hour.",
         scene(form(.2, "Book your photographer", [("Couple", "Ines and Sam"), ("Date", "June 19, 2027"), ("Package", "Full day")], "Confirm"), wire(.8), paper("docusign.png", "Photography agreement", "Photography agreement", ["Between Leon Hart Photography and [Ines Duarte].", "Date: [June 19, 2027]. Package: [Full day]."], sign=("Ines Duarte", "Signed 14 minutes later"), d=1))),
        ("Rentals", "Finish the paperwork before they arrive",
         "Nobody enjoys filling in a rental agreement at the counter with a queue behind them. Customers enter their details at home and sign on their phone. When they arrive, you hand over the keys.",
         scene(win("docusign.png", "Agreements for Saturday", rows([(face("man-denim"), "Jonas Keller", "Two kayaks, 9 AM", tag("Signed")), (face("woman-curls"), "Priya Shah", "Camper van, 10 AM", tag("Signed")), (face("man-suit"), "Rob Tilley", "Four bikes, 10:30 AM", tag("Sent", "b"))], gap=.4), right="3 rentals"), said(1.7, IC["key"], "Two groups can go straight to the water", "Rob’s agreement is in his inbox"))),
        ("New hires", "Welcome new staff with the forms already done",
         "First days get lost in paperwork. New starters give you their details once, and DocuSign sends them the agreement to sign before they begin. Their first morning can be about meeting people.",
         scene(flow((IC["form"], "Bea fills in her details", "Address, start date, role"), (lg("docusign.png"), "Employment agreement sent", "With her answers in place"), (IC["pen"], "Bea signs on her phone", "The same evening"), (IC["mail"], "“See you Monday, Bea”", "Where to go and who to ask for")))),
    ],
    band=("Go from yes to signed in one sitting", "Describe the agreement and what goes in it. Claritia makes the form, and DocuSign sends the rest.", ["A booking form for wedding photography", "A rental form for kayaks and bikes", "A details form for new staff"]))

USES["pandadoc"] = dict(
    color="#248567",
    sub="Your customer has told you what they need. Claritia passes it to PandaDoc, and they get a clear quote with their choices in it while they’re still comparing.",
    uses=[
        ("Quotes", "Be the first quote in their inbox",
         "Customers often choose the first company that answers clearly. When they send your form, PandaDoc builds the quote from your template with their choices and sends it to them. You can follow up with a call instead of a promise to send something.",
         scene(form(.2, "Get an office cleaning quote", [("Space", "3,200 sq ft"), ("How often", "Twice a week"), ("Extras", "Windows, monthly")], "Get my quote"), wire(.8), paper("pandadoc.png", "Quote for Tideline", "Your cleaning plan", ["For [Tideline], [3,200 sq ft], [twice a week], with [windows once a month]."], sign=("Ivy Chen", "Accepted the same day"), d=1, right="Sent"))),
        ("Packages", "Send each customer the proposal that fits them",
         "One long proposal for everyone makes people look for the part that applies to them. Make a form for each package and connect it to its own PandaDoc template. A wedding client reads about weddings, and a company reads about conferences.",
         scene(hub((IC["form"], "What are you planning?", "Your events page"), [(IC["heart"], "Wedding form", "12-page wedding proposal"), (IC["users"], "Conference form", "Conference proposal"), (IC["star"], "Birthday form", "One-page offer"), (IC["cal"], "Team day form", "Team day proposal")]), said(1.7, lg("pandadoc.png"), "Ivy got the conference proposal", "Two minutes after she asked"))),
        ("Renewals", "Make renewals as easy as saying yes again",
         "Renewals slip because nobody wants to restart the paperwork. Send existing customers a short form that asks what should change. Their updated agreement comes from PandaDoc, ready to sign.",
         scene(mail(.2, "Bright Floors", "To Ivy, 30 days before renewal", "Another year of clean floors?", "Everything stays the same unless you’d like to change something.", "Renew or change my plan"), wire(1), win("pandadoc.png", "Renewals this month", rows([(face("woman-hoops"), "Tideline", "Added Friday visits", tag("Signed")), (face("man-beard"), "Greywood", "No changes", tag("Signed")), (face("woman-notes"), "Fern &amp; Co", "Sent this morning", tag("Viewed", "b"))], d=1.2, gap=.3)))),
    ],
    band=("Win the work while others are still typing", "Tell Claritia what you sell and what affects the price. It makes the form, and PandaDoc sends the quote.", ["A cleaning quote form for offices", "Event forms for weddings and conferences", "A renewal form for existing clients"]))

USES["google-drive"] = dict(
    color="#1fa463",
    sub="Files sent by email end up in ten different places. Claritia puts everything people upload into Google Drive, with a new folder for each submission, where your team can find it.",
    uses=[
        ("Client files", "Get every client’s files in one place",
         "Logos come by email, photos by text and the text itself in a link that has expired. Give clients one upload form. Their files are in a new Drive folder a moment later, and your designer can open it and start.",
         scene(files("googledrive.svg", "Client uploads", [("Client files 2027-03-04", "Fig &amp; Biscuit, 5 files"), ("Client files 2027-03-01", "Willow &amp; Wick, 12 files"), ("Client files 2027-02-26", "Voss Interiors, 8 files")], [("Logo.png", "Brand", ""), ("Shopfront.jpg", "Photo", "vintage-shop-sign"), ("Team.jpg", "Photo", "two-women-red-laptop"), ("Menu text.docx", "Words", "")]))),
        ("Job applications", "Keep each applicant’s papers together",
         "When résumés and portfolios arrive in separate emails, someone always asks for the one you can’t find. Each application gets its own folder in Drive. Share it with the hiring panel and everyone reads the same files.",
         scene(files("googledrive.svg", "Applications", [("Pastry chef 2027-03-04", "Rosa Lind, résumé and 2 photos"), ("Pastry chef 2027-03-03", "Theo Grant, résumé and letter")], [("Résumé.pdf", "2 pages", ""), ("Tarts.jpg", "Her work", "bakery-tarts"), ("Rolls.jpg", "Her work", "fresh-rolls")]), said(1.9, face("woman-scarf"), "“These tarts look perfect. Let’s meet her.”", "The whole panel can open the folder"))),
        ("Events", "Collect everyone’s photos after an event",
         "Guests take hundreds of photos and you see about six of them. Send a thank-you email with an upload link. Their pictures go into your Drive, ready for the album, the website and next year’s invitation.",
         scene(mail(.2, "Spring Fair", "To 380 guests, the next morning", "Did you take a good photo?", "We’re making an album and would love to include yours.", "Add my photos"), wire(1), files("googledrive.svg", "Spring fair photos", (), [("From Ada", "11 photos", "gold-balloons"), ("From Hugo", "4 photos", "hands-in-the-air"), ("From Farah", "9 photos", "birthday-candles"), ("From Kai", "2 photos", "two-ice-creams")], d=1, right="142 photos"))),
    ],
    band=("Ask for files once and find them every time", "Tell Claritia what people need to send you. It makes the upload form, and Drive gets a tidy folder.", ["An upload form for new design clients", "A pastry chef application with photos", "A photo collection form for our fair"]))

USES["onedrive"] = dict(
    color="#0f78d4",
    sub="If your company works in Microsoft 365, customer files should be there too. Claritia copies every upload into OneDrive, with a new folder for each submission, beside the documents you already have.",
    uses=[
        ("Client documents", "Collect tax and account documents without chasing",
         "Every January, accountants chase the same bank statements and receipts. A checklist form shows clients exactly what to send and takes it all at once. Each client’s folder is in OneDrive, complete, when you’re ready to begin.",
         scene(files("onedrive.svg", "Tax year 2026", [("Tax documents 2027-01-14", "Hearth Kitchens, 3 files"), ("Tax documents 2027-01-11", "Pike Logistics, 11 files"), ("Tax documents 2027-01-07", "Mori Studio, 6 files")], [("Bank statements.pdf", "January to December", ""), ("Payroll.xlsx", "4 employees", ""), ("Receipts.pdf", "212 receipts", "")]), said(2, IC["check"], "31 of 40 clients have sent everything", "Each one has its own folder in OneDrive"))),
        ("Site photos", "Have site photos in the office before the crew is back",
         "Photos from the field stay on people’s phones until someone asks for them. A form on the phone takes the pictures, the address and a note. They’re in OneDrive in minutes, and the office can order parts or send an invoice.",
         scene(form(.2, "Job photos", [("Address", "Dock Road, unit 4"), ("Note", "Pipe under the sink replaced"), ("Photos", "3 added")], "Send to the office"), wire(.8), files("onedrive.svg", "Job photos 2027-03-04", (), [("Before.jpg", "8:10 AM", "working-hands"), ("After.jpg", "11:25 AM", "window-light"), ("Meter.jpg", "11:27 AM", "wall-painter")], d=1.1))),
        ("Insurance claims", "Open a claim with all the evidence attached",
         "A claim moves only as fast as its slowest document. Customers add their photos, receipts and report in one form while the details are fresh. Your handler opens one folder and has the full story.",
         scene(rec("", "man-gray", "Claim: Alan Pike", "Water damage, February 27", [("Policy", "HH-20418"), ("Estimate", "$3,150")], [(IC["file"], "6 photos and a plumber’s report", "Copied to OneDrive"), (IC["mail"], "“We have everything we need, Alan”", "Sent right after his form")], crumb="Claims"), said(2.6, lg("onedrive.svg"), "Claims / Water damage 2027-03-01", "7 files in one folder"))),
    ],
    band=("Spend January on the work, not on reminders", "Describe the documents you need. Claritia makes the checklist form, and OneDrive gets a folder for each client.", ["A tax document checklist for clients", "A job photo form for our plumbers", "A water damage claim form"]))

USES["dropbox"] = dict(
    color="#0061ff",
    sub="Creative work means files from many people. Claritia gives them a simple place to upload, and everything appears in the Dropbox folder your team already syncs.",
    uses=[
        ("Creative work", "Receive photos, sound and artwork without broken links",
         "Files often come as links that expire before anyone opens them. Your contributors upload through a form instead, and the files go to Dropbox. They’re on your editor’s computer the next time it syncs.",
         scene(files("dropbox.svg", "Episode 12 / raw", (), [("Interview.jpg", "From Noah", "talk-audience"), ("Street.jpg", "From Ines", "main-street"), ("Close-up.jpg", "From Ines", "typing-above"), ("Music.wav", "From Sam", "")], right="Synced"), said(1.7, face("man-red"), "“All the files are here. I’ll cut it tonight.”", "Nobody had to send a link"))),
        ("Submissions", "Run an open call and enjoy judging it",
         "A photo contest can mean 300 emails and a week of saving attachments. With an upload form, each entry has its own Dropbox folder. Your judges scroll through the work instead of the inbox.",
         scene(files("dropbox.svg", "City in Spring, open call", [("City in Spring 2027-04-02", "Yuki Tan, 3 photos"), ("City in Spring 2027-04-02", "Leon Hart, 2 photos"), ("City in Spring 2027-04-01", "Ana Ruiz, 5 photos")], [("Bicycle.jpg", "Yuki Tan", "mint-bicycle"), ("Heart hill.jpg", "Yuki Tan", "heart-on-the-hill"), ("Flowers.jpg", "Yuki Tan", "flower-buckets")], right="318 entries"))),
        ("Print shops", "Get print files that are right the first time",
         "Print shops often receive files in the wrong size or with a missing font. Ask for the size, the paper and the quantity together with the artwork. The job folder in Dropbox has all of it, and the press can start.",
         scene(form(.2, "Send us your artwork", [("Product", "A3 poster, 200 copies"), ("Paper", "Matte, 170 g"), ("File", "Poster-final.pdf")], "Send to print"), wire(.8), files("dropbox.svg", "Jobs", [("Print order 2027-03-04", "Harbor Hotel, 200 posters"), ("Print order 2027-03-03", "Lotus Yoga, 500 flyers")], d=1.1), said(1.7, IC["mail"], "“We’ve got your file, ready Thursday”", "Sent to the customer"))),
    ],
    band=("Let people send you files the easy way", "Tell Claritia who sends you files and what you need to know about them. It makes the form.", ["An upload form for podcast guests", "An open call for city photos", "A print order form with artwork"]))

USES["box"] = dict(
    color="#0061d5",
    sub="Companies choose Box because their documents matter. Claritia collects those documents from clients and partners and puts them straight in Box, under the access rules you’ve already set.",
    uses=[
        ("Client onboarding", "Collect sensitive documents without using email",
         "Passports, contracts and financial statements shouldn’t travel as email attachments. Clients upload them through your form, and they go to the Box folder your compliance team controls. You know where each document is and who can open it.",
         scene(files("box.svg", "Client onboarding", [("Onboarding 2027-03-04", "Harlow Group, 3 files"), ("Onboarding 2027-03-02", "Marlow Hotels, 4 files")], [("Registration.pdf", "Company", ""), ("ID, director.pdf", "Identity", ""), ("Bank letter.pdf", "Finance", "")]), said(1.9, IC["lock"], "Only the legal team can open these", "Your Box permissions apply"))),
        ("Audits", "Be ready for the auditor before they ask",
         "Audit season usually starts with a search through old email. When each site sends its evidence through one form, Box fills up in order, month by month. When the auditor asks for March, you open March.",
         scene(win("box.svg", "Audit evidence 2027", '<div class="iv-cal">' + "".join(at(.2 + n * .12, f"<b>{m}</b><small>{s}</small>", f'iv-mo{" is-on" if n < 3 else ""}') for n, (m, s) in enumerate([("Jan", "12 of 12"), ("Feb", "12 of 12"), ("Mar", "9 of 12"), ("Apr", ""), ("May", ""), ("Jun", "")])) + "</div>", rows([(IC["check"], "Leeds: fire drill record", "Uploaded today", tag("March")), (IC["check"], "York: training log", "Uploaded today", tag("March"))], d=1.1), right="12 sites"), said(1.9, IC["bell"], "Three sites still to send March", "You can see who’s missing at a glance"))),
        ("Legal", "Open a new matter with the documents in place",
         "New legal clients tend to send papers one at a time over several weeks. An intake form asks for what you need by type of case, with clear names for each document. The matter folder in Box is ready for the first meeting.",
         scene(form(.2, "Tell us about your case", [("Type", "Lease dispute"), ("Other party", "Dock Road Properties"), ("Documents", "Lease, 3 letters")], "Send securely"), wire(.8), files("box.svg", "Matters", [("New case 2027-03-04", "Lease and 3 letters"), ("New case 2027-02-25", "Estate planning, 9 files")], d=1.1), said(1.7, IC["cal"], "Everything is read before the first meeting", "So the meeting can be about what to do"))),
    ],
    band=("Collect important documents with care", "Tell Claritia what you need from clients. It makes a clear form in your brand, and Box keeps the files.", ["A client onboarding form for legal", "A monthly evidence form for 12 sites", "An intake form for lease disputes"]))

USES["amazon-s3"] = dict(
    color="#e25444",
    sub="Your engineers already have a place for files, and it’s an S3 bucket. Claritia sends customer uploads there, so your own software can take over the moment they arrive.",
    uses=[
        ("Processing", "Start your own processing when a file arrives",
         "Collecting files is easy to describe and slow to build: upload pages, limits, errors, phones. Claritia takes care of that part and puts each file in your bucket. Your code picks it up from there, just as it does with any other object.",
         scene(form(.2, "Scan your floor plan", [("Address", "14 Mill Street"), ("Plan", "ground-floor.pdf")], "Get my 3D view"), wire(.8), win("s3.png", "acme-plans/claritia/", at(1.1, "<code>+ Floor plan 2027-03-04/ground-floor.pdf</code><small>2.4 MB, just now</small>", "iv-pad")), wire(1.6), said(1.9, IC["bolt"], "Your function made the 3D view", "Started by the new file in S3"))),
        ("Ownership", "Keep customer files in your own cloud",
         "Some customers ask exactly where their files are kept. With uploads copied to your S3 bucket, you can name the region, the encryption and the people with access. Your security team works with settings it already knows.",
         scene(win("s3.png", "Bucket: acme-customer-files", stats([("Region", "Frankfurt"), ("Encryption", "On"), ("Public access", "Blocked")]), rows([(IC["folder"], "Scans 2027-03-04/", "3 objects", tag("New")), (IC["folder"], "Scans 2027-03-03/", "18 objects", ""), (IC["folder"], "Scans 2027-03-02/", "15 objects", "")], d=.8)), said(1.8, IC["lock"], "The rules are the ones you set in AWS", "Claritia writes with the key you give it"))),
        ("Data collection", "Gather training or research data from real people",
         "Research teams often need hundreds of photos or recordings from volunteers, each with consent and a few facts. Claritia explains the project, asks for permission and takes the files. They land in S3 in order, ready for your scripts.",
         scene(win("", "Birdsong study: recordings", big(.2, "Recordings collected", "1,406", "from 312 volunteers"), area([8, 15, 24, 36, 51, 69, 92], d=.5, labels=("Week 1", "Week 3", "Week 6"), marks=(6,)), right="All with consent"), wire(1.5), win("s3.png", "birdsong-study/", rows([(IC["file"], "robin-0714.wav", "Osaka, 6:12 AM", tag("New")), (IC["file"], "thrush-0533.wav", "Leeds, 5:40 AM", tag("New"))], d=1.7)))),
    ],
    band=("Build the clever part and let us take the uploads", "Describe the files you need and from whom. Claritia makes the page and the form, and S3 gets the objects.", ["An upload form for floor plans", "A volunteer page for our birdsong study", "A scan upload with a consent box"]))

USES["stripe"] = dict(
    color="#635bff",
    sub="People are most ready to pay when they’ve just decided. Claritia puts the price and the Stripe payment in the same form, and looks after the customer from there.",
    uses=[
        ("Deposits", "Take the deposit while they’re saying yes",
         "Sending an invoice after a booking gives people time to change their mind. In Claritia, your customer chooses what they want, sees the total and pays the deposit in one form. The money goes straight to your Stripe account.",
         scene(pay(.2, "stripe.svg", "Garden party for 40", [("Buffet, 40 guests", "$1,520"), ("Open bar", "$480")], ("Deposit today", "$400"), "Pay $400", "The rest is due a week before the party"), wire(1.2), win("stripe.svg", "Payments", rows([(face("woman-laughing"), "$400.00", "Ella Brandt, garden party", tag("Succeeded"))], d=1.5), right="Just now"))),
        ("After the payment", "Make a new customer glad they paid",
         "A receipt confirms the charge, but it doesn’t tell people what happens next. A Stripe payment can start a series in Claritia: a warm welcome, a first step, and a check-in after a week. Customers settle in faster and ask fewer questions.",
         scene(flow((lg("stripe.svg"), "Payment received", "$29 from Kai Lund"), (IC["mail"], "“You’re in. Start here.”", "Right away"), (IC["clock"], "Wait 3 days", "Time to look around"), (IC["mail"], "“One thing to try this week”", "Friday morning")), said(1.9, IC["heart"], "Every new customer gets the same good start", "At any time of day"))),
        ("New customers", "Keep a list of everyone who starts paying you",
         "Your best audience for something new is the people who bought before. Once Stripe is connected, each new customer joins a list you pick in Claritia, so you can send them a proper announcement. You don’t have to export anything.",
         scene(win("", "List: Customers", rows([(face("man-laugh"), "Kai Lund", "New in Stripe today", tag("Added")), (face("woman-studio"), "Gwen Adler", "New in Stripe yesterday", tag("Added")), (face("man-red"), "Arjun Mehta", "New in Stripe on Monday", tag("Added"))], gap=.25), right="214 people"), wire(1.1), mail(1.4, "Northwind", "To 214 people on your Customers list", "Yearly plans are here", "Two months free if you switch before April. Your settings stay as they are.", "Switch to yearly"))),
    ],
    band=("Get paid in the same minute they decide", "Tell Claritia what you sell and how you price it. It makes the form with the payment in it.", ["A plan quote with a 20% deposit", "A welcome series after the first payment", "An email to new customers about yearly plans"]))

USES["paypal"] = dict(
    color="#003087",
    sub="Some customers would rather pay with PayPal than type in a card number. Add it to your forms and they can order, donate or book with an account they already trust.",
    uses=[
        ("Trust", "Win the customer who won’t enter a card number",
         "People buying from a small shop for the first time are careful with their card. A PayPal button gives them a familiar way to pay. Fewer of them reach the last step and leave.",
         scene(pay(.2, "", "Handmade clay bowl", [("Blue glaze, large", "$48.00"), ("Shipping", "$9.00")], ("Total", "$57.00"), "Pay with PayPal").replace("iv-btn", "iv-btn iv-btn--pp").replace("Pay with", lg("paypal.svg", 18) + "Pay with"), wire(1.1), win("paypal.svg", "You received a payment", rows([(face("woman-scarf"), "$57.00", "Farah Aziz, blue glaze bowl", tag("Completed"))], d=1.4)))),
        ("Donations", "Make giving as quick as the feeling that prompts it",
         "People decide to give in a moment, and each extra step loses some of them. A short form with a few amounts and PayPal lets them finish on a phone. Claritia thanks them by name and tells them what the gift will do.",
         scene(win("", "Help us plant 500 trees", '<div class="iv-opts">' + "".join(f'<span class="{"on" if x == "$25" else ""}">{x}</span>' for x in ("$10", "$25", "$50", "$100")) + "</div>", at(.6, f'<span class="iv-btn iv-btn--pp">{lg("paypal.svg", 18)}Give $25</span>', "iv-pad"), right="312 planted"), wire(1), mail(1.3, "Green Mile", "To Tara, a minute later", "Tara, you just planted five trees", "They go into the ground on April 12. You’re welcome to come and dig.", "See where they’ll grow", "four-seedlings"))),
        ("Selling abroad", "Sell to customers in other countries",
         "A buyer in another country may not know your business or your bank’s checkout page, but they probably know PayPal. Take orders from your own form and share it anywhere. You don’t need to build a store first.",
         scene(win("paypal.svg", "Orders this week", rows([(IC["globe"], "Farah Aziz", "Dubai, two bowls", "$96.00"), (IC["globe"], "Pavel Novak", "Prague, one vase", "$62.00"), (IC["globe"], "Lucia Mora", "Bogotá, tea set", "$134.00"), (IC["globe"], "Yuki Tan", "Osaka, one bowl", "$57.00")], gap=.3), right="4 countries"), said(1.7, IC["mail"], "Each one got an order confirmation", "With what they bought and when it ships"))),
    ],
    band=("Offer the way to pay your customers prefer", "Tell Claritia what you’re selling or raising money for. It makes the form with PayPal at the end.", ["An order form for clay bowls", "A donation form with four amounts", "A preorder form for our spring tea set"]))

USES["square"] = dict(
    color="#28302c",
    sub="You already take payments at the counter with Square. With Claritia, orders and deposits from your website go to the same Square account, so there’s only one set of books.",
    uses=[
        ("Pre-orders", "Sell tomorrow’s bread tonight",
         "Bakeries throw away what they guessed wrong. When customers order and pay in a form the evening before, you know how much to bake and it’s already paid for. The money is in Square with the rest of the day’s sales.",
         scene(pay(.2, "square.svg", "Pick up tomorrow", [("2 sourdough loaves", "$16.00"), ("6 cinnamon rolls", "$21.00")], ("Total", "$37.00"), "Pay $37"), wire(1.1), win("square.svg", "Saturday", big(1.4, "Sold before you open", "$1,284", "41 orders"), rows([(IC["bag"], "Sourdough", "Loaves to bake", "58"), (IC["bag"], "Cinnamon rolls", "Rolls to bake", "96")], d=1.8)))),
        ("No-shows", "Fill the workshop with people who will come",
         "Free places are easy to book and easy to forget. Taking a small payment with the sign-up means people turn up. You can buy the materials knowing how many you need.",
         scene(win("", "Bread for beginners", stats([("Places", "12"), ("Paid", "12"), ("Waiting", "5")]), rows([(face("man-apron"), "Idris Cole", "Paid $45", tag("Coming")), (face("woman-long-hair"), "Marta Silva", "Paid $45", tag("Coming")), (face("man-beard"), "Tom Becker", "Paid $45", tag("Coming"))], d=.6, gap=.25), right="Sunday, 10 AM"), said(1.7, lg("square.svg"), "$540 collected before the class", "In the same account as the shop"))),
        ("Counter to online", "Stay in touch with the people you serve in person",
         "The person who buys a coffee from you each morning may not know you cater. Put a small sign by the till with a link to your order form. They can book the office breakfast on their way to work and pay with Square.",
         scene('<div class="rw-c iv-table">' + shot("cappuccino") + at(.4, f'<i class="iv-qr"></i>{two("Breakfast for the office?", "Scan to order for tomorrow")}', "iv-tent") + "</div>", wire(1), win("square.svg", "New order", rows([(face("woman-ponytail"), "Maya Lin", "Breakfast for 14, Thursday 8:30 AM", tag("$168 paid"))], d=1.3)), said(1.8, IC["mail"], "“Enjoyed breakfast? Friday is pastry day”", "Sent to Maya the next morning"))),
    ],
    band=("Keep the counter and the website in one account", "Tell Claritia what you sell. It makes the order form, and Square takes the payment.", ["A bread pre-order form for Saturday", "A paid sign-up for our baking class", "An office breakfast order form"]))

USES["webflow"] = dict(
    color="#146ef5",
    sub="You’ve built a Webflow site that looks right. Claritia gives it forms that can do more, and follows up with everyone who fills one in, without changing your design.",
    uses=[
        ("Forms", "Add the form your design deserves",
         "Webflow’s own forms are fine for a name and an email. When you need several steps, prices or questions that depend on the last answer, build it in Claritia and place it on your page. It uses your fonts and colors, so visitors see one site.",
         scene(site("mori.example/start", "Mori Studio", "yellow-desk-set", "Tell us about your space", "Three short steps and you’ll see a price.", '<p class="iv-steps3"><i class="on">1 Room</i><i class="on">2 Size</i><i>3 Style</i></p>' + mini([("Room", "Home office"), ("Size", "3 by 4 meters")], "Next")), said(1.5, IC["check"], "Estimate: $2,400 to $3,100", "Worked out from the visitor’s answers"))),
        ("Follow-up", "Answer everyone who writes from your site",
         "Put a Claritia form on your Webflow contact page, in the same style as everything around it. Each time someone sends it, a well-written reply goes out in a minute. You look attentive even when you’re deep in a project.",
         scene(at(.2, f'<p class="iv-mail__s">{lg("webflow.svg")}{two("The form on your Webflow page", "Sent by Hugo Lang")}</p>', "rw-c"), wire(.6), mail(.9, "Mori Studio", "To Hugo, one minute later", "Your café sounds lovely, Hugo", "Here are two small spaces we finished last year. Suki will write to you tomorrow about dates.", "See the two cafés", "plant-cafe"), said(1.8, IC["bell"], "Suki has Hugo’s message too", "In her inbox and in Slack"))),
        ("Launches", "Give each launch a page and an audience",
         "A launch page in Webflow gets attention for a day, then people move on. A sign-up form keeps them with you, and Claritia writes the emails and posts that bring them back. The next launch begins with a list.",
         scene(site("mori.example/lamp", "Mori Studio", "window-light", "A lamp made from one sheet", "300 pieces, available on April 15.", mini([("Email", "hugo@example.com")], "Tell me first")), wire(1.3), win("", "Launch plan", rows([(IC["mail"], "“How we fold it”", "April 8", tag("Scheduled", "b")), (IC["mail"], "“It’s here”", "April 15, 9 AM", tag("Scheduled", "b")), (IC["heart"], "4 posts", "Instagram and LinkedIn", tag("Scheduled", "b"))], d=1.6, gap=.2), right="612 people waiting"))),
    ],
    band=("Keep your design and add the conversation", "Show Claritia your Webflow site. It makes a form that matches and the emails that follow.", ["A three-step estimate form for interiors", "A reply for our contact form", "A launch list for our new lamp"]))

USES["wordpress"] = dict(
    color="#21759b",
    sub="WordPress has a plugin for everything, and each one needs updating. Claritia gives you forms, follow-up emails and results in one place, and works on the theme you already have.",
    uses=[
        ("Fewer plugins", "Replace three plugins with one form that does it all",
         "A form plugin, an email plugin and a pop-up plugin each have their own settings, updates and bills. A Claritia form covers all three jobs. Your site has less to load, and you have fewer updates to look after.",
         scene(win("wordpress.svg", "Plugins", rows([(IC["form"], "Form builder", "Update available", tag("Not needed", "x")), (IC["mail"], "Email sender", "Update available", tag("Not needed", "x")), (IC["layers"], "Pop-ups", "Not tested with your version", tag("Not needed", "x"))], gap=.3)), wire(1.2), said(1.4, CL, "Claritia does all three", "Forms, emails and pop-ups, added with one snippet"))),
        ("Blog readers", "Turn blog readers into subscribers",
         "People find your article through search, read it and disappear. Offer them something useful at the right point in the page, such as a checklist or the next part. They leave an email, and your next article has readers waiting.",
         scene('<div class="rw-c iv-site iv-post"><p class="iv-url"><i></i><i></i><i></i><span>slowkitchen.example/sourdough</span></p><div class="iv-post__b"><h4>Why your sourdough is flat</h4><s></s><s></s><s style="width:70%"></s>' + at(.6, f'{two("Get the one-page troubleshooting chart", "Six problems and how to fix each one")}{mini([("Email", "idris@example.com")], "Send it to me")}', "iv-inl") + '<s></s><s style="width:55%"></s></div></div>', said(1.6, IC["mail"], "The chart is in Idris’s inbox", "And next week he’ll get part two"))),
        ("Local services", "Get quote requests you can price without a call",
         "A contact page that says “email us” brings vague messages. A guided form asks about the job, the size and the photos you need. You can send a real price the same day instead of arranging a visit to find out.",
         scene(form(.2, "Get a price for your fence", [("Length", "18 meters"), ("Height", "1.8 meters"), ("Wood", "Cedar")], "Get my price"), wire(.8), win("", "New request: Dana Reyes", rows([(IC["flag"], "18 m of cedar, 1.8 m high", "14 Mill Street", tag("$1,980 est.")), (IC["file"], "3 photos of the garden", "Sent with the form", "")], d=1.1), right="From your website"), said(1.9, IC["send"], "Dana has your price", "Twelve minutes after she asked"))),
    ],
    band=("Give your WordPress site one thing to look after", "Tell Claritia what your site is for. It makes the form in your theme’s style and writes the emails.", ["A fence quote form with photos", "A sign-up box for my sourdough article", "A pop-up with our spring offer"]))

USES["framer"] = dict(
    color="#0055ff",
    sub="Framer helps you publish a beautiful site in days. Claritia makes sure it brings something back: people who signed up, asked or bought, and who hear from you again.",
    uses=[
        ("Product launches", "Collect sign-ups before the product is ready",
         "Your Framer page can be live months before your product. A waitlist form gives those early visitors something to do, and a short email series keeps them interested. On launch day you have people to tell.",
         scene('<div class="rw-c iv-dark"><p class="iv-url"><i></i><i></i><i></i><span>orbit.example</span></p><div>' + "<h4>Your week, on one line</h4><p>Orbit is coming this spring.</p>" + at(.6, '<span>rae@example.com</span><b>Join the waitlist</b>', "iv-dark__f") + "</div></div>", wire(1.1), win("", "Orbit waitlist", big(1.3, "People waiting", "2,318", "174 today"), area([5, 9, 16, 22, 38, 61, 95], d=1.5, marks=(6,))))),
        ("Portfolios", "Let clients tell you about the project",
         "A portfolio with only an email address leaves the first move to the client, and many don’t make it. A short, good-looking form asks about the project and the budget. You get real inquiries, and you can say no to the wrong ones sooner.",
         scene(site("inesduarte.example", "Ines Duarte", "terracotta-pots", "Have a project in mind?", "I take on two a month.", mini([("Project", "Packaging for a tea brand"), ("Budget", "$6,000")], "Tell Ines")), said(1.6, IC["mail"], "“This sounds fun. Here’s how I work.”", "Ines’s reply, sent while she’s drawing"))),
        ("Keep your forms", "Use Framer’s forms and still follow up",
         "If you like the form you’ve made in Framer, you can keep it. Claritia receives each submission, adds the person to a list and starts the emails you’ve planned. Your page stays exactly as you designed it.",
         scene(flow((lg("framer.svg"), "Framer form sent", "By Hana, from your pricing page"), (IC["users"], "Hana joins “Interested”", "214 people so far"), (IC["mail"], "“Which plan suits you?”", "Right away"), (IC["mail"], "“How a small studio uses Orbit”", "Three days later")))),
    ],
    band=("Your site is ready. Give visitors something to do", "Tell Claritia about your launch or your work. It makes the form, the emails and the posts.", ["A waitlist for Orbit", "A project form for my portfolio", "Three emails before launch day"]))

USES["shopify"] = dict(
    color="#5e8e3e",
    sub="Most people who visit your store leave without buying. Claritia gives you a way to stay in touch with them, and reasons for the ones who did buy to come back.",
    uses=[
        ("Abandoned checkouts", "Bring back shoppers who left with a full cart",
         "Someone who fills a cart was close to buying, and many leave because they were interrupted or unsure. When a checkout has been left for an hour, Claritia can send a friendly email with a link back to it, and a second one that answers the usual doubts about sizes and returns.",
         scene(at(.2, f'{IC["bag"]}{two("Nora left her checkout an hour ago", "Cart total: $74.00")}{tag("Shopify")}', "rw-c iv-said"), wire(.6), mail(.9, "Fern &amp; Thread", "To Nora", "We’ve saved your cart", "Everything you picked is still in it. Shipping is free, and you can send things back within 30 days.", "Finish my order", "coffee-with-a-view"), said(1.8, IC["check"], "Nora finished her order", "$74, eleven minutes later"))),
        ("Repeat orders", "Turn a first order into a second",
         "It’s easier to sell to someone who liked their last order than to find a new customer. A Shopify order can start a series in Claritia: how to care for it, how others wear it and a small thank-you when it’s time for the next one.",
         scene(flow((lg("shopify.svg"), "First order from Nora", "$74.00"), (IC["mail"], "“How to wash linen”", "When it arrives, day 5"), (IC["mail"], "“Three ways to wear it”", "Day 14"), (IC["heart"], "“10% off, because you came back”", "Day 40")))),
        ("Product questions", "Help people choose so they send less back",
         "Returns eat into your margin, and many come from the wrong size or color. A short “find your fit” form on the product page helps people choose well. You also learn what they were looking for, which your store reports can’t tell you.",
         scene(site("fernandthread.example", "Fern &amp; Thread", "palm-and-books", "Which size fits you?", "Three questions, and no measuring tape.", mini([("You usually wear", "M, but shorter sleeves"), ("You like it", "Loose")], "Show my size")), said(1.6, IC["star"], "Nora’s match: M Petite", "She bought it, and she kept it"))),
    ],
    band=("Give shoppers a reason to come back", "Tell Claritia about your store. It writes the cart emails, the care tips and the size guide in your brand.", ["Two emails for abandoned checkouts", "A series after someone’s first order", "A find-your-fit form for shirts"]))

USES["squarespace"] = dict(
    color="#1d1d1b",
    sub="Your Squarespace site looks good because you kept it simple. Claritia adds what a small business needs next: forms that ask the right things and emails that go out by themselves.",
    uses=[
        ("Bookings and requests", "Let clients request a session at any hour",
         "People look for a massage, a lesson or a portrait in the evening, when you’ve finished work. A request form on your site takes the details and answers with your prices and next steps. You wake up to clients instead of missed calls.",
         scene(site("lotusyoga.example", "Lotus Yoga", "bright-cafe", "Private sessions", "For beginners, back pain and busy weeks.", mini([("I’d like help with", "My lower back"), ("Best time", "Tuesday evenings")], "Request a session")), said(1.5, IC["mail"], "“Thank you, Ruth. Here’s what to bring”", "Sent at 9:48 PM"))),
        ("Events", "Fill a retreat without a ticketing site",
         "A ticketing service takes a cut and sends your guests to someone else’s page. Put the sign-up on your own site and let Claritia send the details, the packing list and a reminder. Your guests stay with you from start to finish.",
         scene(win("", "Autumn retreat, October 8 to 11", stats([("Places", "16"), ("Taken", "13"), ("Left", "3")]), right="Open"), wire(.7), win("", "What each guest gets", rows([(IC["mail"], "“You’re coming!”", "Right after signing up", tag("Sent")), (IC["mail"], "What to pack", "September 24", tag("Scheduled", "b")), (IC["mail"], "How to find us", "October 6", tag("Scheduled", "b"))], d=.9, gap=.3)))),
        ("Newsletters", "Make your newsletter as nice as your website",
         "It’s a shame when a carefully designed site sends plain, generic emails. Claritia learns your colors, fonts and tone from your pages and writes in the same style. Your readers can tell it’s from you before they see the name.",
         scene(mail(.3, "Lotus Yoga", "To 640 readers", "A slower September", "Two new morning classes, a tea we like and one pose for people who sit all day.", "Save my mat", "coffee-and-plant"), said(1.3, IC["pen"], "Colors, fonts and tone from your site", "You said what it was about. Claritia wrote it."))),
    ],
    band=("Let your website do more of the work", "Show Claritia your Squarespace site. It makes a form and a newsletter that look like they were always there.", ["A private session request form", "A retreat sign-up with a packing list email", "A September newsletter for our readers"]))

USES["webhooks"] = dict(
    color="#c73a63",
    sub="If you can’t find your tool on our list, or you built it yourself, you can still connect it. Claritia sends each answer to an address you choose, ready for your own code.",
    uses=[
        ("Your own product", "Let a form do something in your product",
         "Say you want a new customer’s account to be ready when they finish your form. Claritia sends the answers to your server right away, and your code does the rest. You get a polished form without building or maintaining one.",
         scene(form(.2, "Set up your workspace", [("Company", "Tideline"), ("Address", "tideline.app.example"), ("Seats", "24")], "Create it"), wire(.8), code("POST /hooks/claritia", '{\n  <b>"company"</b>: "Tideline",\n  <b>"address"</b>: "tideline",\n  <b>"seats"</b>: 24\n}', d=1, ok="200 OK"), said(2.2, IC["bolt"], "tideline.app.example is live", "Made by your code while the page loaded"))),
        ("Systems without an app", "Reach the systems nobody makes an app for",
         "Warehouses, factories and clinics run on software that will never be in an app store. If it can receive a web request, it can receive your forms. An order on your website can print a label in the warehouse.",
         scene(hub((IC["form"], "New order from your website", "40 boxes, Dock Road"), [(IC["db"], "Warehouse system", "Stock is reserved"), (IC["file"], "Label printer", "Label 0418 printed"), (IC["users"], "Staff screen", "Shown at packing table 2"), (IC["mail"], "Customer", "“Packing it now”")]), said(1.7, IC["link"], "One address on your side", "Your code decides where it goes"))),
        ("Workflow steps", "Call your own code at the right moment",
         "Sometimes the useful moment comes later than the form, such as when a lead clicks a link in the third email. A webhook can be a step in any Claritia workflow. You could extend a trial, create a coupon or call a colleague’s system.",
         scene(flow((IC["mail"], "“Need a few more days?”", "Sent on day 12 of the trial"), (IC["link"], "Kate clicks “Yes please”", "Day 12, 4:20 PM"), (lg("webhooks.svg"), "Your server is called", "extend_trial, 7 days"), (IC["mail"], "“Done. You have until the 26th.”", "A minute later")))),
    ],
    band=("If it has a web address, it can hear from Claritia", "Tell Claritia what to ask and where to send it. The form is ready in minutes, and it’s on every plan.", ["A workspace setup form for new customers", "A box order form for our warehouse", "An email that offers seven more trial days"]))
