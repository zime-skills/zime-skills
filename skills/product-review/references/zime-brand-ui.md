# Zime brand and UI standard

What every Zime product screen is checked against. The goal: a new feature must
look like it belongs in the Zime app. The same kind of thing (a button, a card,
a chip, a table, a heading) must look the same on every screen. A feature that
brings its own colours or fonts is a finding.

This is the standard for the product app. If a design system or brand skill is
available in the session, use it for anything not covered here. Where it
disagrees with this file on the product app, this file wins. Say when you
checked by eye and when you measured a value.

## Brand colours (the standard)

| Role | Value | Use it for |
|---|---|---|
| Primary | Zime Orange `#FE7F50` | Main buttons, active tab or item, links, the one focal point of a view |
| Accent | Light Orange `#FFF3EF` | Highlight fills, selected rows, soft emphasis behind orange |
| Background | Light Gray `#F8FAFC` | Page background |
| Border | `#E2E8F0` | Card borders, dividers, table lines |
| Heading text | `#1E293B` | Titles and headings |
| Body text | `#475569` | Paragraphs, labels, table text |
| Font | Inter | Everything |

Rules that go with the colours:
- One focal point per view gets the orange. If everything is orange, nothing is.
- Red means a problem only. Do not use red as decoration, and do not put red and
  orange on the same element.
- Do not use another colour as the main colour. A blue, purple or green primary
  button, a rainbow gradient, or a second orange is a finding.
- Colour is never the only signal. Pair it with a label or an icon.
- Small orange text on a white card needs enough contrast to read. Use a darker
  orange or a heading colour for small text.

## Layout pattern (structure to match)

From the existing call-detail page. Match the structure, not the colours.

| Part | Pattern |
|---|---|
| Page | Light gray background, content centred with a max width, side padding that grows on larger screens, about 32 px above and below |
| Header | Back button (grey, light hover fill), page title (about 30 px, bold), one-line subtitle (about 18 px) |
| Grid | One column on phones. On wide screens, a two-thirds main column and a one-third side column, about 32 px apart |
| Card | White, rounded corners, 1 px border, very light shadow, about 24 px padding |
| Card title | About 20 px, semibold, heading colour |
| Body and labels | About 14 px. Small notes about 12 px |
| Spacing | About 16 px between items inside a card |
| Hover | Quiet colour change on hover with a short transition. Visible focus ring on keyboard focus |

The older call-detail page uses blue (`#2563EB` and `#DBEAFE`) for its icons,
avatars and bullets, a system font, and slightly different greys (`#F9FAFB`,
`#6B7280`, `#E5E7EB`). Those do not match the brand colours above. Treat them as
off-brand: report them, and do not copy them into new work.

## What to check

| What | Test | Fix wording |
|---|---|---|
| Palette | Is any main colour outside the table above? | "Change X to `#FE7F50`" with the exact value |
| Primary action | Is the main button Zime Orange, and only one per view? | "Make <button> the only orange button" |
| Same thing, same look | Put it next to an existing Zime page. Do buttons, chips, cards, tables, tabs, badges look the same? | "Use the same card style as <page>" |
| Text colours | Headings dark, body mid-grey, nothing paler than body for important text | "Set heading to `#1E293B`, body to `#475569`" |
| Font | Inter everywhere, no second family, no mixed sizes for the same level | "Use Inter" |
| Red and status | Red only for problems. Status colours consistent with the rest of the app | "Use <colour> for <state>" |
| Borders and cards | `#E2E8F0` borders, white cards on a light gray page, no heavy shadows | "Use a 1 px `#E2E8F0` border" |
| Layout | Page width, padding, header, grid and card spacing follow the pattern above | "Move the side panel to the one-third column" |
| States | Hover, focus, disabled and selected states exist and use the palette | "Add a visible focus ring" |
| Contrast | Text is readable on its background. Small orange text is the usual miss | "Use `#1E293B` for small text on `#FFF3EF`" |
| Dark or odd surfaces | A dark panel or a different background only if the rest of the app has it | "Match the app background" |

## How to report it

Use the "Brand fixes" table in the report: where, what it is now, what it should
be. Quote exact hex values and exact labels. If a value was judged by eye and
not measured, write "by eye". Brand findings are "Should fix" unless the screen
looks like a different product, then "Must fix".

## Updating this file

When the brand or the app palette changes, edit the table above. This file is
the one place the review reads the standard from.
