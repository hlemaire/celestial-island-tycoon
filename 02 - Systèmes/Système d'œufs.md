---
tags: [systeme, oeufs]
updated: 2026-12-28
---
# Système d'œufs

Retour à [[00 - Accueil]] · lié à [[Système de pets]].

- **18 modèles 3D** : trois familles (communes, rares, épiques) de six variantes. **Tous refaits en v51** à la demande de l'utilisateur : chaque œuf ressemble au pet vedette qu'il contient (oreilles, queue, décor).
- Exemple de famille commune : Automne, Biscuit, Bambou, Fermier, Printanier, Miel.
- **Chaque œuf a ses trois pets à lui** (v184, liste dans [[Système de pets]]). Avant, les six œufs d'une famille donnaient les mêmes pets.
- **Probabilités configurables côté serveur** (`ServerStorage.Config.EggOdds`). La « chance » des pets équipés modifie les tirages des raretés supérieures à l'œuf.
- **Animation d'éclosion** : apparition, tremblement, fissures lumineuses, ouverture, apparition du pet, puis nom, rareté et bonus. Boutons : « Super ! », « Mes Pets », « Encore ».
- Ouverture via la fenêtre Œufs (bouton latéral) ou les stands du hub (`ProximityPrompt` par famille).
- **Chances affichées** avant chaque ouverture, avec cinq chiffres significatifs, bonus de Chance compris. Obligatoire, car les pièces peuvent s'acheter en Robux (voir [[Boutique Premium]]).
- Si l'inventaire est plein, l'ouverture est refusée.

## Chances (v184)
| Famille | Vedette | Deuxième | Étoile | Pets plus rares |
|---|---|---|---|---|
| Commun | 50 % | 30 % | 15,5 % | un rare 4 %, un épique 0,5 % |
| Rare | 45 % | 35 % | 17 % | un épique 3 % |
| Épique | 45 % | 37 % | 18 % | |

- Le rare et l'épique de chaque œuf sont restés les mêmes qu'avant.
- La force moyenne d'un tirage monte à chaque œuf plus cher : 0,22 (Automne) à 0,27 (Miel), 0,43 (Lagon) à 0,70 (Géode), 1,63 (Volcan) à 1,93 (Tempête). Force = `PetConfig.Score` au niveau 1.
- Contrôlé avec 20 000 tirages par œuf.
- Fenêtre Œufs : une ligne de grandes cases, avec les bonus de chaque pet.
