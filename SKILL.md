---
name: elementor-page-build
version: "1.0.0"
description: >
  Build a WordPress + Elementor Pro page from source content (PDF, brief, or copy doc).
  Two-phase workflow: (1) generate a static HTML/CSS preview the user can review and
  iterate on with you, (2) once approved, convert to an Elementor Pro template JSON
  using flexbox containers (not legacy sections) so every block is independently editable
  in the Elementor editor. Captures the brand system from the live site, uses real links,
  and outputs a JSON ready for "Import Template". Use when the user asks to "build an
  Elementor page", "create an Elementor template", "convert this content to Elementor",
  "make a JSON for Elementor", or hands you a content PDF/brief and a live site to match.
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - WebFetch
metadata:
  triggers:
    - "elementor page"
    - "elementor json"
    - "elementor template"
    - "build this page in elementor"
    - "convert to elementor"
---

# Elementor Page Build

Two-phase workflow for shipping a polished Elementor Pro page from source content.

**Phase 1 — HTML/CSS preview.** Build a static `preview/index.html` + `preview/style.css` reflecting the final design. The user reviews in their browser, gives feedback, you iterate. Do NOT touch JSON during this phase.

**Phase 2 — Elementor JSON.** Only after the user explicitly approves the preview. Generate the template via a Python script that emits flexbox containers and widgets with stable structure.

---

## ARGUMENTS

Pull from the user's message:

- **SOURCE_CONTENT** — PDF, doc, or pasted copy with the page content
- **LIVE_SITE_URL** — the existing site/page so you can match the brand system
- **TARGET_PAGE** — the page being built (e.g. "Double Glazed Doors Perth")
- **IMAGES** — any provided images, or extract from the PDF

If any of these are missing, ask before starting Phase 1.

---

## PHASE 1 — HTML/CSS PREVIEW

### 1. Extract content + images

If the source is a PDF, use `poppler`:

```bash
brew list poppler >/dev/null 2>&1 || brew install poppler
pdftotext -layout "<PDF>" preview/content.txt
pdfimages -all "<PDF>" preview/images/img
```

Read `content.txt`, organise into sections (hero, intro, feature grid, product detail blocks, process, FAQ, CTA, etc.). Rename extracted images by purpose (`hero.png`, `french-doors.png`).

### 2. Reverse-engineer the brand system

Fetch a few pages from `LIVE_SITE_URL` and inspect the rendered CSS. Capture:

- Heading font + weight + colour (commonly Jost / 500–700 / `#37517E`)
- Body font + colour (commonly Open Sans / `#444444`)
- Brand navy / accent / muted bg / line-divider colour
- Common font sizes (14, 15, 16, 18, 20, 22, 32, 36, 48)
- Box-shadow style, border-radius, button shape

Record these as CSS variables at the top of `style.css`. Write them down — they get reused verbatim in Phase 2.

### 3. Build the preview

```
preview/
  index.html   # NO header/footer — just the page sections
  style.css
  images/
```

Conventions that have worked:

- **No site nav/footer in the preview.** The live theme provides those; the user wants to focus on the page body.
- **Real links from the start.** Quote/Contact CTAs → real contact URL. Phone numbers → `tel:` href. Never `href="#"`.
- **Eyebrow + H2 pattern.** Eyebrow is `display: block` (NOT inline-block) above a centred H2 with an underline accent — otherwise they collapse onto the same line in centred section heads.
- **Icons: stroked SVG, single colour, 1.75px stroke, ~44px sitting directly on the card (no background tile).** Match a Dynasty-Garage-Doors-style minimal-line aesthetic. Avoid emoji and multi-colour icons — they read as cartoonish, and emoji will fail user review every time. Some clients prefer no background tile at all (icon floats above the heading); others want a subtle rounded tile. Ask if unclear.
- **Images: rounded with shadow.** Default photo styling for service-page builds is `border-radius: 24px` + soft drop shadow `0 12px 40px rgba(0,0,0,0.08)`. Apply both to the image widget and to any wrapping container (so overflow clips correctly). Hero images go in a max-1200px container, not edge-to-edge full-bleed.
- **Card grids:** flex with explicit `width`s and `flex-grow: 1`, `gap: 24px`. Don't rely on CSS Grid alone — easier to mirror in Elementor flex containers.

### 4. Hand off and iterate

Tell the user where the preview is and how to open it (`open preview/index.html`). Then **stop and wait** for feedback. Common iterations seen on past jobs:

- "Sizing in title seems weird" → tighten H2 line-height, add eyebrow margin-bottom
- "Icons too animated" → swap emoji for stroked SVG
- "Don't like this section" → redesign with eyebrow + 2-col copy + stats card
- "Use real links" → replace any placeholder `#`

**Do not move to Phase 2 until the user says "looks good", "approved", or "let's turn it into JSON".**

---

## PHASE 2 — ELEMENTOR JSON

### 1. Set up the generator

Create `elementor/build_template.py`. **Always use a Python generator** — never hand-write the JSON. It's too long and the IDs need to be unique.

Copy the helper library from `reference/build_template_starter.py` (in this skill) as the foundation. It provides:

- `nid()` — 7-char hex IDs (Elementor convention)
- `container(children, settings, inner)`, `widget(type, settings)`
- `heading()`, `paragraph()`, `button()`, `image()`, `svg_icon()`, `eyebrow()`, `divider()`, `spacer()`
- `SECTION()`, `ROW()`, `COLUMN()`, `GRID()`, `CARD()` container preset lambdas
- `spacing()`, `typography()`, `px()` value helpers

