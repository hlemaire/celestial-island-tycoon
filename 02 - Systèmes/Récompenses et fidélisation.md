---
tags: [systeme, recompenses, fidelisation]
updated: 2026-12-28
---
# Récompenses et fidélisation

Retour à [[00 - Accueil]]. Créé en **v46**. But : donner une raison de rester, puis de revenir. Voir aussi [[Boutique Premium]].

## Guide de départ (`TutorialConfig`, `TutorialService`, `TutorialController`)
Six étapes, validées par le serveur d'après l'état réel du profil :

| Étape | Pièces offertes |
|---|---|
| Construire la Mini-Foreuse | 0 |
| Récupérer ses pièces au collecteur | 75 (60 avant la v194 : un joueur rapide arrivait à 93 pièces pour une machine à 100) |
| Construire la Foreuse Cubique | 100 |
| Ouvrir son premier œuf | 50 |
| Récupérer son cadeau du jour | 0, puis une Potion de Production |
| Battre le Mini-Golem (v208) | un Œuf Lagon (rare), une seule fois |

- Les pièces paient l'étape suivante : jamais d'attente au début.
- Carte sous la barre d'argent, bouton « Y aller », trait doré au sol et cristal doré au-dessus de la cible.
- Les Lampadaires n'apparaissent qu'après la Foreuse Cubique (v194) : achetés trop tôt, ils prenaient les pièces du guide.

### Cadeau d'invitation (v214)
- Le nouveau joueur invité reçoit dès son arrivée une Potion de Chance et un tour de roue. Celui qui l'a invité reçoit un œuf de son niveau et un tour de roue quand son ami finit le guide.
- Origine donnée par Roblox (`GetJoinData().ReferredByPlayerId`), jamais par le client. Seulement pour un joueur sans aucune partie ; un ami compte une fois ; 10 amis au plus.
- Joueur absent : son cadeau l'attend. Boîte `IlesCelestes_Invitations_v1` (clé = UserId de celui qui invite), lue à l'arrivée puis toutes les 3 minutes ; déjà payés dans `Rewards.Invited`.
- Code : `ReferralService`, remise par `RewardService.Welcome` et `RewardService.Invited`. Réglages : `RewardConfig.Invite`. Affiché dans Cadeaux, onglet Amis et codes.
- Test : `DevTools("Refer", nom, "Join" | "Done" | "Box", userId)`.

### Pet du deuxième jour (v211)
- **Loutre de l'Aube** (`LoutreAube`), exclusive : +70 % monnaie, +40 % récompenses. Donnée une seule fois, avec le deuxième cadeau du jour, en plus du cadeau normal.
- Annoncée à la fin du guide (« À demain ! », compte à rebours) et visible dans la case du jour 2 de la fenêtre Cadeaux.
- Joueur plus ancien : avec son prochain cadeau du jour, sauf le septième (déjà un grand lot), alors le suivant (`RewardConfig.LoyalAt`).
- Un jour manqué ne la fait pas perdre. Le jour change à minuit UTC.
- Inventaire plein : tout le cadeau attend. Reçue = `Rewards.Loyal` dans le profil.
- `Gift = true` dans `PetConfig` : absente de la boutique et impossible à échanger (évite les comptes secondaires).
- Réglage : `RewardConfig.LoyalPet`. Fenêtres : `Rewards.ShowLoyal` et `Rewards.TeaseLoyal`.

