"""When each email template goes out, as a picture (tools/emails.py): the short form of its `when` sentence.
  before|gap|event    the email, a gap, then the event ("3 weeks" before "Renewal date")
  after|gap|event     the event, a gap, then the email (a fourth part says it for a list when "gap after" would read oddly)
  days|1-7|label      the weekdays it goes out (1 is Monday)
  months|1-12|label   the months it goes out
  every|label         again and again
An email that isn't here shows only its sentence. Keep each one true to its sentence in tools/emails.json."""
import re

SEND = {}
for line in """
monthly-newsletter every|Every month
company-news every|Every quarter
weekly-tips days|2,3|Every week, in the morning
link-roundup days|5|Friday morning
product-launch after|Same morning|Sale opens
product-update every|Every month
announcement after|Right away|News confirmed
price-change before|30 days|New price
welcome after|Right away|Sign-up
new-customer-welcome after|Within 1 hour|First purchase
getting-started after|1 day|Sign-up
finish-your-setup after|2 to 3 days|Setup stopped
thanks-for-reaching-out after|Right away|Contact form
sales-follow-up after|Same day|Your call
quote-follow-up after|3 to 5 days|Quote sent
introduction after|After|Clear reason|With a clear reason
sale days|4|Thursday morning
last-chance before|Same day|Sale ends
a-code-for-you after|Right away|Sign-up
holiday-sale months|11,12|Late November, then December
abandoned-cart after|1 to 4 hours|Cart left
thanks-for-your-order after|A few minutes|Order placed
back-in-stock after|Right away|Back on the shelf
payment-reminder before|3 days|Payment due
request-received after|Right away|Booking request
booking-confirmed after|Right away|Time agreed
before-your-visit before|1 to 2 days|The visit
time-to-book-again after|Their usual gap|Last visit
event-invite before|3 to 4 weeks|The event
webinar-invite before|10 days|The webinar
event-reminder before|1 day|The event
thanks-for-coming after|Next morning|The event
thank-you after|After|Big moment|After a big moment
quick-survey after|1 week|First use
leave-a-review after|2 weeks|Delivery
refer-a-friend after|After|Good review|After a good review
we-miss-you after|Twice the usual gap|Last visit
still-want-our-emails after|6 months|Last open
happy-holidays before|10 days|Holiday break
new-year months|1|First full week of January
trial-started after|Right away|Trial starts
trial-ending before|3 days|Trial ends
new-feature after|Same day|Feature is live
not-tried-yet after|A few weeks|Sign-up
renewal-coming-up before|30 days|Renewal date
sorry-to-see-you-go after|Right away|Canceled plan
new-arrivals after|Same morning|New stock is live
first-order-discount after|Right away|Sign-up
you-left-this-behind after|2 hours|Cart left
how-to-look-after-it after|1 day|Delivery
time-to-reorder before|Just before|Running out
gift-guide months|11,12|Mid-November, then December
client-kickoff days|4|Thursday before the start
monthly-results every|By the 5th of each month
case-study after|After|Proven result|After a proven result
audit-ready after|2 working days|Audit request
proposal-sent after|2 days|Your call
a-spot-opened after|Right away|Free slot
after-our-first-call after|Same day|First call
workshop-invite before|4 weeks|The workshop
new-research after|Same day|Research is out
proposal-and-next-steps after|2 to 3 days|Problem agreed
project-wrap-up after|Same day|Final files
client-check-in after|3 months|Project ends
welcome-new-patient after|Same day|Registration
what-to-bring before|2 days|The visit
yearly-visit-due after|11 months|Last visit
meet-our-new-provider before|2 weeks|First day
flu-shots-are-here months|9,10|September or early October
how-was-your-visit after|1 day|The visit
new-listing after|Same morning|Listing is live
open-house days|4|Thursday, then the day itself
price-drop after|Same day|New price
just-sold after|After|Closing|After closing
local-market-update every|First week of the month
whats-your-home-worth after|Within 1 day|Value request
enrollment-is-open after|Same day|Enrollment opens
application-received after|Right away|Application
course-starts-soon before|3 to 4 days|First class
open-day-invite before|4 weeks|Open day
parent-newsletter days|5|Friday afternoon
course-feedback after|1 day|Last class
thanks-for-your-inquiry after|Right away|Inquiry
before-your-consultation before|3 to 4 days|Consultation
welcome-new-client after|Same day|Signed agreement
a-law-change-explained before|1 month|New law
documents-we-still-need before|1 week|Documents due
your-matter-is-closed after|Right away|Final bill settled
your-free-class after|Right away|Gym inquiry
after-your-first-class after|Next morning|First class
new-class-schedule days|4|Thursday before it starts
challenge-sign-up before|10 days|Challenge starts
membership-renewal before|3 weeks|Renewal date
come-back-to-class after|4 to 6 weeks|Last class
thank-you-for-your-gift after|Within 1 day|The gift
year-end-appeal months|12|Early and late December
what-your-gift-did every|Every three months
volunteers-needed before|3 weeks|Volunteer day
fundraiser-invite before|6 weeks|Fundraiser
weve-missed-your-support after|12 to 15 months|Last gift
new-menu before|2 to 3 days|New menu
tasting-night before|3 weeks|Tasting night
private-dining after|Same day|Dining request
gift-cards months|5,12|Early December, and Mother's Day
your-table-is-waiting after|2 months|Last visit
holiday-hours months|12|Second week of December
estimate-follow-up after|3 days|Estimate sent
your-job-is-booked after|Right away|Date set
seasonal-tune-up months|3,9|Early spring, early autumn
before-and-after every|Every month
job-finished after|2 to 3 days|Job finished
offer-for-your-neighborhood before|2 to 3 weeks|Work nearby
""".strip().splitlines():
    slug, spec = line.split(" ", 1)
    SEND[slug] = spec.split("|")


def short(slug: str) -> str:
    """The same in a few words, for a list: "3 weeks before", "Friday morning"."""
    s = SEND.get(slug)
    if not s:
        return ""
    if len(s) == 4:
        return s[3]
    if s[0] in ("before", "after"):
        plain = re.match(r"(Right away|Same|Next|A few minutes|Within|Twice|Their|Just)", s[1])
        return s[1] if plain else f"{s[1]} {s[0]}"
    return s[-1]
