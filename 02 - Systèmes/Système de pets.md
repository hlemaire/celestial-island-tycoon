---
tags: [systeme, pets]
updated: 2026-12-28
---
# Système de pets

Retour à [[00 - Accueil]] · voir aussi [[Système d'œufs]], [[Interface style brique]].

## Les 54 pets des œufs (v184)
Trois pets par œuf, introuvables dans les autres œufs de la même famille. La **vedette** est l'ancien pet de l'œuf ; les deux autres sont nouveaux (36 en tout). L'**étoile** est le plus rare des trois.

| Œuf | Vedette | Deuxième pet | Étoile |
|---|---|---|---|
| Automne | Renard | Écureuil | Hérisson |
| Biscuit | Chien | Hamster | Ourson biscuit |
| Bambou | Panda | Panda roux | Caméléon |
| Fermier | Poussin | Cochon tirelire | Vache |
| Printanier | Lapin | Papillon | Coccinelle |
| Miel | Abeille | Ours à miel | Colibri |
| Lagon | Grenouille | Flamant rose | Crocodile |
| Abysses | Requin | Poulpe | Poisson-lanterne |
| Corail | Axolotl | Crabe | Hippocampe royal |
| Nocturne | Hibou | Raton laveur | Loup de lune |
| Nuage | Mouton | Cygne royal | Baleine des nuages |
| Géode | Golem de pierre | Taupe mineuse | Scarabée de cristal |
| Volcan | Dragon de Feu | Salamandre de lave | Taureau de magma |
| Glacier | Dragon de Glace | Yéti | Mammouth des glaces |
| Arcane | Chauve-souris magique | Fantôme arcanique | Corbeau sorcier |
| Solaire | Lion solaire | Griffon doré | Paon solaire |
| Phénix | Phénix | Tigre de braise | Cerf flamboyant |
| Tempête | Dragon électrique | Raie foudroyante | Serpent d'orage |

- Les bonus des 18 anciens pets n'ont pas changé. Les pets déjà possédés non plus.
- Modèles : `ServerStorage.Tools.PetModelsCommon`, `PetModelsRare`, `PetModelsEpic`, chargés par `PetModelBuilder`. Ajouter un pet : écrire son modèle, l'ajouter à `PetConfig`, à `EggOdds` et aux traductions, puis `PetModelBuilder.GenerateOne(id)`.
- Vérifié par calcul sur les 60 pets : les pièces d'un même os ne bougent jamais entre elles, à l'arrêt comme en marche.

Pets exclusifs, hors Collection : cinq dans la [[Boutique Premium]] et le Kitsune Céleste, à gagner seulement à la [[Roue de la chance]] (v66). La Loutre de l'Aube est offerte le deuxième jour, voir [[Récompenses et fidélisation]] (v211).

Chaque pet a son propre modèle 3D (pas de recoloration), des yeux qui clignent, une animation d'attente, de déplacement, de flottement et d'équipement, et des effets adaptés.

## Équipement
- 3 pets maximum, positionnés gauche, centre, droite derrière le joueur.
- Suivi avec distance adaptée, flottement vertical, léger mouvement latéral, rotation douce, rattrapage en course.
- Animation d'apparition à l'équipement et de disparition au retrait (`PetFollowController`).
- Les pets ne gênent ni le joueur ni les autres.

## Bonus (calculés côté serveur)
Monnaie, vitesse des machines, collecte, récompenses, chance. Ils montent avec le niveau du pet. Les règles de cumul se règlent dans `PetConfig`.

## Inventaire
Capacité 50 par défaut, doublons gérés, favoris protégés contre la suppression, suppression multiple avec confirmation (confirmation spéciale pour un pet équipé), sauvegarde persistante des niveaux, de l'XP, des favoris et des équipés.

## Squelette procédural (système d'animation)
> [!note] Pas de Motor6D ni de Weld
> Les pets sont des modèles *ancrés*. Chaque pièce porte l'attribut `Bone`. Le modèle porte `Hinge_<os>` (point de pivot) et `Parent_<os>` (os parent). `PetAnimator` calcule `boneCF = parentCF * CFrame.new(h) * transform * CFrame.new(-h)` pour chaque os (parents d'abord) puis déplace les pièces avec `BulkMoveTo`.

**Hiérarchie :**
- `Body` est la racine.
- `Head`, `Leg*`, `Arm*`, `Tail`, `Wing*`, `Fin*` sont enfants de `Body`.
- `Ear*` est enfant de `Head`.
- `Orbit` n'a pas de parent. `Spin` est enfant de `Head`.
- Les pets « blob » (Grenouille, ChauveSouris, Hibou, Poussin, Abeille, Phénix, Requin) ont tout le corps dans l'os `Head`, et leurs ailes, nageoires et queue restent enfants de `Head`.

**Animations :** attente, flottement, marche, rotation, saut/équipement (bond de 0,8 s et tour complet), apparition (fondu via `SetAlpha`), clignement (pièces `Lid`), scintillement (`Flicker`).

### Historique du bug « seule la tête bouge » (étape 2)
- **Cause :** aucun os `Body` (torse fixe), ailes/nageoires/queue rattachées à la tête, accessoires sans os.
- **Vérifié :** les yeux et le visage suivaient déjà la tête (test numérique : 18 pets × 3 échelles, toutes les pièces d'un os restent rigides).
- **Correctif :** os `Body` racine ajouté, hiérarchie corrigée, mouvement secondaire (roulis du corps, pattes repliées, ailes battantes) dans `PetAnimator`, mêmes règles dans `PetModelBuilder.rigBody`.

### Bug « pièces désolidarisées » (21 déc., vraie cause, v6)
- **Symptôme :** yeux, museau, oreilles, antennes, joues bougeaient indépendamment (Renard, Abeille, tous les pets).
- **Cause réelle :** dans `PetAnimator.new`, `table.insert(self.PartBone, d:GetAttribute("Bone"))` n'ajoute **rien** quand la valeur est `nil` (pièce `Root` sans os). La table des os se décalait d'un cran par rapport à la table des pièces : chaque pièce recevait l'os d'une autre (museau sur l'oreille, tête sur le corps…). L'ordre de `GetDescendants` diffère entre Edit et client, d'où un résultat différent selon l'endroit.
- **Les modèles étaient sains** (audit : toutes les pièces sauf `Root` ont un os valide, aucune soudure ni Motor6D, `PrimaryPart = Root`). Aucun modèle n'a été modifié.
- **Correctif :** index explicite `i = #self.Parts + 1` pour les quatre tables (pièces, repos, os, transparence) ; os inconnu ou absent = `false` (suit la base).
- **Vérifié :** 18 pets × 3 échelles × (dans/hors workspace) avec saut, marche, attente : écart max 0,00001 stud (avant : jusqu'à 1,9). En jeu : pets qui suivent (attente + course), aperçus animés, éclosion réelle : écart 0.
- **Piège de test :** comparer des pièces par `GetFullName` est faux (noms en double : Eye, Ear…). Utiliser l'instance comme clé.

## Fusion (v146)
- **Doré** (Rebirth 3) : trois pets de la même espèce **avec exactement les mêmes mutations** (v166). **Arc-en-ciel** (Rebirth 8) : pareil avec trois pets dorés. **Le niveau ne compte pas.**
- Exemple mesuré, Renard niveau 5 : +22 %, puis +34 % doré, puis +49 % arc-en-ciel.
- Le pet choisi garde le meilleur niveau et ses mutations ; les deux autres disparaissent, après confirmation. Les pets équipés comptent (pris en dernier, le pet obtenu reprend leur place) ; les favoris ne sont jamais pris. Règle unique : `MutationConfig.CanFuse`.
- Bouton « Fusionner » dans la fiche du pet. Lettres `G` et `R` du champ `M` : ne jamais les changer.
- Scripts : `PetService.Fuse`, `MutationConfig.Fusions`, `Shared.Util.PetGild`.

## Mutations (v136)
Chaque événement [[Admin Abuse]] donne la sienne aux pets équipés. Elles sont permanentes, se cumulent, et chacune ne s'obtient qu'une fois par pet.

| Lettre | Mutation | Bonus du pet | Valeur d'échange |
|---|---|---|---|
| D | Divin | +15 % | +60 % |
| F | Ardent | +10 % | +40 % |
| A | Ombral | +15 % | +60 % |
| J | Sacré | +12 % | +50 % |
| C | Corrompu | +10 % | +40 % |
| X | Chaotique | +12 % | +50 % |
| S | Céleste | +20 % | +80 % |
| | Les sept ensemble | +16 % en plus | +120 % en plus |

- Le plafond de bonus des pets monte avec les mutations (`CapShare`), sinon une équipe forte n'y gagnait rien.
- Affichage : aura sur le pet, pastilles dans l'inventaire et l'échange.
- Sauvegarde : champ `M` du pet, une lettre par mutation. **Ne jamais changer ni réutiliser une lettre.** Valeur invalide : nettoyée au chargement.
- Scripts : `Shared.Config.MutationConfig`, `PetService.Mutate`, `UI.MutationArt`. Test : `DevTools ("Mutate", nom, "GodMode")`.
