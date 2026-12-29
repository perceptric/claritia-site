"""The "One workspace" cards on the home page: five things you can ask Claritia for, each with the picture of what comes
back, drawn by tools/solution_art.py like the cards on the Solutions pages. tools/home.py puts them on the page; the
products page keeps the longer version (tools/home_workspace.py). Everything shown is something the app does today, with
sample data."""
import solution_art

HOME = dict(
    brand="Northwind", color="#6a4df4", order="CESFR",
    C=("Describe your campaign.", "Claritia gives you a full timeline, with blog posts, email workflows and social posts for you to approve.",
       "Timelines launches on January 12. Fill the workshop on the 14th too.", "Timelines launch", [("1/5", "blog", "Why project plans slip"), ("1/8", "page", "Planning workshop, January 14"), ("1/12", "mail", "Timelines is here"), ("1/13", "ig", "Every date. One page."), ("1/15", "flow", "After the workshop: your first plan")]),
    E=("Tia designs all your emails in the exact style of your brand,", "then decides which one goes out and at what time, with the conditional logic built in.",
       "w-nw-timeline", "Timelines is here", "See every date in your project on one page. Move one and the rest move with it.", "Try Timelines",
       ("form", "Joined the workshop", "January 14, 6 PM"), ("Your seat is saved", "Right away"), "On the free plan?", ("Bring your team along", "Jan 15"), ("Five plans worth copying", "Jan 15")),
    S=("Tia also writes and posts on all of your social media channels,", "with different words for each one, at the hour your followers are there.",
       "w-nw-phone", [("ig", "Every date. One page. Friday.", "Tue 12:30"), ("li", "Our first roadmap was a wall of sticky notes.", "Wed 9:00"), ("x", "Timelines is live. Bring your messiest project.", "Wed 10:15")]),
    F=("Describe how you want your form to look, or bring one you designed in ChatGPT.", "Claritia builds it and hosts it for you.",
       "workshop-form.html", "Save your seat", [("Name", "Jamie Lee"), ("Email", "jamie@example.com"), ("How do you plan today?", "Spreadsheet")], "Save my seat", "northwind.example/workshop", "chatgpt"),
    R=("Finally, Tia reads the results and builds you insight-rich reports", "on all of your marketing, with what to do next at the top.",
       "The workshop filled up in two days, mostly from the email. Do it again in February, and post the sticky note story first.", [("Sign-ups", "214"), ("Workshop seats", "40")], [("mail", "Timelines is here", 128), ("li", "The sticky note story", 61), ("ig", "Every date", 25)]),
)
HUES = {"C": 340, "E": 70, "S": 250, "F": 160, "R": 200}

SECTION = f'''<section class="sp-sec su-sec" id="workspace" aria-labelledby="all-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="all-h">One workspace <span class="sp-tone">to rule it all</span></h2><p class="sp-lead">Tia is the marketing agent inside Claritia. Tell her what you need, look over what she made, and say yes when it’s right.</p></div>
</div>{solution_art.cards(HOME, HUES)}</section>
'''
