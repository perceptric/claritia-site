# tryclaritia.com

Static site for Claritia. Plain HTML, CSS and a little JavaScript: no WordPress, no build step, no library.
Push to `main` and it's live in a minute or two. The OVH server does it by itself, without GitHub Actions: the `claritia-publisher`
container looks for new changes every minute (`deploy/publish.sh`), publishes the blog articles that are due
(`tools/blog-schedule.txt`) and hands the finished site to the `claritia-site` container, Caddy with the rules in `Caddyfile`,
behind Traefik. `/version.json` shows the commit that's live. If something doesn't go live, `docker logs claritia-publisher` on the
server says why. The setup is in `/docker/claritia-site/` there (`deploy/docker-compose.yml`). `.htaccess` is the old Hostinger
version of the rules, kept for reference.

The home page shows the product: forms, meetings, workflows and routing, a sample of the app, the tools it connects,
form templates, pricing and questions. The look is calm and light (`BRAND.md`).

## How it's laid out

| Path | What |
|---|---|
| `index.html` | The home page: the hero (the Claritia chat planning a sample webinar campaign), the Context Layer, Email and lead capture (five tabs: Emails, Forms, Scheduling, Lead routing, Landing pages), the AI jobs, Use Claritia or connect your own agent, Plan, build, launch and improve (a sticky story that follows the scroll), the product grid and Integrations, then the plan cards (written by `tools/pricing.py`), questions and the last screen. The new sections are styled by `assets/home3.css` (scoped under `.n3`, every class prefixed `n3-`) and run by `assets/home3.js`. Each tab's other states are `<template>`s in the page; the HTML shown is the finished state, so it reads the same with JavaScript or motion off, or with `?still=1`. It also holds the header, phone menu and footer every page shares. |
| `assets/home-motion.js` | The old home page's motion script. No page loads it now. |
| `assets/product-tabs.js` | The old home page's motion script. No page loads it now. |
| `products/` | The product pages: `/products`, Forms, Meetings and Routing, laid out like Arrowsterr's platform pages: the app drawn in HTML, the tools it works with, before and with Claritia, four features beside parts of the app, how it works and templates. Static. Written by `tools/products.py`, styled by `assets/products.css` (raise `PX_V` after changing it). |
| `integrations/` | The integration hub and one page per tool (65), each with three uses of its own, how to connect, templates and questions. Written by `tools/integrations.py` (the first eight and the layout) and `tools/integrations_more.py` (the rest, by kind of tool). Each tool's uses, words and pictures are in `tools/integration_uses/`, drawn with `tools/integration_art.py`: every picture belongs to one tool, so none is shared between pages. Logos in `assets/logos`. |
| `blog/` | The blog: `/blog` and a page per post. Write a post as `blog/posts/<slug>.md` (the lines it starts with are in `tools/blog.py`), then run `python3 tools/blog.py`: it draws the post's cover from `tools/blog-cover.html` (1200 x 630, no words: a drawing of the app on a color set by the category; scenes: form, meeting, workflow, integration, route, robin, logic) and adds it to `sitemap.xml`. |
| `pricing/` | The pricing page: plans, the host count, every feature side by side, questions. Written by `tools/pricing.py`, which also holds the plan data. |
| `404.html`, `privacy/`, `terms/` | Page not found and the legal pages. Written by `tools/legal.py`. |
| `assets/site.css` | Tokens, type, buttons, chips, tags, the header, phone menu, footer, and every home section. |
| `assets/site.js` | Menus, the phone menu, scroll reveals, the pricing switch and the cookie consent banner (see below). |
| `assets/home.js` | The old home page's script (tiles, prompt, How it works, Compare). No page loads it now. |
| `tools/kit.py`, `tools/windows.py`, `tools/people.py` | The parts every page shares: heroes with people, app windows, the green band and the closing envelope. |
| `assets/logos/` | Logos of the tools Claritia works with. |
| `assets/brand/` | Mark, favicon, Apple touch icon and the share image (`og-image.png`). |
| `tools/shell.py` | Copies the sprite, header, phone menu and footer out of `index.html` and writes the shared `<head>`. |
| `assets/email-photos/` | The 46 photos Tia can put in an email, and the 55 the email templates use (saved once per shape, `<name>-<shape>.jpg`). `docs/email-photos.json` says where each came from. |
| `assets/photos/` | Photos for site pages. `docs/photos.json` lists each one with its photographer, source and license; `python3 tools/photos.py` builds the browse page at `sample/photos/`. |
| `templates/` | The form template gallery: `/templates`, list pages and one page per template, each with the form to try. Written by `tools/templates.py`. |
| `tools/templates.py`, `tools/templates.json` | Writes `templates/` and its lines in `sitemap.xml` from the template data, which comes from the app (`node scripts/export-templates.ts` in `dev-arrowsterr/claritia`). |
| `assets/forms.css`, `assets/forms.js` | The gallery's search and filters, the style menu and Shuffle, and the live forms: pages, show-if logic, checks and the end screen. A template page loads only its own style's fonts; the rest load when the style menu, the style previews or the related forms come near. Errors are announced to screen readers, phones skip the cover screen, and the news opt-in box starts unchecked. |
| `email-templates/` | The email template gallery: `/email-templates`, a page per use case, industry and email. Written by `tools/emails.py`. |
| `workflow-templates/` | The workflow template gallery: `/workflow-templates` and a page per complete workflow. Written by `tools/workflows.py` from `tools/workflows.json` and `assets/workflow-templates/`, both from the app (`scripts/export-workflows.ts`). |
| `tools/emails.py`, `tools/emails.json`, `assets/email-templates/` | Writes `email-templates/` and its lines in `sitemap.xml`. The words and HTML come from the app (`node scripts/export-emails.ts ../claritia-site`), the card pictures from `tools/email-pictures.js`. |
| `assets/themes.css`, `assets/form-art/` | The 108 form styles (54 of them B2B) and their drawings. Written by `tools/templates.py` from the app's `src/lib/forms/gallery/themes.ts`. |
| `llms.txt`, `pricing.md` | Short guides for AI tools. |
| `.htaccess` | https and www redirects, the 404 page, app links, cache times. |

