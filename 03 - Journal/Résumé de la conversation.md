---
tags: [journal, resume]
date: 2026-12-21
---
# Résumé de la conversation

Retour à [[00 - Accueil]] · détail par étape dans [[Journal des étapes]].

## Déroulé
1. **Reprise du projet** : l'utilisateur envoie le fichier de mémoire `handoff-iles-celestes.md` et l'image de référence « Mes Pets ».
2. **Refonte des pets** (voir [[Système de pets]] et [[Système d'œufs]]) :
   - 18 pets originaux et 18 œufs ;
   - animation d'éclosion ;
   - 3 pets équipés qui suivent le joueur ;
   - interface « MES PETS » ;
   - bonus calculés côté serveur ;
   - sauvegarde.
   Tout a été testé en jeu. La sauvegarde n'a été testée qu'avec le magasin en mémoire de Studio.
3. **Étape 1, nettoyage de la map** (voir [[Tycoon et map]]) : correction du placement, des escaliers, du décor du hub, du réservoir à nuages, et retrait des emojis des panneaux. Validée par l'utilisateur (sauvegarde v4). Les captures d'écran annoncées n'étaient pas visibles : l'audit a été fait par code et à la caméra.
4. **Étape 2, HUD et animations** (voir [[Interface style brique]]) :
   - cause du bug « seule la tête bouge » : pas d'os Corps, ailes et accessoires mal rattachés. Les yeux suivaient déjà la tête ;
   - squelette corrigé sur les 18 pets, avec mouvement secondaire du corps ;
   - fenêtres Pets et Œufs refaites en style brique, sans changer leur structure ;
   - tests en jeu (galerie des 18 pets, équiper et déséquiper, favori, confirmation de suppression, éclosion, échelle mobile) ; console propre ;
   - sauvegarde v5.
5. **Mémoire Obsidian** : création du coffre `celestial island tycoon` (10 notes reliées), puis push sur GitHub : https://github.com/hlemaire/celestial-island-tycoon.

## Décisions et contraintes données
- Aucun emoji dans les interfaces, aucune copie d'un jeu existant.
- Ne pas toucher à la fenêtre Studio « Tycoon », aux modèles 3D des œufs (validés), ni aux sauvegardes et à l'économie en dehors des demandes.
- Une étape à la fois, avec un périmètre strict.

## Reprise demain
Commencer par [[Reste à faire]] : menus Duo et Admin à restyler, test à 2 joueurs, publication et test du vrai DataStore.
