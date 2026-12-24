---
tags: [systeme, economie, equilibrage]
updated: 2026-12-24
---
# Économie et progression

Retour à [[00 - Accueil]]. Refaite en **v50** : un joueur arrivait au Rebirth en 5 minutes.

## Rythme visé
| Étape | Durée estimée, sans achat Robux |
|---|---|
| Premier Rebirth | environ 50 min |
| Rebirths suivants | 45 à 90 min chacun |

> [!note] Estimation
> Chiffres d'une simulation, pas de vraies parties. À ajuster après les premières statistiques.
> Le créateur possède d'office ses pass : il joue en x2.50 et va bien plus vite qu'un vrai joueur.

## Ce qui règle la vitesse
- `TycoonConfig` : prix et production des 44 constructions (20 de base, 4 par terre de Rebirth).
- `RebirthConfig.Costs` : 2,5M, 65M, 700M, 3,5B, 18B, 85B, 550B, puis x1,35 à chaque fois.
- `UpgradeConfig` : trois améliorations de 10 niveaux.
- `GameConfig` : 50 pièces au départ, +2 % de production par niveau.

## Cadeaux adaptés au niveau
- Les récompenses en pièces sont des **minutes de production**, avec un petit minimum multiplié par le niveau.
- Exemple, cadeau du jour 1 : 40 pièces pour un nouveau joueur, au lieu de 1 000 avant. Un joueur avancé reçoit 10 minutes de sa production.
- Même principe pour la Pluie de Pièces, le Golem, l'arène, les cristaux des terres et les packs de pièces.

## Scripts
`RewardConfig`, `TutorialConfig`, `GameConfig`, `ProductionService`, `Bonus.Permanent` (tout multiplicateur permanent passe par là).
