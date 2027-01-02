"""Sheets and databases, analytics, ads and form tools."""
from integration_art import *

USES = {}

USES["google-sheets"] = dict(
    color="#1fa463",
    sub="Many teams run their orders and lists from a shared sheet. Claritia keeps that sheet filled in, so everyone sees new orders, sign-ups and requests without asking you for an update.",
    uses=[
        ("Orders", "Take orders in a form and pack them from a sheet",
         "Orders by message mean scrolling back to check who wanted what. With a form, each order adds a row with the items, the pickup day and the total. Your kitchen opens one sheet in the morning and gets to work.",
         scene(sheet("googlesheets.svg", "Cake orders", ["Pickup", "Cake", "Serves", "Name"], [["Fri", "Lemon", "8", "Dana"], ["Fri", "Chocolate", "12", "Idris"], ["Sat", "Carrot", "20", "Mrs. Lowe"], ["Sat", "Pistachio", "10", "Yuki"], ["Sun", "Lemon", "16", "Hugo"]], new=3, letters=True, right="Shared with 4"), said(2.6, face("man-apron"), "“Five cakes this weekend, I’ll start with the sponges.”", "Everyone works from the same sheet"))),
        ("Reporting", "Charts that are current whenever someone opens them",
         "Copying numbers into a report every Monday is dull, and the report is old by Tuesday. New answers go straight into the sheet, so your counts and charts update themselves. Share the link once and people can check it whenever they like.",
         scene(sheet("googlesheets.svg", "Sign-ups", ["Date", "Name", "Class"], [["Mar 2", "Marta Silva", "Beginners"], ["Mar 2", "Ben Ortiz", "Evening"], ["Mar 3", "Sia Rao", "Beginners"]], new=2, letters=True), wire(1.6), win("googlesheets.svg", "Sign-ups by class", rank([(IC["star"], "Beginners", "38", 95), (IC["cal"], "Evening", "24", 60), (IC["heart"], "Weekend", "17", 42)], d=1.9)))),
        ("Working together", "Share the list with people who don’t use Claritia",
         "Volunteers, suppliers and part-time staff only need the list, and most of them already know how to use a sheet. They see each new name as it comes in and add their own notes beside it. You decide who has access in Google, as you always have.",
         scene(sheet("googlesheets.svg", "Park clean-up volunteers", ["Name", "Shift", "Brings", "Note"], [["Ada", "Morning", "Gloves", "<em>Gate A</em>"], ["Tom", "Morning", "A van", "<em>Gate B</em>"], ["Farah", "Afternoon", "Snacks", "<em>Thank you!</em>"], ["Kai", "Afternoon", "Rakes", ""]], new=2, letters=True, right=f'{face("woman-scarf")}{face("man-beard")}{face("woman-braids")}'), said(2.1, IC["users"], "46 volunteers, both shifts covered", "The team leads are watching the same sheet"))),
    ],
    band=("Stop copying answers into a spreadsheet", "Tell Claritia what you need to collect. It builds the form, and your sheet starts to fill.", ["A cake order form with pickup days", "A volunteer sign-up with two shifts", "A class registration that adds to our sheet"]))

USES["airtable"] = dict(
    color="#fcb400",
    sub="Airtable is where your team plans and tracks. Claritia is the front door: a form people enjoy filling in, and a complete record in the right table when they finish.",
    uses=[
        ("Submissions", "Collect submissions you can review at a glance",
         "A call for speakers brings in a flood of half-answered emails, each in its own format. With one form, every proposal becomes an Airtable record with the same fields. You can sort, group and choose without cleaning up first.",
         scene(win("airtable.svg", "Call for speakers", '<div class="iv-gal">' + "".join(at(.3 + n * .25, f'{face(p)}<b>{a}</b><small>{b}</small>{tag(c, k)}', "iv-gal__c") for n, (p, a, b, c, k) in enumerate([("woman-hoops", "Pricing without panic", "Ines Duarte, 20 min", "Shortlist", "g"), ("man-laugh", "What 400 calls taught us", "Kai Lund, 40 min", "New", "b"), ("woman-blue", "Design for tired people", "Suki Mori, 20 min", "Shortlist", "g"), ("man-gray", "Small teams, big launches", "Leon Hart, 40 min", "New", "b")])) + "</div>", right="Gallery view"), said(1.7, IC["star"], "214 proposals, 12 on the shortlist", "Everyone answered the same questions"))),
        ("Applications", "Move applicants through each step without losing anyone",
         "Hiring from an inbox means good people wait too long for an answer. Each application becomes a record in your Airtable base, ready to move from new to interview. Everyone on the panel sees the same details and the same status.",
         scene(board("airtable.svg", "Hiring: Barista", [("New", [("Kai Lund", "2 years, weekends")]), ("Trial shift", [("Bea Santos", "Latte art, 4 years")]), ("Offer", [("Rosa Lind", "Starts April 1")])], 0, ("Theo Grant", "3 years, mornings"), d=.6, right="Status"), said(1.6, IC["mail"], "“Thanks Theo, we’ll reply by Friday”", "Sent when he applied"))),
        ("Automations", "Set off your Airtable automations from a form",
         "You may already have automations that assign work, notify people or build a schedule. A new record is all they need to begin. Your customer finishes the form, and the work on your side has started.",
         scene(form(.2, "Request a photo shoot", [("Type", "Menu, 12 dishes"), ("Date", "April 9"), ("Place", "14 Mill Street")], "Request a date"), wire(.8), win("airtable.svg", "Automation: New shoot", rows([(IC["bolt"], "When a record is created", "Menu, 12 dishes", tag("Now")), (IC["users"], "Assign a photographer", "Ines is free on April 9", tag("Done")), (IC["cal"], "Add to the shoot calendar", "14 Mill Street", tag("Done"))], d=1.1, gap=.35)))),
    ],
    band=("Give your base a better way in", "Describe what you’re collecting. Claritia makes a form in your brand, and Airtable gets clean records.", ["A call for speakers", "A barista application form", "A request form for menu shoots"]))

