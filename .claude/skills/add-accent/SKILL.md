---
name: add-accent
description: Ajoute une variante de couleur d'accent au thème (ligne dans ACCENTS), régénère le YAML, vérifie les contrastes et met à jour la documentation. Argument : nom et couleur souhaitée.
---

Ajout d'une variante d'accent, par exemple `Neumorphic Violet`. La variante par défaut s'appelle `Neumorphic` (menthe) : ne pas la renommer.

1. Lire `scripts/build_themes.py` (dictionnaire `ACCENTS`) et choisir le tuple `(clair, sombre, texte sur accent clair, texte sur accent sombre)`. La version sombre est plus claire et plus lumineuse que la version claire.
2. Ajouter la ligne dans `ACCENTS`, avec le préfixe `Neumorphic ` dans le nom. Le hook régénère `themes/neumorphic.yaml`.
3. Lancer `python3 scripts/check_contrast.py` et filtrer sur le nouvel accent. Ajuster les teintes jusqu'à atteindre 4.5 (texte sur accent) et 3.0 (accent sur fond).
4. Ajouter la variante au tableau « Variants » de `README.md`.
5. Lancer `python3 scripts/build_themes.py --check`.
6. Proposer un commit au format `feat: variante d'accent <nom>`.
