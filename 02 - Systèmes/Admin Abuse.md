---
tags: [systeme, admin, evenement]
updated: 2026-12-26
---
# Admin Abuse

Retour à [[00 - Accueil]]. Créé en **v121**. Voir aussi [[Panneau Admin]] et [[Événements et potions]].

Événements cinématiques lancés par les administrateurs, avec le vrai avatar de Hiugy_frr en géant au-dessus des îles. Depuis la **v136**, chaque événement ouvre sur une cinématique commune, transforme la map, donne un bonus au serveur et une mutation permanente aux pets équipés. Constructions et Rebirths ne changent pas.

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

## Effets en jeu (v136)
| Événement | Bonus pendant l'événement | Mutation des pets équipés |
|---|---|---|
| Arrivée du Dieu | Production x2 | Divin |
| Tempête de météores | Éclats à ramasser, production x1,25 | Ardent |
| Apocalypse céleste | XP des pets x5, production x1,5 | Ombral |
| Jugement divin | Collecte x2 | Sacré |
| Corruption du monde | Chance x2 | Corrompu |
| Chaos des îles | Production x1,5 | Chaotique |
| Ascension finale | Production x2, collecte et chance x1,5, XP x3 | Céleste |

- **Mutations** : détails et règles dans [[Système de pets]]. Il faut être présent, pets équipés, au moment où elles tombent (`MutateAt`).
- **Scène commune** : tout le serveur voit les mêmes plans (arrivée, visage, dialogue, monde). Un joueur en combat ou en échange garde la main et voit seulement le dialogue.
- **Map** : couleurs, matières et ciel changent en vague depuis le centre, puis reviennent. Local à chaque client, rien n'est modifié sur le serveur.
- **Sons** : les bips sont remplacés par de vrais sons enregistrés (tonnerre, impacts, chœurs, explosions).
- Scripts : `AbuseEffects`, `AbuseFragments` (serveur) ; `MapController`, `DialogueController` (client). Textes et bonus : `AdminAbuseConfig.Scenes`.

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

## Où apparaissent les événements (v127)
- Huit couloirs de ciel libres autour de la carte : géant, plateforme et portails n'y touchent ni le hub, ni les zones, ni les îles. Depuis la v136, le Jugement divin aussi.
- Seule la Tempête de météores touche les îles, c'est voulu.
- Hauteurs dans `CinematicController` (`FEET`, `FEET_SKY`).

## Bannières (v127)
Un seul système pour l'arrivée du Super Admin et les événements : `AnnounceBanner` dessine et anime, `AnnouncementController` gère la file, `Shared.Config.AnnounceThemes` contient couleurs, durées et mots en or.

| Thème | Événements |
|---|---|
| Bleu nuit et or, ailes | Arrivée du Super Admin, annonces libres |
| Bleu royal et or | Arrivée du Dieu, Jugement divin |
| Violet et rouge | Apocalypse |
| Orange, or et rouge | Tempête de météores |
| Violet et magenta | Corruption |
| Thème propre | Chaos des îles |
| Bleu ciel, blanc et or | Ascension finale |

- Entrée : étoile, couronne qui tombe et rebondit, cadre qui se déplie, bordure qui s'allume, texte, particules. Sortie inverse.
- « Un événement céleste approche... » passe 5 s avant et finit juste avant le début.
- Changer un texte : `AdminAbuseConfig`, et sa traduction dans `Localization.Admin`.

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
