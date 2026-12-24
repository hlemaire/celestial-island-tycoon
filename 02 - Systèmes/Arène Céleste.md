---
tags: [systeme, map, arene, boss]
updated: 2026-12-24
---
# Arène Céleste

Retour à [[00 - Accueil]]. Voir aussi [[Monde et zones]] et [[Événements et potions]]. Refaite en **v38**.

## Position
- Zone à 247,5° du hub, distance 210, hauteur +12, rayon 70 (avant : 200 / 60). Centre ≈ `(-80, 112, -194)`.
- Dans le repère de la zone, `-Z` regarde le hub. Centre de la piste : `(0, 0.62, 6)`. Arrivée en téléportation : `(0, 4, -22)`.
- Le boss, les téléportations et la Pluie de Pièces lisent `Zones.Plan` : ils suivent si l'arène bouge.

## Construction (`Server.World.Arena`)
`Arena.Build(z, h)` construit la zone, `Arena.DressBridge(...)` habille le pont. Appelés par `Server.World.Zones`.
- **Entrée** : pont en pierre violette avec lanternes et bannières, allée, octogone aux épées, portail « Arène Céleste », deux tours à toit bleu.
- **Combat** : piste ronde à cercles lumineux, plateforme centrale, anneaux runiques, 8 cristaux flottants.
- **Gradins** : 3 rangs, 4 escaliers, mur d'enceinte, loge d'honneur.
- **Statue du Golem** : environ 58 studs, derrière la piste.
- **Île** : 4 cascades, arbres, cristaux, brume, Armurerie, Vestiaires, 4 petites îles flottantes derrière.
- **Mesure** (avant les dernières retouches) : environ 3 200 pièces, 18 lumières, 16 émetteurs, tout ancré.

## Animation (`Client.Controllers.ArenaController`)
Visuel seulement, aucune règle de jeu. Les objets animés portent le tag `ArenaFx` et l'attribut `Fx` (`Flame`, `Banner`, `GlowA`, `GlowB`, `Halo`, `Motes`, `Mist`, `Statue`).

| Moment | Couleurs |
|---|---|
| Repos | cyan et violet, pulsation lente |
| Arrivée du boss | l'énergie accélère et s'éclaircit |
| Combat | plus vif ; la statue s'éteint |
| Attaque annoncée | orange, puis éclair blanc à l'impact |
| Victoire | doré |

Les cascades ont 40 traînées d'écume locales. L'animation s'arrête quand la caméra est loin.

> [!important] Combat refait
> Épée, esquive, onde, ultime, phases du Golem et manches entre joueurs : voir [[Combat et arène entre joueurs]]. Le bandeau décrit ci-dessous est l'ancien.

## Bandeau du boss (`EventController`, `buildBossCard`)
- Cadre doré, cristal ailé, icône du Golem (`EventArt.Golem`), « Boss mondial », top 3, chrono, vie, dégâts du joueur, « Y aller ».
- Il se cache pendant les grandes annonces.
- Taille minimale 0,62 sur petit écran.

## Tests (v38)
- Vérifié : apparition, attaque Slam, victoire par vrais clics (dégâts complétés avec DevTools), coffres, « Y aller », arrêt propre, 60 images/s, accès à la piste libres, aucun contact avec les îles voisines.
- Non testé : plusieurs joueurs (2e et 3e places), vrai téléphone.
