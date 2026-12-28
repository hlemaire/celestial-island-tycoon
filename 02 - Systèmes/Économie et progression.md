---
tags: [systeme, economie, equilibrage]
updated: 2026-12-28
---
# Économie et progression

Retour à [[00 - Accueil]]. Refaite en **v50** : un joueur arrivait au Rebirth en 5 minutes.

## Rythme visé
| Étape | Durée estimée, sans achat Robux |
|---|---|
| Premier Rebirth (v205) | environ 40 min : 31 min en optimisant, 55 min en jouant lentement (avant : 46 à 90) |
| Rebirths suivants (v146, inchangés) | environ 90 min en jouant lentement (86 à 111 min) ; bien moins en optimisant avec de bons pets |
| Avec tous les pass (cas du créateur) | premier : 14 à 23 min ; suivants : 36 à 46 min en jouant lentement |

> [!note] Estimation
> Chiffres d'une simulation, pas de vraies parties. À ajuster après les premières statistiques.
> Le créateur possède d'office ses pass : il joue en x2.50 et va bien plus vite qu'un vrai joueur.

## Prix de départ (v205)
- Jusqu'au premier Rebirth, les constructions de 3 000 pièces et plus coûtent **45 % de moins** : `TycoonConfig.FirstIsland`. Le premier Rebirth coûte 800K au lieu de 1,5M.
- Après, les prix normaux reviennent. La fenêtre Rebirth l'annonce : « Perdus : ... prix de départ ».
- Règle de code : tout prix affiché ou encaissé passe par `TycoonConfig.At(item, rebirths)`. L'île porte l'attribut `Rebirths` pour les écrans des autres joueurs.
- Pourquoi une remise et pas une baisse des prix : les 20 premières constructions sont rachetées à chaque Rebirth, une baisse aurait accéléré tout le jeu.

## Ce qui règle la vitesse
- `TycoonConfig` : prix et production des 44 constructions (20 de base, 4 par terre de Rebirth).
- `RebirthConfig.Costs` : 800K (1,5M avant la v205), 6M, 24M, 96M, 380M, 1,5B, 6B, puis x1,6. L'écart est régulier (environ x4) depuis la v146 ; avant, il allait de x5 à x26.
- `UpgradeConfig` : trois améliorations de 10 niveaux.
- `GameConfig` : 50 pièces au départ, +2 % de production par niveau.

## Cadeaux adaptés au niveau
- Les récompenses en pièces sont des **minutes de production**, avec un petit minimum multiplié par le niveau.
- Exemple, cadeau du jour 1 : 40 pièces pour un nouveau joueur, au lieu de 1 000 avant. Un joueur avancé reçoit 10 minutes de sa production.
- Même principe pour la Pluie de Pièces, le Golem, l'arène, les cristaux des terres et les packs de pièces.

## Scripts
`RewardConfig`, `TutorialConfig`, `GameConfig`, `ProductionService`, `Bonus.Permanent` (tout multiplicateur permanent passe par là).
