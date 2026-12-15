#!/usr/bin/env python3
"""Génère themes/neumorphic.yaml à partir des tokens ci-dessous.

Usage:
    python3 scripts/build_themes.py          # écrit themes/neumorphic.yaml
    python3 scripts/build_themes.py --check  # échoue si le fichier n'est pas à jour
"""
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "themes" / "neumorphic.yaml"

# --------------------------------------------------------------------------- #
# Tokens
# --------------------------------------------------------------------------- #

# Accents : (clair, sombre, texte sur accent clair, texte sur accent sombre)
ACCENTS = {
    "Neumorphic": ("#4cbf9d", "#6fdcbc", "#0f3a2d", "#0d2a21"),  # Mint (défaut)
    "Neumorphic Indigo": ("#6c74d6", "#8f97f2", "#ffffff", "#1d2030"),
    "Neumorphic Ocean": ("#2f8fd1", "#5db4ee", "#ffffff", "#12212e"),
    "Neumorphic Amber": ("#d98b17", "#f2b44f", "#ffffff", "#2a1e08"),
    "Neumorphic Rose": ("#d25283", "#f080a8", "#ffffff", "#2d1520"),
}

SURFACES = {
    "light": {
        "bg": "#eff1f4",
        "shadow_dark": "#bfc4cc",
        "shadow_light": "#ffffff",
        "text": "#3b4150",
        "text2": "#7a808c",
        "disabled": "#aab0ba",
        "divider": "rgba(110, 118, 135, 0.16)",
        "track": "#e2e5ea",
        "scrim": "rgba(239, 241, 244, 0.75)",
        "warning": "#e6b93f",
        "error": "#e57b7b",
        "success": "#43b894",
        "info": "#6aaedf",
    },
    "dark": {
        "bg": "#2a2d33",
        "shadow_dark": "#17191d",
        "shadow_light": "#383c44",
        "text": "#e6e8ec",
        "text2": "#a0a5af",
        "disabled": "#62676f",
        "divider": "rgba(200, 205, 215, 0.12)",
        "track": "#212429",
        "scrim": "rgba(42, 45, 51, 0.75)",
        "warning": "#f2cf6b",
        "error": "#f29393",
        "success": "#6fdcbc",
        "info": "#7db9e6",
    },
}


# --------------------------------------------------------------------------- #
# Couche card-mod (optionnelle) — ignorée si card-mod n'est pas installé
# --------------------------------------------------------------------------- #
CARD_MOD = {
    # En-tête du tableau de bord : onglets en pastilles, onglet actif en relief + halo
    "card-mod-root": """\
ha-tab-group { --indicator-color: transparent; --track-color: transparent; }
ha-tab-group-tab { margin: 0 2px; }
ha-tab-group-tab::part(base) {
  border-radius: 999px; padding: 5px 16px;
  transition: box-shadow .2s ease, background .2s ease;
}
ha-tab-group-tab[active]::part(base) {
  background: var(--nm-bg);
  box-shadow: var(--nm-raised-sm), var(--nm-glow);
  color: var(--primary-color);
}
""",
    # Cartes : icône de tuile active avec halo d'accent
    "card-mod-card": """\
ha-card { transition: box-shadow .25s ease; }
ha-card.active ha-tile-icon { border-radius: 50%; box-shadow: var(--nm-glow); }
""",
    # Barre latérale : entrée sélectionnée en pastille en relief + halo
    "card-mod-sidebar": """\
ha-list-item-button.selected {
  border-radius: 999px;
  box-shadow: var(--nm-raised-sm), var(--nm-glow);
}
""",
}


def rgba(hex_color, alpha):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r}, {g}, {b}, {alpha})"


def q(v):
    return '"' + str(v).replace('"', '\\"') + '"'


def common_vars():
    """Variables identiques en clair et en sombre (formes, rayons)."""
    return {
        "nm-radius": "24px",
        "nm-radius-sm": "14px",
        "ha-card-border-radius": "var(--nm-radius)",
        "ha-card-border-width": "0px",
        "ha-dialog-border-radius": "var(--nm-radius)",
        "mush-card-primary-font-size": "14px",
        "mush-icon-border-radius": "50%",
        "mush-control-border-radius": "var(--nm-radius-sm)",
        "mush-chip-border-radius": "999px",
        "mush-card-primary-font-weight": "600",
    }


