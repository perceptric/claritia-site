# Site menus and product pages, after Arrowsterr

Goal: the header works like arrowsterr.com. Two large menus (Platform and Solutions) each lead to a real page.
Every page says what Claritia does today, in plain words. No made-up customers, quotes or numbers (BRAND.md).

## 1. Header

`Platform ▾` · `Solutions ▾` · `Templates ▾` · `Integrations ▾` · `Resources ▾` · `Pricing` · Sign in · Book a demo · Start free

- "Form templates" becomes "Templates", with the same menu.
- "Product" becomes "Platform".
- Blog moves into Resources.
- Book a demo joins the header, as on Arrowsterr.

## 2. Platform menu (4 columns and a Claritia card)

| Campaigns | Email | Social | Forms and pages |
|---|---|---|---|
| Campaign planner | Email workflows | Post writer | Forms |
| Content calendar | A/B tests | Social calendar | Landing pages |
| Brand voice | Link tracking | Social inbox | Lead routing to your CRM |
| Approvals | List cleaning | Social analytics | Audiences |
| Results and Google Analytics | Sending domain | Ads accounts | Form templates |

**Claritia card** (dark box, like "Meet Zippie"):
- Title: "Meet Claritia". Text: "The AI agent in Claritia. Plans campaigns, email workflows and posts, and waits for your approval."
- Link: "See every skill" goes to /platform/ai.
- Under the card, two links: Claritia and MCP server.

This adds 22 pages, at /platform/<name>.

## 3. Solutions menu (5 columns)

**Who it's for**
- Marketing teams
- Founders
- Agencies
- Content teams
- Social media teams
- Email marketers
- Growth teams
- Freelancers and consultants

**Industries:** the same list the template gallery already has.
- SaaS
- Ecommerce
- Agencies
- Consulting
- Healthcare
- Real estate
- Education
- Legal
- Fitness
- B2B services
- Nonprofits
- Restaurants

**Use cases**
- Launch a report or a product
- Follow up every new lead
- Plan a week of social posts
- Grow your email list
- Run a webinar
- Win back old leads
- Show what marketing brings in
- Move from Mailchimp or HubSpot

**Company size**
- Solo and small business
- Growing teams
- Enterprise

**Works with**
- WordPress
- Webflow
- Shopify
- HubSpot
- Salesforce
- Google Analytics
- Claude, ChatGPT and Cursor

The "Works with" links go to the integration pages that already exist. This adds 31 pages, at /solutions/<name>.

## 4. Resources menu

- Blog
- Help docs (app.tryclaritia.com docs)
- MCP server setup
- Compare: Claritia vs Mailchimp, HubSpot, Buffer and Typeform (4 pages)
- llms.txt

## 5. How the pages are built

- A new generator, `tools/pages.py`, works like `tools/integrations.py`, with the data in `tools/pages.json`.
- Every page has the same parts, taken from the home page:
  - Hero: a heading and one line under it.
  - One demo scene from the home page.
  - 3 feature blocks.
  - A list of what it works with.
  - 4 questions.
  - The dark box at the end.
- Each feature claim must match the app as it is today. I check each one against the app repo before writing it.
- The header and footer change in `index.html`. Then I run every generator so all ~1,400 pages get the new menus.
- Each page is added to sitemap.xml and llms.txt.

## 6. Fixes found while planning

- **Pricing page:** it still says "Pay for each teammate who takes calls" and "For small teams that book calls". The
  calls feature was removed, so the plan copy needs rewriting. Prices stay the same.
- **Footer:** the tagline under the logo still says "Forms that book the meeting". The Product column lists only
  Forms and Workflows.

## 6b. Changes made while building step 2

- 20 Platform pages, not 22. "Form templates" links to /templates, and the Ads page was left out because Ads is
  hidden in the app today.
- "Lead routing to your CRM" became "Send leads to your CRM" (/platform/crm-sync). The routing screens were removed
  from the app; the CRM sync stays.
- The Results page says forms send events to your own Google Analytics. Claritia does not pull reports from GA.
- The home page MCP box now lists the tools the MCP server has today (forms, emails, results). Campaigns and social
  are in Claritia only.

## 6c. Changes made while building steps 3 to 5

- Solutions has 31 pages: 8 Who it's for, 12 Industries, 8 Use cases and 3 Company size.
- The 4 Compare pages add a side-by-side table. What they say about the other tools covers only what each tool is
  for and how it is priced, taken from its own website in December 2026, with a note to check its site.
- llms.txt is now built by tools/llms.py from the page data, so it lists every Platform, Solutions and Compare page.

## 7. Order of work

1. Header with all 5 menus, the footer, and the pricing copy fix.
2. The 22 Platform pages.
3. The 11 "Who it's for" and "Company size" pages.
4. The 20 Industry and Use case pages.
5. The 4 Compare pages, sitemap.xml, llms.txt and the last checks.

After each step I check every new page on desktop and phone, then ask before pushing to main.

## 8. Running cost per month

These are static pages on the OVH server Claritia already runs.

| | Beta (50 teams) | Growth (500 teams) |
|---|---|---|
| New pages and menus | $0 | $0 |
| Server | no change | no change |
