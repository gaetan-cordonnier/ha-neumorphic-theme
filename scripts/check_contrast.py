#!/usr/bin/env python3
"""Rapport de contraste WCAG des tokens de build_themes.py.

Usage:
    python3 scripts/check_contrast.py            # rapport complet
    python3 scripts/check_contrast.py --strict   # code de sortie 1 si un seuil texte n'est pas atteint

Seuils : 4.5 pour le texte courant, 3.0 pour les éléments d'interface (accent, icônes).
Les fonds rgba() (divider, scrim) sont ignorés.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_themes as bt  # noqa: E402


def lum(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def pairs(mode, accent):
    s = bt.SURFACES[mode]
    acc_l, acc_d, on_l, on_d = accent
    acc, on_acc = (acc_l, on_l) if mode == "light" else (acc_d, on_d)
    # (libellé, premier plan, fond, seuil)
    return [
        ("texte / fond", s["text"], s["bg"], 4.5),
        ("texte secondaire / fond", s["text2"], s["bg"], 4.5),
        ("texte / piste (champs)", s["text"], s["track"], 4.5),
        ("texte sur accent", on_acc, acc, 4.5),
        ("accent / fond", acc, s["bg"], 3.0),
        ("avertissement / fond", s["warning"], s["bg"], 3.0),
        ("erreur / fond", s["error"], s["bg"], 3.0),
        ("succès / fond", s["success"], s["bg"], 3.0),
        ("info / fond", s["info"], s["bg"], 3.0),
    ]


def main():
    strict = "--strict" in sys.argv
    failures = 0
    for name, accent in bt.ACCENTS.items():
        for mode in ("light", "dark"):
            for label, fg, bg, need in pairs(mode, accent):
                r = ratio(fg, bg)
                ok = r >= need
                failures += not ok
                print(f"{'OK  ' if ok else 'FAIL'} {name:<20} {mode:<5} {label:<26} {r:5.2f} (min {need})")
    print(f"\n{failures} échec(s)")
    return 1 if strict and failures else 0


if __name__ == "__main__":
    sys.exit(main())
