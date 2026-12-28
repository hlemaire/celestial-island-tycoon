---
tags: [systeme, combat, pvp, boss]
updated: 2026-12-28
---
# Combat et arène entre joueurs

Retour à [[00 - Accueil]]. Créé en **v50 à v52**. Remplace le simple clic sur le Golem. Voir aussi [[Arène Céleste]] et [[Événements et potions]].

## Les coups (mêmes règles contre le Golem et entre joueurs)
| Coup | Touche | Effet |
|---|---|---|
| Attaque | clic (rester appuyé suffit) | enchaînement de 4 coups, le dernier frappe fort |
| Esquive | Q (affiché « A » sur un clavier français) | bond de 17 studs, 0,42 s sans dégâts, recharge 1,7 s |
| Parade | E | bloque pendant 0,36 s, étourdit l'attaquant, renforce le coup suivant, recharge 2,6 s |
| Technique | F | change selon l'arme, recharge 4 à 8 s |
| Ultime | R | propre à chaque arme, demande 100 d'énergie |

- Manette : R2, B, L1, X, Y. Téléphone : cinq gros boutons à droite.
- Énergie : on en gagne en touchant et surtout en **esquivant au bon moment** (le coup suivant est aussi renforcé de 60 %).
- 100 points de vie, rendus après 5 s sans être touché. Au sol : 3,5 s, puis 2,5 s de protection.
- Ni les pets, ni le niveau, ni les achats Robux ne donnent d'avantage contre un joueur.

## Armes (v146)
| Arme | Rebirth | Enchaînement | Technique (F) | Ultime (R, v191) | Couleur |
|---|---|---|---|---|---|
| Épée céleste | 0 | 4 coups équilibrés | Onde | Jugement céleste : des épées tombent du ciel | bleu |
| Marteau du tonnerre | 2 | 3 coups lents et lourds | Séisme (zone autour de soi) | Colère du tonnerre : bond, foudre, écrasement | violet et or |
| Dagues jumelles | 5 | 5 coups éclair | Lames volantes | Danse des ombres : 7 coups en une seconde | rose |
| Lance stellaire | 7 | 4 coups à longue portée | Percée (charge qui traverse) | Comète stellaire : saut arrière et lancer | violet clair |

- **Icônes et style (v191)** : chaque arme a ses 5 icônes (`<arme>_<action>` dans `UI.Icons`), la couleur de ses boutons, sa garde, sa sortie d'arme, sa parade, sa traînée et ses impacts.
- Entre joueurs, les quatre ultimes valent 34 ou 35 points. Réglages : `Ultimate` et `Style` dans `WeaponConfig`.
- Choix dans Progression › **Arsenal**. Chaque arme a une **maîtrise** qui monte en combattant et augmente les dégâts.
- Contre un joueur, les quatre armes ont la même force et la maîtrise ne compte pas. Aucune arme ne s'achète avec des Robux.

## Épreuves célestes (v146, Rebirth 1)
- Seul, sur une île à part. Vagues sans fin, un gardien toutes les 5 vagues, une bénédiction à choisir toutes les 2 vagues (7 possibles). Un K.-O. ou « Quitter » termine et ramène à l'île.
- Ennemis : Nuageon, Étincelle, Sentinelle, Colosse, Gardien des Épreuves.
- Gains en secondes de production. Première fois : potions aux vagues 5, 15 et 25, œufs aux vagues 10, 20 et 30.
- Mode cauchemar au Rebirth 9 : ennemis plus forts, gains doublés.
- Ouvrir un combat ferme toutes les fenêtres (v146).
- Réglages : `WeaponConfig`, `TrialConfig`. Scripts : `TrialService` (serveur), `ArsenalController`, `TrialController`, `Combat.Foes` (client). Sauvegarde : champ `Combat` du profil, ajouté sans perte aux anciens.

## Golem des Nuages
- Trois phases. Six attaques annoncées au sol : poing, rochers, onde à sauter, foudre, puis rayon tournant et explosion à partir de la phase 2.
- À 66 % et 33 % de vie, il lève un bouclier : briser les cristaux d'orage l'étourdit 9 s (dégâts doublés).
- Les pets équipés frappent aussi. Sa vie suit le nombre de joueurs et leurs pets.
- Barre de vie sous l'argent, consigne de la phase, classement des dégâts à droite. Le guide de départ se cache pendant le combat.

## Arène entre joueurs
- Ouverte quand le Golem n'est pas là : menu Social › Arène. Entrer sur la piste donne une épée, en sortir la range.
- Une manche de 2 minutes démarre dès que deux joueurs sont sur la piste. Seul : mannequins d'entraînement.
- Un K.-O. ne fait rien perdre. Récompenses selon la production et le niveau, avec délai de 3 min pour un même adversaire (contre la triche à deux comptes).

## Scripts
| Emplacement | Rôle |
|---|---|
| `Shared.Config.CombatConfig` | tous les réglages (dégâts, recharges, récompenses) |
| `Server.Systems.CombatService` | décide seul des dégâts : cadence, portée, esquive, K.-O. |
| `Server.Systems.PvpService` | manches, scores, mannequins |
| `Server.Systems.Events.Boss` | phases et attaques du Golem |
| `Client.Controllers.CombatController`, `PvpController` | touches, barre de combat, affichage |
| `Client.Combat` (`Poses`, `Sword`, `Effects`, `Ultimates`, `Dummy`) | animations, armes, effets, ultimes, chute et relevé des mannequins |

## Animations (v191)
- Pose d'impact au sol : c'est le poignet (`RW`) qui pose l'arme sur le sol. Après une retouche, mesurer le point le plus bas de l'arme sur toute l'animation : il ne doit pas passer sous les pieds.
- Mannequin : le serveur ne déplace plus le modèle. Il annonce la chute, et `Dummy` anime chute, rebond et relevé chez chaque joueur, puis le remet exactement à sa place.

## Tests
- Combat complet contre le Golem, victoire et récompenses ; manche entre deux joueurs simulés dans Studio ; esquive, épée et onde au toucher sur iPhone 13 simulé.
- Non testé : deux vrais joueurs avec du lag, manette, vrai téléphone.
- v191 : quatre armes jouées dans l'arène (attaque, esquive, parade, technique, ultime), dagues dans les Épreuves, mannequin mesuré au-dessus du sol pendant tout le relevé. Rendu 3D non vu dans Studio (affichage blanc) : poses contrôlées sur des dessins faits dans Blender.
