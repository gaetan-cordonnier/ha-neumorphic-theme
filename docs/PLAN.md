# Plan de réalisation

Thème global Home Assistant de style Neumorphism, clair + sombre, publiable via HACS.

## Références visuelles
Voir `docs/inspiration/` (ex01 à ex04) : double ombre claire/sombre sur un fond unique,
éléments en relief (cartes, boutons) et en creux (champs, pistes de curseur), angles très
arrondis, un seul accent coloré pour les états actifs.

## Contraintes
- Mode clair et mode sombre dans le même thème (`modes:` de Home Assistant).
- Utilisable par toute la communauté : aucune entité ni intégration codée en dur,
  tout passe par les variables CSS standard de Home Assistant.
- Compatible avec les cartes custom courantes (Mushroom, button-card, card-mod, kiosk-mode,
  alarmo-card, weather-radar-card, horizon-card, camera-gallery-card, charger-card,
  thermostat-dark-card, waze-travel-time) et les couleurs d'état des intégrations.

## Étapes
1. **Cadrage** : plan, images de référence. *(fait)*
2. **Tokens + générateur** : un seul fichier source (`scripts/build_themes.py`) génère le YAML,
   pour éviter de dupliquer les variantes d'accent.
3. **Thème de base** : variables HA natives (cartes, en-têtes, barre latérale, champs, interrupteurs,
   curseurs, dialogues, tableaux, énergie, couleurs d'état).
4. **Variantes d'accent** : Indigo (défaut), Ocean, Emerald, Amber, Rose.
5. **Compatibilité cartes custom** : variables Mushroom en premier, puis relevé carte par carte
   (`docs/COMPATIBILITY.md`).
6. **Couche card-mod (optionnelle)** : ombres en creux sur champs et pistes de curseur,
   dialogues, barre latérale. À valider visuellement sur une vraie instance.
7. **Documentation et distribution** : README, `hacs.json`, licence, CI (lint YAML + test de génération).
8. **Recette** : test sur l'instance de l'auteur (HA 2026.12), clair/sombre, mobile/tablette/kiosque.
