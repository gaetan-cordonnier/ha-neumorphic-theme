# CLAUDE.md

Thème Home Assistant Neumorphic (clair + sombre, 5 accents, menthe par défaut), distribué via HACS.
Dépôt : https://github.com/gaetan-cordonnier/ha-neumorphic-theme
Dépôt voisin consommateur des tokens : `../ha-neumorphic-cards` (cartes Lovelace, `dist/neumorphic-cards.js`).

Au démarrage d'une session, lire aussi `docs/passation.md` (contexte, décisions, points ouverts).

## Règle centrale

`themes/neumorphic.yaml` est GÉNÉRÉ. La source unique est `scripts/build_themes.py`. Les hooks du projet bloquent l'édition directe du YAML et le régénèrent après chaque modification du script.

## Flux de travail

- Les nouveaux développements se font sur la branche `develop` (créée depuis `main`). Ne pas coder directement sur `main`.
- `main` ne reçoit une fonctionnalité qu'une fois testée et validée par l'utilisateur sur son instance Home Assistant. Merge de `develop` vers `main` seulement sur demande explicite. Le hook `guard_commit.py` demande confirmation pour tout commit ou push sur `main`.
- Avant d'écrire le code d'une nouvelle fonctionnalité ou d'un changement visuel : produire un aperçu du rendu (skill `/preview`), le présenter à l'utilisateur et attendre sa validation. Aucun code de production avant ce feu vert. Si l'aperçu est refusé ou modifié, le refaire.

## Commandes

```bash
python3 scripts/build_themes.py            # régénère themes/neumorphic.yaml
python3 scripts/build_themes.py --check    # vérifie que le YAML est à jour (CI)
python3 scripts/check_contrast.py          # rapport de contraste WCAG (--strict pour un code de sortie)
```

La CI (`.github/workflows/validate.yml`) exécute `--check` et vérifie que les clés `light` et `dark` de chaque variante sont identiques.

## Architecture du générateur

- `ACCENTS` : une ligne par variante (clair, sombre, texte sur accent clair, texte sur accent sombre).
- `SURFACES` : palettes `light` et `dark` (fond, ombres, textes, états).
- `common_vars()` : rayons et formes identiques dans les deux modes.
- `mode_vars(mode, accent)` : toutes les variables par mode. Toute clé ajoutée doit exister en clair ET en sombre.
- `render()` : sortie YAML, valeurs entre guillemets.

## Conventions

- Aucune entité, intégration ou chemin propre à une instance dans le thème. Seules des variables CSS Home Assistant ou de cartes documentées.
- Les tokens `--nm-*` (`nm-bg`, `nm-shadow-dark`, `nm-shadow-light`, `nm-accent`, `nm-raised`, `nm-raised-sm`, `nm-inset`, `nm-inset-sm`, `nm-radius`, `nm-radius-sm`) forment une API publique (le générateur en définit d'autres : `nm-btn`, `nm-knob-*`, `nm-engrave-*`, `nm-glow`, `nm-accent-soft`… : même règle). Les renommer ou les supprimer impose une version majeure et la mise à jour de `docs/COMPATIBILITY.md` et de `ha-neumorphic-cards`.
- Ne pas affirmer qu'une variable Home Assistant existe sans l'avoir vérifiée dans la documentation du frontend ou dans un thème de référence.
- Nouvelle variante d'accent : skill `/add-accent`.
- README et COMPATIBILITY en anglais, PLAN en français, messages de commit en français au format `feat:`, `fix:`, `docs:`.
- Cible de test : Home Assistant 2026.12. La recette visuelle se fait sur une instance réelle (clair, sombre, mobile, tablette, kiosque). Aucun test automatisé ne remplace cette étape, le dire quand un changement est purement visuel.

## Harnais Claude Code (`.claude/`)

| Élément | Rôle |
|---|---|
| `hooks/guard_edit.py` | Bloque l'édition de `themes/neumorphic.yaml` |
| `hooks/regen_theme.py` | Régénère le YAML après modification de `build_themes.py` |
| `hooks/guard_commit.py` | Refuse commit et push si le YAML est périmé ; demande confirmation sur `main` |
| `agents/theme-reviewer` | Relecture : parité clair/sombre, contraste, impact sur les tokens |
| `skills/add-accent` | Ajout d'une variante d'accent |
| `skills/check-contrast` | Analyse et correction des contrastes |
| `skills/preview` | Aperçu visuel à valider avant tout code |
| `skills/release` | Release HACS : merge `develop` vers `main` après validation (invocation manuelle uniquement) |

## État connu des contrastes

Au 2026-12-15, `check_contrast.py` signale 31 échecs, tous en mode clair (texte secondaire à 3.01, texte sur accent de 2.74 à 4.11 selon la variante, accent menthe à 2.00 sur le fond, couleurs d'état entre 1.63 et 2.48). Le mode sombre passe partout. Ne pas brancher `--strict` en CI avant d'avoir décidé des corrections avec l'auteur : le faible contraste est en partie inhérent au style neumorphique.

## À ne pas committer

`images-example/` est actuellement non suivi : demander avant de l'ajouter (images volumineuses, doublon de `docs/inspiration/`).
