# Passation : ha-neumorphic-theme

Document à lire en premier dans une nouvelle session Claude Code. Il résume le contexte, les décisions et la suite. Les règles permanentes sont dans `CLAUDE.md`.

## Objectif

Thème global Home Assistant de style neumorphique, clair et sombre dans le même thème, publiable via HACS. Aucun nom d'entité ni d'intégration codé en dur : tout passe par les variables CSS standard de Home Assistant. Cible de test : Home Assistant 2026.12.

Dépôt : https://github.com/gaetan-cordonnier/ha-neumorphic-theme
Dépôt voisin (cartes Lovelace qui consomment les tokens `--nm-*`) : `../ha-neumorphic-cards`

## État actuel

- Source unique : `scripts/build_themes.py`. Le fichier `themes/neumorphic.yaml` est généré, ne jamais l'éditer à la main (un hook le bloque).
- Variantes dans `ACCENTS` : `Neumorphic` (menthe, défaut), `Neumorphic Indigo`, `Neumorphic Ocean`, `Neumorphic Amber`, `Neumorphic Rose`. Chacune contient les modes clair et sombre.
- Le générateur produit, en plus des tokens de base, des tokens `--nm-*` pour les ombres, les boutons, les molettes, les jauges, la lueur et l'accent doux (liste dans `mode_vars`).
- Documentation : `README.md` (anglais), `docs/COMPATIBILITY.md` (anglais), `docs/PLAN.md` (français, plan initial).
- CI : `.github/workflows/validate.yml` vérifie que le YAML est à jour et que les clés `light` et `dark` sont identiques.

## Commandes

```bash
python3 scripts/build_themes.py            # régénère le YAML
python3 scripts/build_themes.py --check    # vérifie qu'il est à jour
python3 scripts/check_contrast.py          # rapport de contraste WCAG
```

## Décisions prises

- Nouveaux développements sur `develop`. `main` ne reçoit que des fonctionnalités testées et validées par l'auteur sur son instance. Le hook `guard_commit.py` demande confirmation pour tout commit ou push sur `main`.
- Avant de coder une fonctionnalité ou un changement visuel : produire un aperçu avec la skill `/preview`, le faire valider, puis coder.
- Les tokens `--nm-*` forment une API publique. Les renommer ou les supprimer impose une version majeure et une mise à jour du dépôt des cartes.
- Claude Design a été écarté comme lien avec ces dépôts : le projet autonome est fermé depuis le 14 décembre 2026 et `/preview` couvre le besoin.

## Points ouverts

1. Contrastes : `check_contrast.py` signale 31 échecs, tous en mode clair (texte secondaire à 3.01, texte sur accent de 2.74 à 4.11 selon la variante, accent menthe à 2.00 sur le fond, couleurs d'état entre 1.63 et 2.48). Le mode sombre passe partout. À arbitrer avec l'auteur : corriger ou accepter certains écarts propres au style. Ne pas brancher `--strict` en CI avant cette décision.
2. `docs/COMPATIBILITY.md` : plusieurs cartes tierces sont marquées « To verify » (alarmo-card, weather-radar-card, horizon-card, camera-gallery-card, charger-card, waze-travel-time). Vérification visuelle à faire sur une instance réelle.
3. Recette visuelle sur Home Assistant 2026.12 : clair, sombre, mobile, tablette, kiosque. Aucun test automatisé ne la remplace.
4. Aucun tag ni release GitHub à ma connaissance : vérifier avec `git tag` avant la première release (skill `/release`).

## Harnais Claude Code

Détail dans `CLAUDE.md`. Hooks : `guard_edit.py`, `regen_theme.py`, `guard_commit.py`. Agent : `theme-reviewer`. Skills : `/add-accent`, `/check-contrast`, `/preview`, `/release`.

## Première action suggérée

Lire `CLAUDE.md` et ce fichier, lancer `build_themes.py --check` et `check_contrast.py`, puis demander à l'auteur quel point ouvert traiter. Pour tout travail visuel, commencer par `/preview`.
