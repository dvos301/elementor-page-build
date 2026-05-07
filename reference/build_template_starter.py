"""
Build an Elementor Pro page template JSON for the Canon Double Glazing
"Double Glazed Doors Perth" page.

Structure: flexbox containers (not legacy sections). Every content block is
a widget inside a clearly-scoped container so it can be edited independently
in the Elementor editor.

Output: canon-double-glazed-doors.json (ready for Elementor "Import Template")
"""

import json
import secrets
from pathlib import Path

# ---------- helpers ----------

def nid():
    """7-char hex id (Elementor convention)."""
    return secrets.token_hex(4)[:7]

BRAND = {
    "navy":    "#1E407C",
    "heading": "#37517E",
    "text":    "#444444",
    "ink":     "#33373D",
    "muted":   "#343F51",
    "bg":      "#FFFFFF",
    "bg_alt":  "#F6F7F9",
    "line":    "#EAEDF3",
    "accent":  "#F0B429",
}

IMG_PLACEHOLDER = {
    "hero":     "https://canondoubleglazing.com.au/wp-content/uploads/2025/09/canon_double_glazing_05.png",
    "french":   "https://canondoubleglazing.com.au/wp-content/uploads/2025/09/canon_double_glazing_05.png",
    "sliding":  "https://canondoubleglazing.com.au/wp-content/uploads/2025/09/canon_double_glazing_05.png",
    "bifold":   "https://canondoubleglazing.com.au/wp-content/uploads/2025/09/canon_double_glazing_05.png",
    "biparting":"https://canondoubleglazing.com.au/wp-content/uploads/2025/09/canon_double_glazing_05.png",
    "stacker":  "https://canondoubleglazing.com.au/wp-content/uploads/2025/09/canon_double_glazing_05.png",
}

QUOTE_URL = "https://canondoubleglazing.com.au/contact-us/"
PHONE_HREF = "tel:+61892499974"
PHONE_DISPLAY = "(08) 9249 9974"


# ---------- element builders ----------

def container(children, settings=None, inner=False):
    return {
        "id": nid(),
        "elType": "container",
        "settings": settings or {},
        "elements": children,
        "isInner": inner,
    }


def widget(widget_type, settings):
    return {
        "id": nid(),
        "elType": "widget",
        "settings": settings,
        "elements": [],
        "widgetType": widget_type,
    }


def px(n):
    return {"unit": "px", "size": n, "sizes": []}


def spacing(t=0, r=0, b=0, l=0, unit="px", linked=False):
    return {"unit": unit, "top": str(t), "right": str(r), "bottom": str(b),
            "left": str(l), "isLinked": linked}


def responsive_font_sizes(size, tablet=None, mobile=None):
    """Conservative font-size defaults for Elementor tablet/mobile controls."""
    if tablet is None:
        if size >= 44:
            tablet = 40
        elif size >= 34:
            tablet = 32
        elif size >= 28:
            tablet = 26
        elif size >= 22:
            tablet = 21
        else:
            tablet = size
    if mobile is None:
        if size >= 44:
            mobile = 32
        elif size >= 34:
            mobile = 28
        elif size >= 28:
            mobile = 24
        elif size >= 22:
            mobile = 20
        elif size >= 18:
            mobile = 17
        else:
            mobile = size
    return tablet, mobile


def typography(family="Jost", size=16, weight="500", line_height=None,
               letter_spacing=None, tablet_size=None, mobile_size=None):
    tablet_size, mobile_size = responsive_font_sizes(size, tablet_size, mobile_size)
    s = {
        "typography_typography": "custom",
        "typography_font_family": family,
        "typography_font_size": px(size),
        "typography_font_size_tablet": px(tablet_size),
        "typography_font_size_mobile": px(mobile_size),
        "typography_font_weight": weight,
    }
    if line_height:
        s["typography_line_height"] = {"unit": "em", "size": line_height, "sizes": []}
    if letter_spacing is not None:
        s["typography_letter_spacing"] = px(letter_spacing)
    return s


# ---------- widgets ----------

def heading(text, tag="h2", size=36, weight="600", color=None, align=None,
            family="Jost", line_height=1.3, margin_bottom=14,
            tablet_size=None, mobile_size=None, extra=None):
    s = {
        "title": text,
        "header_size": tag,
        "title_color": color or BRAND["heading"],
        **typography(family, size, weight, line_height,
                     tablet_size=tablet_size, mobile_size=mobile_size),
        "_margin": spacing(b=margin_bottom),
        "_margin_mobile": spacing(b=max(8, min(margin_bottom, 16))),
    }
    if align:
        s["align"] = align
    if extra:
        s.update(extra)
    return widget("heading", s)


def eyebrow(text, align="left", color=None):
    return widget("heading", {
        "title": text.upper(),
        "header_size": "div",
        "title_color": color or BRAND["navy"],
        "align": align,
        "align_mobile": "center" if align == "center" else "left",
        **typography("Jost", 14, "700"),
        "typography_letter_spacing": px(2),
        "_margin": spacing(b=14),
        "_margin_mobile": spacing(b=10),
    })


def paragraph(html, color=None, size=16, line_height=1.7, align=None, margin_bottom=16,
              tablet_size=None, mobile_size=None):
    s = {
        "editor": f"<p>{html}</p>",
        "text_color": color or BRAND["text"],
        **typography("Open Sans", size, "400", line_height,
                     tablet_size=tablet_size, mobile_size=mobile_size),
        "_margin": spacing(b=margin_bottom),
        "_margin_mobile": spacing(b=max(8, min(margin_bottom, 14))),
    }
    if align:
        s["align"] = align
        s["align_mobile"] = align
    return widget("text-editor", s)


