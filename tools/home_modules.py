"""The "One workspace" cards on the home page: five things you can ask Claritia for, each with the picture of what comes
back, drawn by tools/solution_art.py like the cards on the Solutions pages. tools/home.py puts them on the page; the
products page keeps the longer version (tools/home_workspace.py). Everything shown is something the app does today, with
sample data."""
import solution_art

HOME = dict(
    brand="Northwind Coffee", color="#7a4a22", serif=True, order="CESFR",
    C=("Describe your campaign.", "Claritia gives you a full timeline, with blog posts, email workflows and social posts for you to approve.",
       "Our January roast is back on the 12th. Fill the tasting on the 14th too.", "January roast", [("1/5", "blog", "How we roast in small batches"), ("1/8", "page", "Coffee tasting, January 14"), ("1/12", "mail", "The January roast is here"), ("1/13", "ig", "Orange peel. Dark chocolate."), ("1/15", "flow", "After the tasting: your first bag")]),
    E=("Tia designs all your emails in the exact style of your brand,", "then decides which one goes out and at what time, with the conditional logic built in.",
       "w-cappuccino", "The January roast is here", "Orange peel, dark chocolate and a slow roast. We only make it once a year.", "Save me a bag",
       ("form", "Joined the tasting", "January 14, 6 PM"), ("Your seat is saved", "Right away"), "Drinks espresso?", ("Grind it finer than you think", "Jan 15"), ("A slow pour for Sunday", "Jan 15")),
    S=("Tia also writes and posts on all of your social media channels,", "with different words for each one, at the hour your followers are there.",
       "w-cafe-desserts", [("ig", "Orange peel. Dark chocolate. Friday.", "Tue 12:30"), ("li", "Nine winters ago we roasted this in a garage.", "Wed 9:00"), ("x", "The January roast is back. Set an alarm.", "Wed 10:15")]),
    F=("Describe how you want your form to look, or bring one you designed in ChatGPT.", "Claritia builds it and hosts it for you.",
       "tasting-form.html", "Save your seat", [("Name", "Jamie Lee"), ("Email", "jamie@example.com"), ("How do you brew?", "Espresso")], "Save my seat", "northwindcoffee.com/tasting", "chatgpt"),
    R=("Finally, Tia reads the results and builds you insight-rich reports", "on all of your marketing, with what to do next at the top.",
       "The tasting filled up in two days, mostly from the email. Do it again in February, and post the garage story first.", [("Sign-ups", "214"), ("Tasting seats", "40")], [("mail", "The January roast", 128), ("li", "The garage story", 61), ("ig", "Orange peel", 25)]),
)
HUES = {"C": 340, "E": 70, "S": 250, "F": 160, "R": 200}

SECTION = f'''<section class="sp-sec su-sec" id="workspace" aria-labelledby="all-h"><div class="sp-frame">
<div class="sp-head"><h2 class="sp-h2" id="all-h">One workspace <span class="sp-tone">to rule it all</span></h2><p class="sp-lead">Tia is the marketing agent inside Claritia. Tell her what you need, look over what she made, and say yes when it’s right.</p></div>
</div>{solution_art.cards(HOME, HUES)}</section>
'''
