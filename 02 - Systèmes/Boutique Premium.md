---
tags: [systeme, boutique, robux]
updated: 2026-12-23
---
# Boutique Premium

Retour à [[00 - Accueil]]. Créée en **v27**, produits en **v28**, visuels en **v29 et v30**, pass permanents et Pack de départ en **v46**, créés sur Roblox et reliés en **v47**.

## Produits (configuration : `Shared.Config.PremiumConfig`)
| Produit | Prix (Robux) | ProductId |
|---|---|---|
| Pack Premium | 799 | 3749688902 |
| Chat Stellaire | 599 | 3749688897 |
| Œuf Stellaire | 399 | 3749688891 |
| x2 Chance | 249 | 3749688881 |
| x2 Production | 199 | 3749688874 |
| x2 Monnaie | 149 | 3749688781 |


### Avantages permanents (Game Passes, v46)
| Pass | Prix (Robux) | Effet | PassId |
|---|---|---|---|
| Revenus x2 | 349 | production doublée | 2131003909 |
| Collecte auto | 249 | collecteur vidé toutes les 5 s, même de loin | 2132263976 |
| VIP | 499 | +25 % de production, cadeau du jour doublé, 8 h hors ligne, titre doré dans le tchat | 2132683682 |
| Grand sac | 99 | +50 places de pets | 2130319735 |

**Pack de départ** : 79 Robux, un seul par joueur, un boost Production et un boost Monnaie de 30 min. `ProductId = 3750924802`.

- Tant qu'un identifiant vaut 0, la boutique affiche « Bientôt » et l'achat est refusé.
- La possession d'un pass est demandée à Roblox à chaque connexion, jamais sauvegardée.
- Le créateur du jeu possède d'office ses propres pass : il voit « Activé » et profite des bonus (multiplicateur x2.50 dès le départ). Pour voir les prix ou tester un vrai achat de pass, utiliser un autre compte.
- Un pass ou un produit ne se supprime pas sur Roblox : le retirer de la vente à la place.
- Choix : aucune vente de pièces contre des Robux, car les pièces ouvrent des œufs au hasard.

### Noms et icônes sur Roblox
Noms et descriptions en anglais (langue source du jeu) et en français sur Roblox depuis le 24 déc. 2026. Les textes dans le jeu suivent [[Langues]].

| Dans le jeu | Sur Roblox | Icône (`05 - Images/Icônes Roblox`) |
|---|---|---|
| Revenus x2 | Income x2 | ![[Pass_IncomeX2.png\|60]] |
| Collecte auto | Auto Collect | ![[Pass_AutoCollect.png\|60]] |
| VIP | VIP | ![[Pass_VIP.png\|60]] |
| Grand sac | Big Bag | ![[Pass_BigBag.png\|60]] |
| Pack de départ | Starter Pack | ![[Product_StarterPack.png\|60]] |
| Pack Premium | Premium Pack | ![[Product_PremiumPack.png\|60]] |
| Œuf Stellaire | Stellar Egg | ![[Product_StellarEgg.png\|60]] |
| Chat Stellaire | Stellar Cat | ![[Product_StellarCat.png\|60]] |
| x2 Monnaie | x2 Cash | ![[Product_CashX2.png\|60]] |
| x2 Production | x2 Production | ![[Product_ProductionX2.png\|60]] |
| x2 Chance | x2 Luck | ![[Product_LuckX2.png\|60]] |

- Les 11 icônes sont en ligne depuis le 24 déc. 2026. Pour en changer une, remplacer le fichier dans ce dossier, partagé avec l'assistant dans Studio (**Local file access**), puis la renvoyer.
- Si les chances de l'Œuf Stellaire changent, corriger aussi les descriptions de Stellar Egg et Premium Pack sur Roblox, dans les deux langues.

### Détails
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
- Onglets : À la une, Avantages, Œufs, Pets, Boosts. Le « + » du compteur de pets ouvre Avantages. Visuels découpés dans l'image de l'utilisateur.
- Le compteur montre les pièces, car Roblox ne donne pas accès au solde de Robux.
- Le Chat Stellaire 3D reprend les couleurs de l'image : ailes cyan, yeux blancs, pelage noir violacé.
- L'ancien menu « Boutique » s'appelle maintenant « Constructions ».

> [!warning] Avant d'ouvrir la boutique
> - Aucun vrai achat n'a été fait : tests simulés seulement.
> - Déclarer les objets aléatoires payants dans le questionnaire de contenu.
> - Ne pas vendre l'œuf, le pack et le boost Chance hors du jeu.
