# tryclaritia.com

Static site for Claritia. Plain HTML, CSS and a little JavaScript: no WordPress, no build step, no library.
Push to `main` and OVH deploys it: `.github/workflows/build-images.yml` builds the image (`Dockerfile`, Caddy with the
rules in `Caddyfile`), publishes `ghcr.io/perceptric/claritia-site`, and the server's autodeploy container restarts the
site within 5 minutes. The run then checks the server shows the new commit at `/version.json`. On the server the site
lives in `/docker/claritia-site/` (`deploy/docker-compose.yml`), behind Traefik. `.htaccess` is the old Hostinger
version of the rules, kept for reference.

The home page shows the product: forms, meetings, workflows and routing, a sample of the app, the tools it connects,
form templates, pricing and questions. The look is white paper, black ink and square corners, taken from baseten.co (`BRAND.md`).

## How it's laid out

| Path | What |
|---|---|
| `index.html` | The home page: the hero with the live demo right under it (pick a brand, Claritia learns its style, then a live form with logic and a calculator, routing, booking and the emails, all in that brand), forms + meetings + email joined into one lead record, "Claritia starts with your brand", five feature rows with tabs, integrations, the AI app (MCP) chat, the sign-up block, Claritia vs. the usual stack, plan cards (written by `tools/pricing.py`), questions and the last screen. Styled by `assets/home2.css` (scoped under `main.nh`), run by `assets/home2.js`, demo photos in `assets/demo/`. It also holds the header, phone menu and footer every page shares. |
| `assets/home-motion.js` | The Branding scan (the address types in, a sample Ridgeline site is read top to bottom, each find drops into `brand.md`, then the site turns into the branded form) and the lead record steps landing in order. Same rules as `product-tabs.js`: the HTML is the finished state, and nothing runs with JavaScript or motion off, or `?still=1`. CSS in `index.html` under "Home motion". |
| `assets/product-tabs.js` | The home page's five product tabs: each panel plays its story (form built from a sentence, a booking, a routing pick, an AI follow-up approved, a drop-off fixed) when its window comes on screen, then the tabs move on by themselves until someone clicks one. The panels in `index.html` are the finished state, so they show as they are with JavaScript or motion off, or with `?still=1`. The CSS is in `index.html` under "Product tab animations". |
| `products/` | The product pages: `/products`, Forms, Meetings and Routing, laid out like Arrowsterr's platform pages: the app drawn in HTML, the tools it works with, before and with Claritia, four features beside parts of the app, how it works and templates. Static. Written by `tools/products.py`, styled by `assets/products.css` (raise `PX_V` after changing it). |
| `integrations/` | The integration hub and one page per tool (73), each with its workflows, how to connect, templates and questions. Written by `tools/integrations.py` (the first eight and the layout) and `tools/integrations_more.py` (the rest, by kind of tool). Logos in `assets/logos`. |
| `blog/` | The blog: `/blog` and a page per post. Write a post as `blog/posts/<slug>.md` (the lines it starts with are in `tools/blog.py`), then run `python3 tools/blog.py`: it draws the post's cover from `tools/blog-cover.html` (1200 x 630, no words: a drawing of the app on a color set by the category; scenes: form, meeting, workflow, integration, route, robin, logic) and adds it to `sitemap.xml`. |
| `pricing/` | The pricing page: plans, the host count, every feature side by side, questions. Written by `tools/pricing.py`, which also holds the plan data. |
| `404.html`, `privacy/`, `terms/` | Page not found and the legal pages. Written by `tools/legal.py`. |
| `assets/site.css` | Tokens, type, buttons, chips, tags, the header, phone menu, footer, and every home section. |
| `assets/site.js` | Menus, the phone menu, scroll reveals, the pricing switch and the cookie consent banner (see below). |
| `assets/home.js` | The old home page's script (tiles, prompt, How it works, Compare). No page loads it now. |
| `tools/last-prompt.html` | The dark "last prompt" box that closes the pricing and product pages (`shell.LAST_PROMPT`). |
| `assets/logos/` | Logos of the tools Claritia works with. |
| `assets/brand/` | Mark, favicon, Apple touch icon and the share image (`og-image.png`). |
| `tools/shell.py` | Copies the sprite, header, phone menu and footer out of `index.html` and writes the shared `<head>`. |
| `templates/` | The form template gallery: `/templates`, list pages and one page per template, each with the form to try. Written by `tools/templates.py`. |
| `tools/templates.py`, `tools/templates.json` | Writes `templates/` and its lines in `sitemap.xml` from the template data, which comes from the app (`node scripts/export-templates.ts` in `dev-arrowsterr/claritia`). |
| `assets/forms.css`, `assets/forms.js` | The gallery's search and filters, the style menu and Shuffle, and the live forms: pages, show-if logic, checks and the end screen. A template page loads only its own style's fonts; the rest load when the style menu, the style previews or the related forms come near. Errors are announced to screen readers, phones skip the cover screen, and the news opt-in box starts unchecked. |
| `assets/themes.css`, `assets/form-art/` | The 18 form styles and their drawings. Written by `tools/templates.py` from the app's `src/lib/forms/themes.ts`. |
| `llms.txt`, `pricing.md` | Short guides for AI tools. |
| `.htaccess` | https and www redirects, the 404 page, app links, cache times. |

## Editing

- **Words on the home page:** edit `index.html`.
- **The header, phone menu or footer:** edit them in `index.html`, then run `python3 tools/templates.py && python3 tools/legal.py && python3 tools/pricing.py && python3 tools/products.py`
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
