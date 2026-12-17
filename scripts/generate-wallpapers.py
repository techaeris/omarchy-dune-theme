#!/usr/bin/env python3
"""Generate all 33 high-DPI (2880x1800 @ 400 DPI, 0% distortion) wallpapers for
"Dune - Sandstorm" (`dune-sandstorm`) Omarchy 4.6+ theme.

Architecture:
  - Strict aspect-ratio containment: zero stretching, squishing, or cropping of
    any source artwork.
  - Deep matte Obsidian Basalt / Night Desert (#14110f) canvas with subtle dark
    wind-swept sand grain texture along the outer margins, smoothly settling to
    exact #14110f along the outer 48px perimeter for seamless multi-monitor edge
    extension (16:9, 21:9, 32:9, portrait).
  - 27 Offset Brutalist Architectural Plates (dune_01..27):
      • ~60% width framed panel (Left on odd plates, Right on even plates) with
        a dark bronze outer border enclosing a crisp 1px Spice Amber (#d98c3f)
        inner hairline rule and delicate geometric corner ticks.
      • ~40% width cinema typography block: minimal geometric twin-moon line-art
        accent, ultra-wide tracked "DUNE" in warm Sand Cream (#f0e4d2), 1px Spice
        Amber (#d98c3f) hairline rule, tracked uppercase "SANDSTORM • ARRAKIS",
        sequential "PLATE XX // DEEP DESERT" in weathered sandstone (#75685b),
        and bottom corner signature "built by TECHAERIS".
  - 6 Full-Width Centered "Monolith" Variants (dune_28..33):
      • Double-bordered centered architectural frame with centered lower title
        block engineered for wide and multi-monitor setups.

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir source-art \
      --output-dir backgrounds
"""

from __future__ import annotations

import argparse
import concurrent.futures
import math
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
DPI = (400, 400)

# Arrakis Obsidian & Spice Palette
OBSIDIAN_BASALT = (20, 17, 15)    # #14110f — Canvas base
DEEP_SHADOW = (11, 9, 8)          # #0b0908 — Deep frame mat
SIETCH_STONE = (29, 24, 20)       # #1d1814 — Dark surface
DARK_BRONZE = (44, 34, 25)        # #2c2219 — Dark bronze outer architectural border
BRONZE_BEVEL = (66, 51, 37)       # #423325 — Subtle metallic bronze edge highlight
CANYON_SHADOW = (47, 38, 30)      # #2f261e — Deep canyon shadow
SANDSTONE_MUTED = (117, 104, 91)  # #75685b — Weathered sandstone plate label
WARM_SANDSTONE = (156, 135, 112)  # #9c8770 — Secondary muted highlight
SUN_SAND = (230, 216, 195)        # #e6d8c3 — Sun-bleached sand foreground
SAND_CREAM = (240, 228, 210)      # #f0e4d2 — Warm Sand Cream hero title
BONE_PARCHMENT = (247, 239, 226)  # #f7efe2 — Crisp brightest highlight
SPICE_AMBER = (217, 140, 63)      # #d98c3f — 1px hairline rule & primary accent
HORIZON_GOLD = (240, 179, 94)     # #f0b35e — Dune Horizon Gold secondary accent

TITLE_TEXT = "DUNE"
SUBTITLE_TEXT = "SANDSTORM • ARRAKIS"
BUILT_BY_TEXT = "built by TECHAERIS"


@dataclass(frozen=True)
class PlateSpec:
    plate_num: int
    slug: str
    filename: str
    layout: str  # "offset_left", "offset_right", "monolith"