USES["notion"] = dict(
    color="#2f3437",
    sub="Your plans, notes and decisions already live in Notion. Claritia adds what people tell you, so feedback and requests sit next to the work they’re about.",
    uses=[
        ("Feature requests", "Keep customer requests next to your roadmap",
         "Requests arrive by email, chat and in passing, and most are forgotten by the time you plan. One form gives them a home. Each becomes an entry in your Notion database, where you can count them and link them to the project that will solve them.",
         scene(win("notion.svg", "Requests", at(.1, "<h4>Feature requests</h4>", "iv-pad"), rows([(IC["file"], "Priya Shah, Alder &amp; Co", "Export to PDF", tag("14 votes", "b")), (IC["file"], "Suki Mori, Mori Studio", "Dark mode", tag("9 votes", "b")), (IC["file"], "Grace Lowe, Marlow Hotels", "Shared calendars", tag("New"))], d=.3, gap=.35), right="Product team"), said(1.7, IC["link"], "“Export to PDF” is linked to the April release", "You know who asked, so you can tell them when it’s out"))),
        ("Project briefs", "Start each client project with a complete brief",
         "A project that begins with missing details usually ends late. Your client answers a guided form, and their brief appears in Notion with goals, budget and dates filled in. Your team can start planning at the first meeting.",
         scene(win("notion.svg", "Client projects", at(.2, shot("yellow-desk-set") + "<h4>Clara Voss</h4>", "iv-page"), '<div class="iv-kvs">' + "".join(at(.6 + n * .2, f"<small>{a}</small><b>{b}</b>", "iv-kv") for n, (a, b) in enumerate([("Project", "Rebrand"), ("Budget", "$12,000"), ("Launch", "May 3"), ("Status", tag("Briefed", "b"))])) + "</div>", at(1.6, "<b>What does success look like?</b><p>People should walk in and recognize the studio from our Instagram.</p>", "iv-pad"), right="New"))),
        ("Team requests", "Let colleagues ask without interrupting",
         "Small requests by chat break up everyone’s day and leave no record. A form with three questions sends them to a Notion list your team works through. People can look up where theirs stands.",
         scene(form(.2, "Ask the design team", [("I need", "Slides for the board meeting"), ("By", "Thursday"), ("Must include", "Q1 numbers")], "Send"), wire(.8), board("notion.svg", "Design requests", [("To do", [("Mina Park", "Team photo, Friday")]), ("Doing", [("Omar Aly", "Menu icons")]), ("Done", [("Tara Singh", "New badges")])], 0, ("Leo Park", "Board slides, Thursday"), d=1.1))),
    ],
    band=("Bring your customers’ words into your workspace", "Tell Claritia what you’d like to hear. It makes the form, and each answer becomes a page in Notion.", ["A feature request form for our app", "A project brief for new clients", "A form for design requests from colleagues"]))

USES["excel-online"] = dict(
    color="#107c41",
    sub="Finance, operations and head office trust Excel. Claritia adds each new answer to your workbook, so their formulas and reports run on today’s numbers.",
    uses=[
        ("Forecasting", "Let your forecast use this morning’s orders",
         "A forecast built on last month’s export is already wrong. Orders and requests go into your workbook as they arrive, and your formulas pick them up. The number you bring to the meeting is the real one.",
         scene(sheet("excel.png", "Orders 2027.xlsx", ["Date", "Branch", "Product", "Total"], [["Mar 1", "Leeds", "Pallets", "1,240"], ["Mar 1", "York", "Racking", "3,800"], ["Mar 2", "Leeds", "Crates", "960"], ["Mar 2", "Hull", "Pallets", "2,150"]], new=2, letters=True, right="OneDrive"), wire(1.5), win("excel.png", "Forecast", stats([("March so far", "$8,150"), ("On track for", "$121,000"), ("Target", "$115,000")], d=1.8)))),
        ("Branches and sites", "Collect the same figures from every location",
         "Each branch sends its numbers in a different format, and someone spends a day putting them together. Give all of them one form. Every report lands in the same columns, and you can see who hasn’t sent theirs yet.",
         scene(sheet("excel.png", "Weekly site report.xlsx", ["Site", "Hours", "Incidents", "Stock"], [["Leeds", "412", "0", "OK"], ["York", "388", "1", "Low"], ["Hull", "295", "0", "OK"], ["Derby", "340", "0", "OK"]], new=4, letters=True, right="Week 9"), said(2.6, IC["check"], "4 of 4 sites reported by Friday noon", "In one table, with the same columns"))),
        ("Surveys", "Hand survey results to the people who analyze them",
         "Analysts want the raw answers in the program they know. Your team fills in a friendly form, and the results are in Excel, ready for a pivot table. You don’t have to export a new file each time someone asks.",
         scene(win("excel.png", "Staff survey.xlsx", '<div class="iv-bars">' + "".join(f'<div><i style="--h:{h}%;--d:{.4 + n * .15:.2f}"></i><small>{a}</small></div>' for n, (a, h) in enumerate([("Pay", 58), ("Tools", 44), ("Team", 91), ("Hours", 66), ("Growth", 72)])) + "</div>", rows([(IC["users"], "Answers so far", "312 of 380 people", tag("82%"))], d=1.3), right="PivotTable"), said(1.9, IC["bolt"], "The chart updates with each new answer", "Refresh the workbook and it’s current"))),
    ],
    band=("Give your spreadsheets fresh numbers", "Describe the figures you need and who has them. Claritia makes the form and fills your workbook.", ["A weekly report form for four sites", "An order form for our branches", "A staff survey with five questions"]))

