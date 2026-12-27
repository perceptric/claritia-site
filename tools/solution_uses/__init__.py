"""What each Solutions page shows: its headline for the five cards, the cards themselves, three uses with a picture each,
a week, and a chat in Claude. One entry per page, about one sample business in that line of work; nothing in here is
shared between pages. Everything must be something the app does today: the sample numbers are samples, never a customer's.

  C campaign   (bold, rest, what they typed, plan's name, [(month/day, kind, title)])     kinds: solution_art.KIND
  E email      (bold, rest, photo, heading, text, button, (icon, starts when, where), (first email, when), question, yes, no)
  S social     (bold, rest, photo, [(network, words, day and time)])
  F form       (bold, rest, what they typed, title, [(question, answer)], button, address)
  R report     (bold, rest, Tia's note, [(label, number)], [(kind, name, number)])
  order        which card comes first; the first two are wide.   hue: the color of the page's light, 0 to 360"""
from . import industries_a, industries_b, jobs, people

USES = {**people.USES, **industries_a.USES, **industries_b.USES, **jobs.USES}
