---
tags: [systeme, economie, equilibrage]
updated: 2026-12-27
---
# Économie et progression

Retour à [[00 - Accueil]]. Refaite en **v50** : un joueur arrivait au Rebirth en 5 minutes.

## Rythme visé
| Étape | Durée estimée, sans achat Robux |
|---|---|
| Chaque Rebirth (v146) | environ 90 min (86 à 111 min) |
| Avec tous les pass (cas du créateur) | 36 à 46 min |

> [!note] Estimation
> Chiffres d'une simulation, pas de vraies parties. À ajuster après les premières statistiques.
> Le créateur possède d'office ses pass : il joue en x2.50 et va bien plus vite qu'un vrai joueur.

## Ce qui règle la vitesse
- `TycoonConfig` : prix et production des 44 constructions (20 de base, 4 par terre de Rebirth).
- `RebirthConfig.Costs` : 1,5M, 6M, 24M, 96M, 380M, 1,5B, 6B, puis x1,6. L'écart est régulier (environ x4) depuis la v146 ; avant, il allait de x5 à x26.
- `UpgradeConfig` : trois améliorations de 10 niveaux.
- `GameConfig` : 50 pièces au départ, +2 % de production par niveau.

## Cadeaux adaptés au niveau
- Les récompenses en pièces sont des **minutes de production**, avec un petit minimum multiplié par le niveau.
- Exemple, cadeau du jour 1 : 40 pièces pour un nouveau joueur, au lieu de 1 000 avant. Un joueur avancé reçoit 10 minutes de sa production.
- Même principe pour la Pluie de Pièces, le Golem, l'arène, les cristaux des terres et les packs de pièces.

## Scripts
`RewardConfig`, `TutorialConfig`, `GameConfig`, `ProductionService`, `Bonus.Permanent` (tout multiplicateur permanent passe par là).
