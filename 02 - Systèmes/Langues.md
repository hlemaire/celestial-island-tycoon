---
tags: [systeme, interface, langue]
updated: 2026-12-24
---
# Langues : anglais et français

Retour à [[00 - Accueil]]. Créé en **v49**. L'anglais est la langue principale, le français se choisit avec le drapeau.

## Pour le joueur
- Bouton drapeau à la suite du menu de gauche. Il montre la langue **vers laquelle on passe** : drapeau français quand le jeu est en anglais, drapeau britannique quand il est en français.
- Premier lancement : français si le compte Roblox est en français, anglais pour tous les autres.
- Changement immédiat, sans se reconnecter, puis mémorisé dans le profil (`Lang`, seul champ ajouté à la sauvegarde).
- Chaque joueur voit sa langue, y compris sur les panneaux 3D partagés.

## Principe
> [!important] Le code continue d'écrire en français
> Le serveur et les fenêtres écrivent leurs textes en français, comme avant. Côté client, `ReplicatedFirst.Locale` suit chaque texte affiché (interfaces et monde 3D), retient l'original et montre sa traduction. Aucune fenêtre n'est dupliquée.

La traduction automatique de Roblox suit la langue du compte, qu'un script ne peut pas changer : elle ne convient pas à un bouton. Elle reste active pour les comptes ni français ni anglais (un joueur espagnol voit le jeu traduit depuis l'anglais, si l'option est activée sur Roblox).

| Emplacement | Rôle |
|---|---|
| `ReplicatedFirst.Locale` | moteur : suivi des textes, traduction, changement de langue |
| `ReplicatedFirst.Locale.LoadingTexts` | textes de l'écran de chargement |
| `Shared.Localization` | dictionnaires `Content` (fichiers Config, panneaux 3D), `Interface`, `Messages` (serveur), `Admin` |
| `Server.Systems.LanguageService` | valide et mémorise le choix (événement `SetLanguage`), publie l'attribut `Lang` du joueur |
| `Client.Controllers.LanguageController` | bouton drapeau |
| `UI.Art.Flag` | drapeaux dessinés en code, sans image |

## Ajouter ou modifier un texte
1. Écrire le français dans le code.
2. Ajouter la ligne `["français"] = "anglais"` dans le bon dictionnaire. **Si on change un texte français, changer aussi sa clé**, sinon il reste en français pour tout le monde.
3. En Play, en anglais, ouvrir `ReplicatedFirst.Locale.Missing` : ce dossier (Studio seulement) liste les textes affichés sans traduction. Les noms de joueurs y sont normaux.

| Écriture | Sens | Exemple |
|---|---|---|
| `#` | un nombre (12, 1.5K, 0:45) | `["Niveau #"] = "Level #"` |
| `#1`, `#2` | nombres dans un autre ordre | |
| `{1}` | morceau variable, traduit lui aussi | `["{1} en place !"] = "{1} built!"` |
| `{1!}` | morceau gardé tel quel (nom de joueur) | `["{1} (vous)"] = "{1!} (you)"` |

- Les textes assemblés avec un retour à la ligne, « • », « · » ou plusieurs espaces sont traduits morceau par morceau.
- Texte montré par Roblox lui-même (expulsion, bannissement) : passer par `Locale.For(player, texte)` côté serveur.
- Texte utilisé dans un calcul ou une recherche côté client : `Locale.T(texte)`. La recherche de pets accepte les deux langues.
- Tester l'anglais sur un compte français : attribut `TestLocale` = `en-us` sur `ReplicatedFirst.Locale` (Studio seulement). Le retirer ensuite.
- Le tchat de Roblox n'est jamais traduit par le jeu.

## Suivi
- 24 déc. (v53) : environ 170 textes ajoutés pour les terres, le combat, l'arène, les packs de pièces, les badges, le Profil et l'Admin. Plus aucun texte manquant dans les fenêtres ouvertes.

## Points ouverts
- Le logo de l'écran de chargement est une image avec « ÎLES CÉLESTES TYCOON » : il reste en français dans les deux langues. Voir [[Reste à faire]].
- Pass et produits : traduits sur Roblox en anglais et en français. Cette fenêtre d'achat suit la langue du compte, pas le bouton drapeau.
- Langues déclarées du jeu sur Roblox : anglais (source) et français. Traduction automatique **désactivée** pour les deux : la laisser ainsi, le jeu a ses propres textes.
- Nom et description du jeu sur la page Roblox : à traduire dans le Creator Dashboard.
- Codes cadeaux `BIENVENUE` et `NUAGES` : mots français, identiques pour tous.
