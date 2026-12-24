---
tags: [systeme, combat, pvp, boss]
updated: 2026-12-24
---
# Combat et arène entre joueurs

Retour à [[00 - Accueil]]. Créé en **v50 à v52**. Remplace le simple clic sur le Golem. Voir aussi [[Arène Céleste]] et [[Événements et potions]].

## Les coups (mêmes règles contre le Golem et entre joueurs)
| Coup | Touche | Effet |
|---|---|---|
| Épée | clic (rester appuyé suffit) | enchaînement de 4 coups, le dernier frappe fort |
| Esquive | Q (affiché « A » sur un clavier français) | bond de 17 studs, 0,42 s sans dégâts, recharge 1,7 s |
| Onde | F | projectile à distance, recharge 6 s |
| Ultime | R | grande zone, demande 100 d'énergie |

- Manette : R2, B, X, Y. Téléphone : quatre gros boutons à droite.
- Énergie : on en gagne en touchant et surtout en **esquivant au bon moment** (le coup suivant est aussi renforcé de 60 %).
- 100 points de vie, rendus après 5 s sans être touché. Au sol : 3,5 s, puis 2,5 s de protection.
- Ni les pets, ni le niveau, ni les achats Robux ne donnent d'avantage contre un joueur.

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
| `Client.Combat` (`Poses`, `Sword`, `Effects`) | animations, épée, effets |

## Tests
- Combat complet contre le Golem, victoire et récompenses ; manche entre deux joueurs simulés dans Studio ; esquive, épée et onde au toucher sur iPhone 13 simulé.
- Non testé : deux vrais joueurs avec du lag, manette, vrai téléphone.
