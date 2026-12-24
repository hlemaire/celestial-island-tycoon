---
tags: [systeme, map, pets, evenements]
updated: 2026-12-24
---
# Bâtiments des pets, île du Gardien et pièces

Retour à [[00 - Accueil]]. Refaits en **v60** à la demande de l'utilisateur : les anciens modèles dataient des premières versions. Voir aussi [[Tycoon et map]] et [[Droppers et machines]].

## Où est le code
- Module `ServerScriptService.Server.World.PetBuildings` : ajoute `PetHouse`, `Palace`, `Statue` et `Cottage` à `Droppers.Builders`, et fournit le décor de l'extension Nord (`Gate`, `Hedge`, `PondGarden`, `Mosaic`).
- `Machines` le charge ; ses anciennes fonctions `PetHouse`, `Statue` et `Cottage` ont été supprimées.
- Prix, bonus, emplacements et dalles (`TycoonConfig`) **inchangés**.
- Les icônes des menus et les hologrammes sont tirés du vrai modèle : rien à redessiner. Seule l'extension Nord a une miniature à part (`ItemPreviews`, un îlot avec le portique).

## Modèles
| Construction | Contenu | Pièces |
|---|---|---|
| Niche Douillette | cabane à colombages, toit en bardeaux avec deux oreilles, arche en pierre, intérieur meublé où l'on peut entrer, gamelles, balle, os, nichoir, girouette poisson | 196 |
| Palais des Pets | escalier au tapis violet, quatre colonnes, fronton à patte, quatre tours, coupole à oreilles, couronne flottante, chats dorés | 369 |
| Statue du Gardien | renard ailé assis, cœur de cristal, halo d'or qui tourne, bassin et quatre cristaux flottants | 233 |
| Maison du Jardinier | maison à colombages au toit vert, rosiers, potager, arrosoir, lampadaire | 161 |
| Extension Nord (décor) | portique aux chats dorés, mosaïque en patte, haies à lanternes, jardin d'eau avec poissons, maison violette | 843 |

## Pièces en 3D
- `ReplicatedStorage.CoinModels` : trois modèles sculptés (opérations 3D faites dans Studio, 4 studs de diamètre, axe X).
	- `Gold` : tranche crantée, étoile en relief. `Big` : pièce orange, patte. `Celeste` : pièce bleue, étoile et cristal lumineux.
- Pluie de Pièces : le serveur garde un simple disque de ramassage ; chaque client l'habille avec le modèle (`Client.EventFX.CoinRain`). Valeurs et règles inchangées.
- La même pièce sert aussi à la collecte et aux tas de pièces du décor (`Props.Coin`).

> [!warning] À savoir
> - Le matériau `Fabric` assombrit les couleurs de moitié : drapeaux et tapis sont en `SmoothPlastic`.
> - Ne pas supprimer `CoinModels` : sans lui, les pièces de l'événement deviennent invisibles.
> - Se téléporter sur une pièce ne la ramasse pas : l'anti-triche le refuse. Tester en marchant.

## Vérifié en jeu
Achat des quatre bâtiments par leur dalle, icônes, hologrammes, passages à pied (niche, portique, escalier du palais, tour de l'île), chute et ramassage des pièces, 60 images par seconde sur l'ordinateur, console propre.
Non vu : les îles des joueurs 2 à 8, un vrai téléphone.
