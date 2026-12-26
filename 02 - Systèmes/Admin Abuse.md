---
tags: [systeme, admin, evenement]
updated: 2026-12-26
---
# Admin Abuse

Retour à [[00 - Accueil]]. Créé en **v121**. Voir aussi [[Panneau Admin]] et [[Événements et potions]].

Événements cinématiques lancés par les administrateurs, avec le vrai avatar de Hiugy_frr en géant au-dessus des îles. Spectacle seulement : ni argent, ni constructions, ni pets, ni sauvegarde ne changent.

## Événements et pouvoirs
| Événement | Rang | Durée (s) |
|---|---|---|
| Arrivée du Dieu | Super Admin | 45 à 300 |
| Tempête de météores | Staff | 40 à 240 |
| Apocalypse céleste | Super Admin | 60 à 300 |
| Jugement divin | Super Admin | 40 à 180 |
| Corruption du monde | Staff | 45 à 300 |
| Chaos des îles | Super Admin | 40 à 180 |
| Ascension finale | Super Admin | 50 à 240 |

Pouvoirs : Avatar géant, Foudre (Staff), Pluie de météores (Staff), Contrôle de la gravité, Portail céleste, Rayon divin, Arrêt du temps, Lévitation des îles. Trois en même temps au maximum.

## Utiliser
Bouton Admin, page **Admin Abuse** : choisir, regarder l'aperçu en 3D, régler durée et intensité, « Lancer l'événement ». « Tout arrêter » coupe tout, tout de suite. La page envoie aussi une annonce à tout le serveur et règle la pause entre deux événements.

## Droits
- **Propriétaire** (rang 4) : tout, sans pause, et nomme les Super Admins (page Paramètres).
- **Super Admin** (rang 3) : tous les événements et pouvoirs.
- **Staff** (rangs 1 et 2) : seulement les fiches `Rank = 1` de la configuration.
- Le serveur vérifie chaque demande par UserId, borne durée et intensité, et note tout dans l'historique, refus compris.

## Fonctionnement
- `Shared.Config.AdminAbuseConfig` : toutes les fiches (durées, rangs, couleurs, textes).
- Serveur : `AdminPermissions`, `AdminEvents`, actions `Abuse…` dans `AdminService`.
- Un lancement = une `Configuration` dans `ReplicatedStorage.AbuseState` (heure de début, graine). Chaque client joue la scène à partir de l'heure du serveur : tous voient la même chose, même en arrivant en cours de route. La supprimer arrête tout.
- Client, dossier `Client.AdminAbuse` : `SkyController`, `CameraEffectsController`, `GiantAvatar`, `VFXController`, `AnnouncementController`, `CinematicController`, `Events`, `Powers` ; `Controllers.AdminEventController` les pilote ; page `AdminController.AdminUI`.
- `ReplicatedStorage.AbuseKit` : 12 modèles (météore, plateforme, cristaux, anneaux). Sources dans `Documents\Codex\iles-celestes-abuse`.
- L'avatar est chargé depuis Roblox au démarrage du serveur : il porte la tenue du moment.
- Pendant un événement Admin Abuse, les événements automatiques attendent.

## Confort des joueurs
- Paramètres, « Effets de caméra : Réduits » : ni cinématique, ni secousse, ni flash.
- « Effets visuels : Réduits » allège les effets.
- « Touchez l'écran pour passer » pendant une cinématique.

## Vérifié (Studio, 26 déc.)
- Les 7 événements joués en entier à l'intensité maximale : 60 images/s en moyenne, pire image 21 ms, ciel, gravité et caméra revenus à la normale, revenus toujours versés.
- Refus : joueur normal, Staff hors de ses droits, double lancement, deuxième événement, quatrième pouvoir, pause, valeurs invalides.
- Arrivée en cours d'événement (simulée), gel puis dégel, français et anglais, ordinateur et téléphone simulé.

## Non vérifié
Deux vrais joueurs, vrai téléphone, sons à l'oreille.

## Test des rangs (Studio)
`DevTools:Invoke("AdminAs", nom, 1)` impose un rang de 1 à 4, `true` simule un joueur normal, `false` rend le vrai rang.