PLATES: list[PlateSpec] = [
    # --- 27 Offset Brutalist Architectural Plates (Odd = Art Left, Even = Art Right) ---
    PlateSpec(1,  "paul_arrakis_dunes_left",      "01-paul-arrakis-dunes.jpg",      "offset_left"),
    PlateSpec(2,  "shai_hulud_sandworm_right",    "02-shai-hulud-sandworm.jpg",     "offset_right"),
    PlateSpec(3,  "arrakis_moon_silhouettes_left","03-arrakis-moon-silhouettes.jpg","offset_left"),
    PlateSpec(4,  "dune_ridge_emblem_right",      "04-dune-ridge-emblem.jpg",       "offset_right"),
    PlateSpec(5,  "dune_night_sands_left",        "05-dune-night-sands.jpg",        "offset_left"),
    PlateSpec(6,  "arrakis_eclipse_right",        "06-arrakis-eclipse.jpg",         "offset_right"),
    PlateSpec(7,  "ornithopters_ridge_left",      "07-ornithopters-ridge.jpg",      "offset_left"),
    PlateSpec(8,  "eyes_of_ibad_right",           "08-eyes-of-ibad.jpg",            "offset_right"),
    PlateSpec(9,  "paul_silver_dunes_left",       "09-paul-silver-dunes.jpg",       "offset_left"),
    PlateSpec(10, "sandworm_storm_right",         "10-sandworm-storm.jpg",          "offset_right"),
    PlateSpec(11, "lone_fremen_sun_left",         "11-lone-fremen-sun.jpg",         "offset_left"),
    PlateSpec(12, "twilight_dune_ridge_right",    "12-twilight-dune-ridge.jpg",     "offset_right"),
    PlateSpec(13, "arrakis_horizon_moons_left",   "13-arrakis-horizon-moons.jpg",   "offset_left"),
    PlateSpec(14, "arrakis_moonrise_right",       "14-arrakis-moonrise.jpg",        "offset_right"),
    PlateSpec(15, "arrakis_orbit_left",           "15-arrakis-orbit.jpg",           "offset_left"),
    PlateSpec(16, "desert_sky_planet_right",      "16-desert-sky-planet.jpg",       "offset_right"),
    PlateSpec(17, "dune_crimson_sands_left",      "17-dune-crimson-sands.jpg",      "offset_left"),
    PlateSpec(18, "house_atreides_arrakis_right", "18-house-atreides-arrakis.jpg",  "offset_right"),
    PlateSpec(19, "canyon_expedition_left",       "19-canyon-expedition.jpg",       "offset_left"),
    PlateSpec(20, "paul_atreides_closeup_right",  "20-paul-atreides-closeup.jpg",   "offset_right"),
    PlateSpec(21, "paul_spice_glow_left",         "21-paul-spice-glow.jpg",         "offset_left"),
    PlateSpec(22, "atreides_dusk_right",          "22-atreides-dusk.jpg",           "offset_right"),
    PlateSpec(23, "lady_jessica_veil_left",       "23-lady-jessica-veil.jpg",       "offset_left"),
    PlateSpec(24, "dune_ensemble_right",          "24-dune-ensemble.jpg",           "offset_right"),
    PlateSpec(25, "salusa_secundus_left",         "25-salusa-secundus.jpg",         "offset_left"),
    PlateSpec(26, "house_atreides_crest_right",   "26-house-atreides-crest.jpg",    "offset_right"),
    PlateSpec(27, "house_atreides_banner_left",   "27-house-atreides-banner.jpg",   "offset_left"),

    # --- 6 Full-Width Centered "Monolith" Variants (Double borders + lower title block) ---
    PlateSpec(28, "monolith_paul_arrakis_dunes",      "01-paul-arrakis-dunes.jpg",      "monolith"),
    PlateSpec(29, "monolith_shai_hulud_sandworm",     "02-shai-hulud-sandworm.jpg",     "monolith"),
    PlateSpec(30, "monolith_arrakis_moon_silhouettes","03-arrakis-moon-silhouettes.jpg","monolith"),
    PlateSpec(31, "monolith_arrakis_eclipse",         "06-arrakis-eclipse.jpg",         "monolith"),
    PlateSpec(32, "monolith_sandworm_storm",          "10-sandworm-storm.jpg",          "monolith"),
    PlateSpec(33, "monolith_lone_fremen_sun",         "11-lone-fremen-sun.jpg",         "monolith"),
]


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    for name in candidates:
        try:
            out = subprocess.check_output(
                ["fc-match", "-f", "%{file}\n%{family}", name],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip().splitlines()
            if len(out) >= 2 and Path(out[0]).is_file():
                base = name.split(":")[0].lower()
                if base in out[1].lower():
                    return out[0]
        except Exception:
            continue
    out = subprocess.check_output(
        ["fc-match", "-f", "%{file}", fallback_pattern],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()
    if out and Path(out).is_file():
        return out
    raise RuntimeError(f"Could not resolve font for {candidates}")


class FontBank:
    def __init__(self) -> None:
        # Ultra-clean geometric architectural display lettering for "D U N E"
        self.display = resolve_font_path(
            [
                "Montserrat:style=Regular",
                "Bahnschrift:style=Light",
                "Bodoni MT:style=Regular",
                "Garamond:style=Regular",
                "Adwaita Sans:weight=light",
                "Liberation Sans:style=Regular",
            ],
            "sans",
        )
        # Tracked uppercase subtitle lettering
        self.sub_sans = resolve_font_path(
            [
                "Montserrat:style=Medium",
                "Bahnschrift:style=SemiLight",
                "Adwaita Sans:weight=medium",
                "Liberation Sans:style=Regular",
            ],
            "sans",
        )
        # Crisp monospace for plate index & signature
        self.mono_med = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Regular",
                "Adwaita Mono:weight=regular",
                "Liberation Mono",
            ],
            "monospace",
        )
        self.mono_bold = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Bold",
                "Adwaita Mono:weight=bold",
                "Liberation Mono:weight=bold",
            ],
            "monospace:bold",
        )
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(getattr(self, kind), size)
        return self._cache[key]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float) -> tuple[float, float]:
    if not text:
        return 0.0, 0.0
    total_w = 0.0
    max_h = 0.0
    for i, ch in enumerate(text):
        bbox = font.getbbox(ch)
        total_w += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
        max_h = max(max_h, bbox[3] - bbox[1])
    return total_w, max_h


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, ...],
    tracking: float = 0.0,
    align: str = "left",
) -> float:
    total_w, _ = measure_tracked(font, text, tracking)
    x, y = pos
    if align == "center":
        x -= total_w / 2.0
    elif align == "right":
        x -= total_w
    cur_x = x
    for i, ch in enumerate(text):
        draw.text((cur_x, y), ch, font=font, fill=fill)
        cur_x += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
    return total_w


