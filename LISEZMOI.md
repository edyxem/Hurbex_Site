# Dossier du site web Hurbex

Matériel brut du site (les images d'origine). Le site lui-même est décrit dans README.fr.md.
Ce dossier est volontairement HORS du dépôt git `hurbex` : les images appartiennent aux éditeurs des jeux.

| Dossier | Contenu |
|---|---|
| `sources/jaquettes/` | 170 bannières de jeux populaires pour le mur qui défile en fond (voir `jaquettes/LISEZMOI.md`) |
| `sources/captures/fr/` | Captures de l'app en français, prises avec `hurbex.exe --showcase` |
| `sources/captures/en/` | Les mêmes captures en anglais |

Captures faites le 28/11/2026 (1600 × 877, en `fr/` et `en/`, avec `hurbex.exe --showcase`) :
`home` (carrousel, Red Dead Redemption 2 au centre), `game` (fiche), `session` (écran de lancement),
`recap` (fin de partie), `palette` (recherche Ctrl K), `stats`, `profile` (avec la bannière),
`settings` (boutiques détectées), `settings-appearance` (taille de l'interface, animations, langue), `platforms`.
Le visuel « Amis » n'est pas une capture : il est dessiné pour le site (dossier `amis/`).
Plan complet : `hurbex/docs/website-screenshots.fr.md`.

Maquette du site : https://claude.ai/artifact/NPYD1dSo2etkX9foCvkY6f
Notes : `../notes-hurbex/` (comparaison avec Hydra).

Dossier `sources/amis/` : les visuels Amis dessinés pour le site (pas des captures) : `Amis.dc.html` (hub),
`AmisDiscussion.dc.html` (discussion + invitation), jaquettes verticales `cv/` et deux jeux d'avatars :
- `av/` : personnages de manga (AniList), utilisés dans la maquette ; images protégées, à ne pas publier telles quelles ;
- `av-libres/` : avatars DiceBear « Lorelei », licence CC0 (voir `av-libres/LICENCE.md`), libres pour le site public.
Les deux dossiers ont les mêmes noms de fichiers (kaze.jpg, yuna.jpg…) : on passe de l'un à l'autre sans rien changer d'autre.

Les images du site (WebP, plus légères) sont fabriquées dans `public/` par `python scripts/prepare_images.py`.
