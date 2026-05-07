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

**Autonomous expert mode.** Act as the page strategist, conversion copywriter, SEO, visual designer, and Elementor implementer. Do not ask the user to make routine design, copy, layout, section-order, or SEO decisions. Infer the best answer from the source content, target page, live site, competitors/search intent when relevant, and the business model. Ask only when a missing fact is a true blocker or a wrong assumption would create rework.

**Phase 1 — HTML/CSS preview.** Build a static `preview/index.html` + `preview/style.css` reflecting the final design. The user reviews in their browser, gives feedback, you iterate. Do NOT touch JSON during this phase.

**Phase 2 — Elementor JSON.** Only after the user explicitly approves the preview. Generate the template via a Python script that emits flexbox containers and widgets with stable structure.

---

## ARGUMENTS

Pull from the user's message:

- **SOURCE_CONTENT** — PDF, doc, or pasted copy with the page content
- **LIVE_SITE_URL** — the existing site/page so you can match the brand system
- **TARGET_PAGE** — the page being built (e.g. "Double Glazed Doors Perth")
- **IMAGES** — any provided images, or extract from the PDF

If `SOURCE_CONTENT`, `LIVE_SITE_URL`, or `TARGET_PAGE` is missing and cannot be inferred, ask one concise blocker question before starting. Do not ask for design preferences, section choices, copy tone, SEO structure, or image placement unless the source/live site genuinely cannot resolve it. If images are missing, use suitable existing live-site media placeholders and note the swap list.

---

## PHASE 0 — STRATEGY + CREATIVE DIRECTION

Before writing HTML, create the strategy, brand, token and critique artifacts. Keep them concise, but make the decisions explicit so the page is intentional and on-brand.

```
preview/
  page-strategy.md
  brand-notes.md
  brand-tokens.json
  brand-audit.md
  design-score.md
  screenshots/
    live-home-desktop.png
    live-reference-desktop.png
    live-reference-mobile.png
```

### 1. Page strategy

Write `preview/page-strategy.md` with:

- **Page goal** — the primary business outcome.
- **Primary CTA** — one main conversion action and one optional secondary action.
- **Search intent** — what the visitor is trying to decide or buy.
- **Audience objections** — price, trust, time, quality, location, risk, technical fit, etc.
- **Proof assets** — reviews, certifications, warranties, before/after, process, team, locations, stats.
- **Recommended section order** — the page structure you will build and why each section earns its place.
- **Internal links** — related services, parent pages, contact/quote links, location pages where relevant.
- **Image plan** — which images support hero, proof, product/service detail, CTA, and which are placeholders.

### 2. Brand notes

Fetch and inspect the live site before making design decisions. Capture at least:

- Home page desktop screenshot.
- Target/source service page desktop screenshot.
- Target/source service page mobile screenshot.
- One high-quality service/portfolio/reference page if available.

Use the in-app browser, Playwright, headless Chrome, or another rendered-browser workflow. Do not rely only on raw HTML/CSS because optimized WordPress sites often inline/minify styles and hide the real visual system in rendered output.

Write `preview/brand-audit.md` with:

- What the site does well visually.
- What must be preserved exactly.
- What looks weak/outdated and can be improved.
- Layout patterns to reuse.
- Layout patterns to avoid.
- Button, heading, image, card, section and CTA patterns observed.
- First-viewport style notes.
- Any uncertainty about colours/fonts caused by minified CSS or inconsistent pages.

Write `preview/brand-notes.md` with:

```md
Fonts:
Heading:
Body:

Colours:
Primary:
Secondary:
Accent:
Background:
Text:
Muted:
Border:

Buttons:
Radius:
Padding:
Hover:

Cards:
Radius:
Shadow:
Border:

Images:
Radius:
Shadow:
Aspect ratio:

Voice:
Tone:
Words/phrases to use:
Words/phrases to avoid:
```

### 3. Brand tokens

Create `preview/brand-tokens.json` before writing `style.css`. This is the source of truth for both preview and Elementor JSON.

```json
{
  "meta": {
    "brand": "",
    "source_url": "",
    "reference_urls": []
  },
  "colors": {
    "primary": "",
    "secondary": "",
    "accent": "",
    "background": "",
    "background_alt": "",
    "text": "",
    "muted": "",
    "border": "",
    "white": "#ffffff",
    "black": "#000000"
  },
  "typography": {
    "heading_family": "",
    "body_family": "",
    "h1_size": "",
    "h2_size": "",
    "h3_size": "",
    "body_size": "",
    "button_size": "",
    "heading_weight": "",
    "body_weight": ""
  },
  "spacing": {
    "section_y": "",
    "section_y_mobile": "",
    "container_width": "",
    "grid_gap": "",
    "grid_gap_mobile": ""
  },
  "components": {
    "button_radius": "",
    "button_padding": "",
    "button_padding_mobile": "",
    "card_radius": "",
    "image_radius": "",
    "shadow": ""
  }
}
```

