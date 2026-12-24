"""The richer Solutions pages: for each page, its hero animation and headline, six picture cards, a week with Claritia,
three facts and the two product pages it links to. tools/pages.py reads PAGES and lays each part out. The pictures are
scenes from tools/ui_art.py; CARDS gives each scene a default title and line, and a page can override them."""

# A title and a line for each picture, written for buyers.
CARDS = {
    "social_cal": ("Every post on one calendar", "Plan a whole month of posts in one sitting."),
    "crosspost": ("Post everywhere at once", "Write one post and send it to every network."),
    "versions": ("Made for each network", "Each post fits its network, from LinkedIn to X."),
    "besttime": ("Post at the best time", "Posts go out when your followers are online."),
    "ai_week": ("A week of posts from one ask", "Claritia writes them in your voice and fills your calendar."),
    "inbox": ("Every comment in one inbox", "Reply on every account without switching apps."),
    "social_stats": ("Growth you can see", "Followers, reach and engagement in one view."),
    "queue": ("A queue that never runs dry", "New posts drop into the next open slot."),
    "workspace": ("Every brand in one place", "Each brand or client gets its own workspace."),
    "prompt_email": ("Emails from one prompt", "Describe the email and get a finished design."),
    "mail_brand": ("Always on brand", "Your colors, fonts and voice in every email."),
    "gallery": ("Designs that work", "Start from a ready-made email and make it yours."),
    "flow": ("Automations that sell for you", "Welcome and win-back emails that run on their own."),
    "triggers": ("Starts when customers act", "A sign-up, an order or a payment sends the right email."),
    "clicks": ("Know what makes money", "See which links people click in every email."),
    "inbox_land": ("Lands in the inbox", "Every email goes out from your own domain."),
    "engaged": ("See who loves your emails", "See who opened, who clicked and who bought."),
    "prompt_form": ("Forms from one prompt", "Describe the form and share it in seconds."),
    "siteform": ("Works on any site", "Add forms to WordPress, Webflow, Framer or Shopify."),
    "logic": ("Forms that feel short", "The next question depends on the last answer."),
    "payments": ("Get paid in the form", "Take payments with Stripe, PayPal or Square."),
    "leads": ("Leads go to your team", "Every lead lands in your CRM and in Slack."),
    "followup": ("Follow up in seconds", "Every new lead gets an email right away."),
    "spam": ("Only real leads", "Fake sign-ups stay off your list."),
    "form_stats": ("See what converts", "See how many visitors become leads."),
    "cal": ("One calendar for every launch", "Emails, posts and forms, all on one plan."),
    "camp_link": ("One idea, every channel", "One campaign sends the emails, posts and forms together."),
    "brand": ("Your brand, learned from your site", "Claritia saves your tone, colors and fonts."),
    "results": ("Know what brought in sales", "See which email or post won each sign-up."),
    "tasks": ("Tasks for the whole team", "See who is on what and what ships next."),
    "template": ("Reuse what worked", "Start the next campaign from your best one."),
    "views": ("See it your way", "Table, board, timeline or calendar."),
    "comments": ("Work together", "Talk about a piece right where it lives."),
    "team": ("Bring the whole team", "Unlimited teammates on every plan."),
    "imports": ("Bring your answers over", "Move answers from Typeform, Tally or Google Forms."),
}

# Facts about Claritia, shown as three big numbers: (number, line).
FACTS = {
    "nets": ("4 networks", "LinkedIn, Instagram, X and Facebook from one place"),
    "tmpl": ("1,000 forms", "Ready-made forms across 38 industries"),
    "team": ("Unlimited", "Teammates on every plan, at no extra cost"),
    "prompt": ("1 prompt", "Is all it takes to make a full email"),
    "secs": ("Seconds", "From a new lead to your first follow-up"),
    "crm": ("12 CRMs", "HubSpot, Salesforce and 10 more get every lead"),
    "trial": ("30 days", "Free trial with every feature, no card needed"),
    "cal": ("1 calendar", "For every email, post and form you send"),
    "emails": ("200,000", "Emails a month on Scale, with more on Enterprise"),
    "brands": ("50 accounts", "Social accounts on Scale, for every brand you run"),
}

