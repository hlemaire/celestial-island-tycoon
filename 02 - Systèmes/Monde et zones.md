---
tags: [systeme, map, monde]
updated: 2026-12-30
---
# Monde et zones

Retour à [[00 - Accueil]]. Le tycoon lui-même est décrit dans [[Tycoon et map]].

> [!important] Tout est généré par code
> En mode édition, le Workspace est vide. Le monde est construit au lancement du serveur (environ 0,6 s). Pour changer un décor, il faut modifier son générateur.

## Voir la map dans l'éditeur
Bouton **« Voir la map »** (onglet Plugins de Studio, groupe « Celestial Islands ») : un clic affiche l'aperçu, un autre le retire.
- L'aperçu lance `WorldService.Build` dans l'éditeur (33 115 pièces, 1,4 s) et range tout dans `Workspace.APERCU_MAP (non enregistre)`, avec `Archivable = false` : ni enregistré, ni publié, absent en Play (vérifié). L'éclairage de l'éditeur est remis comme avant.
- **Pour regarder seulement** : déplacer un décor de l'aperçu ne change rien au jeu.
- Après une modification de `Shared` (configurations, modèles), relancer Studio avant de cliquer : l'ancienne version peut rester en mémoire.
- Installation sur un autre PC : copier `01 - Projet/Scripts Studio/VoirLaMap.rbxmx` dans `%LOCALAPPDATA%\Roblox\Plugins`, puis relancer Studio.
- Une capture de Studio toute blanche veut souvent dire que sa fenêtre est réduite : l'agrandir avant de capturer.

| Module (`Server.World`) | Rôle |
|---|---|
| `Architecture` | îles, ponts, cascades, bâtiments |
| `Props` | arbres, fleurs, rochers, lampadaires, bancs |
| `Zones` | plan et contenu des zones (`Zones.Plan`) |
| `Arena` | [[Arène Céleste]] |
| `Signs` | panneaux et arches |
| `Machines`, `Droppers`, `BuildPads` | constructions, voir [[Droppers et machines]] et [[Plateformes de construction]] |

L'assemblage est fait par `Server.Systems.WorldService`.

## Refonte visuelle (v14 à v22)
| Étape | Contenu | Version |
|---|---|---|
| 3 | Terrain : herbe naturelle, muret, strates de roche, cascades, cristaux | v14 |
| 4 | Chemins pavés, ponts en bois et pierre, escaliers, barrières | v15 |
| 5 | 7 silhouettes d'arbres, buissons, fleurs, jardinières | v16 |
| 6 | Tapis roulant, réacteur-collecteur, finition des machines | v17 |
| 7 | Hall Céleste, grand bâtiment du hub | v18 |
| 8 | Lampadaires, porches, panneaux, maisons, bancs, caisses | v19 |
| 9 | Éclairage : saturation +20 % → −4 %, brume pastel, halo discret | v20, v21 |
| 10 | Optimisation : contact au toucher et ombres retirés des petits décors | v22 |

**Palette** : herbe `112,170,72`, pavés `222,200,160`, pierre `128,132,142`, bleu marine `40,52,92`, cyan `90,210,240`, bois `168,122,82`, violet `176,160,214`, doré `230,180,70`.

## Extension du monde (v36)
- **Hub Central** : île ronde, fontaine au centre sous un cristal géant, château, place des œufs, musée des pets, podium au bord (v110, voir [[Podium et classement]]).
- **Village des Explorateurs** : auberge, 6 maisons, moulin, puits, étals.
- **Observatoire Céleste** : dôme et télescope, annexes, portail décoratif.
- **Jardins Célestes** : lac, kiosque, terrasses, cascade, grotte secrète.
- **[[Arène Céleste]]** : refaite ensuite en v38.
- **Connexions** : 4 ponts de pierre vers les zones, 8 passerelles suspendues et 4 îlots relais.
- Les îles des joueurs sont intactes, éloignées de 60 studs (encore 45 de plus en v82).
- 36 emplacements invisibles prêts pour PNJ, quêtes, boss, secrets et récompenses (aucun système derrière).
- Les bâtiments sont des décors : on n'y entre pas.

## Espace entre les îles (v82)
- Avant, deux îles voisines complètes n'étaient séparées que de **5,5 studs** (extension Est contre terre des Mines) : on pouvait sauter chez le voisin. L'Arène touchait aussi les îles 6 et 7.
- `GameConfig.PlotRingRadius` passe de 320 à **365** : 37,5 studs entre voisins, au moins 48 studs entre une zone et une île. Ne pas réduire.
- **8 murs invisibles** (`World.IslandWalls`, `buildWalls` dans `WorldService`), un à mi-chemin entre chaque paire d'îles. Ils ne touchent aucune île, ni les ponts, ni les zones.
- Un joueur qui saute contre un mur tombe et revient sur son île. Voyages et duo ne sont pas gênés.
- Le pont vers le hub se traverse en 14 s à pied, environ 3 s de plus qu'avant.
- Les lanternes du Festival et les petites îles du décor suivent `PlotRingRadius`.

## Pancartes (v35)
Le bout des pancartes est une vraie pointe de flèche alignée avec la planche, dans le modèle commun à toutes.

## Contrôle complet de la map (v101)
Tour de toute la map à la caméra : hub, 4 zones et entrée de l'Arène, îlots relais, ponts, île vide, île complète (44 constructions) et les 6 terres.
- **Scintillements** : `settle` dans `Build.Part` décale les surfaces superposées (527 cas ramenés à 61).
- **Nuages** : refaits en boules qui se chevauchent, avec une mer de nuages jusqu'à l'horizon (`buildSky`) et des nuages au pied des piliers de pont.
- **Cascades** : le bas se fond dans la brume au lieu de s'arrêter net (`WaterFade`).
- **Musée** : les pets sont posés sur leur socle (ils flottaient).
- **Pancartes du hub** : poteau plus haut, flèches espacées, elles ne se chevauchent plus.
- **Plantes** : `tidyPlants` déplace ou retire celles qui poussaient sur les pavés ; rochers retirés de l'allée Est.
- **Arène** : arrivée avancée de 10 studs (`IslandService`), car la caméra de combat finissait dans un pilier de la porte.

## Lampes et pancartes du hub (v127)
Les pancartes qui traversaient les lampadaires sont retirées, les lampes restent. Les autres lampes et pancartes ont été écartées là où elles se touchaient, et le tablier des ponts ne scintille plus.

## Performance
Environ 30 000 pièces après la v36, 60 images/s sur le PC de test. Une île complète en ajoute 2 300 à 2 800 (mesure v22). À essayer sur téléphone avant publication.
