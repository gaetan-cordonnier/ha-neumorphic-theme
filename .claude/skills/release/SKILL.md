---
name: release
description: Prépare une release HACS du thème (vérifications, tag semver, notes de version). Ne pousse jamais sans confirmation.
disable-model-invocation: true
---

1. `git status` propre, travail sur `develop`, fonctionnalités confirmées testées et validées par l'utilisateur. Le merge `develop` vers `main` (`--ff-only` si possible) n'a lieu qu'après son accord explicite.
2. `python3 scripts/build_themes.py --check` doit afficher OK.
3. `python3 scripts/check_contrast.py` : résumer les échecs restants.
4. Lire `git log` depuis le dernier tag (`git describe --tags --abbrev=0`, absent si première release) et rédiger les notes en français, groupées par `feat`, `fix`, `docs`.
5. Proposer le numéro de version semver : un nouveau token ou une nouvelle variante est mineur, un renommage ou une suppression de token `--nm-*` est majeur (il casse `ha-neumorphic-cards`).
6. Demander confirmation, puis créer le tag annoté et la release GitHub (`gh release create`). HACS lit les releases GitHub.
