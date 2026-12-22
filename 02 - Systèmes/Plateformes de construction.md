---
tags: [systeme, tycoon, construction]
updated: 2026-12-22
---
# Plateformes de construction

Retour à [[00 - Accueil]]. Créées en **v12**, appliquées aux 20 constructions en **v13**, socles et fiches refaits en **v25**.

## Principe
- Petites plateformes dans le sol, à la place des grandes pancartes en bois : dalle bleu marine, angles dorés, liserés cyan, hologramme de la future construction.
- Posées au centre de la future construction, jamais sur un chemin. Celles sans emprise (Lampadaires, Tapis Turbo, Coffre Renforcé, extensions) ont une place d'herbe libre.
- Fiche : icône, nom et prix de loin ; production par seconde et description de près.
- Trop pauvre : prix, contour et plateforme en rouge.
- Un joueur debout sur la plateforme est déplacé devant la machine à l'achat.

## Fichiers
- `Shared.Config.BuildPadConfig` : icône, hologramme, taille, orientation, position, animation, `Enabled`.
- `Server.World.BuildPads` : construction des plateformes.
- Nom, prix et conditions restent dans `TycoonConfig`, sans doublon.
- L'achat passe toujours par `PurchaseService.TryBuy` (droits, distance, prérequis, argent).

L'invite d'achat utilise le panneau commun : [[Chargement et interactions]].
