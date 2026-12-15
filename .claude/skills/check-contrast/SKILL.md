---
name: check-contrast
description: Mesure les contrastes WCAG de toutes les variantes du thème en clair et en sombre et propose des corrections de teintes dans build_themes.py.
---

1. Lancer `python3 scripts/check_contrast.py` et lire le rapport.
2. Pour chaque ligne FAIL, indiquer la paire de tokens concernée (clés de `SURFACES` ou `ACCENTS` dans `scripts/build_themes.py`) et proposer une valeur corrigée en gardant la teinte et en ajustant la luminosité.
3. Appliquer les corrections uniquement si l'utilisateur les valide, puis relancer le rapport.
4. Rappeler que le neumorphisme repose sur un faible contraste entre fond et ombres : seuls les textes et les éléments d'interface actifs sont soumis aux seuils.
