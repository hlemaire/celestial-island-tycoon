---
tags: [systeme, interface, ui]
updated: 2026-12-21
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

> [!todo] Pas encore au nouveau style
> Menus **Duo** et **Admin**, notifications (voir [[Reste à faire]]).
