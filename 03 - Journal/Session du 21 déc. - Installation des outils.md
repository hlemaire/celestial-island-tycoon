---
tags: [journal, outils]
date: 2026-12-21
---
# Session du 21 déc. 2026 : installation des outils

Retour à [[00 - Accueil]] · suite de [[Journal des étapes]].

## Ce qui a été fait
- Installation de **git** (2.56.1) sur le PC.
- Le dépôt a été cloné avec git, puis placé dans `C:\Users\hlemaire\OneDrive - ADISTA\Documents\celestial-island-tycoon`. C'est l'**unique copie** à utiliser (les copies de Téléchargements ont été supprimées). À ouvrir comme coffre dans Obsidian.
- Installation de **Claude Code CLI** (2.1.353) dans `C:\Users\hlemaire\.local\bin\claude.exe`, ajouté au PATH utilisateur (ouvrir un nouveau terminal pour que `claude` soit reconnu).
- Ajout du serveur MCP **Roblox_Studio** pour ce projet. Test de santé : connecté.
  ```powershell
  claude mcp add --transport stdio Roblox_Studio -- cmd.exe /c "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat"
  ```

## Pour reprendre
1. Ouvrir Roblox Studio sur **« Island Tycoon »** (pas la fenêtre « Tycoon », voir [[Règles permanentes]]).
2. Démarrer une **nouvelle session** dans le dossier du projet : les outils Roblox Studio ne se chargent qu'au démarrage d'une session.
3. Lire [[Règles permanentes]], puis [[Reste à faire]], puis [[Journal des étapes]].

## Remarques
- Aucune modification du jeu n'a été faite pendant cette session : sauvegarde Studio toujours en **v5**.
- Le dossier est dans OneDrive : attention aux conflits de synchronisation sur `.git`.