def button(text, href, variant="primary", size="md", extra=None):
    bg = BRAND["navy"] if variant == "primary" else "rgba(0,0,0,0)"
    color = "#FFFFFF" if variant == "primary" else BRAND["navy"]
    border_color = BRAND["navy"] if variant == "ghost" else "rgba(0,0,0,0)"
    s = {
        "text": text,
        "link": {"url": href, "is_external": "", "nofollow": ""},
        "align": "left",
        "background_color": bg,
        "button_text_color": color,
        "border_border": "solid",
        "border_width": spacing(1, 1, 1, 1, linked=True),
        "border_color": border_color,
        "border_radius": {"unit": "px", "top": "50", "right": "50", "bottom": "50", "left": "50", "isLinked": True},
        "text_padding": spacing(14, 28, 14, 28) if size == "md" else spacing(16, 32, 16, 32),
        "text_padding_mobile": spacing(13, 20, 13, 20),
        **typography("Jost", 15 if size == "md" else 16, "600"),
        "typography_letter_spacing": px(0),
        "hover_animation": "float",
        "button_background_hover_color": BRAND["heading"] if variant == "primary" else BRAND["navy"],
        "button_hover_color": "#FFFFFF",
        "align_mobile": "center",
    }
    if extra:
        s.update(extra)
    return widget("button", s)


def image(src, alt="", width=None, radius=12, shadow=True, extra=None):
    s = {
        "image": {"url": src, "id": "", "alt": alt, "source": "library"},
        "image_size": "full",
        "align": "center",
        "image_border_radius": {"unit": "px", "top": str(radius), "right": str(radius),
                                "bottom": str(radius), "left": str(radius), "isLinked": True},
    }
    if shadow:
        s.update({
            "image_box_shadow_box_shadow_type": "yes",
            "image_box_shadow_box_shadow": {"horizontal": 0, "vertical": 0, "blur": 10, "spread": 0,
                                             "color": "rgba(0,0,0,0.5)"},
        })
    if width:
        s["width"] = px(width)
        s["width_mobile"] = {"unit": "%", "size": 100, "sizes": []}
    if extra:
        s.update(extra)
    return widget("image", s)


def svg_icon(svg_markup, color=None, size=28, bg_color="#EAF1FB", bg_size=56, align="left"):
    """Inline SVG icon with a rounded tile background, built as a short HTML widget."""
    c = color or BRAND["navy"]
    wrap_align = "flex-start" if align == "left" else "center"
    html_src = (
        f'<div style="width:{bg_size}px;height:{bg_size}px;border-radius:12px;'
        f'background:{bg_color};display:flex;align-items:center;justify-content:center;'
        f'color:{c};margin-left:{"0" if align == "left" else "auto"};'
        f'margin-right:{"0" if align == "left" else "auto"};">'
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
        f'{svg_markup}</svg></div>'
    )
    return widget("html", {"html": html_src})


def divider(color=None, weight=1, width=60, align="center", margin_top=0, margin_bottom=24):
    return widget("divider", {
        "color": color or BRAND["heading"],
        "weight": px(weight * 3),
        "width": {"unit": "px", "size": width, "sizes": []},
        "align": align,
        "_margin": spacing(t=margin_top, b=margin_bottom),
    })


def spacer(h=40):
    return widget("spacer", {"space": px(h)})


def chip(text, bg="#FFFFFF"):
    return widget("button", {
        "text": text,
        "link": {"url": "", "is_external": "", "nofollow": ""},
        "button_type": "",
        "size": "sm",
        "align": "left",
        "background_color": bg,
        "button_text_color": BRAND["heading"],
        "border_border": "solid",
        "border_width": spacing(1, 1, 1, 1, linked=True),
        "border_color": BRAND["line"],
        "border_radius": {"unit": "px", "top": "50", "right": "50", "bottom": "50", "left": "50", "isLinked": True},
        "text_padding": spacing(6, 14, 6, 14),
        "text_padding_mobile": spacing(6, 12, 6, 12),
        **typography("Jost", 14, "600"),
        "typography_letter_spacing": px(0),
    })


def chip_list(items, bg="#FFFFFF"):
    return container(settings={
        "content_width": "full",
        "flex_direction": "row",
        "flex_wrap": "wrap",
        "flex_align_items": "flex-start",
        "flex_gap": {"unit": "px", "size": 8, "column": "8", "row": "8"},
        "flex_gap_mobile": {"unit": "px", "size": 8, "column": "8", "row": "8"},
        "_margin": spacing(t=4, b=20),
    }, inner=True, children=[chip(item, bg=bg) for item in items])


# ---------- container settings presets ----------

SECTION = lambda bg=BRAND["bg"], pad_y=80, **kw: {
    "content_width": "boxed",
    "flex_direction": "column",
    "flex_gap": {"unit": "px", "size": 0, "column": "0", "row": "0"},
    "padding": spacing(pad_y, 0, pad_y, 0),
    "padding_tablet": spacing(max(48, int(pad_y * 0.75)), 24, max(48, int(pad_y * 0.75)), 24),
    "padding_mobile": spacing(max(36, int(pad_y * 0.5)), 18, max(36, int(pad_y * 0.5)), 18),
    "background_background": "classic",
    "background_color": bg,
    **kw,
}

ROW = lambda gap=40, align="center", **kw: {
    "content_width": "full",
    "flex_direction": "row",
    "flex_direction_mobile": "column",
    "flex_align_items": align,
    "flex_align_items_mobile": "stretch",
    "flex_gap": {"unit": "px", "size": gap, "column": str(gap), "row": str(gap)},
    "flex_gap_tablet": {"unit": "px", "size": max(24, int(gap * 0.75)), "column": str(max(24, int(gap * 0.75))), "row": str(max(24, int(gap * 0.75)))},
    "flex_gap_mobile": {"unit": "px", "size": max(18, int(gap * 0.5)), "column": str(max(18, int(gap * 0.5))), "row": str(max(18, int(gap * 0.5)))},
    **kw,
}

