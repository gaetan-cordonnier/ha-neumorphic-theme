# Neumorphic Theme for Home Assistant

A soft-UI (neumorphism) theme with **light and dark modes**, built only on Home Assistant's
standard theme variables, so it works on any dashboard and with any integration.

![Inspiration](docs/inspiration/ex03.jpg)

## Variants

| Theme | Accent |
|---|---|
| Neumorphic | Indigo (default) |
| Neumorphic Ocean | Blue |
| Neumorphic Emerald | Green |
| Neumorphic Amber | Amber |
| Neumorphic Rose | Rose |

Each variant contains both modes; Home Assistant picks light or dark from your profile
setting (Profile → Theme → Light / Dark / Auto).

## Installation

### HACS
1. HACS → ⋮ → Custom repositories → add this repository, category **Dashboard**
   (themes live in the `themes/` folder).
2. Install **Neumorphic Theme**, then restart Home Assistant or call
   `frontend.reload_themes`.

### Manual
1. Make sure `configuration.yaml` has:
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
2. Copy `themes/neumorphic.yaml` into your `config/themes/` folder.
3. Call the `frontend.reload_themes` action.
4. Profile → Theme → choose **Neumorphic**.

## Custom cards

The theme exposes `--nm-*` tokens (raised / inset shadows, radius, accent) that you can use in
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
