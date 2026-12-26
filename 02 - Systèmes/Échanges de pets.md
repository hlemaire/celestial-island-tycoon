---
tags: [systeme, pets, social, echange]
updated: 2026-12-25
---
# Échanges de pets

Retour à [[00 - Accueil]]. Créés en **v106** à la demande de l'utilisateur. Voir aussi [[Système de pets]].

## Pour le joueur
1. Menu **Social > Échanges** : liste des joueurs du serveur, bouton pour envoyer une demande (valable 30 s).
2. L'autre accepte ou refuse.
3. Chacun pose jusqu'à **6 pets**. Une valeur indicative et un avis (équilibré, avantageux, défavorable, cadeau) aident à juger.
4. Les deux valident. Le moindre changement annule les deux validations.
5. Compte à rebours de **5 s**, puis l'échange se fait d'un seul coup.

Un réglage des Paramètres permet de ne plus recevoir de demandes.

## Valeur indicative (`Shared.Config.TradeConfig`)
| Rareté | Valeur au niveau 1 |
|---|---|
| Commun | 10 |
| Rare | 35 |
| Épique | 130 |
| Exclusif | 400 |

+5 % par niveau. Les mutations suivent le pet et augmentent sa valeur (v136, voir [[Système de pets]]). « Équilibré » : entre 0,8 et 1,25 fois ce qui est donné. C'est un conseil, pas une limite.

## Protections (serveur)
- Les pets favoris sont refusés.
- Pet supprimé pendant le compte à rebours, joueur parti ou entré en combat : échange annulé.
- Inventaire plein : échange refusé.
- Les deux profils sont sauvegardés en urgence.

> [!warning] Règle Roblox
> Les pièces vendues en Robux ouvrent des œufs au hasard : l'échange n'est donc permis que si Roblox l'autorise pour **les deux** joueurs (`IsPaidItemTradingAllowed`). Réponse inconnue = refus. À déclarer dans le questionnaire de contenu.

## Scripts
`TradeConfig`, `Server.Systems.TradeService`, `PetService.HasRoom` et `PetService.Swap`, `Client.Controllers.TradeController`. Coupure générale : réglage `Trade` de `ServerSettings` (panneau Admin).

## Tester seul (`ServerStorage.DevTools`)
- `("Trade", nom, "Allow", true)` : simule l'autorisation de Roblox.
- `("Trade", nom, "Fake", { "Renard", "DragonFeu" })` : crée un second joueur, puis `"FakeDo"`, `"FakePets"`, `"FakeOff"`.

Vérifié en jeu (ordinateur, téléphone simulé, français et anglais) : échange complet, favori refusé, pet supprimé pendant le compte à rebours, inventaire plein. **Non testé : deux vrais joueurs.**