COLUMN = lambda width=50, gap=16, **kw: {
    "content_width": "full",
    "flex_direction": "column",
    "width": {"unit": "%", "size": width, "sizes": []},
    "width_mobile": {"unit": "%", "size": 100, "sizes": []},
    "flex_gap": {"unit": "px", "size": gap, "column": str(gap), "row": str(gap)},
    "flex_gap_mobile": {"unit": "px", "size": max(10, int(gap * 0.75)), "column": str(max(10, int(gap * 0.75))), "row": str(max(10, int(gap * 0.75)))},
    **kw,
}

GRID = lambda cols=3, gap=24, **kw: {
    "content_width": "full",
    "presets_per_container": "",
    "flex_direction": "row",
    "flex_wrap": "wrap",
    "flex_gap": {"unit": "px", "size": gap, "column": str(gap), "row": str(gap)},
    "flex_gap_tablet": {"unit": "px", "size": max(18, int(gap * 0.8)), "column": str(max(18, int(gap * 0.8))), "row": str(max(18, int(gap * 0.8)))},
    "flex_gap_mobile": {"unit": "px", "size": max(14, int(gap * 0.65)), "column": str(max(14, int(gap * 0.65))), "row": str(max(14, int(gap * 0.65)))},
    **kw,
}

CARD = lambda bg="#FFFFFF", pad=24, radius=12, width=32, **kw: {
    "content_width": "full",
    "flex_direction": "column",
    "width": {"unit": "%", "size": width, "sizes": []},
    "width_tablet": {"unit": "%", "size": 48, "sizes": []},
    "width_mobile": {"unit": "%", "size": 100, "sizes": []},
    "flex_grow": 1,
    "padding": spacing(pad, pad, pad, pad, linked=True),
    "padding_mobile": spacing(max(18, int(pad * 0.75)), max(18, int(pad * 0.75)),
                              max(18, int(pad * 0.75)), max(18, int(pad * 0.75)), linked=True),
    "background_background": "classic",
    "background_color": bg,
    "border_border": "solid",
    "border_width": spacing(1, 1, 1, 1, linked=True),
    "border_color": BRAND["line"],
    "border_radius": {"unit": "px", "top": str(radius), "right": str(radius),
                      "bottom": str(radius), "left": str(radius), "isLinked": True},
    "box_shadow_box_shadow_type": "yes",
    "box_shadow_box_shadow": {"horizontal": 0, "vertical": 0, "blur": 10, "spread": 0,
                              "color": "rgba(0,0,0,0.06)"},
    **kw,
}


# =========================================================
# SECTIONS
# =========================================================

# ---------- 1. HERO ----------
hero = container(
    settings=SECTION(bg=BRAND["bg"], pad_y=90),
    children=[
        container(settings=ROW(gap=60), children=[
            # Left column - copy
            container(settings=COLUMN(width=55, gap=18), children=[
                eyebrow("Perth's double glazing specialists"),
                heading("Double Glazed Doors Perth", tag="h1",
                        size=48, weight="700", line_height=1.15, margin_bottom=16),
                paragraph(
                    "Canon Double Glazing is Perth's specialist manufacturer of double glazed doors — "
                    "French, sliding, bifold, biparting and stacker. Custom made in our Wangara facility "
                    "with a <strong>3-week lead time</strong> and a <strong>best price promise</strong>.",
                    size=18, line_height=1.65, margin_bottom=24
                ),
                widget("icon-list", {
                    "icon_list": [
                        {"text": "Own manufacturing facility in Wangara",
                         "selected_icon": {"value": "fas fa-check", "library": "fa-solid"}, "_id": nid()},
                        {"text": "Custom made to your exact openings",
                         "selected_icon": {"value": "fas fa-check", "library": "fa-solid"}, "_id": nid()},
                        {"text": "Low-E glass & AS1266 safety glass options",
                         "selected_icon": {"value": "fas fa-check", "library": "fa-solid"}, "_id": nid()},
                        {"text": "ROTO FRANK multi-point locking as standard",
                         "selected_icon": {"value": "fas fa-check", "library": "fa-solid"}, "_id": nid()},
                    ],
                    "icon_color": BRAND["navy"],
                    "text_color": BRAND["ink"],
                    "space_between": px(10),
                    **typography("Open Sans", 16, "500"),
                    "_margin": spacing(t=8, b=24),
                }),
                # CTA row
                container(settings=ROW(gap=12, align="flex-start", width={"unit": "%", "size": 100}), inner=True, children=[
                    button("Get a Free Quote", QUOTE_URL, variant="primary"),
                    button(f"Call {PHONE_DISPLAY}", PHONE_HREF, variant="ghost"),
                ]),
            ]),
            # Right column - image
            container(settings=COLUMN(width=45), children=[
                image(IMG_PLACEHOLDER["hero"], alt="Double glazed sliding door in a modern Perth home",
                      radius=16),
            ]),
        ]),
    ],
)


