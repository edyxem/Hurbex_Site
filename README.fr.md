[English](README.md) · **Français**

# Site web d'Hurbex

Le site vitrine et de téléchargement d'[Hurbex](https://github.com/edyxem/Hurbex_Launcher), le
launcher de jeux gratuit et open source pour Windows.
(mis en ligne le jour de la sortie, le 5 décembre 2026).

Fait avec Vite, React et TypeScript, en CSS simple. Pas de cookies, pas de traceurs, pas de
statistiques de visite ; les polices sont servies par le site lui-même.

## Les gestes de tous les jours

| Je veux… | Ce que je fais |
|---|---|
| **voir le site sur mon PC** | `npm install` (une fois), puis `npm run dev` et ouvrir <http://localhost:5173/Hurbex_Site/> |
| **ajouter une news** | ajouter deux fichiers dans `content/news/` : `<date>-<slug>.fr.md` et `<date>-<slug>.en.md` (voir plus bas), puis commit et push |
| **corriger un texte** | textes des pages : `src/i18n/fr.json` et `src/i18n/en.json` ; news : `content/news/` ; pages légales : `content/legal/`. Modifier, commit, push |
| **changer la date de sortie, la mention bêta ou un lien** | `content/site.json` |
| **mettre à jour le journal des changements** (`/changelog`) | rien à faire ici : la page lit `CHANGELOG.md` et `CHANGELOG.fr.md` du dépôt de l'app (branche `main`) sur GitHub. On les met à jour là-bas |
| **ajouter un réseau social dans le pied de page** | `content/site.json` → `"social": [{ "name": "Discord", "url": "https://…" }]` |
| **vérifier que tout se construit** | `npm run build` (le résultat va dans `dist/`) |
| **changer une image** | la remplacer dans `sources/`, puis lancer `python scripts/prepare_images.py` (il faut Pillow) |

### Un fichier de news

```markdown
---
date: 2026-12-05
category: version
title: Hurbex 1.0 est sorti
summary: Texte court affiché sur la carte, dans la liste des news.
lead: Premier paragraphe de l'article, facultatif (sinon le summary est repris).
image: home
featured: true
---

## Un intertitre

L'article, en Markdown : **gras**, listes, [liens](https://github.com/edyxem/Hurbex_Launcher)…
```

- `category` : `version`, `nouveaute`, `avenir`, `correctif` ou `coulisses`.
- `image` (facultatif) : une capture de l'app, parmi `home`, `game`, `stats`, `session`, `profile`,
  `palette`, `settings`, `settings-appearance`, `platforms`, `recap`.
- `featured: true` (facultatif) : affichée en grand en haut de la page News. Une seule news à la fois.
- Le même `<slug>` dans les deux fichiers en fait la version française et anglaise de la même news.
  Une news sans fichier anglais s'affiche en français.
- L'adresse de la news est `/news/<slug>`.

## Le bouton Télécharger

La page Télécharger demande à l'API publique de GitHub les versions de `edyxem/Hurbex_Launcher` et
prend la plus récente qui n'est pas un brouillon et qui contient un fichier `Hurbex-<version>-setup.exe`.

- Pas encore de version → « Disponible le 5 décembre » (grisé) et « Suivre le projet sur GitHub ».
- Version trouvée → « Télécharger la bêta » (ou « Télécharger » quand `"beta": false` dans
  `content/site.json`), avec sa version et sa taille. La mention bêta vient de `content/site.json`,
  car le workflow de release de l'app publie la v1.0.0 comme une version normale ; la case
  « pre-release » de GitHub compte aussi.
- GitHub injoignable → un lien vers la page des versions.

La réponse est gardée 10 minutes dans le `sessionStorage` du navigateur.

## Le jour de la sortie (5 décembre 2026)

Une fois, avant le jour J (déjà possible maintenant) :

1. Sur GitHub, ouvrir le dépôt `Hurbex_Site` → **Settings** → **Pages** → **Build and
   deployment** → **Source : GitHub Actions**.
2. Vérifier que le dépôt est **public** (GitHub Pages est gratuit pour les dépôts publics).

Le 5 décembre :

1. Dans le dépôt de l'app, pousser le tag `v1.0.0` : le workflow de release de l'app publie l'installateur.
2. Vérifier que la version apparaît sur <https://github.com/edyxem/Hurbex_Launcher/releases> avec
   `Hurbex-1.0.0-setup.exe`.
3. Dans ce dépôt : **Actions** → **Deploy website** → **Run workflow** (branche `main`).
4. Ouvrir <https://edyxem.github.io/Hurbex_Site/> → page Télécharger : le bouton dit
   « Télécharger la bêta » et affiche la bonne version et la bonne taille.
5. À partir de là, pour publier chaque push automatiquement : dans `.github/workflows/deploy.yml`,
   enlever le `#` devant `push:` et `branches: [main]`, commit et push.

Plus tard, à la sortie de la bêta : `"beta": false` dans `content/site.json`.

## Les dossiers

| Dossier | Contenu |
|---|---|
| `src/pages/` | un fichier par page : `Home`, `Download`, `Stats`, `News`, `Article`, `Legal`, `Changelog`, `NotFound` |
| `src/components/` | les morceaux communs aux pages : en-tête et pied de page (`Layout`), cartes 3D, mur de jaquettes, bouton Télécharger… |
| `src/i18n/` | les textes (`fr.json`, `en.json`) et le hook `useT()` qui les donne aux pages |
| `src/lib/` | la lecture des news (`news.ts`), la recherche de la version sur GitHub (`release.ts`) |
| `src/styles/global.css` | tous les styles |
| `src/fonts/` | polices Anybody, Rubik et Oxanium (SIL Open Font License 1.1) |
| `content/` | `site.json` (réglages), `news/` et `legal/` (Markdown) |
| `public/` | images servies telles quelles (WebP), favicon |
| `sources/` | images d'origine (PNG/JPG), non servies ; `public/` est fabriqué à partir d'elles |
| `maquette/` | la maquette validée (référence seulement, non servie) |
| `scripts/` | `prepare_images.py` (images), `spa-404.mjs` (copie `index.html` en `404.html` pour que GitHub Pages ouvre toutes les adresses) |

## Droits

- Le code de ce site est sous [licence MIT](LICENSE).
- Les **jaquettes et bannières de jeux** (`sources/jaquettes`, `sources/amis/cv`, `public/jaquettes`,
  `public/amis/cv`) et les jeux visibles sur les **captures d'écran** appartiennent aux éditeurs de
  ces jeux. Les **avatars** de la démonstration « Amis » (`sources/amis/av`, `public/amis/av`)
  représentent des personnages qui appartiennent à leurs auteurs. Ces images illustrent seulement
  ce que fait Hurbex et ne sont pas sous licence MIT. Les avatars de `sources/amis/av-libres` sont
  sous CC0 (voir leur `LICENCE.md`).
- Polices : SIL Open Font License 1.1 (`src/fonts/OFL-*.txt`).