USES["postgresql"] = dict(
    color="#336791",
    sub="Your engineers want customer data in the database they already run. Claritia writes each answer there as a row, so your product, your dashboards and your models can use it.",
    uses=[
        ("Dashboards", "Join what people say with what they do",
         "Survey answers in one tool and usage in another can’t be compared. When answers go into your PostgreSQL database, one query brings them together. You can finally see whether the customers who say they’re happy are the ones who stay.",
         scene(code("satisfaction.sql", "**select** plan, avg(score::int), avg(logins)\n**from** survey_answers\n**join** accounts **using** (email)\n**group by** plan;"), wire(.8), sheet("postgresql.svg", "3 rows", ["plan", "avg score", "avg logins"], [["Basic", "6.1", "4"], ["Team", "8.4", "19"], ["Business", "9.0", "31"]], new=3, d=1.1, mono=True))),
        ("Your product", "Change your app’s content from a simple form",
         "Partner profiles, store hours and event listings all change often, and each change shouldn’t need a developer. People fill in a form, the row appears in your table, and your app shows it. Your team can build once and move on.",
         scene(form(.2, "Add your store", [("Store", "Mori Bikes"), ("City", "Osaka"), ("Open", "10 to 19, closed Tuesday")], "Add store"), wire(.8), win("postgresql.svg", "app.stores", at(1, "<code>+ 1 row&nbsp;&nbsp;('Mori Bikes', 'Osaka', '10-19')</code>", "iv-pad")), wire(1.4), said(1.7, IC["globe"], "Mori Bikes is on your store finder", "Your app reads the same table"))),
        ("Ownership", "Keep a full copy of your customer data",
         "Some companies need customer data in their own systems, for audits, backups or peace of mind. Every answer is written to your PostgreSQL table as it arrives. If you change tools one day, nothing has to be rescued.",
         scene(win("postgresql.svg", "leads", big(.2, "Rows in your own database", "48,206", "and counting"), area([10, 19, 27, 38, 52, 67, 84, 97], d=.5, labels=("2024", "2025", "2026", "2027"), marks=(7,)), right="public"), said(1.6, IC["lock"], "Your server, your backups, your rules", "Claritia adds rows with the access you give it"))),
    ],
    band=("Put customer answers where your engineers can use them", "Tell Claritia what to ask. It builds the form, and each answer becomes a row in your database.", ["A satisfaction survey for our accounts", "A form where partners add their store", "A lead form that writes to Postgres"]))

USES["mysql"] = dict(
    color="#00758f",
    sub="Many websites, shops and internal tools run on MySQL. Claritia writes your form answers to it directly, so the systems you already depend on have new data to work with.",
    uses=[
        ("Internal tools", "Feed the back office your team already uses",
         "You may have an admin panel or an old internal app that does its job well. Claritia adds each new request to a MySQL table your panel can read, and it shows up there as if someone had typed it in. Nobody needs to learn a new system.",
         scene(form(.2, "Report a broken machine", [("Machine", "Washer 14"), ("Problem", "Won’t drain"), ("Laundromat", "Elm Street")], "Report it"), wire(.8), sheet("mysql.svg", "repairs", ["machine", "problem", "site"], [["Dryer 3", "No heat", "Oak Ave"], ["Washer 2", "Leaking", "Elm St"], ["Washer 14", "Won’t drain", "Elm St"]], new=1, d=1.2, mono=True, right="admin panel"))),
        ("Registrations", "Run your member list from one table",
         "Clubs and associations often keep members in a MySQL database and take registrations somewhere else. When both are the same place, each new member and each renewal is a new row, without an import. Your member cards and door system can read from it.",
         scene(win("mysql.svg", "members", big(.2, "Registrations", "1,904", "37 this month"), rows([(face("woman-ponytail"), "Maya Lin", "Rowing, evenings", tag("New")), (face("man-red"), "Arjun Mehta", "Rowing, weekends", tag("New")), (face("woman-notes"), "Ana Ruiz", "Renewing for 2027", tag("New"))], d=.6, gap=.3)), said(1.9, IC["key"], "Maya can open the boathouse door", "It checks the same table"))),
        ("Reports", "Build the exact report you need, in plain SQL",
         "Built-in reports never quite answer your question. With answers in MySQL, anyone who knows a little SQL can get exactly what the manager asked for, or connect the reporting tool you already pay for.",
         scene(code("repairs_by_site.sql", "**SELECT** site, **COUNT**(*) **AS** repairs\n**FROM** repairs\n**WHERE** sent_at &gt; '2027-01-01'\n**GROUP BY** site **ORDER BY** repairs **DESC**;"), wire(.8), win("mysql.svg", "repairs this year", rank([(IC["flag"], "Elm Street", "41", 95), (IC["flag"], "Oak Avenue", "17", 40), (IC["flag"], "Dock Road", "9", 21)], d=1.1)))),
    ],
    band=("Connect a modern form to the system you already have", "Describe the form. Claritia builds it, and MySQL gets a row each time someone fills it in.", ["A repair report form for our sites", "A membership form for a rowing club", "A stock request form for the warehouse"]))

