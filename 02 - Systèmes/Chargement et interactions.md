---
tags: [systeme, interface, interactions]
updated: 2026-12-23
---
# Chargement et interactions

Retour à [[00 - Accueil]]. Créés en **v31**, chargement refait en **v44**. Style général : [[Interface style brique]].

## Écran de chargement (`ReplicatedFirst.LoadingScreen`), refait en v44
Logo en haut, île principale au centre, bloc de progression compact en bas. Réglages, textes et images dans `LoadingConfig`.

La barre additionne 7 étapes réelles, dans l'ordre. Le script `Client` fournit chaque vérification avec `Loading.SetCheck(id, fn)` (0 à 1).

| Étape | Vérifie | Indispensable |
|---|---|---|
| World | jeu chargé, serveur prêt | oui |
| Island | île attribuée et reçue, personnage posé dessus | oui |
| Machines | machines possédées présentes sur l'île | non |
| Pets | pets équipés affichés (`PetFollow.Ready`) | non |
| Data | données du joueur reçues | oui |
| Interface | fenêtres initialisées | oui |
| Images | icônes du HUD préchargées | non |

- Étape secondaire bloquée : passée après 6 s. Étape indispensable : la barre attend.
- 14 s sans avancer : message « un peu plus long que prévu ». 45 s : boutons « Se reconnecter » et « Entrer quand même » (seulement si le personnage et le monde existent).
- Serveur plein (aucune île) : le joueur entre au hub après 3 s.
- Fin : fondu, léger zoom de la vue, puis HUD. Interfaces et connexions détruites.
- Masqués pendant le chargement seulement : chat, santé, emotes. Le menu Roblox reste accessible.
- Précharger une image avec un `ImageLabel`, pas avec son identifiant seul : `PreloadAsync` renvoyait un échec.
- Tests (Studio seulement), attributs de `LoadingScreen` : `Hold` (0 à 1) fige la barre, `Fail` = nom d'étape la bloque, `TimeScale` accélère les délais. Les retirer ensuite.

## Interactions (`InteractionController`, `InteractionConfig`)
Un seul panneau pour tout le jeu, à la place des invites Roblox.

| Action | Où |
|---|---|
| Construire | plateformes (rouge avec le montant manquant si trop pauvre) |
| Améliorer | machines : ouvre les Améliorations |
| Collecter | collecteur |
| Ouvrir | présentoirs d'œufs |
| Équiper, Acheter, Voyager | musée des pets, boutique, Grand Hall |

De loin : petite fiche avec nom et prix. De près : panneau complet. Testé avec E, la souris et le toucher simulé.

## Menu de gauche
- Nouvelle icône Boutique (v32), lueur et bulle au survol sur les 8 boutons (v33), menu environ 20 % plus grand et plus espacé (v34).
- **v38** : l'échelle du HUD suit la taille réelle de l'écran. Avant, elle était lue une seule fois au démarrage et pouvait rester trop petite. Utiliser `ctx.OnScale(fn)` pour tout nouvel élément du HUD.
