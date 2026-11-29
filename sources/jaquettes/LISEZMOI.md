# Jaquettes pour le site Hurbex

170 bannières de jeux populaires (320 px de large, JPEG).

- `<numéro>.jpg` (158 fichiers) : jeux Steam. Le numéro est l'identifiant du jeu sur Steam (`appid`) : `730.jpg` = Counter-Strike 2, `2767030.jpg` = Marvel Rivals.
  Page du jeu : `https://store.steampowered.com/app/<numéro>`.
  Source : images publiques du magasin Steam (`shared.akamai.steamstatic.com/store_item_assets/steam/apps/<numéro>/header.jpg`).
- `x-<nom>.jpg` (12 fichiers) : jeux absents de Steam (Fortnite, Genshin Impact, Valorant, League of Legends, Honkai: Star Rail, Zenless Zone Zero, Minecraft, Roblox, World of Warcraft, Hearthstone, Escape from Tarkov, World of Tanks).
  Source : jaquette SteamGridDB donnée par la fonction `metadata` d'Hurbex, mise au format bannière (jaquette au centre sur un fond flou).
Ces images appartiennent aux éditeurs des jeux. Elles servent ici à la maquette (mur de jaquettes qui défile en fond).
Ce dossier est volontairement HORS du dépôt git `hurbex` : ne pas le committer tel quel.