### Mini-Golem (v208)
- But : un moment fort dans les 10 premières minutes. Seul, sur l'île des Épreuves (`TrialService`, mode `Mini`), sans Rebirth demandé.
- Lent, coups annoncés 1,5 s, 1 800 points de vie, 9 de dégâts. Un K.-O. ne termine pas : on se relève et on continue. « Sortir » permet de réessayer.
- Trois conseils à l'écran : frapper, sortir du cercle rouge, lancer l'ultime (l'énergie monte plus vite).
- Victoire : `Combat.Mini` et l'œuf (`Premium.Waiting`) sont écrits tout de suite dans le profil, donc jamais perdus en quittant.
- Étape passée d'office après un Rebirth ou avec la construction `TutorialConfig.SkipGolem` (`tank`). Un ancien joueur moins avancé la reçoit.
- Réglages : `TrialConfig.Kinds.Mini` et `TrialConfig.Starter`. Modèle : `GolemModel` réduit, dans `Combat.Foes`.

### Prochain objectif (v194)
- Après les six étapes et jusqu'au premier Rebirth, la même carte montre quoi faire : boire la potion offerte, vider le collecteur, construire l'objet disponible le moins cher (avec une barre « 457 / 700 »), puis le Rebirth.
- Affichage seulement : rien n'est offert ni sauvegardé. Fonction `goalOf` de `TutorialController`.
- Le trait au sol s'affiche seul jusqu'à la Turbine Arc-en-ciel ; ensuite, avec « Y aller ».

## Fenêtre Cadeaux (`RewardConfig`, `RewardService`, `RewardsController`)
Bouton à droite de la barre d'argent : l'image du cadeau seule, sans texte (v73), avec le nombre de récompenses prêtes.

Fenêtre entièrement redessinée en **v73** : cinq onglets à gauche, la roue à droite. Voir [[Interface style brique]].

- **Du jour** : cycle de 7 cadeaux. Un jour manqué ne fait rien perdre. Changement à minuit UTC.
- **Temps de jeu** : 5, 10, 20, 30, 45 et 60 minutes, remis à zéro chaque jour. Cadeaux tirés pour chaque joueur (v159, voir plus bas).
- **Quêtes** : 3 par jour tirées parmi 13, plus une récompense variable quand les trois sont finies (v159, voir plus bas).
- **Collection** : paliers à 9, 18, 30, 42 et 54 espèces (v184 ; avant : 3, 6, 10, 14 et 18), pour +5, +5, +10, +10 et +20 % de production permanente. Un bonus déjà activé reste acquis : la sauvegarde garde l'ancien numéro (`Id` dans `RewardConfig.Milestones`, à ne jamais changer). L'album défile et ne construit que les pets affichés. Les pets de la boutique ne comptent pas.
- **Amis et codes** : +10 % de production par ami présent, +30 % au maximum.
- **Roue**, à droite de tous les onglets : un tour gratuit toutes les 24 h, puis des tours en Robux. Voir [[Roue de la chance]].

Les montants en pièces suivent la production **et le niveau** du joueur (v50) : 40 pièces le premier jour pour un débutant, 10 minutes de production pour un joueur avancé. Voir [[Économie et progression]].

## Gains hors ligne
- Après 5 minutes d'absence : la moitié de la production, sur 2 h au maximum (8 h avec le pass VIP).
- Fenêtre « Bon retour ! » à la connexion.

## Codes cadeaux
- Liste dans `ServerStorage.Config.Codes`, jamais envoyée aux joueurs. Codes actuels : `BIENVENUE` et `NUAGES`.
- Ajouter un code : une ligne en majuscules, date de fin facultative.

## Événements automatiques (`EventRotation`)
Le premier 4 minutes après l'ouverture du serveur, puis toutes les 12 minutes. Détails dans [[Événements et potions]].

## Classement mondial (`LeaderboardService`)
- Depuis la v106, il s'affiche aussi au hub : [[Podium et classement]].
- **Équipe retirée (v204)** : les joueurs qui ont un rôle admin n'y figurent plus, ni sur le podium ni sur le tableau mondial du hub. Leur ancien score reste enregistré : si on leur retire le rôle, il réapparaît. Le tableau des joueurs présents les montre toujours.
- Onglet « Monde » : les 50 plus gros totaux de pièces collectées, tous serveurs.
- DataStore ordonné `IlesCelestes_TotalCollecte_v1`. Dans Studio, il montre seulement les joueurs présents.

## Statistiques (`Analytics`)
Envoyées à Roblox depuis le serveur : étapes du guide, passage en boutique, entrées et sorties de pièces, récompenses. Visibles dans le Creator Dashboard une fois le jeu publié. Rien n'est envoyé depuis Studio.
- **Équipe exclue (v203)** : un joueur qui a un rôle admin n'est jamais compté (`AdminAccess.IsStaff`). Ses dons faussaient l'argent moyen et les étapes.
- **Du guide au premier Rebirth (v203)** : entonnoir `PremierRebirth`, étapes 5, 10 et 15 constructions, Statue, Premier Rebirth.
- **`MinutesAuRebirth` (v203)** : minutes de jeu totales au moment de chaque Rebirth, à comparer aux 40 min visées pour le premier (v205).
- Visites, rétention et temps de jeu sont calculés par Roblox : l'équipe y reste comptée.

## Tester (`ServerStorage.DevTools`)
`Pass`, `Friends`, `Reward`, `Clock`, `RewardSet`, `Analytics`, `NextEvent` (voir [[Outils et astuces de test]]).

## Tirage du jour adapté au joueur (v159)
- Quêtes et cadeaux de temps de jeu sont tirés chaque jour à minuit UTC, pour chaque joueur, puis sauvegardés. Aucune quête deux jours de suite.
- **13 quêtes** : collecter, vider le collecteur, œufs, œufs rares, œufs épiques, construire, améliorer, jouer, cadeaux de jeu, potions, cristaux, vagues d'épreuve, roue. Certaines demandent un Rebirth ; objectifs plus grands ensuite. Jamais une quête impossible.
- **Puissance** du joueur (`RewardConfig.Power`) : sa meilleure production, et au moins celle d'un joueur habituel de son Rebirth.
- **Œufs offerts** : parmi les trois meilleurs que cette puissance peut payer, jamais moins que l'Œuf Lagon. L'œuf du jour 7 suit aussi.
- Tour de roue dès le Rebirth 1. Pet épique doré possible dès le Rebirth 3 (bonus des trois quêtes) ou 4 (60 minutes).
- Après un Rebirth, l'objectif « Collecter » est réduit.
- Réglages : `RewardConfig` (`Gifts`, `Quests`, `QuestPool`, `QuestBonusPool`). Tirage : `Systems.RewardPicker`. Profil : `Quests[].R`, `QuestPrize`, `GiftSet`, `Peak`.
- La roue garde ses lots fixes, car ses chances sont affichées avant l'achat.
