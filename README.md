# Neumorphic Theme for Home Assistant

A soft-UI (neumorphism) theme with **light and dark modes**, built only on Home Assistant's
standard theme variables, so it works on any dashboard and with any integration.

## Preview

Real rendering on a Home Assistant 2026.12 instance (core cards, Mushroom chips, graphs).

| Light | Dark |
|---|---|
| ![Light mode](docs/screenshots/light.png) | ![Dark mode](docs/screenshots/dark.png) |

Design references are kept in [docs/inspiration](docs/inspiration).

## Variants

| Theme | Accent |
|---|---|
| Neumorphic | Mint (default) |
| Neumorphic Indigo | Indigo |
| Neumorphic Ocean | Blue |
| Neumorphic Amber | Amber |
| Neumorphic Rose | Rose |

Each variant contains both modes; Home Assistant picks light or dark from your profile
setting (Profile → Theme → Light / Dark / Auto).

## Installation

### HACS
1. Click: [![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=gaetan-cordonnier&repository=ha-neumorphic-theme&category=theme)
   or HACS → ⋮ → Custom repositories → add this repository with category **Theme**.
2. Download **Neumorphic Theme** (themes are reloaded automatically).
3. Profile → Theme → choose **Neumorphic**.

### Manual
1. Make sure `configuration.yaml` has:
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
2. Copy `themes/neumorphic.yaml` into your `config/themes/` folder.
3. Call the `frontend.reload_themes` action.
4. Profile → Theme → choose **Neumorphic**.

## Optional: card-mod layer

The theme is complete without any extra dependency. If [card-mod](https://github.com/thomasloven/lovelace-card-mod)
is installed, the theme also styles the dashboard tabs as raised pills, the selected sidebar entry,
and adds an accent glow on active tile icons.

## Companion cards

[ha-neumorphic-cards](https://github.com/gaetan-cordonnier/ha-neumorphic-cards) provides Lovelace cards (thermostat, vertical and horizontal gauges, switch) built on this theme's `--nm-*` tokens.

## Custom cards

The theme exposes `--nm-*` tokens (raised / inset shadows, glow, radius, accent) that you can use in
button-card templates or card-mod. See [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).

## Development

Themes are generated from `scripts/build_themes.py`:

```bash
python3 scripts/build_themes.py          # regenerate themes/neumorphic.yaml
python3 scripts/build_themes.py --check  # CI check
```

Add an accent by adding a line to `ACCENTS`. Plan and roadmap: [docs/PLAN.md](docs/PLAN.md).

## License

MIT
