---
tags: [projet, outils, test]
updated: 2026-12-25
---
# Outils et astuces de test

Retour à [[00 - Accueil]].

## Studio MCP
- Studio de travail : le `studio_id` change à chaque ouverture (dernier : `74d5b7cd-2c4d-437e-961b-49d2c2c58150`). Toujours le revérifier avec `list_roblox_studios`.
- `execute_luau` exige `datamodel_type` (Edit / Client / Server).
- `screen_capture` peut rendre la 3D en blanc (ViewportFrame compris) : se rabattre sur des mesures numériques.
- **Éditer un script** : `execute_luau` en datamodel *Edit*, avec `ScriptEditorService:UpdateSourceAsync(inst, function() return src end)`. Utiliser un helper `rep(ancien, nouveau)` basé sur `string.find(..., 1, true)` avec des `assert`, puis `assert(loadstring(src))` avant d'écrire.
- `script_read` : `target_file`, `start_line_one_indexed`, `end_line_one_indexed_inclusive`, `should_read_entire_file`.
- `script_grep` : paramètre `query` (pas `pattern`).
- Éditer en mode *Edit*, puis arrêter et relancer Play pour charger les nouveaux scripts.

## DevTools (serveur, en Play)
`game.ServerStorage.DevTools:Invoke(...)` :
- `("GiveCash", nom, montant)`
- `("GivePet", nom, espèce, niveau)`
- `("State", nom)` renvoie plot, argent, items, nombre de pets, mode de sauvegarde
- `("GivePrereqs", nom, itemId)` donne tous les prérequis d'un objet (ex. `zoneEast`), à enchaîner avec `("Rejoin", nom)` pour reconstruire l'île
- aussi : `Pets`, `PetXp`, `Rejoin`, `FakeOwner`, `FakeDuo` (le joueur devient partenaire d'un propriétaire simulé), `FakeClear`
- `("AdminAs", nom, action, payload)` lance une action admin comme si le joueur l'avait envoyée (mêmes contrôles). Exemple : `("AdminAs", nom, "GiveCash", { UserId = id, Amount = 1000 })`. Réponse `{ Ok, Data, Error }`.
- `("AdminAs", nom, true)` fait passer le joueur pour un **joueur normal** (rang 0, bouton Admin caché) ; `false` rend les droits. Studio uniquement.
- `("BossHit", nom, dégâts)` frappe le Golem des Nuages par le même chemin qu'un clic (sans limite de clics) ; `("GivePotion", nom, "Production" | "Chance", n)` donne des potions. Événements : `("AdminAs", nom, "EventStart", { EventId = "Boss", Minutes = 15 })` (la clé est `EventId`, pas `Id`).
- Le magasin mémoire Studio repart à zéro à chaque nouveau Play.
- `require` d'un module serveur depuis `execute_luau` (Server) donne une **autre copie** (ex. `DataService.Get` renvoie `nil`) : passer par DevTools.

Espèces : Renard, Chien, Panda, Poussin, Lapin, Abeille, Grenouille, Requin, Axolotl, Hibou, Mouton, Golem, DragonFeu, DragonGlace, ChauveSouris, LionSolaire, Phenix, DragonElec.

## Cliquer dans l'interface en Play
> [!tip] Piège des coordonnées
> Avec `user_mouse_input` (datamodel *Client*), les coordonnées x/y sont celles d'`AbsolutePosition` : **sans** l'inset de 58 px visible sur les captures d'écran. Écran capturé y = coordonnée y + 58.
> Plus fiable : `instance_path`, par exemple `Players.<nom>.PlayerGui.MainGui.SideButtons.Pets` ou `.Eggs`.
> Ajouter une petite attente entre `moveTo` et le clic.

- Ne pas faire `require` d'un contrôleur depuis `execute_luau` : on obtient une autre instance (champs `nil`). Passer par l'interface.
- Pour acheter des items du tycoon en test : téléporter le personnage sur les parts de `Plots.Plot1.Pads`.

## Tester les animations de pets
Galerie client temporaire : `PetModels.Build(id, 1)` puis `PetAnimator.new(model)`, `:Step(dt, {Base, Move})` à chaque `Heartbeat`, `:PlayEquip()` pour le saut. Caméra `Scriptable` forcée via `BindToRenderStep` (le script de caméra du jeu la réinitialise sinon). Nettoyer après.

## Tester les langues
- Textes oubliés : dossier `ReplicatedFirst.Locale.Missing` du client, en Play et en anglais. Règles dans [[Langues]].
- Changer de langue sans cliquer : `LocalPlayer:SetAttribute("Lang", "fr")` côté client.
- Au simulateur iPhone, les clics de `user_mouse_input` sont peu fiables. Donner `GuiService.SelectedObject = bouton` puis presser Entrée. Ne jamais le faire sur un bouton `Buy_*`.

## Tester l'échelle mobile
Les fenêtres utilisent un `UIScale` (`fitScale`). Forcer `UIScale.Scale = 0.56` simule un téléphone en paysage.

## Astuces ajoutées (22 déc.)
- **Captures noires ou blanches** : la fenêtre Studio est sans doute réduite dans la barre des tâches. La restaurer, même derrière une autre fenêtre.
- Après Play, attendre environ 16 s (chargement) avant de tester.
- Les modifications de scripts ne sont prises en compte qu'à la partie suivante. Arrêter Play avant de sauvegarder.
- L'identifiant de Studio change d'une session à l'autre : relister les fenêtres ouvertes.
- Golem : 10 s de compte à rebours, puis l'arrivée. Les coups ne comptent pas avant qu'il soit levé.
- Œufs : utiliser `EggModelBuilder.GenerateOne`, **jamais** `GenerateAll` (les 18 modèles sont validés).
- `Lighting.Technology` ne se change pas par script : à régler à la main dans Studio.

## Simuler un téléphone ou une tablette (v73)
Pendant un Play, dans le datamodel **Client** :
- `StudioDeviceSimulatorService:SetDeviceAsync("samsung_galaxy_a16")` (petit téléphone) ou `"ipad_9th_generation"`, puis `SetOrientationAsync(Enum.ScreenOrientation.LandscapeLeft)`.
- Toujours finir par `StopSimulationAsync()`.

Tester l'anglais : attribut `TestLocale = "en-us"` sur `ReplicatedFirst.Locale` avant le Play. Le retirer avant de sauvegarder.

## Astuces ajoutées (v106)
- **Capture noire** : si la fenêtre Studio est réduite, la restaurer depuis PowerShell avec `ShowWindow(hwnd, 4)`.
- **Second joueur simulé** pour les échanges, **classement imposé** pour le podium : voir [[Échanges de pets]] et [[Podium et classement]].
- **Exporter les scripts en fichiers** ou construire une place à partir de fichiers : skill `roblox-base-code`, voir [[Skills pour les prochains jeux]].
- Après `close_place` ou `open_place`, le `studio_id` change : attendre quelques secondes et relister.
