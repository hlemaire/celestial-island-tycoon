---
tags: [audit, architecture, plan]
updated: 2026-12-23
---
# Audit technique (23 déc. 2026, version 41)

Retour à [[00 - Accueil]]. Voir aussi [[Architecture]] et [[Reste à faire]].

> [!info] Méthode
> Lecture de tous les systèmes serveur (sauvegarde, réseau, îles, production, constructions, pets, œufs, potions, boutique Robux, Rebirth, événements, Admin), recherche automatique dans les 113 scripts (boucles, connexions, appels DataStore, fonctions en double, emojis), puis mesures dans une vraie partie Studio (pièces, lumières, interface, réseau, modèles flottants).
> Rien n'a été modifié pendant l'audit.

## Inventaire
- **113 scripts, environ 37 800 lignes** : 28 000 lignes actives, 9 000 lignes de sauvegarde (`Backup_PetsV1`) et d'outils de modélisation (`ServerStorage.Tools`), qui ne tournent pas en jeu.
- **Serveur** : un seul script d'entrée (`Server`), 22 services dans `Systems`, 9 générateurs de monde dans `World`. Démarrage en deux phases `Init` puis `Start`.
- **Client** : un script d'entrée, 21 contrôleurs, un kit d'interface (`UI`), 8 effets d'événements (`EventFX`).
- **Partagé** : 11 fichiers de configuration, 6 utilitaires (`Net`, `Bonus`, `Format`, `Build`, `PetAnimator`, `GolemPath`).
- **Réseau** : 16 RemoteEvents et 11 RemoteFunctions, tous créés par `Net.Setup`. Aucun module inutilisé trouvé.

## Mesures en partie (Studio, 1 joueur, toutes constructions débloquées)
| Mesure | Valeur |
|---|---|
| Pièces 3D dans le monde | **32 456** (dont 4 245 de moins de 1 stud) |
| Avec collision / détectables / touchables | 8 768 / 26 016 / 1 601 |
| Lumières / particules | 205 (aucune ombre) / 71 |
| Pièces non ancrées (hors personnages) | 0 |
| Éléments d'interface du joueur | **9 066** (toutes les fenêtres construites au démarrage) |
| Réseau reçu par le client | 0,6 Ko/s, 0,8 Ko par mise à jour des données |
| Images par seconde (Studio, PC) | 60 |
| Constructions au-dessus du sol | aucune (test par rayon sous chaque modèle) |
| `StreamingEnabled` | désactivé |
| Joueurs max (`Players.MaxPlayers`) | **12** pour **8** îles |

> [!warning] Limites des mesures
> La mémoire et les FPS de Studio incluent Studio lui-même : ils ne disent rien d'un téléphone. Rien n'a pu être testé à plusieurs joueurs ni avec le vrai DataStore.

## Ce qui est solide (à conserver)
- **Serveur seul juge** : achats, tirages d'œufs (chances dans `ServerStorage`), Rebirth, améliorations, potions, collecte : tout est vérifié côté serveur.
- **Limite de débit** sur toutes les fonctions réseau (`Net.Allow`), paramètres typés et bornés.
- **Admin** : rang vérifié par UserId à chaque appel, table d'actions fixe, montants validés (entiers, NaN refusé), protection des rangs supérieurs, journal.
- **Boutique Robux** : reçu et récompense écrits dans le même profil, `PurchaseGranted` seulement après sauvegarde, `PolicyService` pour les objets aléatoires payants, chances affichées.
- **Sauvegarde** : `UpdateAsync` avec verrou de session, sauvegarde automatique, `BindToClose`, magasin de test en Studio.
- **Monde** : aucune pièce non ancrée, aucune construction en l'air, animations du client limitées aux objets proches.

## Problèmes classés par priorité