# ---------- 2. INTRO + STATS ----------
intro = container(
    settings=SECTION(bg=BRAND["bg"], pad_y=80),
    children=[
        # Head
        container(settings=COLUMN(width=100, gap=12, **{"flex_align_items": "center"}), children=[
            eyebrow("Manufactured in Perth", align="center"),
            heading("Built in Wangara, Engineered for Western Australia",
                    tag="h2", size=36, weight="600", line_height=1.25,
                    align="center", margin_bottom=8),
            divider(color=BRAND["heading"], weight=1, width=60, align="center", margin_bottom=40),
        ]),
        # 2-column copy
        container(settings=ROW(gap=48, align="flex-start"), children=[
            container(settings=COLUMN(width=50), children=[
                paragraph(
                    "Whether you're upgrading old windows and doors or undertaking a whole-house "
                    "double glazing installation, we manufacture and supply glazed windows and doors "
                    "from our own Wangara facility — meaning competitive pricing, faster turnaround, "
                    "and superior performance from day one.",
                    size=16, line_height=1.75
                ),
            ]),
            container(settings=COLUMN(width=50), children=[
                paragraph(
                    "Every double glazed unit we produce uses two panes of glass separated by an "
                    "insulating air or gas-filled cavity, delivering improved energy efficiency, "
                    "noise reduction, and enhanced security compared to single glazing. For Perth "
                    "homeowners looking to lower energy bills, reduce external noise, and increase "
                    "property value, double glazed doors are one of the most cost-effective home "
                    "improvement projects available.",
                    size=16, line_height=1.75
                ),
            ]),
        ]),
        spacer(40),
        # Stats — 4 cards in a row
        container(settings=GRID(cols=4, gap=0, **{
            "background_background": "classic",
            "background_color": "#FFFFFF",
            "border_border": "solid",
            "border_width": spacing(1, 1, 1, 1, linked=True),
            "border_color": BRAND["line"],
            "border_radius": {"unit": "px", "top": "12", "right": "12", "bottom": "12", "left": "12", "isLinked": True},
            "box_shadow_box_shadow_type": "yes",
            "box_shadow_box_shadow": {"horizontal": 0, "vertical": 0, "blur": 10, "spread": 0,
                                       "color": "rgba(0,0,0,0.08)"},
        }), children=[
            _stat := None,  # placeholder replaced below
        ]),
    ],
)

