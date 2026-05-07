#!/usr/bin/env python3
"""
Validate preview CSS colour usage against preview/brand-tokens.json.

Usage:
  python3 validate_preview_brand.py preview/style.css preview/brand-tokens.json

Optional documented exceptions:
  Add an "allowed_extra_colors" array to brand-tokens.json for deliberate,
  documented colour additions that are not live-site tokens.
"""

import json
import re
import sys
from pathlib import Path


HEX_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")


def normalize_hex(value):
    value = value.strip().lower()
    if not value.startswith("#"):
        return None
    if len(value) == 4:
        return "#" + "".join(ch * 2 for ch in value[1:])
    if len(value) == 5:
        return "#" + "".join(ch * 2 for ch in value[1:])
    if len(value) == 9 and value.endswith("00"):
        return "transparent"
    if len(value) in {7, 9}:
        return value
    return value


def collect_token_colors(data):
    colors = set()

    def visit(value):
        if isinstance(value, dict):
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)
        elif isinstance(value, str):
            for match in HEX_RE.findall(value):
                normalized = normalize_hex(match)
                if normalized and normalized != "transparent":
                    colors.add(normalized)

    visit(data.get("colors", {}))
    visit(data.get("allowed_extra_colors", []))
    return colors


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def main():
    if len(sys.argv) != 3:
        print("Usage: validate_preview_brand.py <style.css> <brand-tokens.json>", file=sys.stderr)
        return 2

    css_path = Path(sys.argv[1])
    tokens_path = Path(sys.argv[2])
    css = strip_comments(css_path.read_text())
    tokens = json.loads(tokens_path.read_text())

    allowed = collect_token_colors(tokens)
    if not allowed:
        print("ERROR: brand-tokens.json does not define any hex colours under colors")
        return 1

    used = {
        normalized
        for normalized in (normalize_hex(match) for match in HEX_RE.findall(css))
        if normalized and normalized != "transparent"
    }

    unknown = sorted(used - allowed)
    if unknown:
        print("ERROR: CSS uses colours not present in brand-tokens.json:")
        for color in unknown:
            print(f"  {color}")
        print("Add legitimate exceptions to allowed_extra_colors with a note in brand-audit.md, or replace them with tokens.")
        return 1

    print(f"OK: {css_path} uses {len(used)} token-approved hex colour(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
