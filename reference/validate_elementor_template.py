#!/usr/bin/env python3
"""
Validate an Elementor flex-container template before delivery.

Usage:
  python3 validate_elementor_template.py elementor/page.json
"""

import json
import re
import sys
from pathlib import Path


def pct_size(value):
    if isinstance(value, dict) and value.get("unit") == "%":
        return value.get("size")
    return None


def text_from_html(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html or "")).strip()


def walk(elements, path="content"):
    for index, element in enumerate(elements or []):
        current = f"{path}.{index}:{element.get('elType', '?')}:{element.get('widgetType', '')}"
        yield current, element
        yield from walk(element.get("elements", []), current)


def main():
    if len(sys.argv) != 2:
        print("Usage: validate_elementor_template.py <template.json>", file=sys.stderr)
        return 2

    template_path = Path(sys.argv[1])
    template = json.loads(template_path.read_text())
    errors = []
    warnings = []
    seen_ids = set()
    h1_count = 0
    anchors = set()
    anchor_links = []

    if template.get("page_settings", {}).get("template") != "default":
        errors.append("page_settings.template must be 'default'")

    for path, element in walk(template.get("content", [])):
        element_id = element.get("id")
        settings = element.get("settings", {})
        el_type = element.get("elType")
        widget_type = element.get("widgetType")

        if not element_id:
            errors.append(f"{path}: missing id")
        elif element_id in seen_ids:
            errors.append(f"{path}: duplicate id {element_id}")
        seen_ids.add(element_id)

        if settings.get("_element_id"):
            anchors.add(settings["_element_id"])

        if el_type == "container":
            width = pct_size(settings.get("width"))
            mobile_width = pct_size(settings.get("width_mobile"))
            if width is not None and width < 100 and mobile_width != 100:
                errors.append(f"{path}: desktop width {width}% requires width_mobile 100%")

            if settings.get("flex_direction") == "row" and settings.get("flex_wrap") != "wrap":
                mobile_direction = settings.get("flex_direction_mobile")
                if mobile_direction not in {"column", "column-reverse"}:
                    errors.append(f"{path}: row container must define mobile column stacking")

            if settings.get("padding") and not settings.get("padding_mobile"):
                warnings.append(f"{path}: has desktop padding but no padding_mobile")

        if el_type == "widget":
            if widget_type == "heading":
                tag = settings.get("header_size")
                size = settings.get("typography_font_size", {}).get("size", 0)
                if tag == "h1":
                    h1_count += 1
                if tag in {"h1", "h2", "h3"} and size >= 20:
                    if not settings.get("typography_font_size_mobile"):
                        errors.append(f"{path}: {tag} missing typography_font_size_mobile")

            if widget_type == "text-editor":
                if settings.get("typography_font_size") and not settings.get("typography_font_size_mobile"):
                    warnings.append(f"{path}: text-editor missing typography_font_size_mobile")

            if widget_type == "button":
                link = settings.get("link", {}).get("url")
                if link == "#":
                    errors.append(f"{path}: button link is placeholder #")
                elif isinstance(link, str) and link.startswith("#"):
                    anchor_links.append((path, link[1:]))
                if not settings.get("text_padding_mobile"):
                    errors.append(f"{path}: button missing text_padding_mobile")

            if widget_type == "image":
                alt = settings.get("image", {}).get("alt", "")
                if not alt.strip():
                    warnings.append(f"{path}: image missing alt text")

            if widget_type == "html":
                html = settings.get("html", "")
                visible_text = text_from_html(html)
                allowed_placeholder = "shortcode" in html.lower() or "reviews" in html.lower()
                if "<svg" not in html.lower() and visible_text and not allowed_placeholder:
                    errors.append(f"{path}: html widget appears to contain editable text")

    if h1_count != 1:
        errors.append(f"template must contain exactly one H1, found {h1_count}")

    for path, anchor in anchor_links:
        if anchor not in anchors:
            errors.append(f"{path}: anchor link #{anchor} has no matching container _element_id")

    for warning in warnings:
        print(f"WARN: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1

    print(f"OK: {template_path} passed mobile/import validation with {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
