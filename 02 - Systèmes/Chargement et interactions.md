---
tags: [systeme, interface, interactions]
updated: 2026-12-22
---
# Chargement et interactions

Retour à [[00 - Accueil]]. Créés en **v31**. Style général : [[Interface style brique]].

## Écran de chargement (`ReplicatedFirst.LoadingScreen`)
- Panorama des îles, logo, nuages animés, barre de progression réelle (7 s minimum), conseils qui défilent.
- Le HUD est masqué puis apparaît en fondu.
- Chargement trop long : message, puis bouton « Entrer dans le jeu ».
- Réglages dans `LoadingConfig`.

## Interactions (`InteractionController`, `InteractionConfig`)
Un seul panneau pour tout le jeu, à la place des invites Roblox.

| Action | Où |
|---|---|
| Construire | plateformes (rouge avec le montant manquant si trop pauvre) |
| Améliorer | machines : ouvre les Améliorations |
| Collecter | collecteur |
| Ouvrir | présentoirs d'œufs |
| Équiper, Acheter, Voyager | musée des pets, boutique, Grand Hall |

De loin : petite fiche avec nom et prix. De près : panneau complet. Testé avec E, la souris et le toucher simulé.

## Menu de gauche
- Nouvelle icône Boutique (v32), lueur et bulle au survol sur les 8 boutons (v33), menu environ 20 % plus grand et plus espacé (v34).
- **v38** : l'échelle du HUD suit la taille réelle de l'écran. Avant, elle était lue une seule fois au démarrage et pouvait rester trop petite. Utiliser `ctx.OnScale(fn)` pour tout nouvel élément du HUD.
