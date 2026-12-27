"""What each integration page shows: the line under its title, three uses with a picture each, and the words in the green
band. One entry per tool, written for that tool; nothing here is shared between pages. Each use must be something the
app does today (docs/integrations-plan.md in the app repo)."""
from . import crm, data, talk, work

USES = {**crm.USES, **talk.USES, **data.USES, **work.USES}
