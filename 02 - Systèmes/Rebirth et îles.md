---
tags: [systeme, rebirth, iles]
updated: 2026-12-27
---
# Rebirth et îles débloquables

Retour à [[00 - Accueil]]. Voir aussi [[Tycoon et map]], [[Interface style brique]], [[Plateformes de construction]].

## Une nouveauté par Rebirth (v146)
| Rebirth | Nouveauté | Ce qu'elle change |
|---|---|---|
| 1 | Épreuves célestes | vagues d'ennemis, voir [[Combat et arène entre joueurs]] |
| 2 | Marteau du tonnerre | arme lente et forte |
| 3 | Pets dorés | fusion de trois pets, voir [[Système de pets]] |
| 4 | Double saut | rebond en l'air |
| 5 | Dagues jumelles | arme très rapide |
| 6 | Ailes célestes | planer en gardant saut enfoncé |
| 7 | Lance stellaire | arme à longue portée |
| 8 | Pets arc-en-ciel | fusion de trois pets dorés |
| 9 | Épreuves cauchemar | ennemis plus forts, récompenses doublées |

- La fenêtre Rebirth montre les neuf nouveautés ; après un Rebirth, une fenêtre « Nouveauté ! » propose de l'essayer.
- Réglages : `Shared.Config.FeatureConfig`. Les terres restent, en plus.

## Refonte visuelle des terres (v157)
| Terre | Grand décor de fond | Constructions refaites |
|---|---|---|
| Mines | falaise, géode ouverte, cristaux géants, voie suspendue | Rails Turbo (looping), Grande Mine, Filon Géant |
| Chimique | fiole colossale, tubes, champignons géants | Pompe à Élixir, Cuve Monumentale, Serre aux Potions |
| Énergie | tour foudroyée sous un orage | Bobines Jumelles, Anneau de Foudre |
| Stellaire | croissant de lune, planètes, îlots | Cœur Stellaire |
| Fusion | soleil artificiel tenu par quatre griffes | Tours de Refroidissement, Réacteur à Fusion |
| Légendaire | gardien d'or, soleil rayonnant, colonnade | Trésor Royal, Palais Doré, Arbre Légendaire |

- Chaque terre a aussi son sol, son pont, son entrée, sa place centrale et ses petits décors.
- 14 constructions sur 24 refaites. Gardées telles quelles : les six machines à wagonnet, Phare Électrique, Télescope d'Or, Portail des Étoiles, Dôme de Contrôle.
- Prix, revenus, emplacements et sauvegardes inchangés.
- Scripts dans `Server.World` : `ScapeKit` (outils), `LandScapes` (décors), `LandMonuments` (constructions). `Lands` les assemble ; `Lands.Contains` compte la terrasse du fond.
- Piège : une pièce transparente placée derrière du verre disparaît. Le liquide d'une fiole doit être opaque.
- Nuages d'horizon repoussés à 690 studs et plus : l'un recouvrait la terre de Fusion.

## Terres : principe (v50) : chaque Rebirth agrandit l'île
> [!important] Remplace le principe v39 ci-dessous
> Avant, une petite île à droite changeait seulement d'apparence. Maintenant, chaque Rebirth **ajoute une vraie terre** reliée par un pont, où l'on marche, construit et récolte.

| Rebirth | Terre gagnée | Prix du Rebirth | Construction exigée |
|---|---|---|---|
| 1 | Mines | 1,5M | Statue du Gardien |
| 2 | Chimique | 6M | dernière des Mines |
| 3 | Énergie | 24M | dernière de la terre Chimique |
| 4 | Stellaire | 96M | dernière de la terre d'Énergie |
| 5 | Fusion | 380M | dernière de la terre Stellaire |
| 6 | Légendaire | 1,5B | dernière de la terre de Fusion |
| 7 et plus | bonus seulement | 6B, puis x1,6 | dernière de la terre Légendaire |

- Les terres font le tour de l'île et restent **pour toujours**. Chacune a 4 constructions à racheter et un cristal à récolter toutes les 5 minutes.
- Bonus : +50 % de revenus par Rebirth, plus celui de la terre la plus avancée (+5 à +30 %).
- Le « style » (couleurs d'une terre sur l'île principale) est seulement décoratif.
- Scripts : `RebirthConfig`, `World.Lands`, `World.LandMachines`, `Systems.LandService`, `Controllers.LandsController`.
- Un administrateur peut donner, retirer ou fixer les Rebirths d'un joueur (v80, voir [[Panneau Admin]]).
- Vérifié le 24 déc. : Rebirth réel au clic, argent remis à 50, terre ajoutée, badge mérité, console propre.
- Voir [[Économie et progression]].

## Historique : principe v39 (22 déc. 2026)
- **Le tycoon change d'île** : chaque joueur garde son plot ; l'île choisie l'habille (terrain, îlot, monument, accessoires des machines) et donne son propre bonus. « Voyager » = installer son tycoon sur cette île, sans remise à zéro.
- **Condition** : avoir construit la **Statue du Gardien** et payer **500K**, doublé à chaque Rebirth (500K, 1M, 2M…).
- **Bonus** : +50 % de revenus par Rebirth, pour toujours (x1,5, x2, x2,5…), multiplié par le bonus de l'île active.
- **Remis à zéro** : argent (50), constructions (extensions Est et Nord comprises), améliorations à niveaux, collecteur.
- **Conservés** : pets, potions, achats Premium, niveau, statistiques.
- **Une île par Rebirth** : R1 Mines, R2 Chimique, R3 Énergie, R4 Stellaire, R5 Fusion, R6 Légendaire.

