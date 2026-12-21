---
tags: [journal]
updated: 2026-12-21
---
# Journal des étapes

Retour à [[00 - Accueil]].

## 20 déc. 2026 : refonte complète des pets
Demande : 18 pets originaux, 18 œufs, éclosion animée, 3 pets suivants, nouvelle interface « MES PETS », bonus serveur, sauvegarde.
Résultat : tout livré et testé (équipement, suivi en course, bonus réels, suppression avec confirmation, sauvegarde après reconnexion en mémoire Studio, PC et iPhone simulé). Voir [[Système de pets]].
Corrections au passage : erreur de syntaxe dans `DevTools`, retard des pets en course, panneau mobile qui débordait, emojis retirés.

## 20 déc. 2026 : étape 1, correction de la map
Passe de correction du placement, des escaliers, du décor, du réservoir. Validée par l'utilisateur. Sauvegarde **v4**. Détails dans [[Tycoon et map]].

## 21 déc. 2026 : étape 2, HUD et animations des pets
- Rig corrigé : os `Body` racine et hiérarchie propre pour les 18 pets (voir [[Système de pets]]).
- Fenêtres Pets et Œufs en style brique (voir [[Interface style brique]]), dont la boîte de confirmation et l'écran d'éclosion.
- Tests en jeu : galerie des 18 pets (attente, marche, équipement), déséquiper/équiper, favori, confirmation de suppression d'un pet équipé, éclosion, échelle mobile 0,56. Console propre.
- Correctif : libellé « SUPPRIMER » coupé à petite échelle (`MinTextSize = 4`).
- Sauvegarde **v5**.

## 21 déc. 2026 : correction urgente, pièces des pets désolidarisées
- Cause : décalage des os dans `PetAnimator.new` (`table.insert` avec `nil`), pas les modèles. Détails dans [[Système de pets]].
- Correctif dans `ReplicatedStorage.Shared.Util.PetAnimator` uniquement. Modèles, œufs, map inchangés.
- Tests : audit numérique des 18 pets, pets qui suivent en attente et en course, aperçus animés, vraie éclosion (Chien). Console propre.
- Les captures d'écran Studio ne rendaient pas la 3D (image blanche) : vérification visuelle à faire par l'utilisateur.
- Sauvegarde **v6**.

> [!success] Prochaine étape probable
> Voir [[Reste à faire]] : menus Duo et Admin, test à 2 joueurs, vrai DataStore.
