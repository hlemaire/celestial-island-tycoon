---
tags: [systeme, hub, classement, social]
updated: 2026-12-25
---
# Podium et classement

Retour à [[00 - Accueil]]. Créé en **v106**, déplacé en **v110**. Voir [[Monde et zones]].

## Emplacement (v110)
Retour de l'utilisateur : au centre du hub, on arrivait souvent **dans le dos** du podium, et les tableaux débordaient de la scène, à moitié dans le vide.
- Le podium et la fontaine ont **échangé leurs places**. La fontaine, belle de tous les côtés, est au centre (posée sur la scène).
- Le podium est au bord de l'île, à 82 studs du centre, direction 202,5°, entre les ponts des îles 5 et 6. Dos au vide, il regarde toute la place.
- Podium, tentures et tableaux partagent une seule **terrasse de pierre** (`TERRACE` dans `Podium`). Mesuré : les deux tableaux reposent entièrement dessus.
- Arrivée au hub : sur l'allée du podium, face à lui, la fontaine dans le dos.
- L'ancienne dalle cyan d'apparition est invisible.

> [!tip] Règle
> Un monument qui a une façade s'adosse à un bord. Au centre d'une place, on met un objet beau de tous les côtés.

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

Les effets « x2 Chance » et « x2 Pièces » passent au-dessus de la fontaine centrale (hauteur inchangée).

## Tester
`DevTools ("Podium", nom, { { userId, score }, … })` impose un classement ; sans liste, le vrai revient.

Vérifié : avatars R6 et R15, noms, places libres, tableaux, français et anglais. **Non revu à l'œil** : l'effet « x2 Pièces » à sa nouvelle hauteur ; caméra d'arrivée sur téléphone contrôlée par mesure seulement.

## Tableau des joueurs (v127)
Touche **Tab** : appui bref, il reste ouvert ; appui long, il se ferme au relâchement. Sur téléphone : Social > Joueurs. Il montre rang, Rebirths, niveau, argent, revenus et étiquettes (Créateur, Admin, VIP, Ami). Il remplace la liste de Roblox. Script : `PlayerListController`.
