---
tags: [systeme, pets]
updated: 2026-12-21
---
# Système de pets

Retour à [[00 - Accueil]] · voir aussi [[Système d'œufs]], [[Interface style brique]].

## Les 18 pets
| Rareté | Pets |
|---|---|
| Commun | Renard, Chien, Panda, Poussin, Lapin, Abeille |
| Rare | Grenouille, Requin, Axolotl, Hibou, Mouton, Golem de pierre |
| Épique | Dragon de feu, Dragon de glace, Chauve-souris magique, Lion solaire, Phénix, Dragon électrique |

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