### Critique (perte de données, joueurs bloqués)
| # | Problème | Conséquence | Où |
|---|---|---|---|
| C1 | 12 joueurs maximum pour 8 îles | Sur un serveur plein, 4 joueurs n'ont **aucune île** et ne peuvent pas jouer | Paramètres du jeu, `GameConfig.PlotCount` |
| C2 | Sauvegarde trop fréquente puis trop fragile au départ | Chaque achat déclenche une sauvegarde 4 s après (jusqu'à 15 par minute et par joueur) : à 8 joueurs actifs, le quota d'écriture Roblox peut être dépassé. La sauvegarde de départ ne fait que 3 essais en 4,5 s : si le quota est épuisé à ce moment, **tout depuis la dernière sauvegarde est perdu** | `DataService.RequestSave`, `Save`, `Release` |
| C3 | Vrai DataStore jamais testé | Tout ce qui précède n'a tourné qu'avec le magasin en mémoire de Studio | Publication |

### Important (bugs, sécurité, performances)
| # | Problème | Où |
|---|---|---|
| I1 | Un joueur qui part **pendant le chargement** laisse son verrou de session : sur un autre serveur, il attend environ 20 s avant que le verrou soit forcé | `DataService.Load` |
| I2 | Le profil chargé n'est pas contrôlé (argent, XP, objets, statistiques) et `TrySpend` / `AddCash` acceptent NaN. Un argent NaN ferait échouer **toutes** les sauvegardes suivantes. Aucun chemin actuel ne le provoque, mais rien ne l'empêche | `DataService.reconcile`, `AddCash`, `TrySpend` |
| I3 | Pas de migrations versionnées (version toujours 2) ; les UserId ne sont pas transmis à `UpdateAsync` (suppression automatique RGPD de Roblox) | `DataService` |
| I4 | La position du personnage n'est pas contrôlée : un tricheur qui se téléporte peut ramasser toutes les pièces de la Pluie, collecter à distance ou frapper le Golem de loin (150 studs autorisés) | `CoinRain`, `ProductionService.Collect`, `Boss` |
| I5 | En duo, le partenaire qui collecte encaisse **tout** le collecteur du propriétaire | **Corrigé (v92)** : partage 50/50, `GameConfig.DuoCollectShare` |
| I6 | 32 000 pièces chargées d'un coup, 26 000 détectables par les rayons, 8 800 avec collision : lourd sur téléphone (mémoire, physique) | `World/*`, `WorldService` |
| I7 | 9 066 éléments d'interface créés au démarrage, même pour les fenêtres jamais ouvertes | Contrôleurs du client |
| I8 | Aucun tutoriel : rien n'indique quoi faire en arrivant | — |
| I9 | Le jeu démarre dès `PlayerAdded`, avant que le joueur ait fini de charger (publicité au lancement sur mobile) | `Server`, `DataService` |
| I10 | Notifications à l'ancien style ; emojis restants (cadenas de l'arche, 15 icônes de `TycoonConfig`) | `NotifyController`, `PlotService`, `TycoonConfig` |

