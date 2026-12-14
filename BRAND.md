# Claritia brand: the website

**Version 4.0, 14 December 2026.** Replaces the calm Inter look of version 3 (pills, soft ring shadows, warm
off-white page, rails). Version 4 takes its CSS from baseten.co: white paper, black ink, grays with a faint green cast,
square corners, no shadows, a fine dot texture, Geist and Geist Mono, one loud green. The tokens live at the top of
`assets/site.css`. The app uses the same system (`docs/brand.md` in the app repo).

## The look

White paper and black ink. Flat gray-green fills do the work that shadows used to do. A fine dot texture fills the
gutters beside the page and the bands between sections. Headings are light and tight. Labels are mono capitals.
Show the product itself, drawn in HTML, more than pictures of it.

## Mark

The Slot: a green tile holding six time slots, with one booked in solid white. A form that ends in a meeting, said in
one shape. The name is set in the lockup files; on the page it sits next to the mark at the header's size.

| File (`assets/brand/`) | Use |
|---|---|
| `claritia-mark.svg` | The mark, 20 px and up |
| `claritia-mark-small.svg` | 16 to 19 px and the browser tab: four bigger slots |
| `claritia-mark-ink.svg` | One-color printing and stamps |
| `claritia-mark-white.svg` | On green or on photos |
| `claritia-lockup.svg`, `claritia-lockup-on-dark.svg` | Mark and name as outlines, where text can't be live |
| `claritia-app-icon.png`, `claritia-avatar.png` | App stores and social profiles (square, they round it) |
| `favicon.ico`, `apple-touch-icon.png`, `og-image.png` | Browser, phone home screen, link previews |

- In the lockup the gap is a third of the mark's height. Keep a quarter of its height clear on every side.
- When there's no room for the name (a folded sidebar, a tab, an avatar), show the mark alone.
- Never recolor the tile, move the booked slot, outline, rotate or shadow the mark.

## Color

| Token | Value | Use |
|---|---|---|
| `--white`, `--bg`, `--surface` | #ffffff | The page and surfaces |
| `--black`, `--ink`, `--btn`, `--dark` | #000000 | Headings, the primary button, the footer and dark bands |
| `--grey-1` | #f1f5f0 | Cards, chips, the secondary button, table heads, hover |
| `--grey-2` (`--line`) | #e3eae1 | Hairlines, row lines, tab lines, secondary hover |
| `--grey-3` (`--line-strong`) | #c7d4c4 | Strong lines, input hover |
| `--dark-1` (`--body`) | #323432 | Paragraphs |
| `--dark-2` (`--meta`) | #575d56 | Labels, counts, second lines |
| `--dark-3` (`--faint`) | #a2ae9d | Inactive tabs, indexes, placeholders. Never for text people must read |
| `--dot` | #959f93 | The dot texture |
| `--green` | #19e76e | The accent fill: the running light, live dots, featured cards, chart lines. Text on it is black |
| `--green-ink` | #00782c | Green text on white (5.6:1) |
| `--green-100`, `--green-50` | #d7face, #ecf6ea | Selected chips, the success tag, faint washes |
| `--blue-*`, `--gold-*`, `--pink-*`, `--purple-*` | Baseten's families | Tags and chart series: light fill with the family's near-black text |

Green is a fill, never text on white. Keep it near 5% of a view. Status tags pair a light fill with a near-black text
of the same family: green, gold, blue, purple, gray.

## Type

- Geist for every word (an open stand-in for Baseten's licensed Beausite), Geist Mono for labels and code.
- Display 80px/1.05 at weight 400 with -0.03em (44px on phones). Section titles 56px/1.1 at 400 with -0.02em (36px
  on phones). Card titles 20 to 24px at 400 with -0.01em. Headings are one tone.
- Body 16px/1.4 at weight 350 with +0.01em in `--body`. Small text 14px.
- Labels: Geist Mono 12px, capitals, +0.02em.

## Shape and depth

- Every corner is square: cards, buttons, inputs, chips, tags, menus, product windows. Dots are small squares.
- Nothing casts a shadow. A surface on white gets a 1px `--grey-2` line; a card on white is a `--grey-1` fill.
- No gradients. The dot texture is the only pattern.

## Parts

- **Buttons:** 36px tall, square, 14px at weight 400, a small solid triangle at the right. Primary black, secondary
  `--grey-1`, outline white with a 10% black line. Green is for the last step of a flow, with black text. On hover the
  button lifts up and right by 5px and two shaded sides fill the gap, like a key rising.
- **Section chips:** `--grey-1` (or black) fill, Geist Mono 12px capitals, a "::" marker of four small squares.
- **Tabs and lists:** rows with a `--grey-2` line under each; inactive in `--dark-3`, the active one black with a
  small black square.
- **Header:** a flat white bar across the page with a line under it. Sign in is a secondary button.
- **Footer:** black, with each column's title in a `--grey-1` mono chip.

## Layout

The frame is `min(1368px, 100% - 72px)`, with 36px of room inside and a 12-column grid on a 12px gap. The gutters on
either side show the dot texture. Bands of dot texture separate sections.

## Motion

- **Rise in:** opacity and 6px of travel over 400ms on `cubic-bezier(.22,1,.36,1)`.
- **Lift:** buttons move on `cubic-bezier(.75,0,.1,.99)` over 400ms. Color changes take 200ms.
- **Running light:** a green comet circles the prompt's edge every 5 seconds.
- Everything stops under reduced motion.

## Words

Short, plain and calm, at a 9th-grade level. Sentence case. Buttons say what happens. No hype, no emoji, and no
made-up customers, quotes or numbers.
