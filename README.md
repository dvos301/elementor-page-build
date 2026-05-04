# elementor-page-build

A Claude Code skill for converting source content (PDF / brief / copy doc) into a production-ready WordPress + Elementor Pro page template.

## What it does

Two-phase workflow:

1. **Preview phase** — Builds a static HTML/CSS preview that mirrors the live site's brand system. User reviews in the browser and iterates with Claude until approved.
2. **JSON phase** — Once approved, generates an Elementor Pro template JSON using flexbox containers (not legacy sections) so every block is independently editable in the Elementor editor.

## Trigger phrases

- "build an Elementor page"
- "create an Elementor template"
- "convert this content to Elementor"
- "make a JSON for Elementor"
- Or hand it a content PDF/brief and a live site URL to match

## Install

Drop into your Claude Code skills directory:

```bash
git clone git@github.com:dvos301/elementor-page-build.git ~/.claude/skills/elementor-page-build
```

The skill is auto-discovered by Claude Code on next session.

## Files

- `SKILL.md` — full skill definition + structure rules + gotchas
- `reference/build_template_starter.py` — Python helper library for generating Elementor JSON (containers, widgets, settings presets)

## Battle-tested rules baked in

- HTML widget is for stroked SVG icons ONLY — never numbered badges or visual blocks
- Even grids only (`card_count % cols == 0`)
- Page template must be `default`, never `elementor_canvas` (#1 footgun)
- Numbered/circular badges = container + heading widget pattern (with explicit `flex_grow:0`/`flex_shrink:0`)
- Reviews/testimonials = equal-width cards with `align_items: stretch`
- Images rounded with shadow as default photo styling

See `SKILL.md` for the complete decision tree.

