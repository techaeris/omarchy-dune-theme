<div align="center">

<img src="assets/dune-banner.png" alt="Dune - Sandstorm Theme for Omarchy 4.6+ Banner" width="100%" />

# Dune - Sandstorm for Omarchy

**An Obsidian Basalt & Spice Amber desert-brutalist theme inspired by Arrakis for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-d98c3f?style=for-the-badge&labelColor=14110f)](https://omarchy.org/)
[![Arch Linux](https://img.shields.io/badge/Arch%20Linux-blue?style=for-the-badge&logo=archlinux&logoColor=d98c3f&color=2f261e&labelColor=14110f)](https://archlinux.org/)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-f0b35e?style=for-the-badge&labelColor=14110f)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-3e7fa5?style=for-the-badge&labelColor=14110f)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/Config%20License-MIT-b0432a?style=for-the-badge&labelColor=14110f)](LICENSE)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-dune-theme
```

</div>

---

## Overview

**Dune - Sandstorm** (`dune-sandstorm`) brings the monolithic desert brutalism, wind-swept obsidian basalt architecture, glowing spice-amber horizons, and subtle *Eyes of Ibad* melange-blue accents of Arrakis to **Omarchy 4.6+**. Every color in [`colors.toml`](colors.toml) is validated to WCAG AA/AAA contrast standards via `omarchy agent look theme`—anchoring the desktop in **Obsidian Basalt** (`#14110f`), **Sietch Stone** (`#1d1814`), **Sun-Bleached Sand** (`#e6d8c3`), **Bone Parchment** (`#f7efe2`), **Spice Amber** (`#d98c3f`), **Dune Horizon Gold** (`#f0b35e`), **Deep Canyon Shadow** (`#2f261e`), **Eyes of Ibad** (`#3e7fa5`), and **Terracotta** (`#b0432a`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`Spice Amber → Dune Horizon Gold → Eyes of Ibad`), inactive borders, **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template system.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, carousel background switcher, and lockscreen with Obsidian Basalt & Sietch Stone surfaces, Deep Canyon Shadow selections, and Spice Amber focus rings.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Dedicated Arrakis Obsidian & Spice telemetry graphs for `btop`, matching Chromium/Helium browser chrome (`20,17,15`), and `Yaru-yellow` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + optional sync hook):** Cohesive Obsidian Basalt views, Sietch Stone cards, Deep Canyon Shadow selections, and Spice Amber accents across GTK dialogs and applications.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **2 Optional Lockscreen Explorer Presets ([`lock-designs/DuneMonolith.qml`](lock-designs/DuneMonolith.qml) & [`lock-designs/DuneSietch.qml`](lock-designs/DuneSietch.qml)):** A centered wide-tracked **Monolith** cinema title & clock over dark basalt borders, and an **Asymmetric Sietch** side-aligned clock mirroring the offset typography column.
- **Optional Extras ([`cursors/Arrakis-Spice/`](cursors/Arrakis-Spice/) & [`fastfetch/`](fastfetch/)):** Dual multi-size XCursor (`24`, `32`, `48` px) + native SVG Hyprcursor (`*.hlc`) pack with angular Crysknife desert-blade pointers and an **8-frame rotating Twin-Moon / Eclipse** spinner, plus a custom **Twin Moons & Sandworm Crest** Fastfetch layout.

---

## Desktop Screenshots

<div align="center">
  <img src="preview.png" alt="Dune - Sandstorm Desktop Showcase — Plate 01, Twin Moons Fastfetch & Neovim" width="100%" />
  <br />
  <em>Live Omarchy 4.6 desktop featuring Plate 01 (Paul — Arrakis Dunes), Ghostty with Twin Moons Fastfetch, and Neovim with Spice Amber → Dune Horizon Gold → Eyes of Ibad borders</em>
</div>

<br />

<div align="center">
  <img src="assets/fastfetch-showcase.webp" alt="Ghostty + Fastfetch Dune - Sandstorm Twin Moons Showcase" width="88%" />
  <br />
  <em>Ghostty + Fastfetch showcasing the minimal geometric Twin Moons &amp; Sandworm crest ASCII emblem and Arrakis Obsidian &amp; Spice palette</em>
</div>

<br />

| Optional Lockscreen — Centered Monolith (`DuneMonolith.qml`) | Optional Lockscreen — Asymmetric Sietch (`DuneSietch.qml`) |
| :---: | :---: |
| ![DuneMonolith Lockscreen](assets/lockscreen-monolith-preview.webp) | ![DuneSietch Lockscreen](assets/lockscreen-sietch-preview.webp) |

<div align="center">
  <em>Two optional <a href="#optional-lockscreens-lockscreen-explorer">Lockscreen Explorer presets</a>: Centered Brutalist Monolith over Plate 28 &amp; Asymmetric Side-Aligned Sietch over Plate 02</em>
</div>

### Wallpaper Previews

| Plate 01 — Paul: Arrakis Dunes (Artwork Left) | Plate 02 — Shai-Hulud Sandworm (Artwork Right) |
| :---: | :---: |
| [![Plate 01 Paul Arrakis Dunes](assets/preview-offset-01.webp)](backgrounds/dune_01_paul_arrakis_dunes_left.png) | [![Plate 02 Shai-Hulud Sandworm](assets/preview-offset-02.webp)](backgrounds/dune_02_shai_hulud_sandworm_right.png) |

| Plate 03 — Arrakis Moon Silhouettes (Artwork Left) | Plate 08 — Eyes of Ibad (Artwork Right) |
| :---: | :---: |
| [![Plate 03 Arrakis Moon Silhouettes](assets/preview-offset-03.webp)](backgrounds/dune_03_arrakis_moon_silhouettes_left.png) | [![Plate 08 Eyes of Ibad](assets/preview-offset-08.webp)](backgrounds/dune_08_eyes_of_ibad_right.png) |

| Plate 28 — Paul: Arrakis Dunes (Monolith Edition) | Plate 30 — Arrakis Moon Silhouettes (Monolith Edition) |
| :---: | :---: |
| [![Plate 28 Monolith Paul Arrakis Dunes](assets/preview-monolith-28.webp)](backgrounds/dune_28_monolith_paul_arrakis_dunes.png) | [![Plate 30 Monolith Arrakis Moon Silhouettes](assets/preview-monolith-30.webp)](backgrounds/dune_30_monolith_arrakis_moon_silhouettes.png) |

<details>
<summary><strong>View Complete 33-Wallpaper Gallery Contact Sheet</strong></summary>
<br />
<div align="center">
  <img src="assets/wallpaper-gallery.webp" alt="Complete 33-Wallpaper Contact Sheet for Dune - Sandstorm" width="100%" />
</div>
</details>

---

## Color Palette (`Arrakis Obsidian & Spice`)

| Role | Name | Hex | Swatch |
| :--- | :--- | :---: | :---: |
| **Background / `color0`** | Obsidian Basalt | `#14110f` | ![#14110f](https://img.shields.io/badge/%20-14110f?style=flat-square&color=14110f) |
| **Dark Surface** | Sietch Stone | `#1d1814` | ![#1d1814](https://img.shields.io/badge/%20-1d1814?style=flat-square&color=1d1814) |
| **Bright Black / `color8`** | Night Dune | `#241e19` | ![#241e19](https://img.shields.io/badge/%20-241e19?style=flat-square&color=241e19) |
| **Selection Background** | Deep Canyon Shadow | `#2f261e` | ![#2f261e](https://img.shields.io/badge/%20-2f261e?style=flat-square&color=2f261e) |
| **Muted / Comments** | Weathered Sandstone | `#75685b` | ![#75685b](https://img.shields.io/badge/%20-75685b?style=flat-square&color=75685b) |
| **Primary Foreground / `color7`** | Sun-Bleached Sand | `#e6d8c3` | ![#e6d8c3](https://img.shields.io/badge/%20-e6d8c3?style=flat-square&color=e6d8c3) |
| **Bright White / `color15`** | Bone Parchment | `#f7efe2` | ![#f7efe2](https://img.shields.io/badge/%20-f7efe2?style=flat-square&color=f7efe2) |
| **Primary Accent / `color3`** | Spice Amber | `#d98c3f` | ![#d98c3f](https://img.shields.io/badge/%20-d98c3f?style=flat-square&color=d98c3f) |
| **Secondary Accent / `color11`** | Dune Horizon Gold | `#f0b35e` | ![#f0b35e](https://img.shields.io/badge/%20-f0b35e?style=flat-square&color=f0b35e) |
| **Red / `color1`** | Terracotta / Burnt Ochre | `#b0432a` | ![#b0432a](https://img.shields.io/badge/%20-b0432a?style=flat-square&color=b0432a) |
| **Bright Red / `color9`** | Bright Terracotta | `#d15a3e` | ![#d15a3e](https://img.shields.io/badge/%20-d15a3e?style=flat-square&color=d15a3e) |
| **Green / `color2`** | Oasis Moss | `#6e7a58` | ![#6e7a58](https://img.shields.io/badge/%20-6e7a58?style=flat-square&color=6e7a58) |
| **Bright Green / `color10`** | Bright Moss | `#88966e` | ![#88966e](https://img.shields.io/badge/%20-88966e?style=flat-square&color=88966e) |
| **Blue / `color4`** | Eyes of Ibad / Melange Blue | `#3e7fa5` | ![#3e7fa5](https://img.shields.io/badge/%20-3e7fa5?style=flat-square&color=3e7fa5) |
| **Bright Blue / `color12`** | Bright Melange Blue | `#5da2cc` | ![#5da2cc](https://img.shields.io/badge/%20-5da2cc?style=flat-square&color=5da2cc) |
| **Magenta / `color5`** | Canyon Clay | `#8f6250` | ![#8f6250](https://img.shields.io/badge/%20-8f6250?style=flat-square&color=8f6250) |
| **Bright Magenta / `color13`** | Bright Clay | `#b07c67` | ![#b07c67](https://img.shields.io/badge/%20-b07c67?style=flat-square&color=b07c67) |
| **Cyan / `color6`** | Warm Sandstone | `#9c8770` | ![#9c8770](https://img.shields.io/badge/%20-9c8770?style=flat-square&color=9c8770) |
| **Bright Cyan / `color14`** | Light Sandstone | `#bfa88e` | ![#bfa88e](https://img.shields.io/badge/%20-bfa88e?style=flat-square&color=bfa88e) |

---

## Wallpaper Collection (`33 × 2880×1800` @ `400 DPI`, 0% Cropped, Zero Distortion)

Every master wallpaper in [`backgrounds/`](backgrounds/) is rendered at exact `2880×1800` (16:10) with `400 DPI` metadata via [`scripts/generate-wallpapers.py`](scripts/generate-wallpapers.py) using **strict aspect-ratio containment**—guaranteeing zero stretching, squishing, or cropping across all 27 unique source artworks.

### 27 × Offset Brutalist Architectural Plates (`dune_01`–`dune_27`)
A ~60% framed panel bound in a dark bronze outer border enclosing a crisp 1px Spice Amber (`#d98c3f`) inner hairline rule with delicate geometric corner ticks—alternating **Artwork Left / Typography Right** on odd plates and **Artwork Right / Typography Left** on even plates—over a deep matte Obsidian Basalt (`#14110f`) canvas with subtle dark wind-swept sand grain along the outer margins, paired with a minimal geometric Twin-Moon line-art emblem, ultra-wide tracked `D U N E` in warm Sand Cream (`#f0e4d2`), 1px Spice Amber rule, `SANDSTORM • ARRAKIS`, sequential `PLATE XX // DEEP DESERT` in weathered sandstone (`#75685b`), and `built by TECHAERIS`:

| Plate | File | Layout |
| :---: | :--- | :--- |
| `01` | [`dune_01_paul_arrakis_dunes_left.png`](backgrounds/dune_01_paul_arrakis_dunes_left.png) | Artwork Left · Typography Right |
| `02` | [`dune_02_shai_hulud_sandworm_right.png`](backgrounds/dune_02_shai_hulud_sandworm_right.png) | Artwork Right · Typography Left |
| `03` | [`dune_03_arrakis_moon_silhouettes_left.png`](backgrounds/dune_03_arrakis_moon_silhouettes_left.png) | Artwork Left · Typography Right |
| `04` | [`dune_04_dune_ridge_emblem_right.png`](backgrounds/dune_04_dune_ridge_emblem_right.png) | Artwork Right · Typography Left |
| `05` | [`dune_05_dune_night_sands_left.png`](backgrounds/dune_05_dune_night_sands_left.png) | Artwork Left · Typography Right |
| `06` | [`dune_06_arrakis_eclipse_right.png`](backgrounds/dune_06_arrakis_eclipse_right.png) | Artwork Right · Typography Left |
| `07` | [`dune_07_ornithopters_ridge_left.png`](backgrounds/dune_07_ornithopters_ridge_left.png) | Artwork Left · Typography Right |
| `08` | [`dune_08_eyes_of_ibad_right.png`](backgrounds/dune_08_eyes_of_ibad_right.png) | Artwork Right · Typography Left |
| `09` | [`dune_09_paul_silver_dunes_left.png`](backgrounds/dune_09_paul_silver_dunes_left.png) | Artwork Left · Typography Right |
| `10` | [`dune_10_sandworm_storm_right.png`](backgrounds/dune_10_sandworm_storm_right.png) | Artwork Right · Typography Left |
| `11` | [`dune_11_lone_fremen_sun_left.png`](backgrounds/dune_11_lone_fremen_sun_left.png) | Artwork Left · Typography Right |
| `12` | [`dune_12_twilight_dune_ridge_right.png`](backgrounds/dune_12_twilight_dune_ridge_right.png) | Artwork Right · Typography Left |
| `13` | [`dune_13_arrakis_horizon_moons_left.png`](backgrounds/dune_13_arrakis_horizon_moons_left.png) | Artwork Left · Typography Right |
| `14` | [`dune_14_arrakis_moonrise_right.png`](backgrounds/dune_14_arrakis_moonrise_right.png) | Artwork Right · Typography Left |
| `15` | [`dune_15_arrakis_orbit_left.png`](backgrounds/dune_15_arrakis_orbit_left.png) | Artwork Left · Typography Right |
| `16` | [`dune_16_desert_sky_planet_right.png`](backgrounds/dune_16_desert_sky_planet_right.png) | Artwork Right · Typography Left |
| `17` | [`dune_17_dune_crimson_sands_left.png`](backgrounds/dune_17_dune_crimson_sands_left.png) | Artwork Left · Typography Right |
| `18` | [`dune_18_house_atreides_arrakis_right.png`](backgrounds/dune_18_house_atreides_arrakis_right.png) | Artwork Right · Typography Left |
| `19` | [`dune_19_canyon_expedition_left.png`](backgrounds/dune_19_canyon_expedition_left.png) | Artwork Left · Typography Right |
| `20` | [`dune_20_paul_atreides_closeup_right.png`](backgrounds/dune_20_paul_atreides_closeup_right.png) | Artwork Right · Typography Left |
| `21` | [`dune_21_paul_spice_glow_left.png`](backgrounds/dune_21_paul_spice_glow_left.png) | Artwork Left · Typography Right |
| `22` | [`dune_22_atreides_dusk_right.png`](backgrounds/dune_22_atreides_dusk_right.png) | Artwork Right · Typography Left |
| `23` | [`dune_23_lady_jessica_veil_left.png`](backgrounds/dune_23_lady_jessica_veil_left.png) | Artwork Left · Typography Right |
| `24` | [`dune_24_dune_ensemble_right.png`](backgrounds/dune_24_dune_ensemble_right.png) | Artwork Right · Typography Left |
| `25` | [`dune_25_salusa_secundus_left.png`](backgrounds/dune_25_salusa_secundus_left.png) | Artwork Left · Typography Right |
| `26` | [`dune_26_house_atreides_crest_right.png`](backgrounds/dune_26_house_atreides_crest_right.png) | Artwork Right · Typography Left |
| `27` | [`dune_27_house_atreides_banner_left.png`](backgrounds/dune_27_house_atreides_banner_left.png) | Artwork Left · Typography Right |

### 6 × Full-Width Centered "Monolith" Variants (`dune_28`–`dune_33`)
Double-bordered wide centered architectural frames with centered lower title blocks and pure `#14110f` outer perimeters engineered for wide and multi-monitor setups:
- [`dune_28_monolith_paul_arrakis_dunes.png`](backgrounds/dune_28_monolith_paul_arrakis_dunes.png) · [`dune_29_monolith_shai_hulud_sandworm.png`](backgrounds/dune_29_monolith_shai_hulud_sandworm.png) · [`dune_30_monolith_arrakis_moon_silhouettes.png`](backgrounds/dune_30_monolith_arrakis_moon_silhouettes.png) · [`dune_31_monolith_arrakis_eclipse.png`](backgrounds/dune_31_monolith_arrakis_eclipse.png) · [`dune_32_monolith_sandworm_storm.png`](backgrounds/dune_32_monolith_sandworm_storm.png) · [`dune_33_monolith_lone_fremen_sun.png`](backgrounds/dune_33_monolith_lone_fremen_sun.png)

---

## Multi-Monitor & Ultrawide Auto-Adaptation

All 33 master wallpapers are authored at `2880×1800` (16:10) with pure Obsidian Basalt (`#14110f`) outer borders so 16:10 displays render natively untouched. On external **16:9**, **21:9**, **32:9** ultrawide, or rotated portrait monitors, [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh) seamlessly extends the `#14110f` edges with zero cropping or stretching:

- **Dynamic Output Detection:** Queries active displays via `hyprctl monitors -j` (respecting resolution and rotation `transform`).
- **Native Displays Untouched:** Monitors matching the wallpaper's native aspect ratio receive the original master directly.
- **Seamless Borderless Edge Extension:** Caches adapted canvases in `~/.cache/omarchy-bg-adapted/`.
- **Hook & Hotplug Integration:** Wired into `theme-set` and `bg-next` hooks automatically by `./install.sh`, with `--watch` support for Hyprland IPC monitor hotplug events:

```bash
# Adapt once for currently connected displays
omarchy-adapt-wallpapers

# Watch Hyprland IPC (.socket2.sock) for monitor hotplug events
omarchy-adapt-wallpapers --watch
```

*(Requires `hyprctl`, `jq`, and ImageMagick `magick`; optional `socat` or `python3` for `--watch`.)*

---

## Optional Lockscreens (Lockscreen Explorer)

Two optional custom lockscreen presets for Omarchy's **Lockscreen Explorer** plugin (`io.github.sirjul1337.lock-explorer`) are bundled in [`lock-designs/`](lock-designs/):

| Variant | File | Lockscreen Explorer ID | Best Paired With |
| :--- | :--- | :--- | :--- |
| **Dune Monolith** *(Centered Brutalist Cinema Masthead)* | [`lock-designs/DuneMonolith.qml`](lock-designs/DuneMonolith.qml) | `my-dunemonolith` | Centered Monolith Variants & General Wallpapers |
| **Dune Sietch** *(Asymmetric Side-Aligned Clock)* | [`lock-designs/DuneSietch.qml`](lock-designs/DuneSietch.qml) | `my-dunesietch` | Even Offset Plates (Artwork Right / Typography Left) |

### Installing the Optional Lockscreens

```bash
# 1. Copy one or both presets into Lockscreen Explorer's custom designs directory
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/DuneMonolith.qml lock-designs/DuneSietch.qml ~/.config/omarchy/lock-designs/

# 2. Rescan custom designs in Lockscreen Explorer
omarchy-shell lock rescanDesigns

# 3. Activate your preferred variant
omarchy-shell lock setDesign my-dunemonolith   # Centered Monolith Masthead
omarchy-shell lock setDesign my-dunesietch     # Asymmetric Side-Aligned Sietch

# Optional: preview either variant without locking (press Esc to close)
omarchy-shell lock previewDesign my-dunemonolith
omarchy-shell lock previewDesign my-dunesietch
```

---

## Extras

### Arrakis-Spice Cursor Pack (XCursor + Hyprcursor)

A custom desert-blade vector cursor suite in [`cursors/Arrakis-Spice/`](cursors/Arrakis-Spice/) featuring angular Crysknife pointers in Obsidian Basalt (`#14110f`) with Spice Amber (`#d98c3f`) & Dune Horizon Gold (`#f0b35e`) bevels, Bone Parchment (`#f7efe2`) specular ridges, and Terracotta (`#b0432a`) forbidden indicators. Ships with both **multi-size XCursor binaries** (`24`, `32`, `48` px + `index.theme`) for GTK/Qt/XWayland apps and **native SVG Hyprcursors** (`hyprcursors/*.hlc` + `manifest.hl`) for crisp HiDPI scaling on Hyprland, featuring an **8-frame rotating Twin-Moon / Eclipse** spinner for `wait` and `progress`.

<div align="center">
  <img src="assets/cursor-preview.webp" alt="Arrakis-Spice XCursor and Hyprcursor Theme Preview" width="100%" />
</div>

```bash
# 1. Install into your user icon/cursor directory
mkdir -p ~/.local/share/icons
cp -r cursors/Arrakis-Spice ~/.local/share/icons/

# 2. Apply immediately in Hyprland
hyprctl setcursor Arrakis-Spice 24

# 3. Persist across sessions in Omarchy 4.6+ (~/.config/hypr/envs.lua):
#      hl.env("XCURSOR_THEME", "Arrakis-Spice")
#      hl.env("HYPRCURSOR_THEME", "Arrakis-Spice")
```

### Dune - Sandstorm Fastfetch Layout (Twin Moons & Sandworm Crest)

A custom Arrakis Obsidian & Spice Fastfetch layout in [`fastfetch/`](fastfetch/) pairing a minimal geometric **Twin Moons / Sandworm Crest** ASCII emblem ([`fastfetch/dune-moons.txt`](fastfetch/dune-moons.txt)) with a matching system readout ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)) labeled **`Dune - Sandstorm • built by TECHAERIS`**.

```bash
# Install the Fastfetch config & ASCII art
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/dune-moons.txt ~/.config/fastfetch/

# Run Fastfetch
fastfetch

# Optional: also use the Twin Moons emblem as your Omarchy About logo
omarchy branding about ~/.config/fastfetch/dune-moons.txt
```

### Custom ASCII Screensaver

A custom Arrakis Obsidian & Spice UTF-8 block-art screensaver in [`screensaver/screensaver.txt`](screensaver/screensaver.txt) featuring the twin moons of Arrakis, a sweeping desert dune horizon, and bold **`DUNE`** block typography sized cleanly for Omarchy 4.6+'s native screensaver without wrapping.

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Dune — Arrakis Obsidian & Spice Custom ASCII Screensaver Preview" width="100%" />
</div>

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/screensaver.txt ~/.config/omarchy/branding/screensaver.txt
omarchy launch screensaver force
```

---

## Installation

### Option 1: Native Omarchy 4.6+ One-Line Install

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-dune-theme
```

*(Because this theme uses Omarchy 4.6's native `colors.toml` template engine with zero `.lua` or terminal overrides, `omarchy-theme-install` installs the complete palette, shell styling, `btop.theme`, `chromium.theme`, `icons.theme`, `waybar.css`, and all 33 wallpapers cleanly out of the box.)*

### Option 2: Full Installer Script (Adds Multi-Monitor Auto-Adaptation Hooks, GTK 3/4 Sync & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-dune-theme.git
cd omarchy-dune-theme
./install.sh
omarchy-theme-set dune-sandstorm
```

### Cycling Wallpapers

- Press **`Super + Ctrl + Space`** to open Omarchy's visual background carousel switcher.
- Run **`omarchy theme bg next`** to cycle through all 33 high-DPI wallpapers.

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

---

## Artwork Attribution & Credits

- **Underlying Wallpapers (Curated from Across the Internet):** All underlying wallpapers featured inside the framed plates were **curated from across the internet** (including *Dune*-inspired artwork, promotional imagery, and fan creations). Full copyright, ownership, and credit for the underlying images belong strictly to their respective original creators, artists, studios, and rights holders. Every image was mounted uncropped at `2880×1800` (`400 DPI`) with strict aspect-ratio preservation. If you are a rights holder and would like an image explicitly credited or removed, please open an issue or pull request.
- **Theme Engineering, Framing & Extras (`built by TECHAERIS`):** All theme configuration files, Arrakis Obsidian & Spice palette definitions, offset brutalist architectural framing & Monolith pipeline (`scripts/generate-wallpapers.py`), multi-monitor adaptation scripts & hooks (`scripts/adapt-wallpapers.sh`, `install.sh`), `Arrakis-Spice` XCursor/Hyprcursor pack (`cursors/Arrakis-Spice/`), Lockscreen Explorer QML presets (`DuneMonolith.qml` & `DuneSietch.qml`), Twin Moons Fastfetch ASCII art (`fastfetch/`), and repository banner (`assets/dune-banner.png`) were **built by Techaeris (Alex Hernandez)**.

---

## License

- **Theme Configuration & Bundled Original Assets ([MIT License](LICENSE)):** All theme configuration files, color palette definitions, TOML/CSS stylesheets, hooks, scripts, Lockscreen Explorer QML layouts (`lock-designs/`), `Arrakis-Spice` cursor suite (`cursors/Arrakis-Spice/`), and `fastfetch` ASCII art (`fastfetch/`) are released under the **MIT License** ([`LICENSE`](LICENSE)).
- **Underlying Artwork:** The internet-curated underlying wallpaper artwork remains the property of its respective creators and rights holders and is not covered by the MIT License.
