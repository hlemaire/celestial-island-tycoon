---
tags: [systeme, tycoon, map]
updated: 2026-12-22
---
# Tycoon et map

Retour à [[00 - Accueil]].

> [!info] Mis à jour depuis
> Cette note décrit le tycoon et la map jusqu'à la v9. L'apparence a été refaite : [[Monde et zones]], [[Plateformes de construction]], [[Droppers et machines]], [[Bâtiments des pets]]. Le hub n'est plus en croix et l'arène du boss est une île à part ([[Arène Céleste]]).

## Tycoon
- 20 constructions dans l'ordre de progression, achetées par dalles physiques sur l'île.
- Collecteur physique, convoyeur animé, mode duo avec droits, sauvegarde.
- Duo (v151) : l'île se paie **toujours avec l'argent du propriétaire**, même quand le partenaire construit. Un ami riche ne peut plus acheter l'île d'un autre.
  - Collecte : le propriétaire reçoit 100 %, le partenaire un petit bonus calculé sur **sa propre** production. Revenus : +10 % chacun.
  - Récolte d'une terre : limitée au plus petit des deux revenus.
  - Réglages : `GameConfig.DuoIncomeBonus`, `DuoHelpShare`, `DuoHelpMaxSeconds`, `DuoHelpMinPerLevel`.
- Serveur plein (v151) : un joueur arrivé sans île reçoit la première qui se libère.
- Départ du propriétaire (v92) : le contenu du collecteur lui est versé avant la sauvegarde.
- 8 plots de joueurs, hub central en croix, îles flottantes et ponts.
- Affichages 3D réduits (portée 18 studs, invites à 10–12 studs). Écran de chargement avec avatar, barre et fondu.
- HUD : icônes importées (marteau/brique, patte, œuf, deux joueurs, île, bouclier, pièce). La barre du bas n'affiche que l'argent. La boutique s'appelle « Constructions ».

## Améliorations à niveaux (v7, autorisé par l'utilisateur)
- Config `ReplicatedStorage.Shared.Config.UpgradeConfig` : 3 pistes × 10 niveaux, achetées depuis le menu **Améliorations**.

| Piste | Bonus / niveau | Prix de base | Croissance |
|---|---|---|---|
| `Speed` Vitesse de production | +6 % vitesse | 300 | ×2,5 |
| `Collect` Bonus de collecte | +8 % par collecte | 450 | ×2,5 |
| `Income` Revenus | +5 % revenus | 600 | ×2,6 |

- Profil : nouveau champ `Upgrades = {Speed, Collect, Income}` (défaut 0, nettoyé par `reconcile` via `UpgradeConfig.Sanitize`), envoyé au client dans l'instantané.
- `Bonus.IncomePerSecond(..., upgrades)` ajoute Income au multiplicateur d'argent et Speed au multiplicateur de vitesse ; `Bonus.CollectMultiplier(..., upgrades)` ajoute Collect. `ProductionService` passe `profile.Upgrades` du propriétaire.
- Serveur : `UpgradeService` (fonction distante `UpgradeAction`, « Buy », piste) : piste connue, niveau max, `TrySpend`, sauvegarde demandée.
- La « capacité de stockage » de la maquette n'existe pas (collecteur illimité) : remplacée par **Bonus de collecte**, choix de l'utilisateur.

## Îles = zones du plot (v7)
- Les 3 îles du menu **Îles** sont la zone principale, `zoneEast` « Extension Est » (7 500, requiert `drill4`) et `zoneNorth` « Extension Nord » (120 000, requiert `starReactor`). Le menu ajoute le Hub et l'île du partenaire duo ; il remplace l'ancien menu Voyage.
- Serveur : `IslandService` (fonction distante `IslandAction`) : « Unlock » appelle `PurchaseService.TryBuy(player, index, itemId, true)` (le paramètre `fromMenu` dispense de la dalle ; depuis la v8 il vaut pour **tous** les objets, via aussi la fonction `BuildAction` du menu Constructions, et peut être coupé pour les non-zones par l'interrupteur admin « Construction depuis le menu » ; nouveau refus « Emplacement déjà occupé ») ; « Visit » main / east / north / hub / partner (zone débloquée exigée). Points d'arrivée : est `(88, 0, 6)`, nord `(0, 6, 64)` dans le repère du plot. `PlotService.TeleportTo` exposé.
- Île « actuelle » côté client : position dans le repère `Origin` du plot (X > 62 est, Z > 62 nord), sinon île partenaire, sinon Hub.

## Nettoyage de la map (étape 1, validé)
- `WorldController` : l'animation de montée des zones déplace maintenant les pièces avec `BulkMoveTo` depuis leurs positions finales (les pièces répliquées tard dérivaient de +22 à +45 studs).
- `WorldService` : décor du hub limité à la vraie île en croix, escaliers de l'arène refaits (2 marches), seconde île du hub décalée de −0,02 pour éviter le scintillement.
- `TycoonConfig` : réservoir à nuages décalé (position `28,0,29`, dalle `28,0,41`) pour ne plus chevaucher le coffre-fort.
- Emojis retirés des panneaux du monde et du sol du collecteur.

> [!question] Non traité
> Cristaux sous les îles (supposés voulus). Plots 2 à 8 contrôlés seulement par audit en code.

## Fontaines (v66)
Refaites à la demande de l'utilisateur, dans `Server.World.Fountains` :
- **Hub** (`Sky`, au centre de la place depuis la v110) : une petite île volante verse ses cascades dans une vasque, entourée de baleines et de lanternes.
- **Fontaine Étoilée** à acheter (`Star`) : bassin en étoile, carpes, cristaux, croissant et grande étoile dorée.
- **Jardin** (`Lotus`) : petit bassin avec un lotus rose, dans le jardin à acheter et la zone Jardins.

Prix, bonus et emplacements inchangés. Les icônes des menus montrent les nouveaux modèles. Le jardin à acheter ne passe plus par la « finition » automatique de `Machines`, qui le rendait gris.