### 2. Structure rules (the whole point of using flex containers)

- **Top-level page = a list of section containers.** Each section = one logical block (hero, intro, range grid, why-cards, product-french, product-sliding, …, FAQ, CTA).
- **Inside a section: row → column → widget.** Mark inner containers with `isInner: True`.
- **Cards and grid items are containers, not raw HTML.** Resist the urge to `widget("html", ...)` an entire grid. The user must be able to click any card and edit text without touching code.
- **One widget = one editable block.** A heading is `heading`, a paragraph is `text-editor`, a button is `button`. Don't merge them into HTML widgets.
- **`html` widget is ONLY for stroked SVG icons.** That's it. Not numbered badges, not "decorative" labels, not styled callouts, not trust badges, not breadcrumbs. If a visual element has any text the user might want to edit (a digit, a label, a quote), it must be a styled container + native widget. The test: would the user click it expecting a normal Elementor edit? If yes, no `html`.
- **Numbered/circular badges = container + heading widget, never html.** Pattern that works: container with `width: px(56)`, `flex_grow: "0"`, `flex_shrink: "0"`, `border_radius: radius(28)`, `background_color: GREEN`, `flex_align_items: "center"`, `flex_justify_content: "center"`, then a single heading widget inside holding the digit. Without the explicit `flex_grow:0`/`flex_shrink:0`, the badge will squish into an oval inside a flex row.

### Even grids only

`card_count % cols == 0`. Never ship 7 cards in a 2-col grid (the orphan in the last row is the user's first complaint every time). When the natural count is odd, either:
- consolidate two related items into one,
- split one item into two, or
- redesign the grid to a column count that divides cleanly.

Apply the same rule to pricing factors, pool/product types, process steps, why-choose lists. Check before shipping.

### Reviews / testimonial blocks

Default to N equal-width columns with `align_items: stretch` so cards stretch to the tallest one's height. All cards use the same internal structure (stars + name + source + quote). Resist promoting one to a featured wider/italic style — users almost always come back asking for them to be uniform.

If the user has a reviews shortcode/plugin, leave a clearly-marked placeholder section with a dashed-border html widget and stop there — don't hand-author N testimonials. They'll replace the whole block with a Shortcode widget anyway.

### Hero variations

Some clients (e.g. landscapeswa.com.au) explicitly do not want the dark "PAGE NAME" overlay tab on the hero image even though their reference page has one. The breadcrumb says it; the label is redundant clutter. When in doubt, ship the hero as just a rounded image with no overlay and let the user ask for the label if they want it.

### 3. Page settings — the gotchas

```python
"page_settings": {
    "template": "default",   # NOT "elementor_canvas" — canvas hides the theme nav/footer
    "background_background": "classic",
    "background_color": BRAND["bg"],
    "system_colors": [...],
    "system_typography": [...],
}
```

`elementor_canvas` is the #1 footgun: the page imports fine but loads with no site menu and no footer, and the user thinks something is broken. Always default to `"default"`.

### 4. Images

The user almost certainly hasn't uploaded the new images to WP yet. **Don't fail the import on missing media** — point every image widget at a known-existing URL on the site (a placeholder image from their media library) and tell the user which sections to swap. After import they'll re-upload via Elementor's image picker per widget.

### 5. Top-level wrapper

```python
template = {
    "version": "0.4",
    "title": "<Page title> — <Brand>",
    "type": "page",
    "content": page_content,           # list of top-level containers
    "page_settings": { ... },
}
```

Write to `elementor/<slug>.json`, then deliver to a per-page folder under the brand directory in Downloads:

```
~/Downloads/<brand-slug>/<page-slug>/
    <page-slug>.json
    hero.png
    interior.png
    exterior.png
    ...other images
```

- `<brand-slug>` is derived from the live site domain (e.g. `canondoubleglazing.com.au` → `canondoubleglazing`). If a folder for the brand already exists in `~/Downloads/`, reuse it.
- `<page-slug>` matches the JSON filename and the page's URL slug (e.g. `double-glazed-sliding-doors-perth`).
- Drop the JSON and every image used in the preview into the same folder so the user can upload everything from one place.

Don't leave loose files at the top of `~/Downloads/` — they get lost.

### 6. Verify before declaring done

```bash
python3 -c "import json; t=json.load(open('elementor/<slug>.json')); print('top-level:', len(t['content']), 'template:', t['page_settings']['template'])"
```

Sanity checks:
- Top-level container count matches your section list
- `page_settings.template` is `"default"`
- `grep -c '"id": ""' <slug>.json` returns 0 (no missing IDs)
- File is 100KB+ for a real page — under 30KB usually means a section silently dropped

---

## DELIVERABLES TO THE USER

1. `preview/` folder for ongoing reference (don't delete — useful for design review)
2. `elementor/<slug>.json` (working copy) and `~/Downloads/<brand>/<page-slug>/` containing the JSON plus every image used in the preview
3. A short import note:
   - In WP → Elementor → Templates → Import Templates → upload JSON
   - Edit the page → "Insert from Template"
   - Swap the placeholder images per section (list which sections need which image)
   - If site menu is missing: page settings → Page Layout → "Default" (not Elementor Canvas)

---

## REFERENCE FILES

- `reference/build_template_starter.py` — drop-in helpers + container presets
- `reference/preview_starter.html` — section skeleton (hero, eyebrow+H2, card grid, FAQ, CTA)
- `reference/preview_starter.css` — brand-system CSS variables + reusable classes

Read them before writing your own — they encode the gotchas above.