# ---------------------------------------------------------------------------
# 1. Obsidian Basalt Canvas with Subtle Wind-Swept Sand Grain Along Margins
# ---------------------------------------------------------------------------

def make_arrakis_canvas(seed: int, layout: str) -> Image.Image:
    """Create a deep matte Obsidian Basalt (#14110f) canvas with subtle dark
    wind-swept sand grain texture along the outer margins.

    Outer 48px border settles smoothly to exact #14110f so multi-monitor edge
    extension (16:9, 21:9, 32:9, portrait) is 100% seamless and borderless.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)

    # Smooth edge fade -> exact #14110f along outer 48px perimeter
    edge_x = np.minimum(xx, WIDTH - 1 - xx)
    edge_y = np.minimum(yy, HEIGHT - 1 - yy)
    edge_mask = np.clip(np.minimum(edge_x, edge_y) / 48.0, 0.0, 1.0)

    # Subtle warm ambient desert glow balanced toward artwork/typography
    cx = 0.34 if layout == "offset_left" else (0.66 if layout == "offset_right" else 0.50)
    cy = 0.48 if layout != "monolith" else 0.42
    nx = (xx / WIDTH) - cx
    ny = (yy / HEIGHT) - cy
    dist = np.sqrt((nx * 1.12) ** 2 + (ny * 1.35) ** 2)
    ambient = (np.clip(1.0 - dist / 0.80, 0.0, 1.0) ** 2.2) * edge_mask

    # Fine desert basalt mineral grain across canvas
    fine_grain = rng.normal(0.0, 1.05, size=(HEIGHT, WIDTH)).astype(np.float32)

    # Wind-swept sand ripple streaks localized subtly to the outer margin zones
    dx_center = np.abs(xx / WIDTH - 0.5) * 2.0
    dy_center = np.abs(yy / HEIGHT - 0.5) * 2.0
    margin_weight = np.clip((np.maximum(dx_center, dy_center) - 0.58) / 0.42, 0.0, 1.0) * edge_mask

    # Anisotropic horizontally stretched sand-drift noise (wind-swept texture)
    wind_low = rng.normal(0.0, 1.0, size=(HEIGHT // 3, WIDTH // 28)).astype(np.float32)
    wind_img = Image.fromarray(np.clip(wind_low * 34 + 128, 0, 255).astype(np.uint8), mode="L")
    wind_streaks = (
        np.asarray(wind_img.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR), dtype=np.float32) - 128.0
    ) / 34.0

    # Gentle diagonal dune-wind wave modulation
    wave = np.sin((yy * 0.022) + (xx * 0.0045) + (seed % 17) * 0.7).astype(np.float32)
    sand_drift = (wind_streaks * 1.65 + wave * 0.85) * margin_weight

    # Assemble deep matte Obsidian Basalt (#14110f)
    r = OBSIDIAN_BASALT[0] + ambient * 7.5 + fine_grain * 0.85 * edge_mask + sand_drift * 2.2
    g = OBSIDIAN_BASALT[1] + ambient * 5.6 + fine_grain * 0.78 * edge_mask + sand_drift * 1.7
    b = OBSIDIAN_BASALT[2] + ambient * 4.2 + fine_grain * 0.70 * edge_mask + sand_drift * 1.2

    arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


# ---------------------------------------------------------------------------
# 2. Artwork Preparation (Zero-Distortion Aspect Containment)
# ---------------------------------------------------------------------------

def prepare_artwork(
    src_path: Path,
    max_w: int,
    max_h: int,
    seed: int,
) -> tuple[Image.Image, float, float]:
    """Load source artwork and scale strictly preserving native aspect ratio.

    Returns (prepared_rgb_image, native_aspect_ratio, rendered_aspect_ratio).
    Zero stretching, zero squishing, zero cropping.
    """
    with Image.open(src_path) as raw:
        rgb = raw.convert("RGB")
        src_w, src_h = rgb.size

    native_ar = src_w / src_h
    scale = min(max_w / src_w, max_h / src_h)
    new_w = max(1, int(round(src_w * scale)))
    new_h = max(1, int(round(src_h * scale)))

    if new_w > max_w:
        new_w = max_w
        new_h = max(1, int(round(new_w / native_ar)))
    if new_h > max_h:
        new_h = max_h
        new_w = max(1, int(round(new_h * native_ar)))

    resized = rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    rendered_ar = new_w / new_h

    # Ultra-delicate matte film grain so artwork integrates cleanly into basalt frame
    arr = np.asarray(resized, dtype=np.float32) / 255.0
    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 0.004, size=(new_h, new_w, 1)).astype(np.float32)
    arr = np.clip(arr + grain, 0.0, 1.0)
    return Image.fromarray((arr * 255.0).astype(np.uint8), mode="RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 3. Minimal Geometric Twin-Moon Line-Art Accent (Krelln & Arvon)
# ---------------------------------------------------------------------------

def draw_twin_moons_emblem(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    radius: float,
    amber: tuple[int, int, int, int] = (*SPICE_AMBER, 235),
    gold: tuple[int, int, int, int] = (*HORIZON_GOLD, 220),
    muted: tuple[int, int, int, int] = (*SANDSTONE_MUTED, 145),
) -> None:
    """Draw a minimal geometric Arrakis twin-moon line-art accent.

    Combines an architectural orbital ring, a larger primary moon (Krelln) with
    a sculpted crescent eclipse arc, a smaller secondary moon (Arvon) aligned
    along an orbital diagonal, and crisp horizontal horizon reticle ticks.
    """
    # Outer architectural orbital circle
    r_orb = radius * 1.48
    draw.ellipse([cx - r_orb, cy - r_orb, cx + r_orb, cy + r_orb], outline=muted, width=1)

    # Subtle horizontal architectural horizon axis extending beyond orbital ring
    axis_ext = radius * 2.15
    draw.line([(cx - axis_ext, cy), (cx - r_orb - 8, cy)], fill=muted, width=1)
    draw.line([(cx + r_orb + 8, cy), (cx + axis_ext, cy)], fill=muted, width=1)
    # Fine diamond ticks at ends of axis
    for end_x in (cx - axis_ext, cx + axis_ext):
        draw.polygon([
            (end_x, cy - 3), (end_x + 3, cy), (end_x, cy + 3), (end_x - 3, cy)
        ], fill=amber)

    # Angled orbital chord connecting the two moons
    angle = math.radians(-32.0)
    ux, uy = math.cos(angle), math.sin(angle)
    draw.line(
        [(cx - ux * r_orb * 0.92, cy - uy * r_orb * 0.92),
         (cx + ux * r_orb * 0.92, cy + uy * r_orb * 0.92)],
        fill=(*SPICE_AMBER, 95),
        width=1,
    )

    # Primary Moon (Krelln) — offset slightly lower-left of center
    m1_cx = cx - ux * radius * 0.30
    m1_cy = cy - uy * radius * 0.30
    r1 = radius * 0.66
    # Outer ring of primary moon
    draw.ellipse([m1_cx - r1, m1_cy - r1, m1_cx + r1, m1_cy + r1], fill=(*OBSIDIAN_BASALT, 255), outline=amber, width=2)
    # Illuminated spice-gold crescent arc on the sunlit side
    draw.arc([m1_cx - r1 + 3, m1_cy - r1 + 3, m1_cx + r1 - 3, m1_cy + r1 - 3], start=-55, end=125, fill=gold, width=2)
    # Inner eclipsed concentric hairline
    r1_in = r1 * 0.68
    draw.ellipse([m1_cx - r1_in, m1_cy - r1_in, m1_cx + r1_in, m1_cy + r1_in], outline=(*SPICE_AMBER, 110), width=1)

    # Secondary Moon (Arvon) — smaller geometric orb on upper-right orbital axis
    m2_cx = cx + ux * radius * 0.92
    m2_cy = cy + uy * radius * 0.92
    r2 = radius * 0.25
    draw.ellipse([m2_cx - r2, m2_cy - r2, m2_cx + r2, m2_cy + r2], fill=(*OBSIDIAN_BASALT, 255), outline=gold, width=2)
    draw.ellipse([m2_cx - r2 * 0.38, m2_cy - r2 * 0.38, m2_cx + r2 * 0.38, m2_cy + r2 * 0.38], fill=amber)

    # Top and bottom zenith hairline ticks on orbital ring
    draw.line([(cx, cy - r_orb - 7), (cx, cy - r_orb + 4)], fill=amber, width=1)
    draw.line([(cx, cy + r_orb - 4), (cx, cy + r_orb + 7)], fill=amber, width=1)


# ---------------------------------------------------------------------------
# 4. Panel Framing, Bronze Borders & Geometric Corner Ticks
# ---------------------------------------------------------------------------

def add_drop_shadow(
    canvas: Image.Image,
    box: tuple[int, int, int, int],
    blur: int = 36,
    alpha: int = 210,
    offset: tuple[int, int] = (0, 14),
) -> Image.Image:
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    x0, y0, x1, y1 = box
    ox, oy = offset
    sd.rectangle([x0 + ox, y0 + oy, x1 + ox, y1 + oy], fill=(6, 4, 3, alpha))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(canvas, shadow)


def draw_corner_ticks(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    color: tuple[int, int, int, int],
    gap: int = 10,
    length: int = 22,
    inner_box: tuple[int, int, int, int] | None = None,
) -> None:
    """Delicate geometric brutalist corner ticks outside the frame + crisp corner L-brackets."""
    x0, y0, x1, y1 = box
    # Exterior registration ticks
    draw.line([(x0 - gap - length, y0), (x0 - gap, y0)], fill=color, width=1)
    draw.line([(x0, y0 - gap - length), (x0, y0 - gap)], fill=color, width=1)

    draw.line([(x1 + gap, y0), (x1 + gap + length, y0)], fill=color, width=1)
    draw.line([(x1, y0 - gap - length), (x1, y0 - gap)], fill=color, width=1)

    draw.line([(x0 - gap - length, y1), (x0 - gap, y1)], fill=color, width=1)
    draw.line([(x0, y1 + gap), (x0, y1 + gap + length)], fill=color, width=1)

    draw.line([(x1 + gap, y1), (x1 + gap + length, y1)], fill=color, width=1)
    draw.line([(x1, y1 + gap), (x1, y1 + gap + length)], fill=color, width=1)

    # Delicate bright corner accents right on the 1px Spice Amber hairline rule
    if inner_box is not None:
        ix0, iy0, ix1, iy1 = inner_box
        t = 12
        bright = (*HORIZON_GOLD, 245)
        # Top-left
        draw.line([(ix0, iy0), (ix0 + t, iy0)], fill=bright, width=2)
        draw.line([(ix0, iy0), (ix0, iy0 + t)], fill=bright, width=2)
        # Top-right
        draw.line([(ix1 - t, iy0), (ix1, iy0)], fill=bright, width=2)
        draw.line([(ix1, iy0), (ix1, iy0 + t)], fill=bright, width=2)
        # Bottom-left
        draw.line([(ix0, iy1), (ix0 + t, iy1)], fill=bright, width=2)
        draw.line([(ix0, iy1 - t), (ix0, iy1)], fill=bright, width=2)
        # Bottom-right
        draw.line([(ix1 - t, iy1), (ix1, iy1)], fill=bright, width=2)
        draw.line([(ix1, iy1 - t), (ix1, iy1)], fill=bright, width=2)


def mount_brutalist_panel(
    canvas: Image.Image,
    panel_box: tuple[int, int, int, int],
    art_img: Image.Image,
    double_border: bool = False,
) -> Image.Image:
    """Mount uncropped art_img centered inside a dark bronze outer border
    enclosing a crisp 1px Spice Amber (#d98c3f) inner hairline rule with
    delicate geometric corner ticks.
    """
    px0, py0, px1, py1 = panel_box
    canvas = add_drop_shadow(canvas, panel_box, blur=38, alpha=220, offset=(0, 14))

    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Optional outer double-border (for full-width centered Monolith variants)
    if double_border:
        d.rectangle([px0 - 13, py0 - 13, px1 + 13, py1 + 13], outline=(*SPICE_AMBER, 155), width=1)
        d.rectangle([px0 - 7, py0 - 7, px1 + 7, py1 + 7], outline=(*DARK_BRONZE, 255), width=5)
        d.rectangle([px0 - 7, py0 - 7, px1 + 7, py1 + 7], outline=(*BRONZE_BEVEL, 180), width=1)

    # Dark bronze architectural outer border
    d.rectangle([px0, py0, px1, py1], fill=(*DARK_BRONZE, 255))
    # Subtle outer metallic bronze bevel
    d.rectangle([px0, py0, px1, py1], outline=(*BRONZE_BEVEL, 235), width=1)

    bronze_w = 18
    mat_x0, mat_y0 = px0 + bronze_w, py0 + bronze_w
    mat_x1, mat_y1 = px1 - bronze_w, py1 - bronze_w

    # Deep archival obsidian mat inside the bronze frame
    d.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], fill=(*DEEP_SHADOW, 255))
    # Crisp 1px Spice Amber (#d98c3f) inner hairline rule
    d.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], outline=(*SPICE_AMBER, 240), width=1)

    reg_pad = 15 if double_border else 0
    draw_corner_ticks(
        d,
        (px0 - reg_pad, py0 - reg_pad, px1 + reg_pad, py1 + reg_pad),
        (*SPICE_AMBER, 130),
        gap=12,
        length=22,
        inner_box=(mat_x0, mat_y0, mat_x1, mat_y1),
    )

    canvas = Image.alpha_composite(canvas, ov)

    # Center the strictly aspect-ratio-preserved artwork inside the matted opening
    aw, ah = art_img.size
    inner_w = mat_x1 - mat_x0
    inner_h = mat_y1 - mat_y0
    ax = mat_x0 + (inner_w - aw) // 2
    ay = mat_y0 + (inner_h - ah) // 2

    canvas.paste(art_img.convert("RGBA"), (ax, ay))

    # Crisp 1px obsidian/bronze recess hugging the artwork + re-assert Spice Amber rule
    art_edge = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ad = ImageDraw.Draw(art_edge)
    ad.rectangle([ax - 1, ay - 1, ax + aw, ay + ah], outline=(*DEEP_SHADOW, 245), width=2)
    ad.rectangle([ax, ay, ax + aw - 1, ay + ah - 1], outline=(*BRONZE_BEVEL, 110), width=1)
    ad.rectangle([mat_x0, mat_y0, mat_x1, mat_y1], outline=(*SPICE_AMBER, 245), width=1)
    return Image.alpha_composite(canvas, art_edge)


# ---------------------------------------------------------------------------
# 5. Layout A: Offset Brutalist Architectural Layout (60% Framed / 40% Type)
# ---------------------------------------------------------------------------

def render_offset_plate(spec: PlateSpec, src_path: Path, fonts: FontBank) -> tuple[Image.Image, float, float]:
    canvas = make_arrakis_canvas(seed=101910 + spec.plate_num * 41, layout=spec.layout)

    margin_x = 128
    margin_y = 116
    gutter = 84

    usable_w = WIDTH - margin_x * 2 - gutter
    panel_w = int(round(usable_w * 0.60))
    typo_w = usable_w - panel_w
    panel_h = HEIGHT - margin_y * 2

    if spec.layout == "offset_left":
        panel_x0 = margin_x
        typo_x0 = panel_x0 + panel_w + gutter
    else:
        typo_x0 = margin_x
        panel_x0 = typo_x0 + typo_w + gutter

    zone_box = (panel_x0, margin_y, panel_x0 + panel_w, margin_y + panel_h)

    # 18px dark bronze outer border + 1px Spice Amber hairline + 18px obsidian mat = 36px per side
    frame_pad = 36
    max_art_w = panel_w - frame_pad * 2
    max_art_h = panel_h - frame_pad * 2

    art_img, native_ar, rendered_ar = prepare_artwork(
        src_path=src_path,
        max_w=max_art_w,
        max_h=max_art_h,
        seed=10191 + spec.plate_num * 17,
    )

    aw, ah = art_img.size
    fitted_w = aw + frame_pad * 2
    fitted_h = ah + frame_pad * 2
    zx0, zy0, zx1, zy1 = zone_box
    fx0 = zx0 + ((zx1 - zx0) - fitted_w) // 2
    fy0 = zy0 + ((zy1 - zy0) - fitted_h) // 2
    panel_box = (fx0, fy0, fx0 + fitted_w, fy0 + fitted_h)

    canvas = mount_brutalist_panel(canvas, panel_box, art_img, double_border=False)

    # --- 40% Typography Column ---
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    typo_cx = typo_x0 + typo_w / 2.0

    f_title = fonts.get("display", 140)
    f_sub = fonts.get("sub_sans", 31)
    f_plate = fonts.get("mono_bold", 23)
    f_sig = fonts.get("mono_med", 21)

    # Auto-fit ultra-wide tracked "D U N E" cleanly inside column width
    title_tracking = 52.0
    tw, th = measure_tracked(f_title, TITLE_TEXT, title_tracking)
    if tw > typo_w - 64:
        scale_f = (typo_w - 64) / tw
        f_title = fonts.get("display", int(140 * scale_f))
        title_tracking = 52.0 * scale_f
        tw, th = measure_tracked(f_title, TITLE_TEXT, title_tracking)

    moon_r = 46.0
    moon_block_h = moon_r * 3.0
    gap_moon_title = 68.0
    gap_title_rule = 54.0
    gap_rule_sub = 44.0
    sub_h = 34.0
    gap_sub_plate = 34.0
    plate_h = 26.0

    block_h = (
        moon_block_h + gap_moon_title + th + gap_title_rule + 1.0
        + gap_rule_sub + sub_h + gap_sub_plate + plate_h
    )
    # Slight optical lift above vertical center
    cur_y = (HEIGHT - block_h) / 2.0 - 24.0

    # 1. Minimal Geometric Twin-Moon Line-Art Accent
    draw_twin_moons_emblem(d, cx=typo_cx, cy=cur_y + moon_block_h / 2.0, radius=moon_r)
    cur_y += moon_block_h + gap_moon_title

    # 2. Title: "D U N E" in ultra-wide spaced lettering in warm Sand Cream (#f0e4d2)
    draw_tracked_text(
        d,
        (typo_cx, cur_y),
        TITLE_TEXT,
        f_title,
        (*SAND_CREAM, 255),
        tracking=title_tracking,
        align="center",
    )
    title_bottom_offset = f_title.getbbox(TITLE_TEXT)[3]
    cur_y += title_bottom_offset + 38.0

    # 3. Crisp 1px Spice Amber (#d98c3f) Hairline Rule with center diamond node
    rule_w = min(typo_w - 110, 560)
    d.line([(typo_cx - rule_w / 2.0, cur_y), (typo_cx + rule_w / 2.0, cur_y)], fill=(*SPICE_AMBER, 245), width=1)
    d.polygon([
        (typo_cx, cur_y - 4), (typo_cx + 4, cur_y),
        (typo_cx, cur_y + 4), (typo_cx - 4, cur_y),
    ], fill=(*HORIZON_GOLD, 245))
    cur_y += 1.0 + gap_rule_sub

    # 4. Subtitle: "SANDSTORM • ARRAKIS" in tracked uppercase off-white
    draw_tracked_text(
        d,
        (typo_cx, cur_y),
        SUBTITLE_TEXT,
        f_sub,
        (*SUN_SAND, 236),
        tracking=9.5,
        align="center",
    )
    cur_y += sub_h + gap_sub_plate

    # 5. Plate Label: "PLATE [XX] // DEEP DESERT" in weathered sandstone (#75685b)
    plate_label = f"PLATE {spec.plate_num:02d} // DEEP DESERT"
    draw_tracked_text(
        d,
        (typo_cx, cur_y),
        plate_label,
        f_plate,
        (*SANDSTONE_MUTED, 255),
        tracking=4.6,
        align="center",
    )

    # Subtle vertical architectural plumb hairline at top of typography column
    d.line([(typo_cx, margin_y + 6), (typo_cx, margin_y + 52)], fill=(*SANDSTONE_MUTED, 115), width=1)

    # 6. Bottom Corner Signature: "built by TECHAERIS"
    sig_y = HEIGHT - margin_y - 26
    if spec.layout == "offset_left":
        sig_x = WIDTH - margin_x
        draw_tracked_text(d, (sig_x, sig_y), BUILT_BY_TEXT, f_sig, (*SANDSTONE_MUTED, 235), tracking=2.6, align="right")
    else:
        sig_x = margin_x
        draw_tracked_text(d, (sig_x, sig_y), BUILT_BY_TEXT, f_sig, (*SANDSTONE_MUTED, 235), tracking=2.6, align="left")

    canvas = Image.alpha_composite(canvas, ov)
    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 6. Layout B: Full-Width Centered "Monolith" Variants (Plates 28–33)
# ---------------------------------------------------------------------------

def render_monolith_plate(spec: PlateSpec, src_path: Path, fonts: FontBank) -> tuple[Image.Image, float, float]:
    canvas = make_arrakis_canvas(seed=101910 + spec.plate_num * 41, layout="monolith")

    margin_x = 180
    top_y = 94
    zone_w = WIDTH - margin_x * 2
    zone_h = 1236

    frame_pad = 36
    max_art_w = zone_w - frame_pad * 2
    max_art_h = zone_h - frame_pad * 2

    art_img, native_ar, rendered_ar = prepare_artwork(
        src_path=src_path,
        max_w=max_art_w,
        max_h=max_art_h,
        seed=10191 + spec.plate_num * 17,
    )

    aw, ah = art_img.size
    fitted_w = aw + frame_pad * 2
    fitted_h = ah + frame_pad * 2
    fx0 = margin_x + (zone_w - fitted_w) // 2
    fy0 = top_y + (zone_h - fitted_h) // 2
    panel_box = (fx0, fy0, fx0 + fitted_w, fy0 + fitted_h)

    canvas = mount_brutalist_panel(canvas, panel_box, art_img, double_border=True)

    # --- Centered Lower Architectural Title Block ---
    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    cx = WIDTH / 2.0
    base_y = top_y + zone_h + 44

    f_title = fonts.get("display", 86)
    f_sub = fonts.get("sub_sans", 27)
    f_plate = fonts.get("mono_bold", 22)
    f_sig = fonts.get("mono_med", 20)

    # Compact twin-moon accent centered above the lower title block
    draw_twin_moons_emblem(d, cx=cx, cy=base_y + 24, radius=22.0)

    # Ultra-wide tracked "D U N E"
    title_y = base_y + 66
    draw_tracked_text(
        d,
        (cx, title_y),
        TITLE_TEXT,
        f_title,
        (*SAND_CREAM, 255),
        tracking=48.0,
        align="center",
    )

    # 1px Spice Amber hairline rule
    rule_y = title_y + f_title.getbbox(TITLE_TEXT)[3] + 24
    rule_w = 720
    d.line([(cx - rule_w / 2.0, rule_y), (cx + rule_w / 2.0, rule_y)], fill=(*SPICE_AMBER, 240), width=1)
    d.polygon([
        (cx, rule_y - 4), (cx + 4, rule_y),
        (cx, rule_y + 4), (cx - 4, rule_y),
    ], fill=(*HORIZON_GOLD, 245))

    # Subtitle + Plate index
    sub_y = rule_y + 24
    draw_tracked_text(
        d,
        (cx, sub_y),
        SUBTITLE_TEXT,
        f_sub,
        (*SUN_SAND, 232),
        tracking=9.0,
        align="center",
    )

    plate_y = sub_y + 44
    plate_label = f"PLATE {spec.plate_num:02d} // DEEP DESERT  ·  MONOLITH"
    draw_tracked_text(
        d,
        (cx, plate_y),
        plate_label,
        f_plate,
        (*SANDSTONE_MUTED, 250),
        tracking=4.0,
        align="center",
    )

    # Bottom right corner signature
    draw_tracked_text(
        d,
        (WIDTH - margin_x, HEIGHT - 76),
        BUILT_BY_TEXT,
        f_sig,
        (*SANDSTONE_MUTED, 230),
        tracking=2.4,
        align="right",
    )

    canvas = Image.alpha_composite(canvas, ov)
    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 7. Parallel Generation Driver & Strict Verification
# ---------------------------------------------------------------------------

def render_one(args: tuple[PlateSpec, Path, Path]) -> tuple[str, tuple[int, int], float, float]:
    spec, src_dir, out_dir = args
    fonts = FontBank()
    src_path = src_dir / spec.filename
    if not src_path.is_file():
        raise FileNotFoundError(f"Missing source artwork: {src_path}")

    if spec.layout == "monolith":
        img, native_ar, rendered_ar = render_monolith_plate(spec, src_path, fonts)
    else:
        img, native_ar, rendered_ar = render_offset_plate(spec, src_path, fonts)

    out_name = f"dune_{spec.plate_num:02d}_{spec.slug}.png"
    out_path = out_dir / out_name
    img.save(out_path, format="PNG", dpi=DPI, compress_level=6)
    return out_name, img.size, native_ar, rendered_ar


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Dune - Sandstorm 2880x1800 @ 400 DPI wallpapers")
    parser.add_argument("--source-dir", type=Path, default=Path("source-art"), help="Directory containing source artwork")
    parser.add_argument("--output-dir", type=Path, default=Path("backgrounds"), help="Output directory for master PNGs")
    parser.add_argument("--workers", type=int, default=6, help="Parallel worker processes")
    args = parser.parse_args()

    src_dir = args.source_dir.resolve()
    out_dir = args.output_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    jobs = [(spec, src_dir, out_dir) for spec in PLATES]
    print(f"Generating {len(jobs)} Dune - Sandstorm master wallpapers ({WIDTH}x{HEIGHT} @ {DPI[0]} DPI)...")

    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        for out_name, size, native_ar, rendered_ar in pool.map(render_one, jobs):
            delta = abs(native_ar - rendered_ar)
            assert size == (WIDTH, HEIGHT), f"{out_name} wrong size: {size}"
            assert delta < 0.005, f"{out_name} aspect distortion detected: {native_ar:.4f} vs {rendered_ar:.4f}"
            print(f"  [OK] {out_name:48s} {size[0]}x{size[1]}  AR {native_ar:.3f}->{rendered_ar:.3f} (Δ={delta:.4f})")

    print(f"Successfully generated all {len(jobs)} high-DPI wallpapers in {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
