---
tags: [systeme, admin, securite]
updated: 2026-12-26
---
# Panneau Admin

Retour à [[00 - Accueil]]. Style : [[Interface style brique]]. Créé en **v8**.

## Donner n'importe quel pet (v152)
- Page **Pets** : espèce, puis Normal / Doré / Arc-en-ciel, puis une ou plusieurs mutations d'événements (ou « Toutes »), niveau et quantité.
- L'aperçu montre le pet tel qu'il sera donné, avec son bonus. L'inventaire du joueur affiche les mutations.
- Côté serveur : `GivePet` accepte `Muts` (lettres de `MutationConfig`), nettoyé et vérifié. Administrateur et plus.

## Remise à zéro et objets Robux (v151)
- **Joueurs > Réinit. > TOUT REMETTRE À ZÉRO** : argent, île, Rebirths, pets, objets offerts. Confirmation demandée, définitif. Les reçus d'achat, la langue et les réglages restent ; les pass achetés sur Roblox aussi.
- Page **Objets Robux** : offrir ou retirer un pass (Revenus x2, Collecte auto, VIP, Grand sac), et +1 / -1 sur l'Œuf Stellaire, le Chat Stellaire, les trois boosts et les tours de roue. Bouton **Offrir** pour le Pack de départ, une fois par joueur (v161, Super administrateur).
- Un pass vraiment acheté affiche « Acheté » et ne se retire pas.
- Super admin et propriétaire seulement. Actions : `ResetPlayer`, `ShopInfo`, `SetPass`, `ShopItem`.

## Page Admin Abuse (v121)
Événements cinématiques, pouvoirs, annonce et pause, avec aperçu en 3D. Voir [[Admin Abuse]].

## Rebirths (v80, 25 déc.)
Page **Joueurs**, carte violette « Rebirth » de la fiche du joueur.
- **Donner**, **Retirer** ou **Définir** le nombre tapé dans la case, ou boutons rapides +1, +5, +10 et +50.
- La carte montre le nombre actuel, le multiplicateur de revenus et les terres gagnées.
- Retirer et Définir demandent une confirmation : le joueur perd les terres au-dessus de son nouveau nombre, avec leurs constructions.
- Donner ne remet rien à zéro : argent et constructions restent, les terres gagnées apparaissent tout de suite.
- Limites : 9999 Rebirths donnés au maximum ; en jouant, le plafond reste 99. Nombres entiers seulement.
- Rang Administrateur, joueur connecté seulement. Le joueur est prévenu et l'action va dans l'historique.
- Serveur : `ACTIONS.Rebirths` dans `AdminService`, puis `RebirthService.SetCount`.

## Apparence (v80)
- Même style que la fenêtre Cadeaux : ruban doré « ADMINISTRATION », bouclier, violet et bleu nuit, page ouverte en doré. Briques communes dans `UI.Look`.
- Les actions existantes, les rangs et la sécurité n'ont pas changé.

## Apparence (v52), remplacée
- Style nuit et violet : navigation à icônes, contour doré sur la page ouverte, tuiles de statistiques, icônes des vraies constructions et des événements.
- Tableau de bord : raccourcis « Tous au Hub », « Double Monnaie », « Golem », « Tout arrêter ».
- Les huit pages ont été revues à l'écran en 1080p ; le tableau de bord aussi sur iPhone 13 simulé. Actions et sécurité inchangées.

