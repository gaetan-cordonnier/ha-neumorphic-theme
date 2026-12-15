# Compatibility

Status legend: **Themed** = follows the theme through standard HA variables or documented
variables of the card. **Partial** = readable but not fully neumorphic. **To verify** = not yet
checked visually on a live instance.

| Card / integration | Status | Notes |
|---|---|---|
| Core cards (entities, tile, button, thermostat, glance, history graph, energy…) | Themed | Raised cards, inset tracks via colors, accent for active states |
| Sidebar, header, dialogs, tables, settings pages | Themed | Standard variables |
| Energy dashboard | Themed | `energy-*` colors |
| Alarm control panel (Alarmo, manual…) | Themed | `state-alarm_control_panel-*` colors |
| Mushroom | Themed | Chips, icons and controls use `--mush-*` variables |
| button-card | Themed | Inherits `ha-card` variables; use `var(--nm-raised)` / `var(--nm-inset)` in custom templates |
| card-mod | Supported | Enables pill tabs, sidebar pill and active glow; tokens `--nm-*` are usable in any `card_mod` style |
| kiosk-mode, browser_mod | Not affected | No styling of their own |
| alarmo-card, weather-radar-card, horizon-card, camera-gallery-card, charger-card, waze-travel-time | To verify | Use `ha-card` and theme colors; inner widgets may need card-mod tweaks |
| thermostat-dark-card | Partial | Designed for dark backgrounds; fine in dark mode, check in light mode |

## Tokens for custom cards

`--nm-bg`, `--nm-shadow-dark`, `--nm-shadow-light`, `--nm-accent`,
`--nm-raised`, `--nm-raised-sm`, `--nm-inset`, `--nm-inset-sm`, `--nm-glow`, `--nm-accent-soft`, `--nm-radius`, `--nm-radius-sm`.

Example (card-mod):

```yaml
card_mod:
  style: |
    ha-card { box-shadow: var(--nm-inset); }
```
