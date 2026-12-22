---
tags: [systeme, boutique, robux]
updated: 2026-12-22
---
# Boutique Premium

Retour à [[00 - Accueil]]. Créée en **v27**, produits en **v28**, visuels en **v29 et v30**.

## Produits (configuration : `Shared.Config.PremiumConfig`)
| Produit | Prix (Robux) | ProductId |
|---|---|---|
| Pack Premium | 799 | 3749688902 |
| Chat Stellaire | 599 | 3749688897 |
| Œuf Stellaire | 399 | 3749688891 |
| x2 Chance | 249 | 3749688881 |
| x2 Production | 199 | 3749688874 |
| x2 Monnaie | 149 | 3749688781 |

- Le vrai prix est celui du Creator Dashboard : la boutique l'affiche automatiquement.
- **Pack Premium** : Œuf Stellaire, Chat Stellaire, boost Chance, boost Production.
- **Œuf Stellaire** : Tortue Céleste 45 %, Méduse Astrale 30 %, Licorne Nébuleuse 18 %, Dragon Cosmique 7 % (`ServerStorage.Config.EggOdds`).
- **Boosts** : 30 min, déclenchés par le joueur, temps restant conservé (`PotionConfig`).

### Ajouter un produit
1. Créer le Developer Product dans le Creator Dashboard.
2. Ajouter une entrée dans `Products` avec son `ProductId`.
3. Choisir l'onglet et les récompenses. `ProductId = 0` affiche le produit sans pouvoir l'acheter.

## Sécurité (`Server.Systems.PremiumService`)
- Reçus mémorisés (200 par joueur) : un reçu rejoué ne redonne rien.
- L'achat n'est validé qu'une fois la sauvegarde réussie.
- Inventaire plein : le pet attend dans la boutique.
- Œuf, pack et boost Chance touchent au hasard payant : chances affichées, blocage par pays (`PolicyService`).

## Interface (`PremiumController`)
- Onglets : À la une, Œufs, Pets, Boosts. Visuels découpés dans l'image de l'utilisateur.
- Le compteur montre les pièces, car Roblox ne donne pas accès au solde de Robux.
- Le Chat Stellaire 3D reprend les couleurs de l'image : ailes cyan, yeux blancs, pelage noir violacé.
- L'ancien menu « Boutique » s'appelle maintenant « Constructions ».

> [!warning] Avant d'ouvrir la boutique
> - Aucun vrai achat n'a été fait : tests simulés seulement.
> - Déclarer les objets aléatoires payants dans le questionnaire de contenu.
> - Ne pas vendre l'œuf, le pack et le boost Chance hors du jeu.
