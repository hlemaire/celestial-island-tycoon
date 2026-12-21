---
tags: [systeme, tycoon, map]
updated: 2026-12-21
---
# Tycoon et map

Retour à [[00 - Accueil]].

## Tycoon
- 20 constructions dans l'ordre de progression, achetées par dalles physiques sur l'île.
- Collecteur physique, convoyeur animé, mode duo avec droits, sauvegarde.
- 8 plots de joueurs, hub central en croix, îles flottantes et ponts.
- Affichages 3D réduits (portée 18 studs, invites à 10–12 studs). Écran de chargement avec avatar, barre et fondu.
- HUD : icônes importées (marteau/brique, patte, œuf, deux joueurs, île, bouclier, pièce). La barre du bas n'affiche que l'argent. La boutique s'appelle « Constructions ».

## Nettoyage de la map (étape 1, validé)
- `WorldController` : l'animation de montée des zones déplace maintenant les pièces avec `BulkMoveTo` depuis leurs positions finales (les pièces répliquées tard dérivaient de +22 à +45 studs).
- `WorldService` : décor du hub limité à la vraie île en croix, escaliers de l'arène refaits (2 marches), seconde île du hub décalée de −0,02 pour éviter le scintillement.
- `TycoonConfig` : réservoir à nuages décalé (position `28,0,29`, dalle `28,0,41`) pour ne plus chevaucher le coffre-fort.
- Emojis retirés des panneaux du monde et du sol du collecteur.

> [!question] Non traité
> Cristaux sous les îles (supposés voulus). Plots 2 à 8 contrôlés seulement par audit en code.
