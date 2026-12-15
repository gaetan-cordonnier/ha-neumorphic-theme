---
name: preview
description: Produit un aperçu visuel du rendu attendu (page HTML autonome) et le soumet à validation avant d'écrire le code du thème. À lancer avant tout changement de tokens, d'ombres, de couleurs ou de variante.
---

Objectif : valider le visuel avant de coder.

1. Reformuler en deux lignes le changement visé.
2. Créer `previews/<sujet>.html` (dossier ignoré par Git), page autonome sans dépendance. Y reproduire les éléments concernés (carte, tuile, bouton, champ, interrupteur, curseur, états actif/inactif) en clair ET en sombre, côte à côte, en réutilisant les valeurs de `SURFACES`, `ACCENTS` et les ombres de `scripts/build_themes.py` écrites en variables CSS `--nm-*`. L'aperçu est une maquette : il ne remplace pas le rendu réel dans Home Assistant, le préciser.
3. L'ouvrir pour l'utilisateur (`xdg-open` ou les outils navigateur si disponibles) et le décrire brièvement. Si la maquette est demandée en ligne, proposer de la publier en artifact privé.
4. Demander la validation, puis attendre. Corriger la maquette tant que le visuel n'est pas validé.
5. Seulement ensuite, coder sur `develop` dans `scripts/build_themes.py`.