USES["segment"] = dict(
    color="#43af79",
    sub="Segment sends customer data to all your tools. Claritia gives it the moment that matters most: when a person tells you who they are and what they want.",
    uses=[
        ("One connection", "Send each new lead to every tool at once",
         "Connecting a form to your warehouse, your ad accounts and your product tools one by one takes weeks to set up and maintain. Claritia sends one event to Segment, and Segment passes it to all of them. Add a tool later and it gets the data too.",
         scene(hub((lg("segment.png"), "Form Submitted", "Priya Shah, demo request"), [(IC["db"], "Your warehouse", "For reporting"), (IC["chart"], "Your analytics", "For funnels"), (IC["flag"], "Your ad accounts", "For audiences"), (IC["chat"], "Your support tool", "For context")]), said(1.7, IC["plus"], "New tool next quarter? It’s one switch in Segment", "Nothing to change on your forms"))),
        ("Customer profiles", "Know the person behind the page views",
         "Most visitors are anonymous until they fill something in. When they do, Segment learns their name, email and company from Claritia. From then on, your tools can treat them as a person you know.",
         scene(win("segment.png", "Profile", at(.2, f'<i class="iv-anon">{IC["users"]}</i>{two("Unknown visitor", "4 pages, came from a LinkedIn post")}', "iv-who")), wire(.9), win("segment.png", "Profile", at(1.2, f'{face("woman-curls")}{two("Priya Shah", "priya@alder.example")}', "iv-who"), '<div class="iv-kvs">' + "".join(at(1.6 + n * .18, f"<small>{a}</small><b>{b}</b>", "iv-kv") for n, (a, b) in enumerate([("Company", "Alder &amp; Co"), ("Asked for", "A demo"), ("Campaign", "linkedin-spring"), ("Page", "/pricing")])) + "</div>", right=tag("Known")))),
        ("Workflow events", "Tell your other tools how far someone got",
         "A lead who clicked the pricing email twice is worth more than one who never opened it. Your Claritia workflows can send their own events to Segment at any step, so every connected tool knows which people are getting serious.",
         scene(flow((IC["form"], "Downloaded the guide", "Priya Shah"), (IC["mail"], "Clicked “See pricing”", "Two days later"), (lg("segment.png"), "Event: Sales Ready", "Sent from the workflow")), said(1.7, IC["layers"], "Every connected tool now has “Sales Ready”", "Use it in audiences, reports and alerts"))),
    ],
    band=("Collect it once and use it everywhere", "Tell Claritia what you want to learn about your visitors. Segment takes the answers to the rest of your tools.", ["A demo form that names the visitor in Segment", "An event when someone clicks pricing", "A preferences form for our customers"]))

USES["posthog"] = dict(
    color="#f54e00",
    sub="PostHog tells you what people do in your product. Claritia adds what they said they wanted and which email or page brought them, so you can explain the numbers.",
    uses=[
        ("Reasons", "Find out why people leave, not only when",
         "A retention chart shows the drop but not the reason. Ask people as they cancel, and their answer goes to PostHog as an event on the same person. You can compare what they said with what they did in the weeks before.",
         scene(form(.2, "Before you go", [("Main reason", "Missing an integration"), ("Which one?", "Xero")], "Cancel my plan"), wire(.8), win("posthog.svg", "Reasons for leaving", rank([(IC["link"], "Missing integration", "42%", 95), (IC["card"], "Price", "23%", 54), (IC["clock"], "Not using it", "21%", 49), (IC["users"], "Company closed", "14%", 33)], d=1.1), right="Last 90 days"))),
        ("User interviews", "Recruit the right people to talk to",
         "Finding five users for a research call can take longer than the calls. Put a short sign-up form in your product or an email. In PostHog you can see who volunteered next to how they use the product, and pick the ones you need.",
         scene(win("posthog.svg", "Volunteered for research", rows([(face("man-laugh"), "Kai Lund", "Uses reports every day", tag("Invite")), (face("woman-blue"), "Suki Mori", "Stopped at step 2 last week", tag("Invite")), (face("man-gray"), "Leon Hart", "Admin, 60 seats", "")], gap=.35), right="38 people"), wire(1.4), mail(1.7, "Dana, product team", "To Suki Mori", "Could we borrow 20 minutes?", "I’d love to hear what stopped you at step 2. We’ll thank you with a month free.", "Pick a time to talk"))),
        ("Launches", "See whether your launch emails lead to real use",
         "Email reports stop at the click. Claritia can send an event to PostHog when someone clicks your launch email, and PostHog knows who then tried the feature. If you use emails as user IDs, both show up on the same person.",
         scene(win("posthog.svg", "Launch: Shared reports", funnel([("Clicked the email", "1,120", 100), ("Opened reports", "740", 66), ("Shared one", "391", 35)], d=.4), right="Funnel"), said(1.9, IC["spark"], "A third of readers shared a report", "The email did more than get a click"))),
    ],
    band=("Ask the question your charts can’t answer", "Claritia makes the survey or the email and sends the results to PostHog, on the right person.", ["A cancel survey with one follow-up question", "An invite for user interviews", "A launch email for shared reports"]))