| Île | Rebirth | Bonus île | Ressource | Monument |
|---|---|---|---|---|
| 1 Céleste | 0 | 0 | Cubes colorés | île d'origine |
| 2 Mines | 1 | +5 % | Minerais et gemmes | entrée de mine, rails, wagonnet, cristaux bleus |
| 3 Chimique | 2 | +10 % | Fioles d'élixir | grande cuve violette, cuves latérales, tuyaux |
| 4 Énergie | 3 | +15 % | Cellules d'énergie | anneau tournant, éclair, bobines |
| 5 Stellaire | 4 | +20 % | Éclats d'étoile | cristaux géants, anneau rose tournant |
| 6 Fusion | 5 | +25 % | Plasma | réacteur sous dôme, cœur flottant |
| 7 Légendaire | 6 | +30 % | Lingots d'or | palais de marbre et d'or, cerisiers |

## Scripts
- **Nouveaux**
  - `ReplicatedStorage.Shared.Config.RebirthConfig` : îles, prix, bonus, `IncomeMultiplier`, `Sanitize`.
  - `ServerScriptService.Server.Systems.RebirthService` : `RebirthAction` (« Rebirth », « SetIsland »), tout validé serveur, limité à 1 appel/s.
  - `ServerScriptService.Server.World.IslandThemes` : `Apply(plot, id)` et `DressMachine`. Céleste restaure exactement l'île d'origine.
  - `StarterPlayerScripts.Client.Controllers.RebirthController` : panneau Rebirth avec confirmation en deux clics.
- **Réécrit** : `IslandsController` → menu « Îles Déblocables » (7 cartes sur 2 pages, voyage rapide Mon île / Est / Nord / Hub / Arène / Duo, progression).
- **Modifiés**
  - `DataService` : champs `Rebirths` et `Island` (ajoutés automatiquement aux anciens profils).
  - `ProductionService` : multiplicateur Rebirth × île, `ResetStored`.
  - `PurchaseService` : accessoire thématique des machines, `ResetTycoon`.
  - `SyncService` : `Rebirths`, `Island`, `RebirthCost`, `RebirthReady`, colonne « Rebirths » du classement.
  - `WorldService.IsOnPlot` : îlot thématique compté dans l'île.
  - `Net` : fonction `RebirthAction`.
  - `HudController` : bouton Rebirth (9 boutons), survol/clic animés, halo doré et pastille « ! » quand un Rebirth est possible.
  - `UI.Icons` : `Rebirth` et `Island_<Id>` (images importées).
  - `DevTools` : `SetRebirths`.

## Icône Rebirth (v40)
- Nouvelle tuile fournie le 22 déc. : fond violet, flèches roses, cristal bleu, couronne dorée. Détourée (coins transparents) sans déformation, importée en `rbxassetid://72763659665549` (`UI.Icons.Ids.Rebirth`).
- Dans la barre latérale, la tuile **remplace le fond du bouton** (fond et contour du bouton masqués) et fait 64 px visibles, comme les autres boutons (58 + contour). Même centre que les autres.
- Survol et clic : effet commun à tous les boutons (`UI.Pressable` + bulle). La seconde échelle ajoutée en v39 est retirée (elle pouvait entrer en conflit).
- Rebirth possible : halo doré tournant qui pulse doucement + pastille « ! ».
- La même tuile s'affiche en titre et au centre du panneau Rebirth (design du panneau inchangé).

## Îlot thématique
- Îlot de 40×40 à l'ouest de l'île (repère du plot : centre (-92, 0, -35)), relié par un pont à z = -35.
- Les deux rails de clôture qui barraient le pont sont coupés en deux morceaux, le reste de la clôture est intact.
- Bannières à emblème à l'entrée de l'île principale et de l'îlot.

## Tests faits (v39)
| Test | Résultat |
|---|---|
| Rebirth au clic réel (2 clics) | 600K → 50, 0 construction, île Mines, Rebirth 1, indicateur éteint |
| Revenus Rebirth 2 sur île Chimique | ×2,2 exact (2 × 1,10) |
| 7 îles appliquées puis Céleste | 0,08 à 0,18 s chacune, herbe et clôture d'origine restaurées |
| Passage du pont | aucun obstacle de la clôture jusqu'à l'îlot |
| Reconnexion simulée | Rebirth 2 et île Chimique conservés |
| Refus serveur | sans Statue, île non débloquée, requête invalide |
| Menu Îles au clic | pages 1 et 2, « Voyager », voyage rapide vers le Hub |

## Non testé
- Rendu 3D des îles et des monuments (captures Studio blanches) : **à regarder à l'œil**.
- Téléphone, et 2 joueurs (duo sur une île thématique).
- Vrai DataStore.
- Ressources thématiques des droppers (couleur des cubes) : pas encore faites, les machines gardent leurs cubes actuels.