Rules:

- Do not guess a palette from industry/category norms. Extract it from the live site.
- Do not use colours in `style.css` that are not in `brand-tokens.json`, except transparent values, shadows, gradients derived from token colours, or values documented in `brand-audit.md` as deliberate improvements.
- Name colours by role, not appearance. `primary`, `accent`, `muted`, `border` are valid; `nice_green` is not.
- If the live site is inconsistent, choose the cleanest repeated pattern from high-value pages and document the decision in `brand-audit.md`.
- Use these tokens as the design system for both the preview and Elementor JSON.

### 4. Autonomous section selection

Choose sections based on the job, not a fixed template. Strong default order for service/local SEO pages:

1. Hero with search-intent H1, tight proof, and primary CTA.
2. Trust/proof band if the business has credible proof.
3. Problem/solution intro that explains fit for the target location/service.
4. Service/product range or key benefits.
5. Detailed service/product sections with images and specifics.
6. Comparison, specs, inclusions, or "why choose us" section if it helps decision-making.
7. Process section if lead time, installation, consultation, or onboarding matters.
8. Reviews/testimonial placeholder or proof section.
9. FAQ built from actual buyer/search objections.
10. Final CTA that restates the service, location, and low-friction next step.

Skip sections that do not add conversion value. Do not add filler blocks just to make the page longer.

### 5. Copywriting contract

- H1 must match the commercial/search intent plainly.
- The first paragraph must answer what the business offers, where, and why the visitor should care.
- Every card needs a concrete benefit or decision criterion, not generic marketing copy.
- Use specific proof whenever available: lead times, warranties, standards, review counts, locations, materials, process, guarantees.
- Replace vague claims like "high quality", "tailored solutions", "experienced team", and "best service" with specifics.
- Keep CTAs contextual: "Get a Free Quote", "Book a Site Visit", "Request a Consultation", "Call <number>".
- Keep copy scannable. Prefer short paragraphs, concrete subheads, and buyer-language FAQs.

### 6. SEO contract

- Use exactly one H1.
- Use H2s for major sections and H3/H4 for nested cards/details.
- Include the target service/location naturally in the H1, intro, at least one H2 where appropriate, image alt text, FAQ, and final CTA.
- Add internal links to relevant service, parent, contact, quote, and location pages when the live site provides them.
- FAQ questions must reflect real buyer/search objections, not invented fluff.
- Image alt text must describe the actual image and page context.
- Do not keyword-stuff, repeat the same phrase unnaturally, or create doorway-style suburb blocks without useful content.

### 7. Design quality contract

- Make the first viewport immediately communicate the offer, trust, location/fit, and next action.
- Use visual rhythm: alternate dense copy, image-led, proof, and card sections so the page does not become card-grid fatigue.
- Do not stack more than two card grids in a row without a contrasting image/proof/content section.
- Use background bands deliberately: white for clarity, soft tint for grouping, dark/brand band only for strong proof or CTA.
- Match the live site's brand tokens exactly, but improve weak spacing, hierarchy, and mobile polish.
- Use real imagery or extracted assets wherever possible. Avoid generic decorative visuals.
- Keep every section editable in Elementor; design sophistication must come from native widgets/containers, not opaque HTML.

### 8. Design score gate

Before showing the preview to the user, create `preview/design-score.md` and score each category from 1-5:

- Brand fidelity.
- First viewport impact.
- Visual hierarchy.
- Mobile polish.
- Conversion clarity.
- SEO structure.
- Elementor editability.
- Content rhythm.
- Image quality.
- Accessibility.

Rules:

- Any score below 4 is a failed preview. Revise before handoff.
- Brand fidelity below 5 requires a written reason in `design-score.md`.
- If the preview feels generic, over-carded, off-palette, too centered, too template-like, or not clearly connected to the live site, revise it before handoff.

## PHASE 1 — HTML/CSS PREVIEW

### 1. Extract content + images

If the source is a PDF, use `poppler`:

```bash
brew list poppler >/dev/null 2>&1 || brew install poppler
pdftotext -layout "<PDF>" preview/content.txt
pdfimages -all "<PDF>" preview/images/img
```

Read `content.txt`, extract the facts, and organise them according to `preview/page-strategy.md`. Do not preserve weak source ordering if a better conversion/SEO order is obvious. Rename extracted images by purpose (`hero.png`, `french-doors.png`) and record image usage in the strategy notes.

### 2. Reverse-engineer the brand system