# The product pages a Solutions page links to: (name, headline, picture).
PRODUCTS = {
    "email": ("Email", "On-brand emails from one prompt", "mail_brand"),
    "social": ("Social", "Run every social account in one place", "social_cal"),
    "forms": ("Forms", "Forms that turn visitors into leads", "siteform"),
    "campaigns": ("Campaigns", "Your whole launch, planned in minutes", "camp_link"),
}

ANIM_ALT = {
    "email": "A one-line request becomes a three-email welcome flow for a coffee brand, then goes live.",
    "social": "One idea becomes a post for each network and lands on the social calendar.",
    "forms": "A one-line request becomes a branded form on a website, and new leads come in.",
    "campaigns": "A launch goal becomes a plan with emails, posts and a form on one calendar.",
}


def wk(mon, wed, fri):
    """Three steps of a week with Claritia: each is (title, line, picture)."""
    return [("Monday", *mon), ("Wednesday", *wed), ("Friday", *fri)]


PAGES = {
    # ---------- Who it's for ----------
    "marketing-teams": dict(
        anim="campaigns", h1="Your whole marketing team,", tone="in one place",
        lead="Plan campaigns, send emails, post on social and collect leads together. Claritia does the busy work so your team can focus on ideas.",
        cards=["cal", "tasks", "brand", "results", "views", "comments"],
        week=wk(("Plan the launch", "Ask for a plan and get every email, post and form on one calendar.", "camp_link"),
                ("Everything goes out", "Emails and posts go out on time, in your brand.", "crosspost"),
                ("See what worked", "See which piece brought in the most sign-ups.", "form_stats")),
        facts=["team", "cal", "trial"], links=["campaigns", "email"]),
    "founders": dict(
        anim="campaigns", h1="Marketing that runs", tone="while you build",
        lead="Tell Claritia what you're launching. It writes the emails, posts and forms in your voice and keeps them going every week.",
        cards=["ai_week", "prompt_email", "prompt_form", "flow", "results", "brand"],
        week=wk(("Share the news", "One sentence about your launch becomes a full plan.", "cal"),
                ("Show up everywhere", "Posts go out on every network at the best time.", "besttime"),
                ("Follow up with leads", "Every new sign-up gets a welcome email right away.", "followup")),
        facts=["prompt", "secs", "trial"], links=["campaigns", "social"]),
    "agencies": dict(
        anim="social", h1="Every client,", tone="one workspace",
        lead="Run each client's emails, posts and forms in their own brand. Do more client work without hiring more people.",
        cards=["workspace", "brand", "social_cal", "leads", "results", "team"],
        week=wk(("Plan every client", "Each client's month of posts, planned in one sitting.", "ai_week"),
                ("Ship in their brand", "Emails and forms come out in each client's look and voice.", "mail_brand"),
                ("Report the wins", "Show each client the leads and sales you brought in.", "results")),
        facts=["brands", "team", "crm"], links=["social", "campaigns"]),
    "content-teams": dict(
        anim="social", h1="One idea,", tone="every piece you need",
        lead="Turn a blog post or a report into emails, posts and a landing page in your brand voice, ready the same day.",
        cards=["versions", "prompt_email", "brand", "social_cal", "template", "comments"],
        week=wk(("Start with one idea", "Share the post or report you want to promote.", "brand"),
                ("Get every piece", "A post for each network and an email for your list.", "crosspost"),
                ("Reuse what worked", "Save the best campaign and run it again next month.", "template")),
        facts=["nets", "prompt", "team"], links=["social", "email"]),
    "social-teams": dict(
        anim="social", h1="Every social account,", tone="one calendar",
        lead="Plan, write and schedule posts for every network, then answer every comment from one inbox.",
        cards=["social_cal", "crosspost", "besttime", "inbox", "social_stats", "queue"],
        week=wk(("Fill the week", "Ask for a week of posts and get them in your voice.", "ai_week"),
                ("Post at the best time", "Posts go out when your followers are online.", "besttime"),
                ("Answer everyone", "Reply to every comment from one inbox.", "inbox")),
        facts=["nets", "brands", "team"], links=["social", "campaigns"]),
    "email-marketers": dict(
        anim="email", h1="Emails that sell,", tone="from one prompt",
        lead="Describe the email and Claritia makes it in your brand. Automations welcome, nurture and win back customers on their own.",
        cards=["prompt_email", "mail_brand", "flow", "triggers", "clicks", "engaged"],
        week=wk(("Write the campaign", "One prompt becomes a finished email in your brand.", "prompt_email"),
                ("Send to the right people", "Pick who gets it in plain words.", "inbox_land"),
                ("See what made money", "See which links people clicked and who bought.", "clicks")),
        facts=["prompt", "emails", "trial"], links=["email", "forms"]),
    "growth-teams": dict(
        anim="forms", h1="More sign-ups", tone="from every visit",
        lead="Launch forms and pages fast, follow up with every lead in seconds and see which channel brings in the most.",
        cards=["prompt_form", "form_stats", "followup", "results", "leads", "logic"],
        week=wk(("Launch a page", "A landing page with your form, live from one line.", "siteform"),
                ("Follow up right away", "Every lead gets an email in seconds.", "followup"),
                ("Double down", "See which channel won and do more of it.", "results")),
        facts=["secs", "crm", "tmpl"], links=["forms", "campaigns"]),
    "freelancers": dict(
        anim="email", h1="Do the work of a team,", tone="on your own",
        lead="Write emails, posts and forms for every client in minutes. Spend your time on ideas and client calls.",
        cards=["workspace", "prompt_email", "ai_week", "prompt_form", "brand", "results"],
        week=wk(("Plan for each client", "Each client gets a plan in their own voice.", "brand"),
                ("Ship it all", "Emails, posts and forms go out on time.", "crosspost"),
                ("Show the results", "Share the sign-ups your work brought in.", "results")),
        facts=["prompt", "brands", "trial"], links=["email", "social"]),
    # ---------- Industries ----------
    "saas": dict(
        anim="email", h1="More trials,", tone="more paying users",
        lead="Turn visitors into trials and trials into customers with forms, onboarding emails and launch posts that run on their own.",
        cards=["prompt_form", "flow", "triggers", "camp_link", "leads", "form_stats"],
        week=wk(("Launch a feature", "Emails, posts and a changelog page from one plan.", "cal"),
                ("Onboard every sign-up", "New users get the right email at the right time.", "flow"),
                ("Hand hot leads to sales", "Demo requests land in your CRM right away.", "leads")),
        facts=["crm", "secs", "trial"], links=["email", "forms"]),
    "ecommerce": dict(
        anim="email", h1="Sell more", tone="with every email",
        lead="On-brand emails and posts for every drop, sale and new arrival. Automations bring shoppers back on their own.",
        cards=["prompt_email", "mail_brand", "flow", "triggers", "clicks", "crosspost"],
        week=wk(("Announce the drop", "A launch email and posts for every network, in your brand.", "gallery"),
                ("Bring shoppers back", "Cart and win-back emails run on their own.", "flow"),
                ("Count the sales", "See which email brought in the most orders.", "clicks")),
        facts=["prompt", "emails", "nets"], links=["email", "social"]),
    "agency": dict(
        anim="social", h1="Win more clients,", tone="keep them longer",
        lead="Run every client's emails, posts and forms in their brand, and show them the leads you brought in.",
        cards=["workspace", "brand", "social_cal", "leads", "results", "team"],
        week=wk(("Plan each client", "A month of posts for each client in one sitting.", "ai_week"),
                ("Launch in their brand", "Every email and form matches the client's look.", "mail_brand"),
                ("Prove the value", "Show each client the leads and sales you won.", "results")),
        facts=["brands", "team", "crm"], links=["social", "forms"]),
    "consulting": dict(
        anim="forms", h1="Turn what you know", tone="into new clients",
        lead="Share your ideas on social and by email, then turn readers into booked calls with forms that follow up for you.",
        cards=["ai_week", "prompt_email", "prompt_form", "followup", "leads", "versions"],
        week=wk(("Share an idea", "One idea becomes a post for each network.", "versions"),
                ("Grow your list", "A guide download form brings in new readers.", "siteform"),
                ("Book the call", "Every request gets a reply and lands in your CRM.", "leads")),
        facts=["secs", "crm", "prompt"], links=["forms", "social"]),
    "healthcare": dict(
        anim="forms", h1="Fill your schedule", tone="with new patients",
        lead="Booking forms, reminder emails and posts that keep your clinic top of mind, all in your brand.",
        cards=["prompt_form", "siteform", "followup", "flow", "social_cal", "mail_brand"],
        week=wk(("Open new slots", "A booking form on your site, live from one line.", "prompt_form"),
                ("Send reminders", "Every patient gets a reminder email on time.", "flow"),
                ("Stay top of mind", "Health tips go out on every network.", "social_cal")),
        facts=["tmpl", "secs", "nets"], links=["forms", "email"]),
    "real-estate": dict(
        anim="forms", h1="More showings,", tone="more closings",
        lead="Listing pages, showing forms and follow-up emails that keep every buyer and seller warm.",
        cards=["siteform", "prompt_form", "followup", "leads", "crosspost", "flow"],
        week=wk(("List the home", "A listing page and posts for every network.", "crosspost"),
                ("Book showings", "A showing form sends every lead to your phone.", "leads"),
                ("Keep buyers warm", "New listings go to buyers by email on their own.", "flow")),
        facts=["secs", "crm", "nets"], links=["forms", "social"]),
    "education": dict(
        anim="forms", h1="Fill every class", tone="and course",
        lead="Sign-up forms, welcome emails and posts that bring in new students and keep them coming back.",
        cards=["prompt_form", "payments", "flow", "social_cal", "followup", "form_stats"],
        week=wk(("Open sign-ups", "A sign-up form with payment, live from one line.", "payments"),
                ("Welcome new students", "Each student gets the right email at the right time.", "flow"),
                ("Share the wins", "Student stories go out on every network.", "social_cal")),
        facts=["tmpl", "secs", "trial"], links=["forms", "email"]),
    "legal": dict(
        anim="forms", h1="More clients", tone="for your firm",
        lead="Intake forms, follow-up emails and posts that show what your firm knows, all in your brand.",
        cards=["prompt_form", "logic", "followup", "leads", "ai_week", "mail_brand"],
        week=wk(("Share what you know", "A short guide becomes posts and an email.", "versions"),
                ("Take new cases", "An intake form asks the right questions.", "logic"),
                ("Reply fast", "Every new client hears back in seconds.", "followup")),
        facts=["secs", "crm", "tmpl"], links=["forms", "email"]),
    "fitness": dict(
        anim="social", h1="Fill every class", tone="and keep members",
        lead="Class sign-ups, posts that show your studio and emails that bring members back, all from one place.",
        cards=["social_cal", "besttime", "prompt_form", "payments", "flow", "inbox"],
        week=wk(("Post the schedule", "This week's classes go out on every network.", "social_cal"),
                ("Fill the class", "A sign-up form with payment, ready in seconds.", "payments"),
                ("Win members back", "Members who stopped coming get a friendly email.", "flow")),
        facts=["nets", "secs", "trial"], links=["social", "forms"]),
    "b2b-services": dict(
        anim="campaigns", h1="A steady flow", tone="of qualified leads",
        lead="Run campaigns that bring in leads, follow up in seconds and hand the best ones to sales.",
        cards=["camp_link", "prompt_form", "leads", "followup", "results", "logic"],
        week=wk(("Run the campaign", "Emails, posts and a landing page from one plan.", "cal"),
                ("Qualify the lead", "A short form asks the right questions.", "logic"),
                ("Hand it to sales", "Good leads land in your CRM right away.", "leads")),
        facts=["crm", "secs", "cal"], links=["campaigns", "forms"]),
    "nonprofits": dict(
        anim="email", h1="More donors,", tone="more volunteers",
        lead="Donation forms, thank-you emails and posts that tell your story, so you can spend more time on your mission.",
        cards=["payments", "prompt_email", "flow", "social_cal", "siteform", "engaged"],
        week=wk(("Tell your story", "A post for each network and an email for your list.", "crosspost"),
                ("Raise funds", "A donation form takes payments in seconds.", "payments"),
                ("Say thank you", "Every donor gets a thank-you email right away.", "followup")),
        facts=["team", "prompt", "nets"], links=["email", "forms"]),
    "restaurants": dict(
        anim="social", h1="Fuller tables,", tone="every night",
        lead="Posts that show your food, booking forms for events and emails that bring regulars back.",
        cards=["social_cal", "besttime", "prompt_form", "gallery", "inbox", "flow"],
        week=wk(("Show the menu", "This week's specials go out on every network.", "social_cal"),
                ("Fill the event", "A booking form for your tasting night.", "siteform"),
                ("Bring regulars back", "A friendly email with a reason to come in.", "mail_brand")),
        facts=["nets", "prompt", "trial"], links=["social", "email"]),
    # ---------- Use cases ----------
    "launch": dict(
        anim="campaigns", h1="Launch on every channel", tone="the same day",
        lead="Tell Claritia what you're launching. It plans the emails, posts and forms on one calendar and shows what each one brought in.",
        cards=["cal", "camp_link", "crosspost", "prompt_email", "siteform", "results"],
        week=wk(("Plan the launch", "One sentence becomes a full plan.", "camp_link"),
                ("Launch everywhere", "Emails and posts go out the same day.", "crosspost"),
                ("Count the wins", "See which piece brought in the most sign-ups.", "results")),
        facts=["cal", "nets", "prompt"], links=["campaigns", "email"]),
    "lead-follow-up": dict(
        anim="forms", h1="Every new lead,", tone="answered in seconds",
        lead="When someone fills a form, they get the right email right away and your team gets the lead in the CRM.",
        cards=["followup", "leads", "flow", "triggers", "logic", "engaged"],
        week=wk(("A lead comes in", "Someone fills a form on your site.", "siteform"),
                ("They hear back fast", "A personal email goes out in seconds.", "followup"),
                ("Sales takes it", "The lead lands in your CRM and in Slack.", "leads")),
        facts=["secs", "crm", "tmpl"], links=["forms", "email"]),
    "social-week": dict(
        anim="social", h1="A week of posts", tone="in one ask",
        lead="Ask for a week of posts. Claritia writes one for each network in your voice and puts them on your calendar.",
        cards=["ai_week", "social_cal", "versions", "besttime", "queue", "social_stats"],
        week=wk(("Ask once", "Plan next week's posts in one sentence.", "ai_week"),
                ("Posts go out", "Each one at the best time for your followers.", "besttime"),
                ("See the growth", "Followers, reach and engagement in one view.", "social_stats")),
        facts=["nets", "brands", "trial"], links=["social", "campaigns"]),
    "grow-your-list": dict(
        anim="forms", h1="Grow your list", tone="every day",
        lead="Sign-up forms on your site, a welcome series that runs on its own and posts that bring in new readers.",
        cards=["prompt_form", "siteform", "flow", "spam", "form_stats", "crosspost"],
        week=wk(("Add a sign-up form", "A form on your site, live from one line.", "prompt_form"),
                ("Welcome new readers", "A welcome series runs on its own.", "flow"),
                ("Watch it grow", "See how many visitors join your list.", "form_stats")),
        facts=["tmpl", "secs", "prompt"], links=["forms", "email"]),
    "webinar": dict(
        anim="campaigns", h1="Fill your next webinar", tone="from one plan",
        lead="A sign-up page, invite emails, reminders and posts, all planned on one calendar. Then follow up after.",
        cards=["siteform", "camp_link", "flow", "crosspost", "followup", "results"],
        week=wk(("Open sign-ups", "A sign-up page and invites from one plan.", "siteform"),
                ("Fill the room", "Posts and reminders go out on time.", "crosspost"),
                ("Follow up after", "Everyone gets the recording and a next step.", "followup")),
        facts=["cal", "secs", "nets"], links=["campaigns", "forms"]),
    "win-back": dict(
        anim="email", h1="Win back customers", tone="who went quiet",
        lead="Emails that bring people back on their own, written in your voice and sent at the right time.",
        cards=["flow", "prompt_email", "mail_brand", "engaged", "clicks", "triggers"],
        week=wk(("Find quiet customers", "Pick everyone who hasn't opened in 90 days.", "engaged"),
                ("Send a reason to return", "An email with an offer, written in your voice.", "mail_brand"),
                ("Count who came back", "See who clicked and who bought.", "clicks")),
        facts=["prompt", "emails", "trial"], links=["email", "campaigns"]),
    "marketing-results": dict(
        anim="campaigns", h1="Show what marketing", tone="brings in",
        lead="See the sign-ups and sales each campaign brought in, down to the email or post that won them.",
        cards=["results", "form_stats", "clicks", "social_stats", "engaged", "leads"],
        week=wk(("Run your campaigns", "Emails, posts and forms on one plan.", "cal"),
                ("Track every lead", "Each sign-up is tied to the piece that won it.", "leads"),
                ("Share the report", "Show your team what worked this week.", "results")),
        facts=["cal", "crm", "team"], links=["campaigns", "forms"]),
    "switch": dict(
        anim="email", h1="Switch to Claritia", tone="in an afternoon",
        lead="Bring your people, tags and unsubscribes over from Mailchimp, Kit, beehiiv or HubSpot, and keep sending.",
        cards=["imports", "mail_brand", "flow", "inbox_land", "leads", "team"],
        week=wk(("Bring your list", "Move your people over with their tags.", "imports"),
                ("Send in your brand", "Your first email goes out from your domain.", "inbox_land"),
                ("Keep growing", "Forms and automations keep your list growing.", "flow")),
        facts=["trial", "team", "emails"], links=["email", "forms"]),
    # ---------- Company size ----------
    "small-business": dict(
        anim="email", h1="Big marketing", tone="for a small team",
        lead="Emails, posts and forms that look like a big team made them. Claritia does the writing so you can run your business.",
        cards=["prompt_email", "ai_week", "prompt_form", "brand", "flow", "results"],
        week=wk(("Share your news", "One sentence becomes an email and posts.", "prompt_email"),
                ("Show up everywhere", "Posts go out on every network.", "crosspost"),
                ("Get new customers", "Every lead gets a reply in seconds.", "followup")),
        facts=["trial", "prompt", "team"], links=["email", "social"]),
    "growing-teams": dict(
        anim="campaigns", h1="Room to grow", tone="as your team does",
        lead="Start with one person and add the whole team for free. Plans grow with how many emails you send.",
        cards=["team", "tasks", "cal", "brand", "views", "results"],
        week=wk(("Plan together", "Every launch on one calendar your team shares.", "cal"),
                ("Split the work", "Each task has an owner and a date.", "tasks"),
                ("Grow the results", "See what worked and do more of it.", "results")),
        facts=["team", "emails", "cal"], links=["campaigns", "email"]),
    "enterprise": dict(
        anim="campaigns", h1="Marketing at scale", tone="for larger teams",
        lead="Custom volume, every brand in one place and a named account manager. Your whole team works from one plan.",
        cards=["workspace", "team", "cal", "leads", "results", "views"],
        week=wk(("Plan every brand", "Every brand and region on one calendar.", "cal"),
                ("Ship at volume", "Campaigns go out on time across every channel.", "crosspost"),
                ("Report to leaders", "See what each campaign brought in.", "results")),
        facts=["team", "crm", "emails"], links=["campaigns", "email"]),
}