# Build stats cards
def stat_item(big, small, label, with_left_border=True):
    settings = {
        "content_width": "full",
        "flex_direction": "column",
        "flex_align_items": "center",
        "width": {"unit": "%", "size": 25, "sizes": []},
        "width_tablet": {"unit": "%", "size": 50, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "padding": spacing(32, 24, 32, 24),
        "padding_mobile": spacing(24, 18, 24, 18),
    }
    if with_left_border:
        settings["border_border"] = "solid"
        settings["border_width"] = spacing(0, 0, 0, 1)
        settings["border_color"] = BRAND["line"]
    return container(settings=settings, children=[
        widget("heading", {
            "title": f"{big}<span style='font-size:16px;color:{BRAND['navy']};font-weight:500;margin-left:4px;'>{small}</span>" if small else big,
            "header_size": "div",
            "align": "center",
            "title_color": BRAND["heading"],
            **typography("Jost", 36, "700", 1.1),
            "_margin": spacing(b=8),
        }),
        widget("text-editor", {
            "editor": f"<p>{label}</p>",
            "align": "center",
            "text_color": BRAND["text"],
            **typography("Open Sans", 14, "400", 1.5),
        }),
    ])

# Replace the placeholder children
intro["elements"][-1]["elements"] = [
    stat_item("~3", "weeks", "Custom manufacturing lead time", with_left_border=False),
    stat_item("5", "styles", "French, sliding, bifold, biparting, stacker"),
    stat_item("AS1266", "", "Australian Safety Glass standards"),
    stat_item("4.5★", "/ 32", "Verified customer reviews"),
]


# ---------- 3. DOOR RANGE ----------
def range_card(title, blurb, img_key, anchor):
    return container(settings={
        "content_width": "full",
        "flex_direction": "column",
        "width": {"unit": "%", "size": 32, "sizes": []},
        "width_tablet": {"unit": "%", "size": 48, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "flex_grow": 1,
        "background_background": "classic",
        "background_color": "#FFFFFF",
        "border_border": "solid",
        "border_width": spacing(1, 1, 1, 1, linked=True),
        "border_color": BRAND["line"],
        "border_radius": {"unit": "px", "top": "12", "right": "12", "bottom": "12", "left": "12", "isLinked": True},
        "box_shadow_box_shadow_type": "yes",
        "box_shadow_box_shadow": {"horizontal": 0, "vertical": 0, "blur": 10, "spread": 0, "color": "rgba(0,0,0,0.06)"},
        "overflow": "hidden",
    }, children=[
        widget("image", {
            "image": {"url": IMG_PLACEHOLDER[img_key], "id": "", "alt": title, "source": "library"},
            "image_size": "full",
        }),
        container(settings={
                "content_width": "full",
                "flex_direction": "column",
                "padding": spacing(24, 24, 24, 24, linked=True),
                "padding_mobile": spacing(20, 18, 20, 18, linked=True),
                "flex_gap": {"unit": "px", "size": 10, "column": "10", "row": "10"},
        }, inner=True, children=[
            heading(title, tag="h3", size=22, weight="600", color=BRAND["heading"], margin_bottom=4),
            paragraph(blurb, size=15, line_height=1.6, margin_bottom=12),
            widget("button", {
                "text": "Explore →",
                "link": {"url": f"#{anchor}", "is_external": "", "nofollow": ""},
                "button_type": "",
                "size": "sm",
                "background_color": "rgba(0,0,0,0)",
                "button_text_color": BRAND["navy"],
                "border_border": "none",
                "text_padding": spacing(0, 0, 0, 0),
                "text_padding_mobile": spacing(0, 0, 0, 0),
                **typography("Jost", 14, "700"),
                "typography_letter_spacing": px(1),
                "text_transform": "uppercase",
                "align": "left",
            }),
        ]),
    ])


def range_cta_card():
    return container(settings={
        "content_width": "full",
        "flex_direction": "column",
        "width": {"unit": "%", "size": 32, "sizes": []},
        "width_tablet": {"unit": "%", "size": 48, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "flex_grow": 1,
        "background_background": "classic",
        "background_color": BRAND["navy"],
        "border_radius": {"unit": "px", "top": "12", "right": "12", "bottom": "12", "left": "12", "isLinked": True},
        "padding": spacing(32, 32, 32, 32, linked=True),
        "padding_mobile": spacing(24, 20, 24, 20),
        "flex_justify_content": "center",
        "flex_gap": {"unit": "px", "size": 12, "column": "12", "row": "12"},
    }, children=[
        heading("Not sure which door?", tag="h3", size=22, weight="600", color="#FFFFFF", margin_bottom=6),
        paragraph(
            "Tell us your opening size and style — we'll recommend the right configuration and send a tailored quote.",
            color="#CFE0F7", size=15, line_height=1.6, margin_bottom=16
        ),
        button("Get a free consultation", QUOTE_URL, variant="primary",
               extra={"background_color": "#FFFFFF", "button_text_color": BRAND["navy"],
                      "button_background_hover_color": BRAND["accent"],
                      "button_hover_color": BRAND["ink"]}),
    ])


range_section = container(
    settings=SECTION(bg=BRAND["bg_alt"], pad_y=80, **{"_element_id": "range"}),
    children=[
        container(settings=COLUMN(width=100, gap=12, **{"flex_align_items": "center"}), children=[
            eyebrow("Our door range", align="center"),
            heading("Double Glazed Doors We Manufacture", tag="h2",
                    size=36, weight="600", align="center", margin_bottom=8),
            divider(color=BRAND["heading"], weight=1, width=60, align="center", margin_bottom=16),
            paragraph("Five custom door styles, all made in Perth and engineered for local conditions.",
                      align="center", size=18, margin_bottom=40),
        ]),
        container(settings=GRID(cols=3, gap=24), children=[
            range_card("French Doors",
                       "Dual-seal 28mm units, ROTO FRANK 5-point locking, optional colonial bars.",
                       "french", "french"),
            range_card("Sliding Doors",
                       "Inline design up to 6m wide. Ciilock rollers rated to 300kg panel weight.",
                       "sliding", "sliding"),
            range_card("Bifold Doors",
                       "100% clear opening. Top-hung, bottom-hung and the preferred Invisifold system.",
                       "bifold", "bifold"),
            range_card("Biparting Doors",
                       "Two panels meeting centrally — wide clear spans without extra wall space.",
                       "biparting", "biparting"),
            range_card("Stacker Doors",
                       "Multiple panels stack behind one another for expansive alfresco openings.",
                       "stacker", "stacker"),
            range_cta_card(),
        ]),
    ],
)


# ---------- 4. WHY ----------
WHY_ICONS = {
    "energy":       '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
    "noise":        '<path d="M11 5 6 9H2v6h4l5 4zM15.54 8.46a5 5 0 0 1 0 7.07M19.07 4.93a10 10 0 0 1 0 14.14"/>',
    "security":     '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "condensation": '<path d="M12 2s6 7 6 12a6 6 0 0 1-12 0c0-5 6-12 6-12z"/>',
    "value":        '<path d="M3 3v18h18"/><path d="M7 15l4-4 4 4 5-6"/>',
    "wa":           '<path d="M12 3 4 6v6c0 5 3.5 9 8 10 4.5-1 8-5 8-10V6l-8-3z"/>',
}

def why_card(icon_key, title, text):
    return container(settings=CARD(bg="#FFFFFF", pad=28), children=[
        svg_icon(WHY_ICONS[icon_key], color=BRAND["navy"], size=28, bg_size=56),
        spacer(16),
        heading(title, tag="h3", size=20, weight="600", margin_bottom=8),
        paragraph(text, size=15, line_height=1.65, margin_bottom=0),
    ])


why_section = container(
    settings=SECTION(bg=BRAND["bg"], pad_y=80),
    children=[
        container(settings=COLUMN(width=100, gap=12, **{"flex_align_items": "center"}), children=[
            eyebrow("Why double glaze in Perth", align="center"),
            heading("Perth's Climate Demands More Than Single Glazing",
                    tag="h2", size=36, weight="600", line_height=1.25,
                    align="center", margin_bottom=8),
            divider(color=BRAND["heading"], weight=1, width=60, align="center", margin_bottom=16),
            paragraph(
                "Hot summers, cool winters, and strong UV exposure mean single glazing "
                "simply doesn't cut it for year-round comfort or energy efficiency.",
                align="center", size=18, margin_bottom=40
            ),
        ]),
        container(settings=GRID(cols=3, gap=20), children=[
            why_card("energy", "Energy Efficiency & Lower Bills",
                     "Two panes with an insulating gap significantly reduce heat transfer — less reliance on heating and cooling, lower energy bills year-round. Low-E glass pushes thermal performance even further."),
            why_card("noise", "Noise Reduction",
                     "For homes near busy roads, flight paths, or neighbours, the insulating cavity delivers meaningful noise reduction compared to single glazing — quieter, more comfortable living spaces."),
            why_card("security", "Enhanced Security",
                     "High-grade locking hardware paired with toughened or laminated safety glass and multi-point mechanisms delivers a level of security older windows and doors simply cannot match."),
            why_card("condensation", "Reduced Condensation",
                     "The insulating cavity keeps the inner pane closer to room temperature, significantly reducing condensation and the moisture issues that come with it in Perth's cooler months."),
            why_card("value", "Increased Property Value",
                     "Energy-efficient, secure, low-maintenance windows and doors are a strong selling point for buyers. Double glazing consistently improves a home's appeal and assessed value."),
            why_card("wa", "Built for WA Conditions",
                     "All glass meets AS1266 Australian Safety Glass standards. Frames, hardware and units are selected specifically for Perth's heat, UV exposure, and coastal environments."),
        ]),
    ],
)


# ---------- 5. PRODUCT DETAIL SECTIONS ----------
def product_section(anchor, eyebrow_text, title, lead, spec_blocks, chips, img_key,
                    img_alt, alt_bg=False, reverse=False):
    bg = BRAND["bg_alt"] if alt_bg else BRAND["bg"]

    # Build spec blocks (heading + paragraph with left border)
    spec_children = []
    for h, p in spec_blocks:
        spec_children.append(
            container(settings={
                "content_width": "full",
                "flex_direction": "column",
                "border_border": "solid",
                "border_width": spacing(0, 0, 0, 3),
                "border_color": BRAND["navy"],
                "padding": spacing(0, 0, 0, 20),
                "padding_mobile": spacing(0, 0, 0, 16),
                "_margin": spacing(b=20),
            }, inner=True, children=[
                heading(h, tag="h4", size=18, weight="600",
                        color=BRAND["navy"], margin_bottom=6),
                paragraph(p, size=15, line_height=1.7, margin_bottom=0),
            ])
        )

    copy_col = container(settings=COLUMN(width=50, gap=14), children=[
        eyebrow(eyebrow_text),
        heading(title, tag="h2", size=36, weight="600", line_height=1.25, margin_bottom=12),
        paragraph(lead, size=16, line_height=1.75, margin_bottom=8),
        *spec_children,
        chip_list(chips, bg="#FFFFFF" if alt_bg else BRAND["bg_alt"]),
        button(f"Quote {title.split('Double Glazed ')[-1]}", QUOTE_URL, variant="primary"),
    ])

    media_col = container(settings=COLUMN(width=50), children=[
        image(IMG_PLACEHOLDER[img_key], alt=img_alt, radius=12),
    ])

    row_children = [media_col, copy_col] if not reverse else [copy_col, media_col]

    return container(
        settings=SECTION(bg=bg, pad_y=80, **{"_element_id": anchor}),
        children=[
            container(settings=ROW(gap=60), children=row_children),
        ],
    )


product_french = product_section(
    anchor="french",
    eyebrow_text="French doors",
    title="Double Glazed French Doors",
    lead="One of our most popular door styles for Perth homeowners seeking a combination of elegance, energy efficiency, and maximum safety. Built around a dual-seal system with a 28mm double glazed unit for strong thermal performance year-round.",
    spec_blocks=[
        ("Security & Glass Specification",
         "Every set comes fitted with a <strong>ROTO FRANK 5-point locking mechanism</strong> for enhanced security against forced entry. All glass meets <strong>AS1266 Australian Safety Glass</strong> standards, available as laminated or toughened. <strong>Low-E glass upgrade</strong> available for improved thermal performance and reduced UV."),
        ("Colonial Bar Options",
         "Colonial bars can be integrated within the double glazing assembly — a classic architectural style without compromising energy efficiency or security. Check measure and installation handled by our own team."),
    ],
    chips=["28mm DGU", "ROTO FRANK 5-point lock", "AS1266 safety glass", "Low-E upgrade", "Colonial bars"],
    img_key="french",
    img_alt="Double glazed French doors with colonial bars, Perth home",
    alt_bg=True,
)

product_sliding = product_section(
    anchor="sliding",
    eyebrow_text="Sliding doors",
    title="Double Glazed Sliding Doors",
    lead="The go-to solution for Perth homes where space saving and clean architectural lines matter. Our inline sliding design keeps panels within the wall line, preserving floor space while allowing openings up to <strong>6 metres wide</strong>.",
    spec_blocks=[
        ("Glass & Performance Options",
         "Each unit is specified to achieve the right balance of U-value, SHGC and noise attenuation for your project — whether the priority is reducing energy bills, blocking external noise, or improving thermal performance. Low-E glass available as an energy-efficient upgrade."),
        ("Hardware & Locking System",
         "<strong>Ciilock rollers</strong> rated to carry panel weights of up to <strong>300kg</strong>, mounted in a heavy-duty aluminium track. <strong>ROTO FRANK 4-point hook locking</strong> provides added security across all configurations."),
    ],
    chips=["Up to 6m wide", "300kg panel weight", "Ciilock rollers", "ROTO FRANK 4-point lock", "Low-E upgrade"],
    img_key="sliding",
    img_alt="Double glazed sliding doors overlooking a pool in Perth",
    reverse=True,
)

product_bifold = product_section(
    anchor="bifold",
    eyebrow_text="Bifold doors",
    title="Double Glazed Bifold Doors",
    lead="Designed to maximise the opening width — folding back completely for a seamless connection between indoor and outdoor spaces. Unlike other double glazed doors, bifolds deliver a <strong>100% clear opening</strong>, ideal for alfresco areas and open-plan living in Perth homes.",
    spec_blocks=[
        ("Configurations",
         "Three configurations: <strong>top-hung</strong>, <strong>bottom-hung</strong>, and our preferred <strong>Invisifold</strong> — a patented inline slide-and-fold design with minimal maintenance, no exposed external hardware, and superior performance in energy efficiency and aesthetics. uPVC frames and toughened glass DGUs as standard."),
        ("Energy Efficiency & UV Protection",
         "Low-E glass available across all configurations for improved thermal performance and UV protection — a worthwhile consideration for north- or west-facing openings in Perth."),
    ],
    chips=["100% clear opening", "Invisifold system", "uPVC frames", "Toughened DGU", "Low-E upgrade"],
    img_key="bifold",
    img_alt="Double glazed bifold doors opening to an alfresco area in Perth",
    alt_bg=True,
)

product_biparting = product_section(
    anchor="biparting",
    eyebrow_text="Biparting doors",
    title="Double Glazed Biparting Doors",
    lead="A sleek, space-efficient way to create wide, unobstructed openings. Two panels travel in opposite directions and meet at the centre — dividing the opening equally and maximising the usable clear span without requiring additional wall space on either side.",
    spec_blocks=[
        ("Thermal Performance & Condensation Control",
         "Manufactured with a high-performance DGU for strong thermal performance, effective noise reduction and enhanced security. Reduces heat loss in winter, limits heat gain in summer, and cuts down on condensation — a practical advantage when replacing older single glazed doors."),
    ],
    chips=["Centre-meeting panels", "Wide clear span", "High-performance DGU", "Noise reduction", "Enhanced security"],
    img_key="biparting",
    img_alt="Biparting double glazed doors in a modern Perth home",
    reverse=True,
)

product_stacker = product_section(
    anchor="stacker",
    eyebrow_text="Stacker doors",
    title="Double Glazed Stacker Doors",
    lead="A versatile solution for Perth homes requiring large openings with practical, space-saving operation. Multiple panels slide along a parallel track and stack neatly behind each other when open — creating an expansive, unobstructed connection between indoor and outdoor living.",
    spec_blocks=[
        ("Glass Options & Specifications",
         "Each system incorporates a DGU with two panes for effective thermal insulation, noise reduction and UV protection year-round. Low-E glass available as an energy-efficient upgrade. All glass supplied as toughened or laminated safety glass in line with Australian standards."),
        ("Installation Across Perth & WA",
         "Canon Double Glazing handles check measure, manufacture, and full installation across Perth and regional Western Australia. Contact us for a free consultation and competitive pricing."),
    ],
    chips=["Multi-panel stacking", "Parallel tracks", "Toughened/laminated", "Low-E upgrade", "Custom sized"],
    img_key="stacker",
    img_alt="Double glazed stacker doors opening to an outdoor entertaining area",
    alt_bg=True,
)


# ---------- 6. PROCESS ----------
def process_step(num, title, text):
    return container(settings={
        "content_width": "full",
        "flex_direction": "column",
        "width": {"unit": "%", "size": 24, "sizes": []},
        "width_tablet": {"unit": "%", "size": 48, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "flex_grow": 1,
        "padding": spacing(28, 28, 28, 28, linked=True),
        "padding_mobile": spacing(22, 20, 22, 20, linked=True),
        "background_background": "classic",
        "background_color": "rgba(255,255,255,0.06)",
        "border_border": "solid",
        "border_width": spacing(1, 1, 1, 1, linked=True),
        "border_color": "rgba(255,255,255,0.1)",
        "border_radius": {"unit": "px", "top": "12", "right": "12", "bottom": "12", "left": "12", "isLinked": True},
    }, children=[
        widget("heading", {
            "title": num,
            "header_size": "div",
            "title_color": BRAND["accent"],
            **typography("Jost", 32, "700", 1),
            "_margin": spacing(b=8),
        }),
        heading(title, tag="h4", size=18, weight="600", color="#FFFFFF", margin_bottom=6),
        paragraph(text, color="#AAB8CC", size=15, line_height=1.6, margin_bottom=0),
    ])


process_section = container(
    settings=SECTION(bg=BRAND["navy"], pad_y=80),
    children=[
        container(settings=COLUMN(width=100, gap=12, **{"flex_align_items": "center"}), children=[
            eyebrow("How it works", align="center", color="#8FB5EE"),
            heading("From First Quote to Installed Doors in ~3 Weeks",
                    tag="h2", size=36, weight="600", color="#FFFFFF",
                    align="center", margin_bottom=8),
            divider(color="#FFFFFF", weight=1, width=60, align="center", margin_bottom=40),
        ]),
        container(settings=GRID(cols=4, gap=20), children=[
            process_step("01", "Free consultation",
                         "Tell us your openings, style preferences and priorities. We'll recommend a configuration."),
            process_step("02", "Check measure",
                         "Our team attends on site to confirm dimensions and flag any install considerations."),
            process_step("03", "Manufacture in Wangara",
                         "Your doors are custom made in our Perth facility — typically within 3 weeks."),
            process_step("04", "Professional install",
                         "Full installation handled in-house, across Perth and regional WA. No subcontractors."),
        ]),
    ],
)


# ---------- 7. FAQ ----------
faq_items = [
    ("What affects the cost of double glazed doors in Perth?",
     "Cost varies depending on door type, overall size, glass specification, and the style of hardware and frame selected. French, sliding, bifold, biparting and stacker doors each have different manufacturing requirements. We offer a best price promise across our full range — contact us for a tailored quote."),
    ("How do double glazed doors differ from single glazing?",
     "Single glazing uses one pane and provides minimal insulation against heat, cold, noise or UV. Double glazed doors use two panes separated by an insulating cavity, delivering significantly improved thermal performance, noise reduction, condensation control and enhanced security. The difference in year-round comfort and energy bills is substantial."),
    ("Can I upgrade to Low-E glass?",
     "Yes. Low-E glass is available across our full range as an energy-efficient option. A microscopic coating reflects heat and limits UV exposure, improving thermal performance beyond standard glass. Particularly recommended for north- and west-facing doors in Perth."),
    ("How long does manufacturing and installation take?",
     "Canon Double Glazing can turn around custom double glazed doors in approximately 3 weeks from our Perth manufacturing facility. Installation timeframes depend on project scope — our team will provide a clear schedule from check measure through to completed installation."),
    ("Are your double glazed doors suitable for Australian conditions?",
     "Yes. All glass — toughened, laminated or Low-E — meets Australian Safety Glass standard AS1266. Frames, hardware and DGUs are selected specifically for Australian conditions, including the heat, UV exposure and coastal environments common across Perth and WA."),
]

faq_section = container(
    settings=SECTION(bg=BRAND["bg"], pad_y=80, **{"_element_id": "faq"}),
    children=[
        container(settings=COLUMN(width=100, gap=12, **{"flex_align_items": "center"}), children=[
            eyebrow("FAQs", align="center"),
            heading("Frequently Asked Questions", tag="h2", size=36, weight="600",
                    align="center", margin_bottom=8),
            divider(color=BRAND["heading"], weight=1, width=60, align="center", margin_bottom=32),
        ]),
        container(settings={
            "content_width": "boxed",
            "flex_direction": "column",
            "width": {"unit": "%", "size": 80, "sizes": []},
            "width_tablet": {"unit": "%", "size": 92, "sizes": []},
            "width_mobile": {"unit": "%", "size": 100, "sizes": []},
            "flex_gap": {"unit": "px", "size": 0, "column": "0", "row": "0"},
        }, children=[
            widget("toggle", {
                "tabs": [
                    {"tab_title": q, "tab_content": f"<p>{a}</p>", "_id": nid()}
                    for q, a in faq_items
                ],
                "selected_icon": {"value": "fas fa-plus", "library": "fa-solid"},
                "selected_active_icon": {"value": "fas fa-minus", "library": "fa-solid"},
                "title_color": BRAND["heading"],
                "tab_active_color": BRAND["navy"],
                "icon_color": BRAND["navy"],
                "icon_active_color": BRAND["navy"],
                "border_color": BRAND["line"],
                "border_width": px(1),
                "tab_background_color": "#FFFFFF",
                **typography("Jost", 18, "600"),
            }),
        ]),
    ],
)


# ---------- 8. CTA ----------
cta_section = container(
    settings={
        "content_width": "boxed",
        "flex_direction": "column",
        "padding": spacing(72, 0, 72, 0),
        "padding_tablet": spacing(56, 24, 56, 24),
        "padding_mobile": spacing(44, 18, 44, 18),
        "background_background": "gradient",
        "background_color": BRAND["navy"],
        "background_color_b": BRAND["heading"],
        "background_gradient_angle": {"unit": "deg", "size": 135, "sizes": []},
    },
    children=[
        container(settings=ROW(gap=48, align="center"), children=[
            container(settings=COLUMN(width=60, gap=8), children=[
                eyebrow("Best price promise", color="#BFD4F0"),
                heading("Get a free quote on double glazed doors", tag="h2",
                        size=36, weight="600", color="#FFFFFF", margin_bottom=8),
                paragraph(
                    "Custom manufactured in Wangara. 3-week lead time. Fully installed by our own team across Perth and WA.",
                    color="#CFE0F7", size=18, line_height=1.6, margin_bottom=0
                ),
            ]),
            container(settings=COLUMN(width=40, gap=12), children=[
                button(f"Call {PHONE_DISPLAY}", PHONE_HREF, variant="primary", size="lg",
                       extra={"background_color": "#FFFFFF", "button_text_color": BRAND["navy"],
                              "button_background_hover_color": BRAND["accent"],
                              "button_hover_color": BRAND["ink"]}),
                button("Request a Quote Online", QUOTE_URL, variant="ghost", size="lg",
                       extra={"button_text_color": "#FFFFFF", "border_color": "rgba(255,255,255,0.4)",
                              "button_background_hover_color": "#FFFFFF",
                              "button_hover_color": BRAND["navy"]}),
            ]),
        ]),
    ],
)


# =========================================================
# ASSEMBLE PAGE
# =========================================================

page_content = [
    hero,
    intro,
    range_section,
    why_section,
    product_french,
    product_sliding,
    product_bifold,
    product_biparting,
    product_stacker,
    process_section,
    faq_section,
    cta_section,
]

template = {
    "version": "0.4",
    "title": "Double Glazed Doors Perth — Canon Double Glazing",
    "type": "page",
    "content": page_content,
    "page_settings": {
        "template": "default",  # inherits theme header/footer (site menu)
        "background_background": "classic",
        "background_color": BRAND["bg"],
        "system_colors": [
            {"_id": "primary",   "title": "Primary",   "color": BRAND["navy"]},
            {"_id": "secondary", "title": "Secondary", "color": BRAND["heading"]},
            {"_id": "text",      "title": "Text",      "color": BRAND["text"]},
            {"_id": "accent",    "title": "Accent",    "color": BRAND["accent"]},
        ],
        "system_typography": [
            {"_id": "primary",   "title": "Primary",   "typography_font_family": "Jost",
             "typography_font_weight": "600"},
            {"_id": "secondary", "title": "Secondary", "typography_font_family": "Jost",
             "typography_font_weight": "500"},
            {"_id": "text",      "title": "Text",      "typography_font_family": "Open Sans",
             "typography_font_weight": "400"},
            {"_id": "accent",    "title": "Accent",    "typography_font_family": "Jost",
             "typography_font_weight": "700"},
        ],
    },
}


# =========================================================
# OUTPUT
# =========================================================

out = Path(__file__).parent / "canon-double-glazed-doors.json"
out.write_text(json.dumps(template, indent=2))
print(f"Wrote {out}")
print(f"  size: {out.stat().st_size/1024:.1f} KB")
print(f"  top-level containers: {len(page_content)}")