USES["mixpanel"] = dict(
    color="#7856ff",
    sub="Mixpanel is good at showing where people drop off. Claritia adds the marketing side, so your funnel can begin with the campaign that brought someone in.",
    uses=[
        ("Campaign quality", "Find the campaigns that bring people who stay",
         "The campaign with the most sign-ups isn’t always the one worth paying for. Claritia sends the source with every sign-up, so Mixpanel can break your reports down by it. You can put your budget into the channels whose people come back.",
         scene(win("mixpanel.svg", "Still active after 30 days", rank([(lg("linkedin.svg"), "LinkedIn guide", "46%", 92), (IC["mail"], "Partner email", "41%", 82), (lg("googleads.svg"), "Search ads", "19%", 38), (lg("instagram.svg"), "Giveaway", "6%", 12)], d=.3), right="By campaign"), said(1.4, IC["spark"], "The giveaway had the most sign-ups", "And the fewest people who stayed"))),
        ("Segments", "Compare users by what they told you",
         "Averages hide the interesting part. If you ask about role or goal when people sign up, Mixpanel can show how managers and founders use your product differently. You’ll know who to build for next.",
         scene(form(.2, "One question before you start", [("I’m a", "Team manager"), ("I want to", "Stop chasing updates")], "Continue"), wire(.8), win("mixpanel.svg", "Weekly use, by role", '<div class="iv-duo">' + area([20, 34, 48, 60, 71, 80, 88], d=1.1, marks=(6,)) + '</div>', rows([(IC["users"], "Managers", "5.2 sessions a week", tag("+64%")), (IC["star"], "Founders", "2.1 sessions a week", tag("Flat", "x"))], d=1.8)))),
        ("Onboarding", "Email people at the step where they get stuck",
         "Mixpanel shows that many people stop before inviting their team. Claritia can write the email that helps with exactly that, and send Mixpanel an event when someone clicks it. You can see whether the help worked.",
         scene(win("mixpanel.svg", "New user funnel", funnel([("Signed up", "900", 100), ("Made a project", "610", 68), ("Invited team", "207", 23)], d=.3), right="Before the email"), wire(1.5), mail(1.8, "Northwind", "To people with one project and no team", "It’s better with two", "Invite one colleague and assign them something small. That’s when it starts to save you time.", "Invite someone"))),
    ],
    band=("Follow a customer from first ad to daily use", "Describe your campaign or your onboarding. Claritia makes the pages and emails, and Mixpanel measures them.", ["A sign-up page for our LinkedIn guide", "An email for users who haven’t invited anyone", "One question to ask at sign-up"]))

USES["amplitude"] = dict(
    color="#1e61f0",
    sub="You can see what people do in your product. With Claritia connected, Amplitude also knows which campaign they came from and what they asked for before they got there.",
    uses=[
        ("Campaigns", "See which campaigns bring your best customers",
         "Marketing counts sign-ups and product counts active users, so nobody knows which campaign was worth it. Claritia sends each sign-up to Amplitude with its campaign and page. You can follow one group from the first visit to regular use, and spend more on what works.",
         scene(win("amplitude.png", "Sign-ups by campaign", big(.2, "Form Submitted, last 30 days", "1,284", "up 18%"), area([14, 22, 19, 34, 41, 38, 57, 66, 79, 92], d=.5, labels=("Week 1", "Week 2", "Week 3", "Week 4"), marks=(9,)), rank([(lg("linkedin.svg"), "Spring guide", "512", 95), (IC["mail"], "Newsletter", "431", 80), (lg("googleads.svg"), "Search ads", "341", 63)], d=1.4)))),
        ("Customer goals", "Understand why some users stick around",
         "Two users can behave the same way in week one and want very different things. Ask about their goal when they sign up, and Amplitude can group people by the answer. You’ll see which goals your product serves well and where it lets people down.",
         scene(form(.2, "What would you like to do first?", [("My goal", "Plan our team’s week"), ("Team size", "8 people")], "Get started"), wire(.8), win("amplitude.png", "Still active in week 4, by goal", '<div class="iv-heat">' + "".join(f'<p><b>{a}</b>{"".join(f"""<i style="--o:{o};--d:{1.1 + n * .15 + k * .07:.2f}">{int(o * 100)}%</i>""" for k, o in enumerate(v))}</p>' for n, (a, v) in enumerate([("Plan the week", [1, .82, .74, .71]), ("Track hours", [1, .6, .44, .31]), ("Just looking", [1, .35, .18, .09])])) + "</div>", right="Retention"))),
        ("Lifecycle emails", "Prove that your emails change what people do",
         "Opens and clicks don’t tell you whether an email helped. When someone clicks, your Claritia workflow can send Amplitude an event such as “Clicked setup tips”. Compare those people with everyone else, and you’ll know whether the series is worth keeping.",
         scene(flow((IC["mail"], "“Set up your first week”", "Day 2 of the welcome series"), (IC["link"], "Omar clicked the button", "Tuesday, 9:12 AM"), (lg("amplitude.png"), "Event: Clicked setup tips", "On Omar’s profile")), win("amplitude.png", "Finished setup", rank([(IC["mail"], "Clicked the email", "68%", 90), (IC["users"], "Everyone else", "39%", 52)], d=1.7)))),
    ],
    band=("Connect what people asked for with what they did next", "Tell Claritia about your launch or your onboarding. It makes the pages, forms and emails, and Amplitude shows the effect.", ["A sign-up form that asks for one goal", "A welcome series for new workspaces", "A landing page for our spring guide"]))

