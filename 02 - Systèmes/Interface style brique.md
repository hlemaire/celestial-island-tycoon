---
tags: [systeme, interface, ui]
updated: 2026-12-28
---
# Interface style brique

Retour à [[00 - Accueil]] · utilisée par [[Système de pets]] et [[Système d'œufs]].

## Direction artistique
Cubique, inspirée des briques : relief et profondeur, bordures **bleu nuit** épaisses (≈ `16,20,62`), couleurs vives, petits détails 3D sur les contours (plots, rivets), boutons en bloc, ombres douces. **Aucun emoji.**

## Outils ajoutés dans `UI.Components`
| Fonction | Rôle |
|---|---|
| `UI.Navy` | Couleur bleu nuit commune |
| `UI.BrickButton(props)` | Bouton bloc : face colorée, tranche sombre, reflet. Compatible `SetButtonColor` et `SetButtonText` |

> `UI.Stud`, `UI.BrickSkin`, `UI.BrickBox` et `UI.BrickTab` ont été supprimés en v179 : plus aucune fenêtre ne les utilisait.

## Fenêtres concernées
Mes Pets et Œufs ont quitté cet ancien style en v179, voir plus bas.

## Fenêtre brique commune (v7, 21 déc.) : retirée en v171
> `UI.BrickWindow` n'existe plus. Toute nouvelle fenêtre utilise `UI.Look` (`Look.Window`).

Utilisée par **Îles**, Constructions, Rebirth, Profil et Classement ; Améliorations l'a quittée en v168 ; Duo l'a quittée en v110, voir plus bas (maquette fournie par l'utilisateur, reconstruite en vrais éléments, sans image de fond).
| Fonction | Rôle |
|---|---|
| `UI.BrickWindow(props)` | Fenêtre 880×470 bleu-violet : grande icône PNG qui déborde en haut à gauche, titre blanc contour bleu nuit, croix rouge, cubes d'herbe aux coins, `Body` 840×352. Ouverture `Back` depuis 0,72, fermeture `Quad`. `UI.OpenExclusive`, mise à l'échelle à droite de la barre latérale (0,6 sur mobile 812×375). `OnOpen` / `OnClose` |
| `UI.CreamCard(props)` | Carte crème en relief (contour bleu nuit, lèvre en bas) |
| `UI.InkLabel(props)` | Texte bleu nuit sans contour pour les cartes crème |

Module `UI.Art` (client) : illustrations dessinées en Frame/UICorner/UIStroke/UIGradient, animables par `Art.Step(anims, t)` :
- `Art.Factory` (forge, convoyeur, engrenages qui tournent, fumée), `Art.BigIsland` (île flottante avec cascade).
- `Art.Island(parent, cx, top, w, variant, cascade)` avec variantes `main`, `east` (moulin), `north` (arbres roses), `hub`, `partner`.
- Petits éléments : `Cloud`, `Tree`, `Gear`, `Chest`, `Lock`, icônes de cartes `ConveyorIcon`, `CubesIcon`, `CoinsIcon`.

> [!note] Astuce
> Les illustrations sont en 2D (pas de ViewportFrame) : elles s'affichent dans les captures Studio, contrairement à la 3D.

## Constructions et Admin (v8, 21 déc.)
Même `UI.BrickWindow`, en plus grand, avec un `UIScale` d'apparition par page.
- **CONSTRUCTIONS** (`ShopController`) : 900×540, bleu. Solde dans l'en-tête, phrase « Votre île : construisez en marchant sur les dalles vertes, ou directement ici. », 5 onglets `BrickButton` colorés avec icône dessinée (l'actif est plus grand, contour blanc). Grille de cartes 408×152 : illustration, nom, description, puce d'effet, puce de prix, ligne d'état, bouton vert « Construire », violet « Dalle » (guide), « Verrouillé » (voile gris + cadenas) ou « Construit ».
- **ADMINISTRATION** (`AdminController`) : 1000×590, violet. Badge de rang rouge, nom, nombre de joueurs. Navigation à gauche (8 boutons violets, l'actif bleu), pages 744×472, fenêtre modale crème pour confirmations, historique, bannissement. Voir [[Panneau Admin]].
- Les plots décoratifs du bandeau sont retirés dans ces deux fenêtres pour laisser la place au solde et au badge.

> [!tip] Piège du ZIndex
> `UI.Art` utilise un ZIndex global croissant : un voile ou un cadenas posé sur une illustration doit prendre (ZIndex max des descendants + 1).

> [!success] Notifications refaites (v52)
> Voir plus bas.

## HUD mobile (v101, 25 déc.)
Demande : une très belle interface pour les joueurs sur téléphone, après recherches. Remplace la colonne « Téléphone et tablette » de la v80 ci-dessous. L'ordinateur ne change pas.

- **Haut centre** : argent, cadeau, Rebirth et niveau sur une seule ligne, dans la barre de Roblox.
- **Haut gauche** : 6 tuiles en 3 x 2 (Boutique, Gestion, Progression, Social, Options, Langue), plus la tuile Admin pour les administrateurs.
- **Haut droite** : événement en cours ou prochain, avec « Y aller ».
- **Bas centre** : guide de départ. Le joystick et le bouton de saut restent libres.
- **Combat** : épée, esquive, onde et ultime en arc autour du bouton de saut, vie et énergie en bas au centre, bouton rouge **Quitter** en haut à gauche (`LeaveFight` dans `PvpController`) qui ramène sur l'île.
- **Fenêtres** : plus grandes, petits textes agrandis de 30 %, noms des badges du Profil sur deux lignes.
- **Éclosion** : les rayons vont jusqu'aux bords sur les écrans à encoche (`OverlayGui.ClipToDeviceSafeArea = false`). Roblox étend déjà seul les voiles unis : ne pas ajouter de bandes.
- Règle retenue : zones à toucher d'au moins 44 px.
- `UI.Components` : `UI.IsTouch()`, `UI.JumpSpot()`, `UI.OnJumpMoved(fn)`, `UI.TouchFit`, `UI.TouchArea`.
- Sources : [Roblox, position et taille](https://create.roblox.com/docs/ui/position-and-size), [Roblox, design adaptatif](https://create.roblox.com/docs/production/publishing/adaptive-design), [Fortnite, conception mobile](https://dev.epicgames.com/documentation/fortnite/designing-for-mobile-in-fortnite).

## HUD actuel (v80, 25 déc.)
Demande : placer les boutons comme dans les tycoons récents, pour avoir un grand espace de jeu. Remplace les positions de la v41 ci-dessous.

| Élément | Ordinateur | Téléphone et tablette |
|---|---|---|
| Argent, cadeau, Rebirth et niveau | bas gauche | haut centre |
| 4 menus, puis Admin et langue en petit | colonne à gauche, sans fond | carré de 2 x 2 en haut à gauche |
| Événement en cours ou prochain | bas droite | haut droite (tablette : à côté des menus) |
| Boosts | juste au-dessus de l'événement | sous l'événement |
| Guide de départ | haut centre | bas centre, entre joystick et saut |

- Le centre et le bas au milieu restent vides. Observé dans Steal a Brainrot, Steal an Egg, Grow a Garden et Cash Tycoon : petites icônes à gauche à mi-hauteur, argent en petit, minuteurs dans un coin.
- **En combat** : la ligne de progression et l'événement disparaissent ; sur téléphone, l'argent et les menus aussi.
- **Fenêtre ouverte au tactile** : argent, menus et événements se cachent, et la fenêtre prend presque tout l'écran. Tout revient à la fermeture.
- `HudController` place tout (`fitSide`, `placeWallet`, `applyVisibility`). Un autre script suit la disposition avec `ctx.OnHudLayout(fn)`, `ctx.TopY()` et `ctx.CornerHeight`.
- `UI.Components` : `UI.SideSpace()` (place réservée aux menus), `UI.WindowMargin()` (marge en hauteur) et l'événement `UI.WindowsChanged`.
- `UI.Look` : briques visuelles communes aux fenêtres Cadeaux et Administration (avant sous `RewardsController`).

## HUD épuré (v41, 22 déc.), positions remplacées en v80
`HudController` réécrit. Le HUD permanent ne garde que :
- **Barre de ressources** (haut centre, `TopBar`) : argent, revenus/s de sa propre île (attribut `Income` du plot), bouton vert « + » qui ouvre la boutique Robux. Pas de gemmes ni de monnaie premium : elles n'existent pas dans le jeu.
- **Barre latérale** (`SideButtons`) : 4 tuiles violettes avec légende. Chacune ouvre un **sous-menu** (`MenuPopout`, bulle à droite) dont chaque entrée appelle `ctx.Controllers[clé].Toggle()` :
  - **Boutique** : Robux (`Premium`), Œufs, Mes pets.
  - **Gestion** : Constructions (`Shop`, décorations comprises), Améliorations.
  - **Progression** : Rebirth, Îles, Profil.
  - **Social** : Duo, Arène, Échanges (v106 ; le Classement est passé sur la carte, voir [[Podium et classement]]).
  - Tuile **Admin** grise en dessous, visible pour les administrateurs seulement.
  - Un clic hors de la bulle la ferme (`MenuCatcher`). Halo doré sur « Progression » et pastille sur l'entrée « Rebirth » quand un Rebirth est possible.
- **Barre de progression** (bas centre, `ProgressBar`) : médaille Rebirth (clic : panneau Rebirth), niveau + barre d'XP, multiplicateur permanent (Rebirth × île, `RebirthConfig.IncomeMultiplier`). Un clic sur la barre ouvre le Profil.
- **Événement actif** (bas gauche, `EventBadges`) : icône, nom, temps restant (ou « Dans 0:05 » avant le début). Les grandes cartes du haut (`EventController`) ne s'affichent plus que pour le Golem (barre de vie), sous la barre de ressources.
- **Boosts** (bas droite, `EventController.buildPotionBar`) : petites tuiles avec multiplicateur, temps restant (« prêt » si en réserve) et nombre en réserve ; un clic boit la potion.
- **Liste des joueurs Roblox** masquée (`LoadingScreen` : `CoreGuiType.PlayerList` désactivé) : remplacée par la fenêtre Classement.

Nouvelles fenêtres `UI.BrickWindow` :
- **Classement** (`LeaderboardController`, menu Social) : joueurs du serveur triés par Argent, Niveau ou Rebirths (onglets), avatar, nom affiché + @nom, médailles or/argent/bronze, votre ligne en vert, votre rang. Valeurs lues dans les `leaderstats` (serveur).
- **Profil** (`ProfileController`, menu Progression) : avatar, nom, niveau, et 12 statistiques réelles (argent, revenus, niveau/XP, Rebirths, multiplicateur, île, pets, constructions, œufs éclos, pièces collectées, temps de jeu, potions). Boutons vers Classement et Rebirth.

Écran tactile : barre latérale en haut à gauche (80 % de la hauteur au plus, tuiles ≥ 44 px sur iPhone), encart d'événement à sa droite, boosts en colonne à droite : le bas de l'écran reste libre pour le joystick et le bouton de saut. Vérifié au simulateur sur iPhone 17 Pro et iPad 10e génération.

> [!note] Clés `ctx.HudButtons`
> Boutique, Gestion, Progression, Social, Admin, les entrées (Premium, Eggs, Pets, Shop, Upgrades, Rebirth, Islands, Profile, Duo, Leaderboard), TopPlus, ProgressBar, RebirthMedal.

## Refontes du 24 déc. (v51 et v52)
- **Notifications** (`NotifyController`) : cartes nuit en haut à droite, icône de l'objet concerné, barre de temps, messages identiques regroupés (x2), quatre au maximum.
- **Profil** (`ProfileController`) : bandeau avec l'image de la terre la plus avancée, avatar, niveau et XP, trois fiches (Mon île, Ma collection, Mes exploits), badges.
- **Événement à venir ou en cours** : en haut à gauche (déplacé en v80, voir plus haut).
- **Médaille Rebirth** : cristal et flèches, à la place du soleil.
- **Guide de départ** : se cache quand une fenêtre ou un combat occupe l'écran.

## Suite
Chargement, panneau d'interaction et menu de gauche : [[Chargement et interactions]]. Boutique Robux : [[Boutique Premium]]. Bandeau du boss : [[Arène Céleste]].

## Fenêtre Cadeaux (v73, 25 déc.)
Refaite à la demande de l'utilisateur, qui n'aimait pas le fond des cases. Style proche de la boutique : violet, bleu nuit et or.

| Module (sous `RewardsController`) | Rôle |
|---|---|
| `UI.Look` (déplacé en v80) | Briques visuelles : cases colorées avec rayons de lumière, états prêt / fait / plus tard, boutons, barres, ruban, onglets, fenêtre 1140×612 et petites fenêtres |
| `Pages` | Les cinq onglets : Du jour, Temps de jeu, Quêtes, Collection, Amis et codes |
| `WheelPage` | Le panneau de la roue, à droite |

- La couleur d'une case dépend du lot : orange pour les pièces, bleu ou violet pour les potions, vert pour les œufs.
- Case prête : contour doré et bouton vert. Case prise : assombrie avec une coche.
- « Bon retour ! » et les gains de la roue utilisent la même petite fenêtre (`Look.Popup`).

| Image | Identifiant |
|---|---|
| ![[Gift_ribbon.png\|120]] ruban | 90309132654819 |
| ![[Gift_burst.png\|60]] rayons | 96118528387561 |
| ![[Gift_glow.png\|60]] lueur | 120139242758600 |
| ![[Gift_pattern.png\|60]] motif de fond | 86311102972586 |

## Titres au-dessus des joueurs (v151)
- Plaques Fondateur, Super Admin, Admin, Modérateur et VIP, puis nom doré, niveau et Rebirths. Mêmes titres dans le chat.
- Source unique : `Shared.Util.Titles` ; affichage : `TitleController` (visible jusqu'à 90 studs).
- Cachés pour un admin invisible et pour les autres joueurs en combat. Les bulles de chat passent au-dessus.
- Le nom Roblox d'origine est masqué (`NameDisplayDistance = 0`).

## Page Duo (v110, 25 déc.)
Refaite à la demande de l'utilisateur : éléments trop collés, et une couronne dessinée en blocs. Même style que Cadeaux et Échanges (`Look.Window`, 1000 x 548).
- **Deux grandes cartes** face à face : le propriétaire (vraie couronne 3D, `Icons.Ids.Crown`) et le partenaire, reliés par un cœur qui bat quand le duo est formé.
- Place libre : bouton « Inviter un ami », qui ouvre la liste des joueurs du serveur.
- « Quitter » et « Retirer » demandent un **second appui** (« Confirmer ? »).
- En bas, une carte à part pour verrouiller ou ouvrir l'île. Invité chez un autre joueur, on passe de son île à celle du duo.
- L'invitation reçue est une petite carte en haut de l'écran, qui ne bloque plus le jeu.
- Zones tactiles d'au moins 44 px, y compris la croix de toutes les fenêtres `Look.Window`.
- `Look.Avatar` : portrait rond commun à Duo et Échanges.
- Côté serveur, rien n'a changé (`PlotService.HandleDuo`).

## Améliorations (v168)
- Fenêtre `Look.Window` 940 x 540 (violet, liseré doré, ruban), comme Cadeaux et Arsenal. Script `UpgradesController`.
- Trois grandes cartes : Vitesse (bleu, vrai tapis 3D), Collecte (violet), Revenus (or). Chacune montre le niveau, le bonus actuel, le bonus suivant en vert, dix crans et le prix.
- Bouton vert si on peut payer, gris sinon, jaune « MAX » au niveau 10. Argent du joueur en haut à droite.
- Téléphone : bouton d'achat plus haut (44 px).
- Prix et bonus inchangés (`UpgradeConfig`).

## Constructions, Mes Terres, Rebirth, Profil, Classement (v171)
Les cinq derniers menus de l'ancien modèle passent à `Look.Window`. Fonctionnement, prix et serveur inchangés.
- **Constructions** (960 x 560) : trois colonnes, une couleur par catégorie, vrai modèle 3D, revenu, prix et statut. Verrouillé : case sombre et cadenas. Onglet Œufs : trois grandes cartes avec les œufs 3D.
- **Mes Terres** (960 x 560) : une couleur par terre, contour vert là où se trouve le joueur, doré pour la prochaine. Page incomplète : cartes centrées.
- **Rebirth** (960 x 560) : cristal animé, bonus, conditions, fiche de la nouveauté et rangée des neuf nouveautés.
- **Profil** (960 x 560) : trois fiches colorées, badges, raccourcis.
- **Classement** (820 x 560) : or, argent, bronze pour les trois premiers, couronne au premier, contour vert pour le joueur.
- Téléphone (`ctx.IsPhone()`) : moins de texte, boutons plus grands.

## Mes Pets et Œufs (v179)
Les deux dernières fenêtres de l'ancien modèle passent à `Look.Window`. Fonctionnement, prix et chances inchangés.
- **Mes Pets** : onglets Inventaire, Équipés, Favoris et Supprimer à gauche, grille au centre, fiche à droite dans la couleur de la rareté (`Look.RarityTone`).
- Bouton de fusion affiché : l'aperçu passe de 148 à 114 px de haut pour garder les pattes visibles.
- **Œufs** : trois familles en haut, six œufs 3D, fiche avec les chances.
- Notifications : à 104 px du haut quand une fenêtre est ouverte, 12 px sinon.
