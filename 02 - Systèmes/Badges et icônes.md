---
tags: [systeme, badges, icones]
updated: 2026-12-28
---
# Badges et icônes

Retour à [[00 - Accueil]]. Ajoutés en **v52**.

## Badges Roblox
| Badge | Condition | BadgeId | Icône |
|---|---|---|---|
| Bienvenue | rejoindre le jeu | 634556915775716 | ![[Badge_Welcome.png\|60]] |
| Premier Rebirth | faire un Rebirth | 740128593358342 | ![[Badge_Rebirth.png\|60]] |
| Golem | vaincre le Golem des Nuages | 2700748772687157 | ![[Badge_Golem.png\|60]] |
| Arène | gagner une manche entre joueurs | 3415418080654168 | ![[Badge_Arena.png\|60]] |
| Légende | atteindre la Terre Légendaire (6 Rebirths) | 3630025376414380 | ![[Badge_Legend.png\|60]] |

- Réglages : `Shared.Config.BadgeConfig`. Attribution : `Server.Systems.BadgeAwards` (vérifiée à la connexion, donc jamais perdue).
- Dans Studio, rien n'est donné : la console affiche « [Badges] Studio : … mérité ».
- Roblox offre 5 créations de badge par jour ; au-delà, c'est payant.
- Ils s'affichent aussi en bas de la fenêtre Profil.

## Icônes du jeu
- Toutes dans `Client.UI.Icons` (`Icons.Ids`). Celles refaites en v51 et v52 sont modélisées en 3D puis importées ; les autres viennent des images fournies par l'utilisateur.
- **Constructions, améliorations et décorations** : photos des vrais modèles du jeu, donc identiques à ce qui est construit.
- **Pets et œufs exclusifs de la boutique** : vrais modèles 3D, comme dans la Collection.
- **Refaites** : couronne, aimant, sac, Rebirth, événements, potions gagnées en jouant, île Céleste.
- **Combat (v191)** : 20 icônes, cinq par arme (attaque, esquive, parade, technique, ultime), modélisées dans Blender. Voir [[Combat et arène entre joueurs]].
