---
tags: [systeme, hub, classement, social]
updated: 2026-12-25
---
# Podium et classement

Retour à [[00 - Accueil]]. Créé en **v106** au centre du hub, à la demande de l'utilisateur. Voir [[Monde et zones]].

## Sur la carte
- **Podium** : les avatars des trois meilleurs joueurs du monde, avec leur nom et leur total. Ils saluent de temps en temps.
- Place libre : « Place à prendre ».
- **Deux tableaux** : classement mondial et joueurs présents (rafraîchi toutes les 10 s). Un point d'interaction ouvre la fenêtre complète.
- En arrivant au hub, la caméra se place derrière le personnage, face au podium.

L'entrée « Classement » n'est plus dans le menu Social : la fenêtre s'ouvre depuis les tableaux du hub, sur l'onglet « Monde ».

## Critère
Total de **pièces collectées depuis toujours** (`LeaderboardService`, DataStore ordonné `IlesCelestes_TotalCollecte_v1`). Dans Studio, seuls les joueurs présents sont classés.

## Scripts
| Module | Rôle |
|---|---|
| `Server.World.Podium` | modèle, marches, tableaux |
| `Server.Systems.HallOfFameService` | avatars (7,7 studs, R6 et R15), textes |
| `LeaderboardService` | données : `Top`, `OnChanged` |
| `WorldService`, `WorldController` | place du podium, arrivée au hub, caméra |

Les effets « x2 Chance » et « x2 Pièces » passent maintenant au-dessus du podium.

## Tester
`DevTools ("Podium", nom, { { userId, score }, … })` impose un classement ; sans liste, le vrai revient.

Vérifié : avatars R6 et R15, noms, places libres, tableaux, français et anglais. **Non revu à l'œil** : l'effet « x2 Pièces » à sa nouvelle hauteur ; caméra d'arrivée sur téléphone contrôlée par mesure seulement.