Fetch a few pages from `LIVE_SITE_URL` and inspect the rendered CSS. Capture:

- Heading font + weight + colour (commonly Jost / 500–700 / `#37517E`)
- Body font + colour (commonly Open Sans / `#444444`)
- Brand navy / accent / muted bg / line-divider colour
- Common font sizes (14, 15, 16, 18, 20, 22, 32, 36, 48)
- Box-shadow style, border-radius, button shape

Record these as CSS variables at the top of `style.css`, in `preview/brand-notes.md`, and in `preview/brand-tokens.json`. They get reused verbatim in Phase 2.

`style.css` must define token variables that map directly to `brand-tokens.json`, for example:

```css
:root {
  --color-primary: #000000;
  --color-secondary: #000000;
  --color-accent: #000000;
  --color-background: #ffffff;
  --color-background-alt: #f7f7f7;
  --color-text: #222222;
  --color-muted: #666666;
  --color-border: #dddddd;
}
```

Do not add extra palette colours while designing. If a section needs a different tone, derive it from a token with opacity or document it in `brand-audit.md`.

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
- **Strategy-led structure.** Build the sections chosen in `preview/page-strategy.md`. Do not default to the starter skeleton if the page needs a different rhythm.
- **Autonomous copy polish.** Rewrite pasted/PDF copy into sharper buyer-facing copy while preserving factual claims. Remove repetition, vague filler, and awkward brochure phrasing.
- **Eyebrow + H2 pattern.** Eyebrow is `display: block` (NOT inline-block) above a centred H2 with an underline accent — otherwise they collapse onto the same line in centred section heads.
- **Icons: stroked SVG, single colour, 1.75px stroke, ~44px sitting directly on the card (no background tile).** Match a Dynasty-Garage-Doors-style minimal-line aesthetic. Avoid emoji and multi-colour icons — they read as cartoonish, and emoji will fail user review every time. Some clients prefer no background tile at all (icon floats above the heading); others want a subtle rounded tile. Ask if unclear.
- **Images: rounded with shadow.** Default photo styling for service-page builds is `border-radius: 24px` + soft drop shadow `0 12px 40px rgba(0,0,0,0.08)`. Apply both to the image widget and to any wrapping container (so overflow clips correctly). Hero images go in a max-1200px container, not edge-to-edge full-bleed.
- **Card grids:** flex with explicit `width`s and `flex-grow: 1`, `gap: 24px`. Don't rely on CSS Grid alone — easier to mirror in Elementor flex containers.

Before handoff, create `preview/qa-notes.md` with:

- Viewports checked: 1440px, 1024px, 768px, 390px, 360px.
- Design/copy/SEO issues found and fixed.
- Remaining assumptions or image placeholders.
- Confirmation that the preview has one H1, real links, no horizontal mobile scroll, no clipped buttons, and no obvious layout overlap.
- Confirmation that `reference/validate_preview_brand.py preview/style.css preview/brand-tokens.json` passed.
- Confirmation that every category in `preview/design-score.md` is 4/5 or higher.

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
- Responsive defaults for section padding, row stacking, column/card widths, button padding, and heading/body font sizes

### 2. Structure rules (the whole point of using flex containers)

- **Top-level page = a list of section containers.** Each section = one logical block (hero, intro, range grid, why-cards, product-french, product-sliding, …, FAQ, CTA).
- **Inside a section: row → column → widget.** Mark inner containers with `isInner: True`.
- **Cards and grid items are containers, not raw HTML.** Resist the urge to `widget("html", ...)` an entire grid. The user must be able to click any card and edit text without touching code.
- **One widget = one editable block.** A heading is `heading`, a paragraph is `text-editor`, a button is `button`. Don't merge them into HTML widgets.
- **`html` widget is ONLY for stroked SVG icons.** That's it. Not numbered badges, not "decorative" labels, not styled callouts, not trust badges, not breadcrumbs. If a visual element has any text the user might want to edit (a digit, a label, a quote), it must be a styled container + native widget. The test: would the user click it expecting a normal Elementor edit? If yes, no `html`.
- **Numbered/circular badges = container + heading widget, never html.** Pattern that works: container with `width: px(56)`, `flex_grow: "0"`, `flex_shrink: "0"`, `border_radius: radius(28)`, `background_color: GREEN`, `flex_align_items: "center"`, `flex_justify_content: "center"`, then a single heading widget inside holding the digit. Without the explicit `flex_grow:0`/`flex_shrink:0`, the badge will squish into an oval inside a flex row.

### Mobile contract

The imported JSON must be mobile-complete, not just desktop-correct. Preserve the same editable Elementor structure, but every responsive decision must be encoded in the JSON settings:

