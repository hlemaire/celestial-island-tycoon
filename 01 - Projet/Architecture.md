---
tags: [projet, architecture, roblox]
updated: 2026-12-21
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