USES["meta"] = dict(
    color="#0866ff",
    sub="Your ads can only find more of the right people if Meta knows who became a lead. Claritia tells it about each one, and gives your ads a page and form that people finish.",
    uses=[
        ("Lower cost per lead", "Help Meta find more people like your real leads",
         "When ad blockers and privacy settings hide your leads, Meta learns from half the picture and your cost per lead goes up. Claritia reports each lead from the page and from its server, so your campaign learns from all of them.",
         scene(win("meta.svg", "Campaign: Free kitchen design", stats([("Leads reported", "148"), ("Cost per lead", "$21.40")]), area([88, 84, 79, 66, 58, 49, 44, 40], d=.5, labels=("Week 1", "Cost per lead", "Week 4"), marks=(7,)), right=tag("Active")), said(1.7, IC["check"], "41 leads the browser couldn’t see", "Reported from the server instead"))),
        ("Ad landing pages", "Send ad clicks to a page that matches the ad",
         "People click an ad for a free kitchen design and land on a general home page, so they leave. Claritia makes a page for that one offer, with the same promise and a short form. More of the clicks you’ve paid for become leads.",
         scene('<div class="iv-side">' + at(.2, f'<p class="iv-mail__s">{IC["star"]}{two("Hearth Kitchens", "Sponsored")}</p>{shot("yellow-canteen")}<p class="iv-ad"><b>Your new kitchen, drawn for free</b><span>Sign up</span></p>', "rw-c iv-adc") + site("hearth.example/free-design", "Hearth", "yellow-canteen", "Your new kitchen, drawn for free", "Two photos and your measurements are all we need.", mini([("Email", "carla@example.com")], "Draw my kitchen"), d=.8) + "</div>", said(2, IC["chart"], "The ad and the page make the same promise", "So people know they’re in the right place"), wide=True)),
        ("Speed to lead", "Reply to ad leads before they scroll on",
         "Someone who came from Instagram was looking at something else a minute ago, and will be again. Claritia sends them a useful email straight away and tells your team. You’re still on their mind when you call.",
         scene(form(.2, "Your free kitchen design", [("Name", "Carla Jensen"), ("Kitchen", "3 by 4 meters"), ("Budget", "$15,000")], "Draw my kitchen"), wire(.8), mail(1, "Hearth Kitchens", "To Carla, 1 minute later", "We’re drawing your kitchen", "You’ll have the first sketch by Thursday. Meanwhile, here are three kitchens your size.", "See three kitchens"), said(1.8, lg("meta.svg"), "Counted as a lead in Meta", "With the ad that brought her"))),
    ],
    band=("Get more from the ad budget you already have", "Describe your offer. Claritia writes the page, the form and the follow-up, and reports the leads to Meta.", ["A page for our free kitchen design ad", "A short lead form for Instagram traffic", "An email that goes out a minute later"]))

USES["google-ads"] = dict(
    color="#4285f4",
    sub="Google Ads bids better when it knows which clicks became customers. Claritia sends that back, and gives each ad a page that answers what the person searched for.",
    uses=[
        ("Smarter bidding", "Teach Google which clicks are worth paying for",
         "If Google only counts clicks, it buys you more clicks. Claritia reports each lead with the ad click it came from, so automated bidding aims for people who get in touch. Your budget moves away from searches that never lead anywhere.",
         scene(win("googleads.svg", "Search keywords", sheet("googleads.svg", "", ["Keyword", "Clicks", "Leads", "Cost per lead"], [["emergency roofer", "212", "31", "$18"], ["roof repair tulsa", "340", "29", "$27"], ["roof types", "518", "1", "$460"]], new=3, d=.4, w="1.6fr .8fr .7fr 1.1fr").replace('<div class="rw-c iv-win iv-win--sheet">', '<div class="iv-bare">'), right="Last 30 days"), said(2, IC["spark"], "“roof types” cost $460 and brought one lead", "Now Google can see it too"))),
        ("Search landing pages", "Answer the search on the first screen",
         "Someone who types “emergency roofer” doesn’t want to read about your company history. Claritia can make a page for each of your main searches, with the answer, a phone number and a short form at the top. Fewer of the clicks you pay for are wasted.",
         scene(at(.2, f'{lg("googleads.svg")}<span>emergency roofer near me</span>{IC["search"]}', "rw-c iv-ask"), site("ridgeline.example/emergency", "Ridgeline Roofing", "wall-painter", "A roofer at your door in 2 hours", "Leaks, storm damage and missing tiles, day or night.", mini([("Phone", "+1 555 0109")], "Send someone now"), d=.7), said(1.9, IC["clock"], "Everything they need is on the first screen", "One question, one button"))),
        ("Longer sales", "Count the leads that turn up later",
         "People often click on a phone and come back days later from a laptop, or with a browser that blocks tracking. Claritia sends the lead to Google Ads from its server with the original click, so campaigns that work slowly still get the credit.",
         scene(win("", "Carla’s path", rows([(lg("googleads.svg"), "Clicked your ad", "Monday, on her phone", tag("Click", "b")), (IC["eye"], "Read the page and left", "Monday", ""), (IC["form"], "Asked for a quote", "Thursday, tag blocked", tag("Lead"))], gap=.4)), wire(1.5), said(1.8, lg("googleads.svg"), "Counted for Monday’s ad", "Sent from the server with the click it came from"))),
    ],
    band=("Pay for customers instead of clicks", "Tell Claritia what people search for when they need you. It makes the page and the form, and reports the leads.", ["A page for “emergency roofer near me”", "A quote form that fits on a phone", "Three landing pages, one for each service"]))