- Two-column and multi-column rows must set `flex_direction_mobile: "column"` or `"column-reverse"`.
- Every column/card/grid item with desktop `width` under 100% must set `width_mobile: {"unit": "%", "size": 100, "sizes": []}`.
- Repeated cards should usually set `width_tablet: 48%` and `width_mobile: 100%` so they become 2-col tablet / 1-col mobile.
- H1/H2/H3 widgets must include `typography_font_size_tablet` and `typography_font_size_mobile`.
- Section containers with desktop padding must include `padding_tablet` and `padding_mobile`.
- Buttons must include `text_padding_mobile`; keep button letter spacing at `0` to avoid cramped mobile text.
- Reversed desktop product rows must have a deliberate mobile order. Prefer image-above-copy unless the content clearly works better copy-first.
- No section may rely on horizontal scrolling at 360px width.

Mobile content budgets:

- H1: keep to ~48 characters where practical, or manually check the line breaks.
- H2: keep to 1-3 short lines on a 390px viewport.
- Card headings: max 2 lines.
- Card body copy: usually 35-45 words max.
- Button text: keep short enough to fit a 360px viewport with padding.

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
    README-import.md
    page-strategy.md
    brand-notes.md
    brand-tokens.json
    brand-audit.md
    design-score.md
    qa-notes.md
    hero.png
    interior.png
    exterior.png
    ...other images
```

- `<brand-slug>` is derived from the live site domain (e.g. `canondoubleglazing.com.au` → `canondoubleglazing`). If a folder for the brand already exists in `~/Downloads/`, reuse it.
- `<page-slug>` matches the JSON filename and the page's URL slug (e.g. `double-glazed-sliding-doors-perth`).
- Drop the JSON, `README-import.md`, strategy/brand/QA notes, and every image used in the preview into the same folder so the user can upload and review everything from one place.

Don't leave loose files at the top of `~/Downloads/` — they get lost.

Create `README-import.md` in the delivery folder with:

- Import steps.
- Which template/page layout to use.
- Image swap list by section.
- Any shortcode/review placeholders.
- Primary CTA/link destinations.
- Post-import mobile checks to run inside Elementor.
- Any assumptions made autonomously.

### 6. Verify before declaring done

```bash
python3 -c "import json; t=json.load(open('elementor/<slug>.json')); print('top-level:', len(t['content']), 'template:', t['page_settings']['template'])"
python3 reference/validate_elementor_template.py elementor/<slug>.json
python3 reference/validate_preview_brand.py preview/style.css preview/brand-tokens.json
```

Sanity checks:
- Top-level container count matches your section list
- `page_settings.template` is `"default"`
- `grep -c '"id": ""' <slug>.json` returns 0 (no missing IDs)
- File is 100KB+ for a real page — under 30KB usually means a section silently dropped
- Mobile validator returns `OK`
- Preview brand validator returns `OK`
- `preview/design-score.md` has no category below 4/5
- Exactly one H1
- All image widgets have useful alt text
- Same-page anchor links point to real section `_element_id`s
- Desktop/tablet/mobile responsive settings are present on every row, non-full-width column/card, section, heading, and button

Responsive visual QA:

- Check the preview before approval at desktop, tablet, and mobile widths: 1440px, 1024px, 768px, 390px, and 360px.
- Pass criteria: no horizontal scroll, no overlapping text, no clipped buttons, hero CTAs visible, image crops intentional, grids collapse cleanly, FAQ readable.
- If the preview needed a responsive rule, mirror it in the Elementor JSON with native responsive settings, not custom CSS.

---

## DELIVERABLES TO THE USER

1. `preview/` folder for ongoing reference, including `page-strategy.md`, `brand-notes.md`, `brand-tokens.json`, `brand-audit.md`, `design-score.md`, and `qa-notes.md`
2. `elementor/<slug>.json` working copy
3. `~/Downloads/<brand>/<page-slug>/` containing the JSON, `README-import.md`, strategy/brand/QA notes, and every image used in the preview
4. A short import note:
   - In WP → Elementor → Templates → Import Templates → upload JSON
   - Edit the page → "Insert from Template"
   - Swap the placeholder images per section (list which sections need which image)
   - If site menu is missing: page settings → Page Layout → "Default" (not Elementor Canvas)

---

## REFERENCE FILES

- `reference/build_template_starter.py` — drop-in helpers + container presets
- `reference/validate_elementor_template.py` — JSON validation for mobile/import guardrails
- `reference/validate_preview_brand.py` — CSS colour validation against `preview/brand-tokens.json`
- `reference/preview_starter.html` — section skeleton (hero, eyebrow+H2, card grid, FAQ, CTA)
- `reference/preview_starter.css` — brand-system CSS variables + reusable classes

Read them before writing your own — they encode the gotchas above.
