---
tags: [systeme, evenements, potions]
updated: 2026-12-24
---
# Événements et potions

Retour à [[00 - Accueil]]. Voir aussi [[Panneau Admin]] (page Événements) et [[Interface style brique]].

## Version actuelle (v37 et v38)
Les 5 événements ont été refaits et se règlent depuis le [[Panneau Admin]].

| Événement | Durée par défaut | Réglages | Effets |
|---|---|---|---|
| Double Monnaie | 15 min | ×2 à ×5 | symbole doré, onde sur les îles, halo des machines |
| Chance Divine | 10 min | ×1,5 à ×10 (défaut ×3) | colonne violette, œuf géant, runes |
| Pluie de Pièces | 3 min | rythme, nombre, valeur | ciel doré, 3 pièces sculptées (voir [[Bâtiments des pets]]), bilan |
| Golem des Nuages | 15 min | PV (0 = auto), récompenses | portail, 3 phases, 6 attaques à esquiver, coffres |
| Festival des Lanternes | 20 min | bonus (défaut +50 %), feux, intensité | nuit, lanternes, feux d'artifice |

- **Incompatibles** : le Golem avec la Pluie de Pièces et le Festival.
- Serveur : `EventService`, `Events.Boss`, `Events.CoinRain`. Client : `EventFX.*` et `EventController`.
- Ajouter un événement : une entrée dans `EventConfig`, un module serveur facultatif et un module d'effets.
- Le combat a lieu dans l'[[Arène Céleste]] (plus au hub), à l'épée. Règles et touches : [[Combat et arène entre joueurs]].
- Vaincu : coffres et récompense selon les dégâts. Sinon, il s'enfuit.
- Vérifié : retour exact à la normale après arrêt, refus d'un non-admin, 60 images/s avec trois événements.

## Rotation automatique (v46)
- Premier événement 4 min après l'ouverture du serveur, puis toutes les 12 min.
- Ordre : Pluie de Pièces (2 min), Double Monnaie (5 min), Golem (8 min), Chance Divine (5 min), Festival (8 min).
- Le prochain événement et son compte à rebours s'affichent en haut à gauche, à l'écart du menu (v51).
- Un événement déjà en cours repousse la rotation d'une minute.
- À couper dans le [[Panneau Admin]] : « Événements automatiques ».

> [!note] Historique
> La suite décrit la **première version (v9)**. Le principe serveur et les potions restent utiles, mais les chiffres et le déroulement ci-dessus font foi.

## Principe
- Le serveur décide de tout : début, fin, durée, vie du Golem, dégâts, récompenses, bonus de production.
- L'état est publié dans `ReplicatedStorage.EventState` (une `Configuration` par événement : `Active`, `EndsAt`, `Duration` ; pour `Boss` aussi `Health`, `MaxHealth`, `Top`, `Defeated`). Un joueur qui arrive en cours d'événement lit cet état et voit tout tout de suite.
- Événements indépendants : on peut en lancer plusieurs à la fois. Les bonus se **multiplient**, chacun une seule fois (choix utilisateur) : Double Monnaie ×2 et Festival ×1,25 donnent ×2,5.
- Ciel : `EventService.applyAmbience` calcule l'ambiance à partir des événements actifs (Festival > Golem > normal) et la restaure à la fin. Les valeurs normales sont relevées au démarrage du serveur.

