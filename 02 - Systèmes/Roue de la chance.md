---
tags: [systeme, recompenses, boutique, roue]
updated: 2026-12-24
---
# Roue de la chance

Retour à [[00 - Accueil]]. Créée en **v66** à la demande de l'utilisateur. Voir aussi [[Récompenses et fidélisation]] et [[Boutique Premium]].

![[Wheel.png|120]]

## Pour le joueur
- Onglet **Roue** de la fenêtre Cadeaux. Un bouton « Roue » dans la boutique y mène aussi.
- **Un tour gratuit toutes les 24 h**. Ensuite, des tours vendus en Robux, sans limite.
- Les tours achetés ou gagnés restent en réserve. Le tour gratuit est toujours utilisé en premier.

## Lots et chances (`Shared.Config.WheelConfig`)
| Lot | Chance |
|---|---|
| **Kitsune Céleste** (pet spécial, seulement ici) | 0,2 % |
| **Œuf Stellaire** (399 Robux en boutique) | 1 % |
| Pièces : 180 min de production | 1,3 % |
| Œuf Volcan | 2 % |
| Boost Production | 2,5 % |
| Pièces : 45 min | 5 % |
| Un tour offert | 7 % |
| Œuf Lagon | 9 % |
| Potion de Chance | 14 % |
| Pièces : 15 min | 16 % |
| Potion de Production | 18 % |
| Pièces : 5 min | 24 % |

- La somme doit faire 100 : sinon le jeu affiche une erreur au démarrage.
- Les chances sont affichées à côté de la roue. Les boosts de chance ne les changent pas.
- L'ordre des lots suit les couleurs de l'image : ne pas le changer sans refaire l'image.
- Les deux lots rares sont annoncés à tout le serveur.

## Tours vendus (`PremiumConfig`, onglet `Wheel`)
Créés sur Roblox le 24 déc. 2026 (v68), avec icônes et textes en anglais et en français.

| Produit | Sur Roblox | Prix (Robux) | ProductId | Icône |
|---|---|---|---|---|
| Tour1 : 1 tour | 1 Wheel Spin | 29 | 3751453977 | ![[Product_Spin1.png\|60]] |
| Tour5 : 5 tours | 5 Wheel Spins | 119 | 3751454109 | ![[Product_Spin5.png\|60]] |
| Tour10 : 10 tours | 10 Wheel Spins | 199 | 3751454131 | ![[Product_Spin10.png\|60]] |

Les descriptions renvoient aux chances affichées dans le jeu : rien à corriger sur Roblox si les chances changent.

> [!warning] Hasard payant
> Garder `Random = true` : les tours sont bloqués dans les pays où le hasard payant est restreint. Le tour gratuit y reste disponible. À déclarer dans le questionnaire de contenu.

## Fonctionnement (`RewardService`)
- Le serveur tire le lot et l'enregistre **avant** l'animation (`Rewards.Win`). Il est remis quand la roue s'arrête.
- Fenêtre fermée ou déconnexion : le lot est remis tout seul. Inventaire de pets plein : il attend, avec un message.
- Sauvegarde : `Rewards.WheelAt` (dernier tour gratuit), `Spins` (réserve), `Win` (lot en attente).
- Affichage : `RewardsController.WheelPage`. Images : `Icons.Ids.Wheel`, disque `90894606360875`, cadre `102762855700519`.

## Kitsune Céleste
Renard des neiges à neuf queues, croissant d'or et feux follets. +200 % monnaie, +100 % vitesse des machines, +40 % chance. Modèle dans `PetModelBuilder` (141 pièces). `Wheel = true` dans `PetConfig` le retire des onglets de la boutique.

## Tester (`ServerStorage.DevTools`)
- `("Wheel", nom, { Win = 7 })` : impose le lot en attente (rang dans la liste du fichier).
- `("Wheel", nom, { Draws = 200000 })` : compte les tirages.
- `("Clock", nom, secondes)` : avance l'horloge. `("PremiumBuy", nom, "Tour5", "reçu")` : achat simulé.

## Vérifié en jeu
- Tour gratuit, attente de 24 h, tours en réserve, les 12 lots, 200 000 tirages conformes aux chances.
- Achats simulés, reçu rejoué sans effet, inventaire plein, lot gardé après reconnexion.
- Pays restreint simulé : boutons d'achat gris « Indisponible », achat bloqué par le serveur, tour gratuit toujours possible. Prix et région redemandés à chaque ouverture de l'onglet (v68).
- Français et anglais, taille téléphone simulée, 60 images par seconde, console propre.
- Non testé : vrai achat, vrai téléphone, vrai DataStore.