## Sécurité (côté serveur)
- Une seule remote `AdminAction` (RemoteFunction), gérée par `AdminService`.
- Chaque appel est vérifié dans cet ordre :
  1. rang > 0, sinon « Accès refusé » ;
  2. action = texte de 32 caractères max, présente dans la table fixe `ACTIONS` (pas d'exécution de texte, pas d'injection possible) ;
  3. limite d'appels : lecture 8/s, écriture 3/s (compteur à part pour l'arrêt d'urgence) ;
  4. rang suffisant pour l'action ;
  5. cible résolue **par UserId uniquement**, jamais par nom ;
  6. on ne peut pas viser un admin de rang égal ou supérieur (sauf soi-même) ;
  7. montants validés (entiers, max 1e15, pas de NaN ni d'infini), textes sans caractères de contrôle.
- Les attributs `IsAdmin` / `AdminRank` du joueur servent seulement à l'affichage : le serveur ne s'y fie jamais.

## Rangs
| Rang | Valeur | Peut |
|---|---|---|
| Modérateur | 1 | lire, téléporter, soigner, expulser |
| Administrateur | 2 | + argent, pets, constructions, événements, bannir |
| Super administrateur | 3 | + paramètres serveur, **gérer les rôles** 1 et 2 |
| Propriétaire | 4 | + nommer les Super administrateurs, aucune pause entre les événements |

- Rôles fixes : `GameConfig.AdminRoles` (Hiugy_frr `4199479226` = Owner). Ils ne peuvent pas être retirés depuis le jeu.
- Rôles donnés en jeu (1 à 3) : DataStore `IlesCelestes_AdminRoles_v1`. Le Super administrateur modifie les rangs 1 et 2, le Propriétaire aussi le rang 3 ; jamais les siens.
- En Studio, `AdminsInStudio` donne le rang 3.

## Modules
- `Systems.AdminAccess` : rangs, rôles, mode « joueur normal » simulé (Studio).
- `Systems.AdminService` : toutes les actions.
- `Systems.AdminLog` : historique (200 en mémoire, 100 sauvegardés dans `IlesCelestes_AdminLog_v1`). Chaque entrée : admin, cible, action, valeur, date, résultat (refus compris).
- `Systems.ServerSettings` : multiplicateurs globaux, interrupteurs, verrouillage, bonus de revenus temporaire par joueur. Propre au serveur, non sauvegardé. Publié dans `ReplicatedStorage.ServerSettings`.
- Client : `Controllers.AdminController` (fenêtre, tableau de bord, joueurs) et son enfant `Pages` (économie, pets, constructions, événements, téléportation, paramètres).

## Pages
- **Tableau de bord** : joueurs, constructions, événements actifs, infos serveur, dernières actions, raccourcis, historique complet.
- **Joueurs** : recherche, fiche (avatar, Name, DisplayName, UserId, argent, niveau, île, statut), aller vers, amener, soigner, tuer, expulser, bannir, niveau, Rebirths, réinitialiser. Compte hors ligne par UserId (lecture seule + bannir/débannir).
- **Économie** : +1K à +100M, montant libre (2500, 15K, 3M), donner, retirer, définir, réinitialiser, à tous, bonus de revenus ×1 à ×10 pendant 1 à 240 min.
- **Pets** : grille des 18 vrais pets, filtre de rareté, niveau 1-30, quantité 1-20, inventaire avec niveau et retrait.
- **Constructions** : donner / retirer chaque objet (prérequis et dépendants gérés), tout débloquer, réinitialiser, niveaux des 3 améliorations.
- **Événements** : les 5 événements existants, durée bornée, démarrer / prolonger, terminer, arrêter, tout arrêter, compte à rebours.
- **Téléportation** : vers un joueur, l'amener, l'envoyer au Hub / sur son île / sur l'île n°, tous au Hub.
- **Paramètres** : multiplicateur de revenus et de chance (0,1 à 10), éclosions, invitations duo, construction depuis le menu, verrouillage du serveur, annonce globale filtrée, rôles.

Les actions dangereuses (tuer, expulser, bannir, retirer, réinitialiser, tous au Hub, verrouiller) demandent une confirmation.

## À savoir
- **Bannir** utilise `Players:BanAsync` : il faut activer `Players.BanningEnabled` dans les propriétés (Studio) avant publication.
- Les deux DataStores admin ont besoin de l'accès API, comme la sauvegarde joueur.

## Page Événements (v37)
- Module `AdminController.EventsPage` : lancer, prolonger, modifier, relancer, terminer ou arrêter chaque événement.
- Durée, réglages, sons, effets et message d'annonce au même endroit, avec historique.
- Les réglages viennent de `EventConfig` et sont revérifiés par le serveur. Détails dans [[Événements et potions]].
