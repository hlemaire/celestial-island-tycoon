---
tags: [journal]
updated: 2026-12-28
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

## 21 déc. 2026 : refonte Constructions + panneau Admin complet
Demande : menu Constructions au style brique (mêmes fonctions) et vrai tableau de bord admin sécurisé (8 pages, rangs, historique).
- **Constructions** (`ShopController` réécrit) : en-tête avec solde, 5 onglets illustrés animés, cartes (illustration, description, effet, prix, statut), bouton « Construire » qui passe par la nouvelle fonction serveur `BuildAction` (argent, prérequis, emplacement libre vérifiés dans `PurchaseService.TryBuy`), animation « Construit ! ». Onglet Œufs = familles d'œufs.
- **Admin** : nouveaux modules serveur `AdminAccess`, `AdminLog`, `ServerSettings`, `AdminService` réécrit ; client `AdminController` + `Pages`. Détails et sécurité dans [[Panneau Admin]].
- Branchements : `ProductionService` (× multiplicateur serveur et bonus admin), `EggService` (× chance, interrupteur éclosions), `PlotService` (interrupteur duo), `PurchaseService` (`AdminGrant`, `AdminRemove`), `DataService.PeekOffline`, `GameConfig.AdminRoles`, `Net` (`BuildAction`).
- Emojis retirés des notifications (`LevelService`, `EventService`, `PlotService`, `PurchaseService`) et des astuces de `LoadingController`.
- DevTools : nouvelle commande `AdminAs`.
- Tests serveur (`AdminAs`) : toutes les actions, montants et cibles invalides refusés, auto-expulsion / auto-bannissement refusés, historique rempli. Joueur normal simulé : toutes les actions répondent « Accès refusé », bouton Admin caché.
- Tests au clic réel : Constructions (achat Presse à Gemmes, débit, animation, cadenas des zones), Admin (fiche joueur, confirmation « Tuer », +10K, don d'une Abeille, don des Lampadaires construits sur l'île, Double Monnaie avec compte à rebours, éclosions désactivées puis refusées puis réactivées, tous au Hub, historique). Console propre.
- Non testé : 2 vrais joueurs (expulser, bannir, rang Modérateur), écran de téléphone, vrai DataStore.
- Sauvegarde **v8**.

## 30 déc. 2026 : YouTube et bouton « Voir la map »
- YouTube : nom et lien du jeu ajoutés, commentaires ouverts. Voir [[Vidéos publicitaires]].
- Plugin Studio « Voir la map » : aperçu de la map dans l'éditeur. Voir [[Monde et zones]]. Aucun script du jeu modifié.
- Vérifié : afficher et retirer deux fois, éclairage intact, refus propre hors du jeu, map unique en Play. Non vérifié : clic réel sur le bouton et rendu à l'image (écran verrouillé).

> [!success] Prochaine étape probable
> Voir [[Reste à faire]] : style des notifications, test à 2 joueurs, publication et vrai DataStore, `BanningEnabled`.

