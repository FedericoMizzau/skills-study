---
name: craftedwell-brand
description: Apply CraftedWell's brand identity (colors, fonts, logos, layouts) to any document, report, presentation, or slide deck being created for CraftedWell. Use this skill whenever the user asks to make something "on brand," "with our branding," "in the CraftedWell style," or mentions CraftedWell by name in the context of a doc/deck/report — even if they don't explicitly ask for "brand guidelines." Also use it proactively whenever building a .docx, .pdf, or .pptx deliverable for CraftedWell, since those should default to this look rather than generic styling. Covers: hex color palette, Georgia/Arial typography rules, logo usage (primary/horizontal/reversed), slide layout templates, table and chart styling, and accessibility contrast rules.
---

# CraftedWell Brand

CraftedWell's visual identity centers on three pillars: **Artisanal Quality**, **Warm & Inviting**, and **Simple Elegance**. In practice that means warm chocolate/caramel tones, serif headings paired with clean sans-serif body text, generous white space, and no harsh or saturated colors. Tagline: *"Crafted with care, savored with joy."*

Everything below is a cheat sheet. For the complete spec (full tables, every layout variant, accessibility ratios), read [references/brand-guide.md](references/brand-guide.md) before producing a deliverable — don't guess at values that are already defined there.

## Quick-reference palette

| Role | Color | Hex |
|------|-------|-----|
| Headings / primary accent | Chocolate | `#5A2C10` |
| Body text / dark backgrounds | Dark Chocolate | `#3D2314` |
| Secondary text | Cocoa | `#8B4A24` |
| Highlights | Caramel | `#C07F43` |
| Premium accents | Soft Gold | `#D4A45A` |
| Card/section background | Cream | `#FDF8F3` |
| Page background | White | `#FFFFFF` |
| Positive / negative | Forest `#5A7A4A` / Terracotta `#B85C38` |

Chart series should cycle through Chocolate → Cocoa → Caramel → Soft Gold → Dark Chocolate, in that order.

## Typography

- **Georgia (serif, bold)** for all titles, headings, and quotes.
- **Arial** for everything else — body text, captions, labels, table content.
- Never swap these: Georgia signals craftsmanship, Arial keeps it readable at small sizes.

## Logos

Three logo files ship in [assets/logos/](assets/logos/): `primary.png`, `horizontal.png`, `reversed.png`. Copy the needed file(s) into the output when building a doc or deck rather than recreating the mark.

- Use **primary** on white/light backgrounds.
- Use **horizontal** in headers and footers (title slides, document headers).
- Use **reversed** only on Dark Chocolate backgrounds (section dividers, closing slides) — it's a cream tone, not pure white.
- Leave clear space around the logo equal to the height of the "C" mark, never stretch or distort it, and never place it over busy photography.

## Applying this to a deliverable

1. **Word/PDF documents** — use the `docx` or `pdf` skill for mechanics, but set fonts/colors/margins per the Document Styles table in the reference file (1" margins, Letter size, Georgia Bold titles in Chocolate, Arial 11pt body in Dark Chocolate). Put the horizontal logo in the header, tagline or doc title in the footer.
2. **Presentations** — use the `pptx` skill for mechanics, but follow the Slide Layouts table in the reference file for which background/logo/accent combination each layout type uses (Title, Section Divider, Content, Two Column, Data & Charts, Quote, Three Cards, Closing).
3. **Tables** — Chocolate header row with white text, alternating White/Cream body rows, 1pt Border-color horizontal rules only, numbers right-aligned.
4. **Accessibility** — Dark Chocolate and Chocolate are safe for text on White/Cream (12:1 and 9:1 contrast). Caramel and Soft Gold are decorative/large-text only — never use them for body copy, and never use color alone to convey status (pair with a label or icon).
5. **Photography, if any** — warm, natural lighting, rounded corners (6–8px). Avoid cold/blue-toned images, heavy shadows, or 3D effects.
6. **Voice** — warm, approachable, concise; avoid jargon and excessive punctuation in any copy you write.

When in doubt about a specific value (exact pt size, a layout's exact element positions, a color not listed above), check [references/brand-guide.md](references/brand-guide.md) rather than approximating.