### Moyen (qualité du code, progression)
- **M1. Fonctions copiées** dans plusieurs contrôleurs : `notify` (8), `setZ` (9), `text` (6), `layout` (5), `screenSize` (3). À regrouper dans `UI.Components`.
- **M2. Fichiers trop longs** : `Props` 1 499 lignes, `WorldController` 1 124, `AdminService` 1 051, `Components` 1 007, `WorldService` 933, `PetsController` 908, `AdminController` 907.
- **M3. Synchronisation** : chaque changement (même l'XP passive des pets) renvoie tout le profil, jusqu'à 50 pets. Envoyer seulement ce qui change.
- **M4. Progression** : le prix du Rebirth double à chaque fois alors que le bonus n'augmente que de +50 % ; après le Rebirth 6, plus aucune nouvelle île. Mur de progression en fin de jeu.
- **M5. Pas de mesures** (`AnalyticsService`) : impossible de savoir où les joueurs abandonnent après la sortie.
- **M6. Pas de traduction** : le jeu est en français seulement (anglais par défaut demandé).
- **M7.** Le contenu du collecteur est perdu quand le propriétaire quitte le jeu. **Corrigé (v92)** : versé au propriétaire juste avant la sauvegarde de départ.

### Faible (confort)
- Avertissement « Player:Move called » au lancement.
- Peu de sons (achat, notification) ; pas d'ambiance ni de musique.
- Pas de badges.
- `Backup_PetsV1` et les outils de modélisation restent dans la place (aucun coût en jeu ; conservés selon les règles).

## Plan de développement proposé
Chaque étape : modifications, tests en Play, console, sauvegarde Studio, note dans ce coffre, puis compte rendu.

### Étape 4 : sauvegardes et blocages (critique) : faite en v42 sauf le point 1
1. **Joueurs max = 8** (réglage du jeu, à faire par vous : *Paramètres du jeu > Lieux*), ou 12 îles si vous préférez des serveurs plus grands.
2. Sauvegardes regroupées : 30 s pour un changement ordinaire, immédiate pour un achat Robux ; contrôle du quota (`GetRequestBudgetForRequestType`) ; sauvegarde de départ avec essais espacés jusqu'à environ 20 s.
3. Libération du verrou si le joueur part pendant le chargement.
4. Contrôle complet du profil chargé (types, NaN, bornes) ; garde-fous dans `AddCash` / `TrySpend` ; migrations numérotées qui ne remettent jamais rien à zéro ; UserId transmis à `UpdateAsync`.
5. **Tests** : nouveau joueur, sauvegarde existante, ancienne sauvegarde (v1), départ pendant une sauvegarde, reconnexion, reçu Robux rejoué.

### Étape 5 : anti-triche et optimisation : faite en v43 (points 1 à 4), point 5 à décider
1. Contrôle serveur des déplacements (vitesse, téléportation) pour la collecte, les pièces de la Pluie et le Golem ; journal des actions suspectes.
2. Décor : couper collision, détection et contact sur les pièces purement décoratives ; mesurer avant et après.
3. Fenêtres d'interface construites à la première ouverture.
4. Synchronisation partielle des données.
5. Étude de `StreamingEnabled` (gros gain sur mobile, mais il faut adapter les scripts du client) : proposée, pas faite sans votre accord.

#### Résultat mesuré (Studio, 1 joueur, partie neuve)
| Mesure | Avant (v42) | Après (v43) |
|---|---|---|
| Pièces 3D | 32 512 | 32 512 |
| Avec collision | 8 768 | **8 280** |
| Détectables par les rayons | 26 016 | **12 105** |
| Touchables | 1 601 | 1 601 |
| Éléments d'interface au démarrage | 8 915 | **1 267** |
| Données envoyées par mise à jour | environ 0,8 Ko | **72 à 276 octets** relevés |

Le nombre de pièces ne change pas : la mémoire sur téléphone reste le point faible. Seul `StreamingEnabled` peut vraiment l'améliorer.

> [!question] Proposé, pas fait
> - `StreamingEnabled` : ne charger que les îles proches. Les scripts du client qui cherchent des objets dans le monde (`WorldController`, `ArenaController`, `EventController`, `InteractionController`, `PetFollowController`) doivent d'abord accepter qu'ils soient absents.
> - **Server Authority** (contrôle des déplacements intégré à Roblox) : à activer à la main, avec conversion des scripts de jeu. Remplacerait `MovementGuard`.

### Étape 6 : interface et expérience joueur
1. Notifications au style brique, plus aucun emoji.
2. **Tutoriel de départ** : marcher sur une dalle, collecter, acheter un œuf, équiper un pet, avec la flèche « Y aller » qui existe déjà.
3. Fonctions d'interface regroupées dans `UI.Components`.
4. Sons : achat, collecte, niveau, éclosion, ambiance des îles (Audio API).
5. Démarrage au chargement réel du joueur (`Player.Presence`).

### Étape 7 : fonctionnalités manquantes (à choisir)
- Anglais par défaut avec bascule français (drapeau).
- Classement global (`OrderedDataStore`, onglets Amis / Monde de la liste des joueurs Roblox).
- Récompenses quotidiennes et quêtes dans le menu Progression.
- Badges, mesures `AnalyticsService`.
- Rééquilibrage du Rebirth au-delà de 6 et nouvelles îles.

### Étape 8 : validation finale
Test à 2 joueurs, publication de test avec vrai DataStore, achat Robux réel (par vous), téléphone réel, puis vérification de chaque système de ce rapport.

> [!question] Décisions à prendre
> - Joueurs max : 8 (recommandé) ou 12 îles ?
> - Duo : le partenaire garde-t-il tout le collecteur, ou partage-t-on ?
> - Économie (Rebirth, prix) : à rééquilibrer à l'étape 7 seulement si vous le demandez.