## Golem des Nuages (`Boss`, 15 min par défaut)
- Arrivée : annonce, ciel brumeux bleuté, 14 nuages autour du Hub, portail de 16 blocs lumineux, le Golem sort du sol sur l'arène du Hub.
- Modèle en blocs (`buildGolem`) : corps de nuages blancs, gros bras et poings, jambes cubiques, yeux et noyau bleus lumineux, particules. Chaque pièce a un attribut `Limb`.
- Déplacement : cercle lent calculé à partir de l'heure serveur (`Shared.Util.GolemPath`), donc identique chez tous les joueurs. Le serveur ne bouge que la boîte de clic ; chaque client anime le modèle (respiration, marche, bras, tête tournée vers le joueur proche, recul et flash quand on le frappe).
- Combat : clic sur le Golem (`ClickDetector`). Le serveur vérifie : événement actif, Golem sorti, limite de clics, joueur à moins de 150 studs. 10 % de coups critiques (×2). Dégâts comptés par **UserId**.
- Attaques visuelles toutes les 9 à 14 s : « Slam » (onde de choc, secousse, petit recul sans dégâts si collé au Golem) ou « Rugissement ».
- PV : `GameConfig.Boss` (4 000 + 2 500 par joueur).
- Victoire : récompenses une seule fois par Golem, et seulement au-delà d'un minimum de dégâts (3 clics) :
  - pièces = max(1 500, revenu × 180 s) × (1 + 2 × part des dégâts), ×1,5 pour le 1er ;
  - 1 potion au hasard ; +1 de l'autre sorte pour le top 3 ou 25 % des dégâts ; +1 Potion de Production pour le 1er ;
  - un Œuf Lagon offert (éclosion 6 s après) ;
  - écran « VICTOIRE ! » avec rang, part, et les récompenses.
- Si le temps finit avant : « LE GOLEM S'EST ENFUI… », pas de récompense.

## Festival des Lanternes (`Festival`, 15 min par défaut)
- Nuit festive (heure 20 h 24, brume chaude, couleurs saturées, bloom).
- Hub : 8 guirlandes de lanternes, 4 portiques rouges, 34 lanternes volantes, lucioles.
- Chaque île possédée : une guirlande, 8 lanternes volantes, 12 cubes lumineux sur le bord, lucioles.
- Les lanternes volantes montent puis flottent et tournent doucement (animation client, tag `SkyLantern`).
- **+25 % de production** appliqué au vrai calcul (`EventConfig.CashMultiplier`). Tout disparaît et le ciel revient à la fin.
- Pas de musique : aucun son festif importé (sons Roblox de base pour les annonces).

## Potions (nouveau champ de sauvegarde `Potions`, accord utilisateur)
- `Shared.Config.PotionConfig` : Potion de Production (×2 revenus, 5 min) et Potion de Chance (×2 chance, 5 min), 99 max.
- `PotionService` : `Grant`, `Drink` (fonction réseau `PotionAction`, limitée), effets cumulables jusqu'à 1 h restante. L'effet en cours n'est pas sauvegardé (attributs `PotionEnds_<id>`).
- Barre de potions en bas à droite (quantité, chrono, clic pour boire).
- Admin : action `GivePotion` (rang Admin).

## Côté client
- `Controllers.EventController` : cartes des événements en haut (chrono, bonus, barre de vie, dégâts perso, top 3, « Y aller »), grandes annonces de début et de fin (illustration dessinée, sans emoji), animation du Golem, chiffres de dégâts, attaques, chute du Golem, lanternes, écran de victoire, barre de potions.
- L'ancien bandeau d'événements du HUD est caché.

## Tests (v9)
- Golem : apparition, annonce, clics réels (−20 par clic), barre de vie et top 3, défaite → 6,75K pièces, 3 potions, œuf éclos, retour du ciel normal. Console propre.
- Potion de Production bue au clic : revenu 21 → 42/s, chrono 5:00.
- Festival : 34 lanternes + 42 lanternes volantes, nuit, revenu ×1,25 ; cumul avec Double Monnaie et potion = 105/s (21 × 2 × 2,5) ; arrêt → décor retiré, ciel 13 h 30, revenu 42/s.
- Arrivée en cours d'événement (`Rejoin`) : décor et bonus présents.
- Lancement depuis le vrai bouton « Démarrer » du panneau Admin.
- Joueur normal simulé : `EventStart` et `GivePotion` refusés.
- Non vu : le rendu 3D (captures Studio blanches), 2 vrais joueurs.