def mode_vars(mode, accent):
    s = SURFACES[mode]
    acc_light, acc_dark, on_light, on_dark = accent
    acc = acc_light if mode == "light" else acc_dark
    on_acc = on_light if mode == "light" else on_dark
    sd, sl = s["shadow_dark"], s["shadow_light"]
    v = {}

    # Tokens neumorphiques réutilisables (cartes custom, card-mod, dashboards)
    v["nm-bg"] = s["bg"]
    v["nm-shadow-dark"] = sd
    v["nm-shadow-light"] = sl
    v["nm-accent"] = acc
    # Éclairage peu incliné : reflet haut/gauche marqué, ombre bas/droite courte et atténuée.
    # Un biseau interne (reflet + ombrage de 1 px) donne l'aspect « argile » des tuiles.
    sd_soft = rgba(sd, 0.7)
    if mode == "light":
        bevel = f"inset 1px 1px 2px {rgba('#ffffff', 0.95)}, inset -1px -1px 2px {rgba(sd, 0.35)}"
    else:
        bevel = f"inset 1px 1px 2px {rgba('#ffffff', 0.07)}, inset -1px -1px 2px {rgba('#000000', 0.35)}"
    v["nm-raised"] = f"-6px -6px 12px {sl}, 4px 4px 10px {sd_soft}, {bevel}"
    v["nm-raised-sm"] = f"-4px -4px 8px {sl}, 3px 3px 7px {sd_soft}, {bevel}"
    v["nm-inset"] = f"inset 5px 5px 10px {sd_soft}, inset -5px -5px 10px {sl}"
    v["nm-inset-sm"] = f"inset 3px 3px 6px {sd_soft}, inset -3px -3px 6px {sl}"
    v["nm-glow"] = f"0 0 14px {rgba(acc, 0.6)}"
    v["nm-accent-soft"] = rgba(acc, 0.22)

    # Couleurs de base
    v["primary-color"] = acc
    v["accent-color"] = acc
    v["dark-primary-color"] = acc
    v["light-primary-color"] = s["track"]
    v["primary-background-color"] = s["bg"]
    v["secondary-background-color"] = s["bg"]
    v["card-background-color"] = s["bg"]
    v["ha-card-background"] = s["bg"]
    v["ha-card-box-shadow"] = "var(--nm-raised)"
    v["primary-text-color"] = s["text"]
    v["secondary-text-color"] = s["text2"]
    v["disabled-text-color"] = s["disabled"]
    v["text-primary-color"] = on_acc
    # Initiales du badge utilisateur (sinon #212121 par défaut, invisible en sombre)
    v["text-light-primary-color"] = s["text"]
    v["divider-color"] = s["divider"]
    v["outline-color"] = s["divider"]
    v["outline-hover-color"] = acc
    v["scrollbar-thumb-color"] = s["shadow_dark"]
    v["clear-background-color"] = s["bg"]
    v["lovelace-background"] = s["bg"]

    # Entête, barre latérale
    v["app-header-background-color"] = s["bg"]
    v["app-header-text-color"] = s["text"]
    v["app-header-selection-bar-color"] = acc
    v["sidebar-background-color"] = s["bg"]
    v["sidebar-text-color"] = s["text2"]
    v["sidebar-icon-color"] = s["text2"]
    v["sidebar-selected-background-color"] = s["bg"]
    v["sidebar-selected-text-color"] = acc
    v["sidebar-selected-icon-color"] = acc

    # États sémantiques
    v["error-color"] = s["error"]
    v["warning-color"] = s["warning"]
    v["success-color"] = s["success"]
    v["info-color"] = s["info"]
    v["label-badge-red"] = s["error"]
    v["label-badge-green"] = s["success"]
    v["label-badge-blue"] = s["info"]
    v["label-badge-yellow"] = s["warning"]

    # Interrupteurs
    v["switch-checked-color"] = acc
    v["switch-checked-button-color"] = s["bg"]
    v["switch-checked-track-color"] = acc
    v["switch-unchecked-color"] = s["text2"]
    v["switch-unchecked-button-color"] = s["bg"]
    v["switch-unchecked-track-color"] = s["track"]

    # Curseurs
    v["slider-color"] = acc
    v["slider-bar-color"] = s["track"]
    v["slider-secondary-color"] = s["divider"]
    v["paper-slider-knob-color"] = acc
    v["paper-slider-knob-start-color"] = acc
    v["paper-slider-active-color"] = acc
    v["paper-slider-container-color"] = s["track"]
    v["paper-slider-pin-color"] = acc
    v["paper-slider-secondary-color"] = s["divider"]

    # Champs de saisie / listes déroulantes / boutons Material
    v["input-fill-color"] = s["track"]
    v["input-ink-color"] = s["text"]
    v["input-label-ink-color"] = s["text2"]
    v["input-disabled-ink-color"] = s["disabled"]
    v["input-idle-line-color"] = s["divider"]
    v["input-dropdown-icon-color"] = s["text2"]
    v["mdc-text-field-fill-color"] = s["track"]
    v["mdc-text-field-ink-color"] = s["text"]
    v["mdc-text-field-label-ink-color"] = s["text2"]
    v["mdc-text-field-idle-line-color"] = s["divider"]
    v["mdc-text-field-hover-line-color"] = acc
    v["mdc-theme-primary"] = acc
    v["mdc-theme-secondary"] = acc
    v["mdc-theme-surface"] = s["bg"]
    v["mdc-theme-on-surface"] = s["text"]
    v["mdc-theme-on-primary"] = on_acc
    v["mdc-ripple-color"] = acc
    v["mdc-select-fill-color"] = s["track"]
    v["mdc-dialog-scrim-color"] = s["scrim"]
    v["mdc-dialog-heading-ink-color"] = s["text"]
    v["mdc-dialog-content-ink-color"] = s["text"]
    v["ha-dialog-surface-background"] = s["bg"]
    v["dialog-box-shadow"] = "var(--nm-raised)"
    v["mdc-tab-text-label-color-default"] = s["text2"]

    # Tableaux, éditeur de code
    v["table-header-background-color"] = s["bg"]
    v["table-row-background-color"] = s["bg"]
    v["table-row-alternative-background-color"] = s["track"]
    v["data-table-background-color"] = s["bg"]
    v["code-editor-background-color"] = s["track"]

    # Couleurs d'état des entités (actif / inactif / indisponible)
    v["state-icon-color"] = s["text2"]
    v["state-active-color"] = acc
    v["state-icon-active-color"] = acc
    v["state-icon-unavailable-color"] = s["disabled"]
    v["state-unavailable-color"] = s["disabled"]
    v["state-inactive-color"] = s["text2"]
    v["state-light-active-color"] = s["warning"]
    v["state-climate-heat-color"] = "#e0742b" if mode == "light" else "#f29a58"
    v["state-climate-cool-color"] = s["info"]
    v["state-lock-locked-color"] = s["success"]
    v["state-lock-unlocked-color"] = s["warning"]
    v["state-binary_sensor-active-color"] = acc
    v["state-binary_sensor-battery-on-color"] = s["error"]
    v["state-alarm_control_panel-armed_away-color"] = s["error"]
    v["state-alarm_control_panel-armed_home-color"] = s["warning"]
    v["state-alarm_control_panel-armed_night-color"] = s["warning"]
    v["state-alarm_control_panel-disarmed-color"] = s["success"]
    v["state-alarm_control_panel-triggered-color"] = s["error"]

    # Énergie (tableau de bord Énergie, Easee, Octopus, Linky...)
    v["energy-grid-consumption-color"] = s["info"]
    v["energy-grid-return-color"] = s["success"]
    v["energy-solar-color"] = s["warning"]
    v["energy-battery-in-color"] = "#a06cd5" if mode == "light" else "#be93ec"
    v["energy-battery-out-color"] = acc
    v["energy-gas-color"] = "#e0742b" if mode == "light" else "#f29a58"
    v["energy-water-color"] = s["info"]
    v["energy-non-fossil-color"] = s["success"]

    # Mushroom (couleurs de puces / cartes)
    v["mush-chip-background"] = s["bg"]
    v["mush-chip-box-shadow"] = "var(--nm-raised-sm)"
    v["mush-chip-border-width"] = "0px"
    v["mush-card-primary-color"] = s["text"]
    v["mush-card-secondary-color"] = s["text2"]
    return v


def render():
    lines = [
        "# GÉNÉRÉ par scripts/build_themes.py — ne pas modifier à la main.",
        "# Neumorphic theme for Home Assistant (light + dark modes).",
        "",
    ]
    for name, accent in ACCENTS.items():
        lines.append(f"{name}:")
        for k, val in common_vars().items():
            lines.append(f"  {k}: {q(val)}")
        lines.append(f"  card-mod-theme: {q(name)}")
        for k, css_text in CARD_MOD.items():
            lines.append(f"  {k}: |")
            lines.extend(f"    {ln}" if ln else "" for ln in css_text.rstrip("\n").split("\n"))
        lines.append("  modes:")
        for mode in ("light", "dark"):
            lines.append(f"    {mode}:")
            for k, val in mode_vars(mode, accent).items():
                lines.append(f"      {k}: {q(val)}")
        lines.append("")
    return "\n".join(lines)


def main():
    content = render()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text() != content:
            print("themes/neumorphic.yaml n'est pas à jour : lancer scripts/build_themes.py")
            return 1
        print("OK")
        return 0
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(content)
    print(f"écrit {OUT} ({content.count(chr(10))} lignes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
