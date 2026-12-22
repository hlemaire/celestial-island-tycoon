---
tags: [systeme, interface, ui]
updated: 2026-12-22
---
# Interface style brique

Retour à [[00 - Accueil]] · utilisée par [[Système de pets]] et [[Système d'œufs]].

## Direction artistique
Cubique, inspirée des briques : relief et profondeur, bordures **bleu nuit** épaisses (≈ `16,20,62`), couleurs vives, petits détails 3D sur les contours (plots, rivets), boutons en bloc, ombres douces. **Aucun emoji.**

## Outils ajoutés dans `UI.Components`
| Fonction | Rôle |
|---|---|
| `UI.Navy` | Couleur bleu nuit commune |
| `UI.Stud` | Petit plot de brique avec reflet |
| `UI.BrickSkin(root, opts)` | Habille une fenêtre : ombre douce, mur bleu nuit, face en dégradé, rivets, rangée de plots |
| `UI.BrickBox(props)` | Zone en retrait (ombre intérieure en haut, filet clair en bas) |
| `UI.BrickButton(props)` | Bouton bloc : face colorée, tranche sombre, reflet. Compatible `SetButtonColor` et `SetButtonText` |
| `UI.BrickTab(tab, haut, bas)` | Onglet de titre en brique |

## Fenêtres concernées
- **MES PETS** (`PetsController`) : face bleu-indigo, onglet jaune/orange. Dimensions de conception 940×590.
- **ŒUFS** (`EggsController`) : face bleu ciel, onglet rose. Dimensions 920×580.
- Les deux utilisent un `UIScale` (`fitScale`) pour s'adapter à l'écran. La structure n'a pas changé, seulement l'apparence.

## Fenêtre brique commune (v7, 21 déc.)
Utilisée par **Améliorations**, **Duo** et **Îles** (maquette fournie par l'utilisateur, reconstruite en vrais éléments, sans image de fond).
| Fonction | Rôle |
|---|---|
| `UI.BrickWindow(props)` | Fenêtre 880×470 bleu-violet : grande icône PNG qui déborde en haut à gauche, titre blanc contour bleu nuit, croix rouge, cubes d'herbe aux coins, `Body` 840×352. Ouverture `Back` depuis 0,72, fermeture `Quad`. `UI.OpenExclusive`, mise à l'échelle à droite de la barre latérale (0,6 sur mobile 812×375). `OnOpen` / `OnClose` |
| `UI.CreamCard(props)` | Carte crème en relief (contour bleu nuit, lèvre en bas) |
| `UI.InkLabel(props)` | Texte bleu nuit sans contour pour les cartes crème |

Module `UI.Art` (client) : illustrations dessinées en Frame/UICorner/UIStroke/UIGradient, animables par `Art.Step(anims, t)` :
- `Art.Factory` (forge, convoyeur, engrenages qui tournent, fumée), `Art.Friends` (deux personnages cubiques bleu/rouge, cœur qui bat), `Art.BigIsland` (île flottante avec cascade).
- `Art.Island(parent, cx, top, w, variant, cascade)` avec variantes `main`, `east` (moulin), `north` (arbres roses), `hub`, `partner`.
- Petits éléments : `Cloud`, `Tree`, `Gear`, `Heart`, `Buddy`, `Chest`, `Lock`, `Crown`, icônes de cartes `ConveyorIcon`, `CubesIcon`, `CoinsIcon`.

> [!note] Astuce
> Les illustrations sont en 2D (pas de ViewportFrame) : elles s'affichent dans les captures Studio, contrairement à la 3D.

## Constructions et Admin (v8, 21 déc.)
Même `UI.BrickWindow`, en plus grand, avec un `UIScale` d'apparition par page.
- **CONSTRUCTIONS** (`ShopController`) : 900×540, bleu. Solde dans l'en-tête, phrase « Votre île : construisez en marchant sur les dalles vertes, ou directement ici. », 5 onglets `BrickButton` colorés avec icône dessinée (l'actif est plus grand, contour blanc). Grille de cartes 408×152 : illustration, nom, description, puce d'effet, puce de prix, ligne d'état, bouton vert « Construire », violet « Dalle » (guide), « Verrouillé » (voile gris + cadenas) ou « Construit ».
- **ADMINISTRATION** (`AdminController`) : 1000×590, violet. Badge de rang rouge, nom, nombre de joueurs. Navigation à gauche (8 boutons violets, l'actif bleu), pages 744×472, fenêtre modale crème pour confirmations, historique, bannissement. Voir [[Panneau Admin]].
- Les plots décoratifs du bandeau sont retirés dans ces deux fenêtres pour laisser la place au solde et au badge.

> [!tip] Piège du ZIndex
> `UI.Art` utilise un ZIndex global croissant : un voile ou un cadenas posé sur une illustration doit prendre (ZIndex max des descendants + 1).

> [!todo] Pas encore au nouveau style
> Notifications (voir [[Reste à faire]]).

## Suite
Chargement, panneau d'interaction et menu de gauche : [[Chargement et interactions]]. Boutique Robux : [[Boutique Premium]]. Bandeau du boss : [[Arène Céleste]].