USES["google-analytics"] = dict(
    color="#e37400",
    sub="Google Analytics shows how people move through your website. Claritia fills in the part it usually misses: who started your form, who finished and where they came from.",
    uses=[
        ("Form drop-off", "Find out where people give up on your form",
         "A form that few people send could have a traffic problem or a form problem, and the fix is different. Claritia reports when your form is seen, started and sent. You’ll know whether to change the page, the questions or the ad.",
         scene(win("googleanalytics.svg", "Quote form, last 28 days", funnel([("Saw the form", "4,210", 100), ("Started it", "1,680", 40), ("Sent it", "1,310", 31)], d=.4), right="Funnel"), said(1.8, IC["spark"], "People who start usually finish", "So the work is on the page above the form"))),
        ("Traffic sources", "Learn which channels bring leads, not only visits",
         "A post that brings 5,000 visitors can bring fewer leads than an email to 400 people. Set the form being sent as a key event in Google Analytics, and each channel shows how many leads it earned. You’ll know where next month’s effort should go.",
         scene(sheet("googleanalytics.svg", "Traffic acquisition", ["Channel", "Visitors", "Leads"], [["Social", "5,120", "18"], ["Search", "2,940", "96"], ["Email", "410", "71"], ["Partners", "180", "24"]], new=4, d=.4, w="1.2fr 1fr .8fr", right="This month"), said(2.7, IC["mail"], "Email brought 71 leads from 410 visitors", "The best rate of any channel"))),
        ("Testing pages", "Compare two pages on what matters",
         "Time on page tells you little about sales. When you try a new headline or a shorter form, Google Analytics can compare the two pages by how many people sent the form. You keep the one that brings in more business.",
         scene('<div class="iv-side iv-side--even">' + at(.3, f'{shot("bright-cafe")}<b>“Catering for any event”</b><small>8 questions</small><p class="iv-pct">1.9%</p>', "rw-c iv-ab") + at(.7, f'{shot("team-lunch")}<b>“Lunch for 40, sorted by noon”</b><small>4 questions</small><p class="iv-pct">4.6%</p>{tag("More leads")}', "rw-c iv-ab is-win") + "</div>", said(1.6, lg("googleanalytics.svg"), "The specific headline brought twice the leads", "Same traffic, same week"))),
    ],
    band=("Improve the page people decide on", "Describe what you’re offering. Claritia makes the page and the form, and Google Analytics shows how each one does.", ["A shorter version of our quote form", "A second landing page to compare", "A page for our catering lunch offer"]))

USES["google-forms"] = dict(
    color="#673ab7",
    sub="Google Forms is a fine place to start. When the form represents your business, bring it to Claritia by pasting its link, and give it your brand and a proper follow-up.",
    uses=[
        ("Your brand", "Turn a plain Google Form into one people trust",
         "Customers hesitate when a purple form asks for their details. Paste your Google Form’s link and Claritia rebuilds it with the same questions. Then give it your colors, fonts and logo, so it feels like part of your business.",
         scene('<div class="iv-side iv-side--even">' + at(.2, '<i class="iv-gf__t"></i><b>Dog grooming request</b><p>Dog’s name</p><s></s><p>Breed</p><s></s><p>Preferred day</p><s></s>', "rw-c iv-gf") + at(1, f'{shot("heart-hands")}<b>A fresh cut for your best friend</b><p>Dog’s name</p><s>Biscuit</s><p>Breed</p><s>Cockapoo</s><span class="iv-btn">Choose a day</span>', "rw-c iv-gf iv-gf--new") + "</div>", said(1.8, IC["check"], "Same questions, your look", "Your original Google Form isn’t changed"))),
        ("Follow-up", "Answer people who used to get a “response recorded” page",
         "With Google Forms, the conversation ends when someone presses Submit. In Claritia, the same form can send a warm confirmation, answer the usual questions and check in a few days later. You don’t have to watch a spreadsheet.",
         scene(at(.2, '<p>Your response has been recorded.</p><small>Submit another response</small>', "rw-c iv-old"), wire(.7), mail(1, "Fig &amp; Biscuit", "To Dana, right after sending", "Biscuit is in good hands", "We’ll confirm your day this afternoon. Here’s how to get him ready for his first visit.", "First visit tips"), said(1.8, IC["clock"], "Then a check-in three days later", "Written once, sent to everyone"))),
        ("Better questions", "Ask less by asking only what applies",
         "Long forms lose people, and a Google Form often shows everyone everything. Once it’s in Claritia, you can split it into short pages and show a question only when it’s needed. People get through it faster and more of them finish.",
         scene(form(.2, "Any health problems?", [("Biscuit has", "Sensitive skin")], "Next"), wire(.7), form(1, "Tell us about his skin", [("What sets it off?", "Most shampoos"), ("Vet’s advice", "Oat shampoo only")], "Next", right=""), said(1.8, IC["flow"], "Other owners never see this page", "It opens only when the answer calls for it"))),
    ],
    band=("Bring your Google Form over in a minute", "Paste its link and the questions come with it. Then ask Claritia for the look and the emails you want.", ["Move my grooming request form over", "Make this form match our website", "A thank-you email with first visit tips"]))

