---
tags: [projet, architecture, roblox]
updated: 2026-12-25
---
# Architecture du projet

Retour à [[00 - Accueil]].

> [!important] Source de vérité
> Le **Studio MCP** fait foi. Il n'y a pas de copie complète sur disque : les scripts se lisent et s'éditent dans Studio (voir [[Outils et astuces de test]]).

## Dossiers principaux
| Emplacement | Contenu |
|---|---|
| `ReplicatedStorage.Shared.Config` | `GameConfig`, `TycoonConfig`, `PetConfig`, `EggConfig` |
| `ReplicatedStorage.Shared.Util` | `Net`, `PetAnimator` (client), `PetModels`, utilitaires |
| `ReplicatedStorage.Assets.Pets.<Id>` | 18 modèles de pets (voir [[Système de pets]]) |
| `ServerStorage.Tools.PetModelBuilder` | Générateur procédural des pets |
| `ServerStorage.DevTools` | Commandes de test en Studio |
| `ServerStorage.Backup_PetsV1` | Anciens scripts de pets (ne pas toucher) |
| `ServerScriptService.Server.Systems` | Services serveur (monde, sauvegarde, pets, œufs, duo, admin) |
| `StarterPlayerScripts.Client.Controllers` | `PetsController`, `EggsController`, `PetFollowController`, `WorldController` |
| `StarterPlayerScripts.Client.UI` | `Components` (kit d'interface), `Theme`, `Icons` |

## Interface
Le kit `Components` fournit `UI.new`, `Corner`, `Stroke`, `Gradient`, `Label`, `Button`, `Panel`, `Scroll`, `PetViewport`, `EggViewport`, et le style brique (voir [[Interface style brique]]).

## Réseau
- `Net.Function("PetAction")` : actions de pets (Equip, Unequip, Favorite, Delete, EquipBest), validées côté serveur.
- `Net.Function("HatchEgg")` et événement `HatchResult` : ouverture d'œufs.

## Sauvegarde
- `DataService` utilise le DataStore `IlesCelestes_Player_v1`.
- En Studio sans accès API : bascule automatique sur un magasin en mémoire (`SaveMode = StudioMemory`). Le vrai DataStore n'est donc **pas encore testé** ([[Reste à faire]]).

## Modules ajoutés (v12 à v38)
| Emplacement | Modules |
|---|---|
| `Shared.Config` | `UpgradeConfig`, `PotionConfig`, `EventConfig`, `BuildPadConfig`, `PremiumConfig`, `InteractionConfig` |
| `Server.World` | `Architecture`, `Props`, `Zones`, `Arena`, `Signs`, `Machines`, `Droppers`, `BuildPads` (voir [[Monde et zones]]) |
| `Server.Systems` | `PremiumService`, `PotionService`, `IslandService`, `UpgradeService`, `EventService`, `Events.Boss`, `Events.CoinRain` |
| `Client.Controllers` | `PremiumController`, `EventController`, `ArenaController`, `InteractionController`, `AdminController` (`Pages`, `EventsPage`, `AdminUI`), `AdminEventController` |
| `Client.AdminAbuse` | Cinématiques des événements administrateur (voir [[Admin Abuse]]) |
| `Client.EventFX` | `Manager`, `FX`, `DoubleCash`, `LuckBoost`, `CoinRain`, `Boss`, `GolemModel`, `Festival` |
| `ReplicatedFirst` | `LoadingScreen`, `LoadingConfig`, `LoadingStart` |

## Modules ajoutés (v46)
| Emplacement | Modules |
|---|---|
| `Shared.Config` | `RewardConfig`, `TutorialConfig` |
| `ServerStorage.Config` | `Codes` |
| `Server.Systems` | `RewardService`, `TutorialService`, `PassService`, `FriendService`, `EventRotation`, `LeaderboardService`, `Progress`, `Analytics` |
| `Client.Controllers` | `RewardsController`, `TutorialController`, `ChatController` |

- Multiplicateur permanent : toujours passer par `Bonus.Permanent` (Rebirth, île, pass, collection).
- Texte minimal du kit d'interface : 6 au lieu de 8, sinon les fins de texte disparaissent sur téléphone.
- Voir [[Récompenses et fidélisation]].

## Modules ajoutés (v49)
| Emplacement | Modules |
|---|---|
| `ReplicatedFirst` | `Locale` (moteur de langue), `Locale.LoadingTexts` |
| `Shared.Localization` | `Content`, `Interface`, `Messages`, `Admin` (français = anglais) |
| `Server.Systems` | `LanguageService` |
| `Client.Controllers` | `LanguageController` |

- **Tout nouveau texte** s'écrit en français dans le code, avec sa ligne anglaise dans `Shared.Localization`. Voir [[Langues]].
- Sauvegarde : champ facultatif `Lang` (`en` ou `fr`), format toujours en version 2.

## Modules ajoutés (v106)
| Emplacement | Modules |
|---|---|
| `Shared.Config` | `TradeConfig` |
| `Server.World` | `Podium` |
| `Server.Systems` | `TradeService`, `HallOfFameService` |
| `Client.Controllers` | `TradeController` |

- Réseau : `TradeAction` (demandes du client), `TradeUpdate` (état envoyé aux deux joueurs).
- Voir [[Échanges de pets]] et [[Podium et classement]].

## Règles ajoutées en v43
- **Téléportation côté serveur** : toujours l'annoncer avec `MovementGuard.Teleported(player, départ, arrivée)` avant `PivotTo`, sinon le joueur est pris pour un tricheur. Poussée : `MovementGuard.Pushed`. Récompense liée à la position : vérifier `MovementGuard.Trusted(player)`.
- **Fenêtres à la demande** : table `LAZY` du script `Client`. Une fenêtre qui doit réagir avant d'être ouverte déclare ses écoutes dans `Wire(ctx, wake)`. Toujours passer par `ctx.Controllers`.
- **`DataUpdate`** : premier message `{ Full }`, puis `{ Set, Clear, Pets, Gone }`. Lire les données par `Client.State`, jamais directement par l'événement.
- **Décor** : `WorldService.optimizeStatic` coupe `CanQuery` sur les pièces sans collision. Test : `DevTools ("Guard", nom)`.

- Le monde est **généré au lancement** : Workspace vide en mode édition.
- `DevTools` est rangé dans `Server.Systems` et disponible dans `ServerStorage` pendant une partie.
- Un nouveau contrôleur client s'ajoute à la table `order` du script `Client`.
