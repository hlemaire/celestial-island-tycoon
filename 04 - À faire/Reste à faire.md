---
tags: [todo]
updated: 2026-12-21
---
# Reste à faire

Retour à [[00 - Accueil]].

## Interface
- [x] Menus **Améliorations**, **Duo** et **Îles** refaits (v7, voir [[Interface style brique]]).
- [ ] Restyler le menu **Admin** avec le style de [[Interface style brique]].
- [ ] Notifications existantes : retirer l'emoji étoile de « Niveau X ! » et ceux des objets construits.- [ ] Restyler les notifications.
- [ ] Retirer les emojis restants (liste d'objets de `TycoonConfig`, autres menus). Non vérifié s'ils s'affichent.
- [ ] Capturer la fenêtre Œufs et le libellé « SUPPRIMER » à l'échelle téléphone après correctif.
- [ ] Vérifier le texte des petits libellés sur téléphone (petit car limité par la hauteur d'écran).
- [ ] Mettre le jeu principalement en Anglais mais avec la traduction possible en Français à la suite du menu avec un drapeau Français qui se transforme en anglais en meme temp que la traduction

## Tests
- [ ] Duo avec 2 vrais joueurs (Test > Clients et serveurs > 2 joueurs) : invitation depuis la liste du nouveau menu Duo, « Retirer », avatar et statut du partenaire.
- [ ] Menus Améliorations / Duo / Îles sur un vrai téléphone (échelle 0,6 calculée, pas vue à l'écran).
- [ ] Équilibrage des améliorations à niveaux (`UpgradeConfig` : bonus par niveau et prix) après quelques parties.
- [ ] `AdminsInStudio = false` pour tester le refus d'accès admin.
- [ ] Vérifier : bouton « Y aller », fumée de cheminée, invites sur mobile, fondu du chargement, étiquettes d'œufs.
- [ ] Parcourir à la caméra les plots 2 à 8 (seulement audités en code).

## Sauvegarde et publication
- [ ] Publier le jeu et activer « Autoriser l'accès Studio aux services API ».
- [ ] Tester le **vrai DataStore** (pets, niveaux, favoris, équipés après reconnexion).
- [ ] Régler le maximum de joueurs à 8.

## À trancher
- [ ] Cristaux sous les îles : stalactites voulues ou à rattacher ?
