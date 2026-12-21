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

## 21 déc. 2026 : refonte des menus Améliorations, Duo et Îles
Demande : reproduire une maquette de 3 panneaux brique avec de vrais éléments d'interface fonctionnels.
Choix de l'utilisateur : nouveau système d'améliorations à niveaux (autorise un champ de sauvegarde et un bonus d'économie), déblocage des îles depuis le menu + voyage intégré (remplace Voyage), avantages duo réels uniquement, invitation serveur + amis Roblox.
- Serveur : `UpgradeConfig`, `UpgradeService`, `IslandService`, champ `Upgrades`, `fromMenu` dans `PurchaseService.TryBuy`, `PlotService.TeleportTo`. Détails dans [[Tycoon et map]].
- Client : `UI.BrickWindow`, `UI.CreamCard`, `UI.InkLabel`, module `UI.Art`, `UpgradesController`, `IslandsController`, `DuoController` réécrit (mécaniques duo existantes conservées). Barre latérale : bouton Améliorations (icône Pièce) ajouté, bouton île branché sur Îles. Détails dans [[Interface style brique]].
- DevTools : nouvelle commande `GivePrereqs`.
- Tests en Play, au clic réel : achats d'améliorations (débit exact, niveau, barre, prix, MAX au niveau 10, piste inconnue refusée), formule de production vérifiée ; déblocage de l'Extension Est depuis le menu (7 500 débités, 2/3), voyages est / hub / main / partenaire avec sol sous les pieds, refus serveur (île verrouillée, prérequis manquants, pas de partenaire) ; Duo avec propriétaire simulé, « Quitter », verrouillage, fenêtre d'invitation reçue, fenêtre Roblox d'invitation d'amis (fermée sans inviter) ; croix et ouverture exclusive. Échelle calculée pour 812×375 à 1920×1080. Console propre.
- Non testé : invitation entre 2 vrais joueurs, rendu sur un vrai téléphone.
- Sauvegarde **v7**.

> [!success] Prochaine étape probable
> Voir [[Reste à faire]] : menu Admin, notifications sans emoji, test à 2 joueurs, vrai DataStore.