## 21 déc. 2026 : événements dynamiques (Golem des Nuages, Festival des Lanternes)
Demande : deux vrais événements jouables avec décor, mécaniques, récompenses et synchronisation serveur.
Choix de l'utilisateur : potions réelles sauvegardées (pas de gemmes), cumul des bonus par multiplication (×2,5).
- Serveur : `EventService` largement réécrit (ambiance du ciel centralisée, annonces `EventAnnounce`, Golem en blocs avec combat, attaques `BossAttack`, dégâts `BossHit`, victoire `BossVictory`, décor du Festival sur le Hub et les îles). Nouveaux `PotionConfig`, `PotionService`, `Shared.Util.GolemPath`. Champ de sauvegarde `Potions` (ajout seulement). Branchements `ProductionService` et `EggService` (potions). Action admin `GivePotion`. `EventConfig` : Golem 15 min.
- Client : nouveau `Controllers.EventController` (cartes d'événements, annonces dessinées sans emoji, animation du Golem, chiffres de dégâts, écran de victoire, lanternes, barre de potions). Ancien bandeau du HUD caché.
- DevTools : `BossHit`, `GivePotion`.
- Tests : voir [[Événements et potions]]. Console propre.
- Non vu : rendu 3D (captures blanches), 2 vrais joueurs.
- Sauvegarde **v9**.

## Versions 10 et 11
Aucune trace dans cette mémoire : la reprise s'est faite à partir de la v9 et la sauvegarde suivante était la v12.

## 21 déc. 2026 : plateformes de construction (v12, v13)
Pancartes en bois remplacées par des plateformes au sol avec hologramme : d'abord la Mini-Foreuse, puis les 20 constructions. Contrôle de placement sur les 8 îles. Voir [[Plateformes de construction]].

## 21 déc. 2026 : refonte visuelle de la map, étapes 1 à 10 (v14 à v22)
Analyse, plan validé, puis terrain, chemins et ponts, végétation, tapis et réacteur, Hall Céleste, décorations, éclairage, optimisation. Les positions de jeu n'ont pas bougé. Voir [[Monde et zones]].
- Captures noires aux étapes 8 et 9 : la fenêtre Studio était réduite. Rendu contrôlé ensuite (v21).

## 21 déc. 2026 : droppers et machines (v23 à v26)
Mini-Foreuse validée d'abord, puis les 6 autres machines, les socles, les fiches et trois améliorations. Prix et revenus inchangés. Voir [[Droppers et machines]].

## 21 déc. 2026 : boutique Premium (v27 à v30)
Boutique Robux, Œuf Stellaire, 5 pets exclusifs, 3 boosts, 6 produits créés sur Roblox, visuels de l'image et couleurs du Chat Stellaire. Tests avec achats simulés. Voir [[Boutique Premium]].

## 21 déc. 2026 : chargement et interactions (v31)
Nouvel écran de chargement et panneau d'interaction unique dans tout le jeu. Voir [[Chargement et interactions]].

## 21 déc. 2026 : menu de gauche et pancartes (v32 à v35)
- v32 : icône Boutique détourée.
- v33 : lueur et bulle au survol sur les 8 boutons.
- v34 : menu plus grand et plus espacé.
- v35 : pointe des pancartes réalignée.

## 22 déc. 2026 : extension du monde (v36)
Nouveau hub, Village, Observatoire, Jardins, Arène, ponts et passerelles. Îles des joueurs éloignées de 60 studs. Voir [[Monde et zones]].

## 22 déc. 2026 : événements célestes et menu Admin (v37)
Les 5 événements refaits et réglables par l'admin. Attaque du Golem refaite, car elle ne réagissait pas aux clics de test. Voir [[Événements et potions]].

## 22 déc. 2026 : refonte de l'Arène Céleste (v38)
- Zone entièrement reconstruite, animation accordée au boss, nouveau bandeau.
- Corrigé au passage : cascades de l'arène fixes, annonces qui recouvraient mal le bandeau, échelle du HUD parfois trop petite au lancement.
- Scripts de combat, de récompenses et de classement inchangés. Victoire par vrais clics vérifiée.
- Voir [[Arène Céleste]].

## 22 déc. 2026 : Rebirth et îles débloquables (v39)
- Nouveau système de Rebirth : Statue + 500K (doublé à chaque fois), +50 % de revenus par Rebirth, une île par Rebirth.
- 6 îles thématiques (Mines, Chimique, Énergie, Stellaire, Fusion, Légendaire) : terrain, îlot relié par un pont, monument, bannières, accessoire sur chaque machine.
- Bouton Rebirth dans la barre latérale (indicateur quand c'est possible), panneau Rebirth, menu « Îles Déblocables ».
- Corrigé au passage : les panneaux se reconstruisaient à chaque mise à jour des données et perdaient les clics.
- Voir [[Rebirth et îles]].

## 22 déc. 2026 : nouvelle icône Rebirth (v40)
- Tuile fournie détourée et importée ; elle remplace le fond du bouton de la barre latérale, aux mêmes dimensions que les autres boutons.
- Survol et clic communs à tous les boutons, halo doré pulsant quand un Rebirth est possible. Système Rebirth inchangé.

## 22 déc. 2026 : HUD épuré (v41)
- Barre latérale réduite à 4 menus (Boutique, Gestion, Progression, Social) avec sous-menus ; Admin à part pour les administrateurs.
- Barre de ressources en haut, barre de progression en bas (Rebirth, niveau, XP, multiplicateur), encart d'événement en bas à gauche, boosts compacts en bas à droite.
- Liste des joueurs Roblox masquée ; nouvelles fenêtres Classement (menu Social) et Profil (menu Progression).
- Les 12 accès testés par vrais clics ; vu au simulateur sur iPhone 17 Pro et iPad.
- Voir [[Interface style brique]].

## 23 déc. 2026 : audit technique complet (v41, rien de modifié)
- Lecture de tous les systèmes serveur, recherche automatique dans les 113 scripts, mesures en partie.
- 3 problèmes critiques (joueurs max 12 pour 8 îles, sauvegardes fragiles sous quota, vrai DataStore jamais testé), 10 importants, 7 moyens.
- Plan en 5 étapes (sauvegardes, anti-triche et optimisation, interface et tutoriel, nouveautés, validation).
- Voir [[Audit technique]].

## 23 déc. 2026 : étape 4, sauvegardes fiabilisées (v42)
- `DataService` réécrit avec les mêmes fonctions (aucun autre système à changer) ; format de sauvegarde inchangé (version 2).
- Sauvegardes regroupées : changement ordinaire écrit au plus tard 30 s après, Rebirth et achats Robux 4 s après, autosauvegarde étalée toutes les 2 min ; attente du quota DataStore au lieu d'échouer.
- Départ : jusqu'à 7 essais espacés (~20 s). Verrou rendu si le joueur part pendant son chargement ; une reconnexion sur le même serveur attend la fin de la sauvegarde de départ.
- Profil chargé contrôlé (types, bornes, NaN) ; migrations numérotées qui ne suppriment rien ; pet d'espèce inconnue mis de côté (`Orphans`), jamais effacé ; Rebirths jamais réduits.
- `AddCash` / `TrySpend` refusent NaN et infini ; aucune valeur invalide n'est écrite ; UserId transmis à `UpdateAsync`.
- Réglages ajoutés à `GameConfig` (`SaveDebounce`, `UrgentSaveDelay`, `FinalSaveAttempts`, `MaxCash`) ; sauvegardes urgentes dans Rebirth, Œufs (premium), Potions (boosts premium), Premium.
- Nouvelles commandes de test `DevTools` : Raw, RawSet, FailWrites, SaveInfo, SaveNow, Reconcile, AbandonLoad, Leave, RejoinRace.
- Tests en Play (magasin en mémoire de Studio) : tous réussis, console propre. Vrai DataStore et 2 serveurs non testés (jeu non publié).
- Reste à faire par vous : Joueurs max = 8 (Paramètres du jeu > Lieux).

## 23 déc. 2026 : étape 5, anti-triche et optimisation (v43)
- Nouveau service `MovementGuard` : la distance parcourue en trop devient un temps d'attente (30 s maximum) pendant lequel collecte, pièces de la Pluie et coups au Golem sont refusés. Le joueur n'est jamais repoussé. Écarts de 60 studs ou plus notés dans l'historique Admin (« Anti-triche »), une fois par minute et par joueur au plus.
- Distance revérifiée pour les pièces de la Pluie (14 studs) ; portée des coups au Golem ramenée à l'île de l'arène (78 studs du centre au lieu de 150 du Golem).
- Décor sans collision ignoré par les rayons ; dessous des îles sans collision. Un joueur qui tombe au bord ne peut plus rester sur certains rebords rocheux sous l'île.
- 11 fenêtres construites à leur première ouverture ; invitation duo, éclosion et achat Robux réveillent leur fenêtre.
- `SyncService` n'envoie que ce qui change ; `Client.State` recompose l'état.
- Tests en Play : tricheur 0 pièce pour 49 téléportations, 0 dégât au Golem, collecte refusée environ 16 s ; joueur honnête 24 pièces en 25 s, 270 studs à pied par le pont sans incident, coups au Golem comptés après un voyage et après une poussée. Les 11 fenêtres ouvertes par vrais clics (pire image 58 ms). État du client identique à celui du serveur. Console sans nouvelle erreur.
- Limite connue : 2 s après un voyage, l'endroit quitté reste accepté (un retour triché y est toléré).
- Non testé : vrai lag réseau, plusieurs joueurs, vrai téléphone.
- Voir [[Audit technique]].

## 23 déc. 2026 : écran de chargement refait (v44)
- Nouvelle composition, nouveau panorama et logo mieux détouré (images importées), barre fine, conseils en fondu, nuages sur deux plans.
- Progression réelle en 7 étapes : plus de durée minimale de 7 s ni d'entrée forcée automatique après 90 s.
- Tests en Play : chargement normal (environ 3,5 s de barre), étape secondaire bloquée, données bloquées, boutons de secours, nettoyage complet, HUD jamais visible trop tôt.
- Affichage vérifié au simulateur : iPhone 17 Pro, iPad 10, 640x480, plus un format portrait.
- Non testé : vraie connexion lente, vrai téléphone, reconnexion réelle (Studio la refuse), serveur plein, fenêtre en erreur.
- Voir [[Chargement et interactions]].

## 23 déc. 2026 : écran de chargement redessiné (v45)
- Retour sur la v44 : jugée presque identique à l'ancienne, à raison. Elle réutilisait la même illustration recadrée, et le logo contenait encore sa petite île et le ruban du slogan.
- Nouveau décor modélisé dans Blender et découpé en images séparées ; logo seul sur fond transparent ; slogan, pourcentage et conseils en textes Roblox.
- Hiérarchie de l'interface reconstruite, nouvelle barre, panneau de conseils, anciennes images retirées des scripts. Moteur de progression de la v44 conservé.
- Tests en Play : chargement normal, étape Pets bloquée (entrée après 8,5 s), données bloquées, les deux boutons de secours, nettoyage, HUD jamais visible trop tôt. Une seule image longue (0,2 à 0,6 s) à 0 %, à l'arrivée du monde.
- Affichage vérifié : 1080p, iPhone 17 Pro, iPad 10, 640x480 au simulateur, portrait par redimensionnement. Aucun texte coupé, aucun débordement.
- Non testé : vraie connexion lente, vrai téléphone, reconnexion réelle, serveur plein.
- Voir [[Chargement et interactions]].

## 23 déc. 2026 : rentabilité et fidélisation (v46)
Demande : rendre le jeu rentable et attractif, développer la boutique et le jeu lui-même.
- Boutique : onglet Avantages (4 pass permanents) et Pack de départ. Identifiants à 0 : rien n'est en vente tant qu'ils ne sont pas créés sur Roblox.
- Jeu : guide de départ, fenêtre Cadeaux (5 onglets), gains hors ligne, collection, bonus d'amis, codes, événements automatiques, classement mondial, statistiques Roblox.
- Tests serveur en Play : doubles réclamations refusées, reçu rejoué sans effet, profil abîmé réparé, cumul des bonus exact (31,57 puis 63,14 avec Revenus x2, 78,93 avec VIP, 94,71 avec deux amis).
- Tests à l'écran : guide joué de bout en bout, onglets de Cadeaux et de la boutique sur ordinateur et iPhone simulé, aucun texte coupé. Console propre.
- Corrections au passage : fins de texte perdues sur téléphone (minimum du kit), multiplicateur affiché sans le bonus d'amis, compteur de pets sur deux lignes.
- Non testé : vrai achat, vrai DataStore, vrais amis, vrai téléphone.
- Voir [[Récompenses et fidélisation]] et [[Boutique Premium]].

## 23 déc. 2026 : pass et Pack de départ créés (v47)
- Créés sur Roblox et mis en vente : Revenus x2 (349), Collecte auto (249), VIP (499), Grand sac (99), Pack de départ (79). Identifiants reportés dans `PremiumConfig`.
- Vérifié en Play : prix affichés pour un joueur sans pass, « Activé » pour le créateur, qui possède d'office ses pass. Console propre.
- Non testé : vrai achat. Icônes encore par défaut. Jeu non publié.
- Voir [[Boutique Premium]].

## 24 déc. 2026 : anglais et français (v49)
Demande : anglais comme langue principale, français avec un bouton drapeau à la suite du menu de gauche.
- Un seul mécanisme : le code reste en français, le client affiche la traduction. Environ 1 200 textes traduits (fenêtres, notifications, erreurs, panneaux 3D, événements, admin, chargement).
- Langue du compte au premier lancement, puis choix mémorisé dans le profil. Bascule immédiate.
- Tests en Play : toutes les fenêtres et pages Admin en anglais, événements, combat et victoire du Golem, éclosion, construction, invitation duo, panneaux 3D ; 9 appuis rapides sur le drapeau ; choix conservé après reconnexion (magasin de test).
- iPhone 13 simulé : fenêtres mesurées dans les deux langues, aucun texte coupé (Admin : page d'accueil seulement). Écran de chargement vu dans les deux langues, avec bascule en direct. Console propre.
- Corrections au passage : traits du slogan placés selon le texte ; trois textes français raccourcis car coupés sur téléphone (« Équipé : ses bonus sont actifs », « Perdus : argent... », « tous vos bonus réunis »).
- Non testé : vrai téléphone, vrai DataStore, deux joueurs de langues différentes, messages d'expulsion à l'écran.
- Voir [[Langues]].

## 24 déc. 2026 : icônes et textes anglais des articles
- 11 icônes de 512 x 512 créées dans le style de la boutique. Pièces, aimant, couronne et sac modélisés en 3D ; œuf, chat, coffre et fioles repris des visuels existants.
- Noms et descriptions des 4 pass et 7 produits passés en anglais sur Roblox, relus ensuite : prix et mise en vente inchangés.
- Français ajouté aux langues du jeu sur Roblox, sans traduction automatique, puis noms et descriptions des 11 articles traduits. Les deux langues ont été relues.
- Icônes mises en ligne, puis contrôlées sur les miniatures publiques de Roblox : 11 sur 11 affichées, chacune sur le bon article.
- Aucun script modifié, version toujours v49. Voir [[Boutique Premium]].

## 24 déc. 2026 : grande mise à jour après le test de l'utilisateur (v50 à v54)
Demande : progression trop rapide (Rebirth en 5 minutes), cadeaux mal dosés, Rebirth sans contenu, combat ennuyeux, icônes et œufs à refaire, packs d'argent, combats entre joueurs, HUD, Profil, notifications, Admin, icônes des produits et badges.
- **Économie** : prix et production refaits, premier Rebirth estimé à 50 min. Cadeaux selon le niveau. Voir [[Économie et progression]].
- **Rebirth** : une vraie terre reliée par un pont à chaque fois, quatre constructions et un cristal. Voir [[Rebirth et îles]].
- **Combat** : épée, esquive, onde, ultime ; Golem en trois phases ; arène entre joueurs. Voir [[Combat et arène entre joueurs]].
- **Images** : 18 œufs refaits, icônes tirées des vrais modèles, pets exclusifs en 3D. Voir [[Badges et icônes]].
- **Boutique** : cinq packs de pièces créés sur Roblox avec icônes et textes en deux langues, cinq badges.
- **Interface** : événement déplacé en haut à gauche, Profil, notifications et Admin refaits.
- **Règle Roblox (v54)** : packs de pièces bloqués dans les pays où le hasard payant est restreint, chances des œufs plus précises.
- **Vérifié en jeu** : parcours d'un nouveau joueur, Rebirth réel, Golem, manche à deux joueurs simulés, reçu rejoué sans effet, pays restreint simulé, anglais et français, 1080p et iPhone 13 simulé. Console propre.
- **Non testé** : vrai achat, vrai DataStore, vrais joueurs, vrai téléphone, attribution réelle des badges.

## 24 déc. 2026 : récompenses du Golem (v55)
- Fenêtre « VICTOIRE ! » : vraie pile de pièces, fioles plus grandes et vrai œuf Lagon en 3D qui bouge, à la place des anciens dessins.
- Le compteur « COMBO » ne reste plus affiché si un dernier coup touche après la fin du combat.
- Vérifié en battant le Golem en jeu, console propre.

## 24 déc. 2026 : bâtiments des pets, île du Gardien et pièces (v60)
Demande : les maisons des pets, l'île du fond (statue, temple) et les pièces de l'événement étaient en dessous du reste.
- Niche, Palais des Pets, Statue du Gardien et Maison du Jardinier entièrement refaits ; extension Nord réaménagée.
- Trois vraies pièces sculptées pour la Pluie de Pièces, réutilisées à la collecte et dans le décor.
- Prix, bonus et emplacements inchangés. Vérifié en jeu, console propre. Voir [[Bâtiments des pets]].

## 24 déc. 2026 : fontaines et roue de la chance (v66)
Demande : retravailler les fontaines, ajouter une roue aléatoire avec un tour gratuit, un œuf payant et un pet spécial très rares, et des tours en Robux.
- Trois fontaines refaites (hub, Fontaine Étoilée, jardins). Le jardin à acheter a retrouvé ses couleurs. Voir [[Tycoon et map]].
- Onglet « Roue » dans Cadeaux : 12 lots, chances affichées, tirage par le serveur, tour gratuit toutes les 24 h. Voir [[Roue de la chance]].
- Nouveau pet Kitsune Céleste, 0,2 % à la roue.
- Vérifié en jeu en français et en anglais, achats simulés, console propre.

## 24 déc. 2026 : tours de roue en vente (v68)
- Trois produits créés sur Roblox (29, 119 et 199 Robux), avec icônes et textes en deux langues, puis reliés à la roue.
- Correction : la roue redemande les prix et la région à chaque ouverture de l'onglet, et plus seulement la première fois.
- Vérifié en jeu : prix affichés, 16 tours crédités par achats simulés, reçu rejoué sans effet, pays restreint simulé, console propre.
- Non testé : vrai achat. Voir [[Roue de la chance]].

## 25 déc. 2026 : fenêtre Cadeaux redessinée (v73)
Demande : revoir toute la fenêtre Cadeaux, sortir la roue de son onglet pour la mettre à droite sans les pourcentages, et ne garder que l'image du cadeau à côté de l'argent.
- Cinq onglets refaits, nouvelles cases, ruban en 3D, fenêtre « Bon retour ! » assortie. Voir [[Interface style brique]].
- Roue visible en permanence, avec « Tourner » et son minuteur, puis les trois achats. Voir [[Roue de la chance]].
- Les pourcentages restent accessibles par « Voir les chances » : règle de Roblox pour le hasard payant.
- Récompenses, prix et chances inchangés.
- Vérifié en jeu : tous les onglets, tour gratuit, tours en réserve, lot rare, achat simulé, pays restreint simulé, accès depuis la boutique, français et anglais, téléphone et tablette simulés. 60 images par seconde, console sans erreur.
- Non testé : vrai achat, vrai téléphone.

## 25 déc. 2026 : HUD replacé, menu Admin et don de Rebirths (v80)
Demande : pouvoir donner le nombre de Rebirths voulu à un joueur, revoir le look du menu Admin, comparer avec les tycoons récents et replacer le HUD pour laisser un grand espace de jeu.
- **HUD** : argent en bas à gauche, menus en colonne sans fond, événement et boosts en bas à droite, centre vide. Au tactile, tout se cache quand une fenêtre est ouverte. Voir [[Interface style brique]].
- **Admin** : fenêtre au style des Cadeaux, carte « Rebirth » pour donner, retirer ou définir. Voir [[Panneau Admin]].
- **Fenêtres sur téléphone** : Constructions, Œufs, Pets et les autres sont plus grandes.
- Corrections : multiplicateur trop long écrit « x409 », annonce du Golem sur une seule ligne.
- Vérifié en jeu : don, retrait et valeur fixée au clic et au doigt, refus des nombres invalides, français et anglais, ordinateur 1280 x 720 et plus, téléphone et tablette simulés, Golem, manche d'arène, guide de départ, cadeaux et roue. Console sans erreur.
- Non testé : vrai téléphone, don à un autre joueur réel.

## 25 déc. 2026 : espace entre les îles et murs invisibles (v82)
Question : avec tous les Rebirths, les îles voisines se gênent-elles, et peut-on sauter de l'une à l'autre ?
- Mesuré avec les 8 îles complètes : 5,5 studs seulement entre voisins, et l'Arène touchait deux îles. Corrigé : îles écartées, 37,5 studs partout.
- Un mur invisible entre chaque paire d'îles. Voir [[Monde et zones]].
- Vérifié en jeu : sauts forcés à grande vitesse (jamais traversé), pont à pied dans les deux sens, 12 voyages, pets équipés, console propre.
- Non testé : deux vrais joueurs côte à côte.

## 25 décembre 2026 : préparation du lancement (v83 à v91)
Audit, île de départ, sons, sprint, paramètres et crédits, pouvoirs Super Admin, chargement bilingue, réglages et page Roblox. Détail et reste à faire : [[Page Roblox et réglages]].

## 25 décembre 2026 : deux défauts corrigés et dernière passe de test (v92)
- Collecteur : son contenu n'est plus perdu quand le propriétaire quitte le jeu.
- Duo : le partenaire qui collecte partage à parts égales, au lieu de tout garder. Texte du jeu mis à jour en français et en anglais.
- Vérifié en jeu : réglages après reconnexion, éclosion, roue, cadeau du jour, foreuse et collecte, achat simulé (reçu rejoué sans effet), bouton PvP, téléphone simulé en anglais sans texte manquant, console propre.
- Trouvé, non corrigé : pas de bouton pour quitter l'Arène sur téléphone.
- Non testé : écoute des sons, vrai téléphone, vrai achat, vraie sauvegarde, deux vrais joueurs. Voir [[Page Roblox et réglages]].

## 25 décembre 2026 : HUD mobile, map et relecture avant sortie (v101)
Demande : préparer le jeu comme s'il sortait juste après, avec un très beau HUD sur téléphone, après recherches, et un contrôle de toute la map.
- **HUD mobile** refait, bouton « Quitter » en combat. Voir [[Interface style brique]].
- **Map** contrôlée en entier et corrigée. Voir [[Monde et zones]].
- **Arène** : la caméra ne se bloque plus dans la porte à l'arrivée.
- Vérifié en jeu : téléphone simulé (Galaxy A16, en anglais), tablette simulée, ordinateur ; 14 fenêtres sans texte coupé, achat d’une foreuse, éclosion, Golem, bouton « Quitter » (retour sur l’île), prix des 15 produits. 60 images par seconde sur ordinateur, console sans erreur du jeu.
- Non testé : écoute des sons, vrai téléphone, vrai achat, vraie sauvegarde, deux vrais joueurs. Voir [[Page Roblox et réglages]].

## 25 décembre 2026 : échanges, podium, classement sur la carte et skills (v106)
Demande : échanger des pets entre joueurs, afficher les trois meilleurs au centre du hub, mettre le classement sur la carte, et garder le savoir-faire pour d'autres jeux.
- **Échanges** de pets, avec valeur indicative et double validation. Voir [[Échanges de pets]].
- **Podium et tableaux** au hub ; le classement quitte le menu Social. Voir [[Podium et classement]].
- **Sept skills** et un socle de jeu réutilisable. Voir [[Skills pour les prochains jeux]].
- Vérifié : ordinateur et téléphone simulé, français et anglais, 176 scripts sans erreur de syntaxe, console propre.
- Non testé : deux vrais joueurs, vrai téléphone, vraie sauvegarde.

## 25 décembre 2026 : podium déplacé et page Duo (v110)
Demande : on voyait le dos du podium en arrivant, les tableaux étaient à moitié dans le vide, la page Duo était trop serrée et la couronne du propriétaire laide.
- **Podium** au bord du hub, face à la place ; la **fontaine** prend le centre. Terrasse unique sous le podium et les tableaux. Voir [[Podium et classement]].
- **Page Duo** redessinée, invitation reçue comprise. Voir [[Interface style brique]].
- Vérifié en jeu : arrivée au hub, vues depuis plusieurs côtés, ouverture du classement au tableau, page Duo (seul, propriétaire, invité), verrouillage, départ avec confirmation, invitation refusée, français et anglais, ordinateur et téléphone simulé, console sans erreur.
- Non testé : une vraie invitation acceptée entre deux joueurs ; la liste des joueurs a été vue avec des lignes d'essai.

## 26 décembre 2026 : Admin Abuse (v121)
Demande : des événements administrateur cinématiques avec le vrai avatar du propriétaire, un panneau complet et trois niveaux de droits.
- **7 événements, 8 pouvoirs**, annonces, aperçu 3D, réglage « Effets de caméra ». Voir [[Admin Abuse]].
- Corrigé pendant les tests : arrêt d'urgence bloqué par la limite d'actions, météores et éclairs trop souvent hors du champ de vision.
- Vérifié : chaque événement en entier, droits, retour à la normale, fluidité, téléphone simulé, deux langues ; 189 scripts sans erreur de syntaxe.
- Non testé : deux vrais joueurs, vrai téléphone, sons à l'oreille.

## 26 décembre 2026 : bannières, apparitions et tableau des joueurs (v127)
Demande : événements collés au hub, pancartes dans les lampes, tableau sur Tab, et refonte des bannières Super Admin et événements.
- **Bannières** communes, une couleur par événement ; **apparitions** dans le ciel libre. Voir [[Admin Abuse]].
- **Tableau des joueurs** sur Tab. Voir [[Podium et classement]].
- **Pancartes** du hub retirées. Voir [[Monde et zones]].
- Vérifié : ordinateur, téléphone et tablette simulés, français et anglais, synchronisation avec de vrais lancements, console sans erreur du jeu.
- Non testé : plusieurs vrais joueurs (tableau et bannières), vrai téléphone.

## 26 décembre 2026 : Admin Abuse change vraiment le jeu (v136)
Demande : même scène pour tous avec dialogue, effets sur le jeu, pets qui cumulent les raretés, map transformée, vrais sons.
- **Cinématique commune**, dialogues, bonus de serveur, map transformée, sons remplacés. Voir [[Admin Abuse]].
- **7 mutations** de pets, permanentes et cumulables. Voir [[Système de pets]].
- Corrigé pendant les tests : scène masquée par les fenêtres, dialogue sur les boutons d'attaque au téléphone, auras invisibles, plafond de bonus qui annulait les mutations.
- **Incident** : le premier test a écrit dans la vraie sauvegarde de Hiugy_frr (3 pets et une mutation ajoutés), car Studio a maintenant accès au vrai DataStore. Ces ajouts ont été retirés. Un peu d'argent ou d'XP gagné pendant environ 3 minutes a pu rester, et deux lignes d'essai sont dans l'historique Admin.
- Vérifié : les 7 événements joués, pouvoirs lancés, map restaurée, mutations cumulées et relues après reconnexion, échange complet, ordinateur, téléphone et tablette simulés, français et anglais, 198 scripts sans erreur de syntaxe.
- Non testé : plusieurs vrais joueurs, vrai téléphone, sons à l'oreille.

> [!warning] Tester dans Studio sans toucher à la vraie sauvegarde
> Avant Play : attribut `TestStore = true` sur `ServerStorage` (magasin en mémoire). Vérifier `DevTools State` : `SaveMode` doit valoir `StudioMemory`. Retirer l'attribut avant de sauvegarder.

## 27 décembre 2026 : une nouveauté par Rebirth, combat développé, argent ralenti (v146)
Demande : moins d'argent gagné en jouant, écarts de prix plus réguliers entre Rebirths, une vraie nouveauté à chaque Rebirth, un combat plus riche.
- **Économie** ralentie, prix des Rebirths environ x4 à chaque fois. Voir [[Économie et progression]].
- **Neuf nouveautés**, du Rebirth 1 au 9. Voir [[Rebirth et îles]].
- **Combat** : quatre armes, parade, maîtrise, Épreuves célestes. Voir [[Combat et arène entre joueurs]].
- **Fusion** de pets. Voir [[Système de pets]].
- Corrigé pendant les tests : barres de vie des ennemis invisibles, décor devant la caméra, cartes d'armes trop petites au téléphone, compteur de combo sur un bouton, poubelle dans la fenêtre de fusion.
- Vérifié : un Rebirth réel, les quatre armes, boss, bénédictions, fusions, Golem, reconnexion, ancien profil, ordinateur et téléphone simulés, français et anglais, 209 scripts sans erreur de syntaxe. Tout sur le magasin de test.
- Durées simulées, pas jouées. Non testé : deux vrais joueurs (dont l'arène entre joueurs avec les nouvelles armes), vrai téléphone, tablette, manette.

## 27 déc. 2026 : duo équitable, admin, titres (v151)
- Duo revu : le propriétaire paie, le partenaire aide et gagne un bonus.
- Admin : remise à zéro complète, page Objets Robux.
- Titres au-dessus des joueurs et dans le chat.
- Partie complète jouée par script jusqu'au Rebirth 7 : toutes les constructions achetables, aucune erreur. 100 œufs ouverts jusqu'à l'inventaire plein.
- Corrigé : œuf perdu quand l'inventaire était plein, fenêtres « Nouveauté » empilées, joueur sans île sur un serveur plein.
- Pas testable seul : duo à deux vrais joueurs, île rendue par un départ, titres des autres joueurs en combat.

## 27 déc. 2026 : don de pets dorés et mutés (v152)
- Le menu admin peut donner n'importe quel pet : doré, arc-en-ciel, avec les mutations d'événements.
- Testé : combinaisons, demandes invalides refusées, rang insuffisant, reconnexion, téléphone simulé, anglais.

## 27 déc. 2026 : refonte des terres de Rebirth (v157)
- Six grands décors, six entrées et 14 constructions refaits, voir [[Rebirth et îles]].
- Testé dans Studio : ponts et cristaux accessibles, console propre, téléphone simulé, titres anglais. 60 images/s sur l'ordinateur avec les huit îles remplies (92 000 pièces).
- Reste à tester : fluidité sur un vrai téléphone.

## 27 déc. 2026 : quêtes et temps de jeu variés (v159)
- Tirage par joueur et par jour, voir [[Récompenses et fidélisation]].
- Onglet « Amis et codes » : les quatre cases « +5 % » tiennent dans la carte.
- Testé dans Studio : 30 jours simulés pour six profils, réclamations, double réclamation refusée, reconnexion, Rebirth réel, téléphone simulé, anglais.
- À surveiller : équilibre des œufs épiques et des pets dorés offerts.

## 27 déc. 2026 : Pack de départ complété et offrable (v161)
- Pack à 79 Robux : ajout d'un Requin garanti. Voir [[Boutique Premium]].
- Menu admin, Objets Robux : bouton pour l'offrir. Voir [[Panneau Admin]].
- Testé dans Studio : don, second don refusé, modérateur refusé, achat simulé, reçu rejoué, téléphone simulé, anglais.

## 27 déc. 2026 : Pack de départ avec pièces, œuf et potions (v163)
- Le Requin garanti (v161) est remplacé par des pièces et un Œuf Abysses. Voir [[Boutique Premium]].
- Description du produit mise à jour sur Roblox, en anglais et en français.
- Testé dans Studio : achat simulé, reçu rejoué, œuf ouvert plus tard, reconnexion, don admin, pays restreint, téléphone simulé, anglais.

## 27 déc. 2026 : porte de la mine dégagée (v164)
- Terre des Mines (Rebirth 1) : un rocher de la falaise, placé avec un décalage au hasard, recouvrait le côté gauche de la porte.
- `LandScapes.Mines.Back` : au premier plan, plus aucun rocher à moins de 9,9 studs du centre. Parois et plafond en bois ajoutés derrière l'encadrement. Cristaux du sommet reculés dans la roche.
- Vérifié en jeu, et sur six autres tirages.

## 27 déc. 2026 : Discord en embeds et annonces automatiques
- Messages du serveur refaits en embeds, première annonce de mise à jour postée, tâche automatique créée. Voir [[Serveur Discord]].
- Les versions 157, 163 et 164 sont indiquées comme publiées par Roblox.

## 27 déc. 2026 : fusion à niveaux différents (v166)
- Trois pets de la même espèce fusionnent quel que soit leur niveau, même s'ils sont équipés. Avant, les pets équipés n'étaient pas comptés.
- Il faut maintenant exactement les mêmes mutations. Les favoris restent protégés.
- Vérifié en jeu : niveaux 2, 5 et 9, mutations différentes refusées, favori refusé, bouton, reconnexion. Voir [[Système de pets]].

## 27 déc. 2026 : menu Améliorations refait (v168)
- Nouveau design en trois grandes cartes colorées, avec le bonus actuel et le suivant. Voir [[Interface style brique]].
- Prix mieux arrondis à l'affichage : 8 700 s'écrit 8.7K et non 8.69K.
- Vérifié : achats, argent insuffisant, niveau maximum, ordinateur, téléphone simulé, anglais.

## 28 déc. 2026 : cinq menus refaits (v171)
- Constructions, Mes Terres, Rebirth, Profil et Classement ont le même style violet et or que Cadeaux et Améliorations. Voir [[Interface style brique]].
- Vérifié : construction achetée, Rebirth complet au bouton, voyage vers une terre, ordinateur en français, téléphone simulé en anglais.
- Non vu : Classement avec plusieurs joueurs, vrai téléphone.

## 28 déc. 2026 : contrôle général, Mes Pets et Œufs refaits (v179)
**Interfaces**
- Mes Pets et Œufs passent au style commun (`Look.Window`). Voir [[Interface style brique]].
- Mes Pets : le bouton de fusion ne coupe plus les pattes du pet. Téléphone : noms longs sur deux lignes.
- Constructions : après un achat, la liste revient à la construction suivante au lieu de rester tout en bas.
- Notifications : elles ne cachent plus la croix de la fenêtre ouverte. Le compte à rebours d'événement ne s'affiche plus par-dessus une fenêtre.
- Mes Terres : compteur 0/6, comme dans Profil. Admin : joueurs sur 8, et non sur 60.
- Textes « +$ » et « Construit ! » : plus de tache noire quand ils disparaissent.
- Anglais : « FUSIONNER » et « [PROPRIÉTAIRE] » traduits.

**Bugs**
- Anti-triche : un joueur honnête dont le jeu se figeait environ 3 s juste après une téléportation était bloqué jusqu'à 30 s. Délai de grâce porté de 2 à 8 s (`MovementGuard.TELEPORT_GRACE`). Un faux saut de 300 studs est toujours détecté.
- Le magasin de test (`TestStore`) couvre aussi le journal et les droits admin.

**Map**
- Clignotement des fontaines et des caisses corrigé (`Fountains`, `Props.Crate`).

**Optimisation**
- « Effets visuels : Réduits » coupe aussi les ombres, le flou de profondeur et les rayons du soleil.
- `UI.Components` : environ 400 lignes inutilisées supprimées.
- Mesures au hub : environ 540 000 triangles, 600 à 640 appels de dessin, serveur 1 ms. Images par seconde trop variables sur ce PC pour conclure sur un effet précis.

**Vérifié en jeu** : les menus sur ordinateur et téléphone simulé ; dans Mes Pets, équiper, équiper les meilleurs, favori, fusion, suppression simple et multiple, filtre et tri ; éclosion, construction, pages Admin (sans lancer d'action), réglages, combat contre le Golem.
**Non vu** : recherche dans Mes Pets, arène entre joueurs, tablette, vrai téléphone, plusieurs joueurs, îles 2 à 8 de près.

## 28 déc. 2026 : 36 nouveaux pets, trois par œuf (v184)
Demande : au moins trente pets de plus, car les prix montaient mais les œufs donnaient les mêmes pets.

- 36 pets originaux, deux par œuf. Listes et chances : [[Système de pets]] et [[Système d'œufs]].
- Album de 54 espèces, qui défile. Paliers recalés à 9, 18, 30, 42 et 54, même bonus total (+50 %). Bonus déjà activés conservés.
- Fenêtre Œufs : cases plus grandes, bonus de chaque pet visibles.
- Noms et descriptions traduits en anglais.

**Vérifié en jeu** (magasin de test) : chances réelles, éclosion, pets équipés, album, Mes Pets, page Pets de l'admin, anglais, fenêtre Œufs et album au téléphone simulé, bonus d'un ancien joueur. Console sans erreur du jeu.
**Non vu** : l'affichage 3D de Studio était blanc presque tout le temps. Les 36 modèles ont été contrôlés avec un dessin fait par script ; seuls les 12 communs ont été vus dans le vrai affichage. Pets rares et épiques, et suivi dans le monde, à regarder après un redémarrage de Studio.

## 28 déc. 2026 : combat, une identité par arme (v191)
Demande : le sac de frappe se relevait à moitié dans le sol ; une icône, des capacités, un style et des animations propres à chaque arme.

- **Mannequin** : il se relève au ras du sol, exactement à sa place, avec chute, rebond et balancement.
- **20 icônes** : cinq par arme, sur ordinateur, téléphone et dans l'Arsenal. Boutons à la couleur de l'arme.
- **4 ultimes différents** au lieu d'un seul, de force égale entre joueurs.
- **Animations** : garde, sortie d'arme, parade et mouvements de jambes par arme. Les armes ne s'enfoncent plus dans le sol aux impacts.
- Bug trouvé et corrigé pendant les tests : erreur à la fin de chaque ultime (`Ultimates.run`).
- **Vérifié en jeu** : les quatre armes dans l'arène, les dagues dans les Épreuves, Arsenal en français et en anglais, téléphone simulé, onglet Commandes. Console propre.
- **Non vu** : rendu 3D réel (affichage de Studio en panne), deux vrais joueurs, Golem avec les nouveaux ultimes.

## 28 déc. 2026 : les 5 premières minutes (v194)
Demande : améliorer le début du jeu, une fois la version 191 mise en ligne. Méthode : jouer le début avec un profil neuf, sans les pass du créateur.

- **Pièces du guide** : on a toujours de quoi acheter la deuxième machine. Avant, il pouvait manquer 7 pièces.
- **Prochain objectif** : le guide s'arrêtait au bout d'une minute et demie, sans rien indiquer ensuite. Une carte montre maintenant quoi faire jusqu'au premier Rebirth. Voir [[Récompenses et fidélisation]].
- **Potion offerte** : le jeu propose de la boire tout de suite.
- **Revenus** : une décimale sous 100 par seconde. Le +20 % du premier pet se voit (4.8 au lieu de 4).
- **Notifications** : la carte grandit pour les textes longs, au lieu d'écrire tout petit.
- **Panneaux des machines** : ils ne passent plus derrière la carte du guide.
- **Vérifié en jeu** : début complet au clic, joueur déjà avancé, objectif Rebirth, carte absente après un Rebirth, téléphone simulé en anglais. Console propre.
- **Vu en 3D** : les quatre ultimes de la v191, joués avec la vraie touche.
- **Non vu** : vrai téléphone, vrais débutants.

## 28 déc. 2026 : annonce Discord et vidéos publicitaires
Demande : annoncer la mise à jour sur Discord, puis créer des vidéos publicitaires. Aucun changement dans le jeu.

- Version 194 publiée par l'utilisateur. Annonce postée dans announcements, en embed avec logo et bannière. Voir [[Serveur Discord]].
- Trois vidéos verticales d'environ 15 s (armes, île, pets), en anglais et en français. Voir [[Vidéos publicitaires]].
- Vu en 3D pendant le tournage : 12 des nouveaux pets, deux éclosions, les pets qui suivent le joueur, la construction complète de l'île.
- Studio : une fenêtre affichait toute la 3D en blanc. Ouvrir une deuxième fenêtre de Studio a suffi.
- **Vérifié** : images et niveau sonore des vidéos. **Non vérifié** : écoute du son.

## 28 déc. 2026 : premières statistiques lues, mesures corrigées (v203)
Demande : analyser les statistiques Roblox et adapter le jeu.

- **Chiffres du 25 au 28 déc.** : 11 visites, 3 nouveaux joueurs, 0 Robux. Ce sont surtout l'utilisateur et deux amis admins, avec des dons : inutilisables pour régler les prix.
- Vues de la page en hausse, 21 personnes le 27 déc., mais aucun nouveau joueur ce jour-là.
- Un joueur sur quatre s'est arrêté avant de vider son collecteur. Un seul cas, avant la v194 qui a refait le début : rien changé.
- Aucune erreur du jeu en ligne sur 24 h, un seul avertissement sans gravité.
- **Changé** : équipe exclue des mesures, suivi jusqu'au premier Rebirth. Voir [[Récompenses et fidélisation]]. Prix et gains inchangés.
- **Vérifié dans Studio** : admin, aucun envoi ; joueur normal, 20 constructions puis Rebirth, chaque étape envoyée une fois. Réception par Roblox à voir après publication.

## 28 déc. 2026 : admins retirés du classement mondial et du podium (v204)
- Leurs scores, gonflés par les dons, prenaient les premières places. Voir [[Récompenses et fidélisation]].
- Classement vide : message « La première place est à prendre ! ». Un admin y lit « Équipe non classée ».
- Vérifié dans Studio : admin retiré et les suivants remontent, même joueur sans rôle classé premier, classement vide. Traductions anglaises ajoutées, pas vues à l'écran.

## 28 déc. 2026 : premier Rebirth vers 40 minutes (v205)
- But : que les nouveaux voient une terre et les Épreuves célestes avant de partir. Voir [[Économie et progression]].
- Vérifié dans Studio : 20 constructions débitées au prix affiché, Rebirth réel, retour aux prix normaux, reconnexion, Rebirths changés par un admin, français et anglais, console propre. Durées simulées, pas jouées.

## 28 déc. 2026 : Mini-Golem à la fin du guide (v208)
- Sixième étape du guide : premier combat, puis un œuf rare. Voir [[Récompenses et fidélisation]].
- Vérifié dans Studio : guide complet, vrai combat à la souris, K.-O., sortie et reprise, œuf, reconnexion, lancement trop tôt et deuxième fois refusés, téléphone simulé, français et anglais, Épreuves normales.

## 28 déc. 2026 : pet du deuxième jour (v211)
- Loutre de l'Aube : modèle original de 91 pièces, annonce à la fin du guide, don au deuxième cadeau. Voir [[Récompenses et fidélisation]].
- Vérifié dans Studio : guide puis annonce, don au jour 2, dix jours de suite sans doublon, reconnexion, ancien joueur, inventaire plein, échange refusé, boutique inchangée, téléphone simulé, français et anglais.

## 29 déc. 2026 : cadeau d'invitation (v214)
- Cadeau pour le nouveau joueur invité et pour celui qui l'a invité. Voir [[Récompenses et fidélisation]].
- Vérifié dans Studio avec des arrivées simulées : auto-invitation refusée, joueur déjà connu refusé, un ami compté une fois, limite de 10, reconnexion, ordinateur en français, téléphone simulé en anglais.
- Non vérifié : vraie invitation entre deux comptes et vraie boîte DataStore (impossible dans Studio).

## 30 déc. 2026 : trois nouveaux Shorts
- Ciel, Golem et Loutre, en anglais et en français. Voir [[Vidéos publicitaires]].
- Jeu non modifié : tournage avec le magasin de test, réglages de Studio remis à la fin.
- Version 2 : plans refilmés plus nets, transitions, musique originale, son remixé à -14 LUFS.
- Les trois versions anglaises sont publiées sur la chaîne YouTube.
- Contrôlé sur planches d'images et niveau sonore mesuré ; pas écouté.

> [!success] Prochaine étape probable
> Publier les trois vidéos, faire venir les premiers joueurs, puis lire les statistiques du guide de départ dans le Creator Dashboard. Voir [[Reste à faire]].