USES["typeform"] = dict(
    color="#262627",
    sub="Your Typeform already asks the right questions. Paste its link and Claritia brings them over, then adds your brand, a reply to each answer and the tools your team uses.",
    uses=[
        ("Import", "Bring your Typeform over by pasting its link",
         "You don’t have to build your quiz again. Claritia reads the questions, the options and which ones are required, and makes a form you can edit. Then give it your colors, fonts and logo. Your original Typeform isn’t changed.",
         scene(at(.2, '<small>4 of 5</small><h4>What’s holding your podcast back?</h4><p><i>A</i>I never have time to edit</p><p><i>B</i>Nobody finds it</p><p><i>C</i>I run out of ideas</p>', "rw-c iv-tf"), wire(1), form(1.3, "What’s holding your podcast back?", [("Your answer", "I never have time to edit"), ("Your email", "noah@example.com")], "See my result"), said(2.1, IC["check"], "Your questions came over", "With their options, ready for your brand"))),
        ("Follow-up", "Give every quiz answer a reply worth reading",
         "People put real thought into a good quiz and often get a single thank-you screen in return. Once yours is in Claritia, each answer can get an email that fits it, then another a few days later. The interest you worked for doesn’t fade.",
         scene(flow((IC["form"], "Noah finished your quiz", "“I never have time to edit”"), (IC["flow"], "Chose “No time to edit”?", "Yes")), wire(1), mail(1.3, "Loud &amp; Clear Studio", "To Noah, a minute later", "Get your editing down to 30 minutes", "You said editing takes over your week. Here’s the checklist we use for our own show.", "Get the checklist"))),
        ("Your tools", "Send quiz leads to the tools your team uses",
         "Quiz results are full of clues that never leave the results page. From your new form, each person can go to your CRM, a sheet and Slack. Your team sees what they picked and can start from there.",
         scene(hub((IC["form"], "Noah finished your quiz", "“I never have time to edit”"), [(lg("hubspot.svg"), "HubSpot", "A new contact"), (lg("slack.svg"), "Slack", "Posted in #leads"), (lg("googlesheets.svg"), "Google Sheets", "A new row"), (IC["mail"], "Noah’s inbox", "The editing checklist")]))),
    ],
    band=("Bring the quiz and add what comes after it", "Paste your Typeform’s link and the questions come with it. Then ask Claritia for the emails you want.", ["Bring my podcast quiz over", "Three emails for people who finish our quiz", "An offer for people who have no time to edit"]))

USES["tally"] = dict(
    color="#ff63d4",
    sub="Tally makes it quick to put a form online. Paste its link and Claritia makes the answers count, with emails that go out by themselves and leads that end up in the right place.",
    uses=[
        ("Side projects", "Launch with the form you have and still look prepared",
         "When you’re testing an idea, you want a form online tonight, not a marketing setup. Paste your Tally form’s link and its questions come over. Claritia sends the welcome email and keeps track of who signed up. Early users get a good first impression.",
         scene(at(.2, '<h4>Get early access 🐝</h4><p>What’s your email?</p><s>rae@example.com</s><p>How many hives do you keep?</p><s>4</s><span>Submit →</span>', "rw-c iv-tally"), wire(.7), said(.9, IC["check"], "Both questions came over", "Your Tally form isn’t changed"), mail(1.4, "Hivenote", "To Rae, a minute later", "You’re number 58", "We open to the first hundred beekeepers in April. Four hives is exactly who we’re building this for.", "Tell us what you track"))),
        ("Research", "Turn survey answers into people you can go back to",
         "A survey tells you what people think, but you often want to ask a second question. Bring your survey to Claritia and it keeps a contact for each person who answers, so you can thank them, share the results or invite a few to try the first version.",
         scene(win("", "Beekeeper survey", stats([("Answers", "231"), ("Keep notes on paper", "74%"), ("Would try an app", "163")])), wire(.9), mail(1.2, "Hivenote", "To the 163 who said they’d try it", "The first version is ready", "You told us about wet notebooks. We’d love you to try this on your next inspection.", "Try it this weekend"))),
        ("Your tools", "Get your answers into the tools you run on",
         "As a project grows, answers in one place and work in another start to cost you time. From your new form, Claritia sends each answer to your CRM, your sheet and your team chat. You connect it once and forget about it.",
         scene(hub((IC["form"], "Rae’s answer", "4 hives, notes on paper"), [(lg("notion.svg"), "Notion", "A page in Early users"), (lg("discord.svg"), "Discord", "Posted in #new-people"), (lg("kit.svg"), "Kit", "Joined the newsletter"), (IC["mail"], "Rae’s inbox", "A welcome from you")]), said(1.7, IC["check"], "58 early users, no copying and pasting", "You can get back to building"))),
    ],
    band=("Your questions are ready. Now give them a voice", "Paste your Tally link and tell Claritia about your project. It writes the welcome email and the ones that follow.", ["A welcome email for early access sign-ups", "Share survey results with everyone who answered", "Five posts to launch my beekeeping app"]))