# An industry's own words in the shared pictures (tools/windows.py, tools/ui_art.py), where a coffee shop's would read
# as a mistake: (what the picture says, what this page says). tools/pages.py swaps them and stops on one it can't find.
# Health examples keep to contact details and times, never a condition, because that's all a form here should ask.
WORDS = {
    "healthcare": [
        ("Tasting sign-up", "Visit request"), ("A sign-up form for our coffee tasting. Ask what they brew with.", "A visit request form for our clinic. Ask when suits them."),
        ("Northwind colors", "Your clinic's colors"), ("Answers go to HubSpot", "The front desk gets an alert"),
        ("Save your seat", "Request a visit"), ("Dec 14 at 6 PM, 20 seats", "We call back within one business day"),
        ("How do you brew?", "Best time to visit"), ("Pour over", "Morning"), ("Espresso", "Afternoon"), ("French press", "Evening"),
        ('1.55">Save my seat', '1.55">Request my visit'), ('ua-btn--brand">Save my seat', 'ua-btn--brand">Request my visit'),
        ("Send big leads to sales and write back to everyone else.", "Send new patients to the front desk and write back to everyone else."),
        ("<small>Get a quote</small>", "<small>Visit request</small>"), ("Team is over 50 people", "New patient is yes"), ("To Maya, sales", "To Maya, front desk"), ("#big-leads", "#new-patients"),
        ("Your quote is on its way", "We got your request"),
        ("Emails that sell while you sleep", "Emails that look after people"), ("Welcome new customers and win back quiet ones on autopilot.", "Welcome new patients and remind them when a checkup is due."),
        ("New customer</b><small>Shopify", "New patient</b><small>Visit request form"), ("/assets/logos/shopify.svg\" alt=\"\" width=\"18\" height=\"18\" loading=\"lazy\"></i><span><b>New patient", "/assets/brand/claritia-mark-small.svg\" alt=\"\" width=\"18\" height=\"18\" loading=\"lazy\"></i><span><b>New patient"),
        ("Welcome to Northwind", "Welcome to the clinic"), ("How we roast your coffee", "What to bring to your visit"), ("15% off your next bag", "Time to book your checkup"), ("Starts with the next new customer", "Starts with the next new patient"),
        ("from the first idea to the last sale", "from the first question to the next visit"),
        ("A sign-up form for our coffee tasting.", "A form for new patients to ask for a visit."), ('background:#3a2216">NW<', 'background:#1f6f5c">MC<'), ("Book a coffee tasting", "Ask for a visit"), ("Sat, Dec 14", "Mon, Dec 14"),
        ("northwindcoffee.com/tasting", "mapleclinic.example/talk"), ("LIVE TASTING", "FREE HEALTH TALK"), ("Brewing at home", "Sleeping better"),
        ("Jamie Lee filled the tasting form", "Jamie Lee asked for a visit"), ("Your seat is saved, Jamie", "We got your request, Jamie"),
        ("Every new lead gets an email right away.", "Every request gets an email right away."),
        ("Signs up on the site", "Asks for a visit"), ("Welcome, here&#39;s 15% off|Welcome, here's 15% off", "What to bring to your visit"), ("Still thinking it over?", "Did you find a time?"), ("If no order", "If no visit is booked"),
        ("Automations that sell for you", "Emails that run on their own"), ("Welcome and win-back emails that run on their own.", "Welcome emails and checkup reminders, sent on time."),
        ("Spring blend is back", "New open hours"), ("The pour, up close", "Meet our front desk"), ("Three days to go", "Free talk this week"), ("Meet the roaster", "Meet Dr. Lane"), ("Why we roast to order", "Five tips for better sleep"), ("Launch day", "Health talk today"), ("Thank you, 300 of you", "Thank you for coming"),
        ("FREE SHIPPING OVER $40", "NOW OPEN SATURDAYS"), ("NORTHWIND", "MAPLE CLINIC"), ('/assets/art/pour.jpg"', '/assets/recook/photos/consult.webp" style="object-position:50% 12%"'), ("Here&#39;s 15% off your first bag.|Here's 15% off your first bag.", "It's time for your checkup."), ("Shop coffee", "Ask for a visit"),
        ("Plan next week’s posts for our spring sale and put them on my Claritia calendar.", "Plan next week’s posts for our health talk and put them on my Claritia calendar."),
        ("Spring sale starts Monday", "Free health talk on Friday"), ("Our new colors, up close", "Meet the speaker"), ("48 hours left on the sale", "A few seats left"), ("Last call for 20% off", "See you tonight"),
    ],
}


def in_words_of(slug: str, page: str) -> str:
    """The page with an industry's own words in its pictures. `a|b` is one line written two ways; either may be there."""
    for old, new in WORDS.get(slug, []):
        hit = [x for x in ([old] if old.startswith("/") else old.split("|")) if x in page]
        if not hit:
            raise SystemExit(f"tools/solutions_plus.py WORDS[{slug}]: the pictures no longer say {old!r}")
        for x in hit:
            page = page.replace(x, new)
    return f'<div class="ua-own ua-own--{slug}">{page}</div>' if slug in WORDS else page