## Editing

- **Words on the home page:** edit `index.html`.
- **The header, phone menu or footer:** edit them in `index.html`, then run `python3 tools/templates.py && python3 tools/emails.py && python3 tools/legal.py && python3 tools/pricing.py && python3 tools/products.py`
  so every page gets them.
- **CSS or JS:** edit the file, then raise `?v=` on its link in `index.html` and `SITE_CSS_V` or `SITE_JS_V` in
  `tools/shell.py`, and run the two tools above.
- **Form templates:** templates are written in the app repo. To refresh the site, run
  `node scripts/export-templates.ts > ../claritia-site/tools/templates.json` there, then `python3 tools/templates.py` here.
  Don't edit `templates/` by hand. For `forms.css` or `forms.js`, raise `CSS_V` or `JS_V` in `tools/templates.py`.
- **Prices:** edit the plans and features in `tools/pricing.py` (they follow `docs/pricing.md` in the app repo), then run
  `python3 tools/pricing.py`. The home page cards and `pricing.md` are written from the same data; update them to match.

Preview locally: `python3 -m http.server 8000`, then open http://localhost:8000.

## Cookie consent and analytics

Every page shows a small cookie card on the first visit (`assets/site.js`, styled in `assets/site.css`). Reject all and
Accept all carry the same weight; Choose shows the categories. The answer is kept in one cookie, `cl_consent`, for
12 months, and Cookie settings in the footer opens the card again. The site loads no analytics today.

To add an analytics tag, write it so it waits for a yes:

```html
<script type="text/plain" data-consent="analytics" data-src="https://example.com/tag.js"></script>
```

Inline code works too (leave out `data-src`). Other code can call `window.claritiaConsent.get()` or listen for the
`claritia:consent` event. If you add a new kind of cookie (ads, for example), add its category to the card and update
the Cookies part of the privacy policy in `tools/legal.py`.

## Running cost

$0 added at Beta (50 teams) and at Growth (500 teams). The site is static on the existing OVH plan, and so are
the 700 gallery pages.
Fonts come from Google Fonts for free. No new paid service.
