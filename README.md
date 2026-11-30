**English** · [Français](README.fr.md)

# Hurbex website

The showcase and download website of [Hurbex](https://github.com/edyxem/Hurbex_Launcher), the free
and open-source game launcher for Windows.
(published on launch day, 5 December 2026).

Made with Vite, React and TypeScript, plain CSS. No cookies, no trackers, no visit statistics;
the fonts are served by the site itself.

## Every-day tasks

| I want to… | What to do |
|---|---|
| **see the site on my PC** | `npm install` (once), then `npm run dev` and open <http://localhost:5173/Hurbex_Site/> |
| **add a news** | add two files in `content/news/`: `<date>-<slug>.fr.md` and `<date>-<slug>.en.md` (see below), then commit and push |
| **fix a text** | texts of the pages: `src/i18n/fr.json` and `src/i18n/en.json`; news: `content/news/`; legal pages: `content/legal/`. Edit, commit, push |
| **change the release date, the beta wording or a link** | `content/site.json` |
| **update the changelog page** (`/changelog`) | nothing to do here: the page reads `CHANGELOG.md` and `CHANGELOG.fr.md` of the app repository (branch `main`) on GitHub. Update them there |
| **add a social network in the footer** | `content/site.json` → `"social": [{ "name": "Discord", "url": "https://…" }]` |
| **check that everything builds** | `npm run build` (the result goes to `dist/`) |
| **change an image** | replace it in `sources/`, then run `python scripts/prepare_images.py` (needs Pillow) |

### A news file

```markdown
---
date: 2026-12-05
category: version
title: Hurbex 1.0 is out
summary: Short text shown on the card in the news list.
lead: Optional first paragraph of the article (the summary is used when missing).
image: home
featured: true
---

## A heading

The article, in Markdown: **bold**, lists, [links](https://github.com/edyxem/Hurbex_Launcher)…
```

- `category`: `version`, `nouveaute` (new feature), `avenir` (coming soon), `correctif` (fix) or `coulisses` (behind the scenes).
- `image` (optional): a screenshot of the app, among `home`, `game`, `stats`, `session`, `profile`,
  `palette`, `settings`, `settings-appearance`, `platforms`, `recap`.
- `featured: true` (optional): shown big at the top of the news page. Keep it on one news only.
- The same `<slug>` in both files makes them the French and English versions of the same news.
  A news without an English file is shown in French.
- The address of the news is `/news/<slug>`.

## The download button

The download page asks GitHub's public API for the releases of `edyxem/Hurbex_Launcher` and takes
the newest one that is not a draft and has a `Hurbex-<version>-setup.exe` file.

- No release yet → "Available on 5 December" (disabled) and "Follow the project on GitHub".
- Release found → "Download the beta" (or "Download" when `"beta": false` in `content/site.json`),
  with its version and size. The beta wording comes from `content/site.json`, because the app's
  release workflow publishes v1.0.0 as a normal release; GitHub's "pre-release" box also counts.
- GitHub unreachable → a link to the releases page.

The answer is kept 10 minutes in the browser's `sessionStorage`.

## Launch day (5 December 2026)

Once, before launch day (already possible now):

1. On GitHub, open the `Hurbex_Site` repository → **Settings** → **Pages** → **Build and
   deployment** → **Source: GitHub Actions**.
2. Check that the repository is **public** (GitHub Pages is free for public repositories).

On 5 December:

1. In the app repository, push the tag `v1.0.0`: the app's release workflow publishes the installer.
2. Check that the release appears on <https://github.com/edyxem/Hurbex_Launcher/releases> with
   `Hurbex-1.0.0-setup.exe`.
3. In this repository: **Actions** → **Deploy website** → **Run workflow** (branch `main`).
4. Open <https://edyxem.github.io/Hurbex_Site/> → Download page: the button says
   "Download the beta" and gives the right version and size.
5. From then on, to publish each push automatically: in `.github/workflows/deploy.yml`, remove the
   `#` in front of `push:` and `branches: [main]`, commit and push.

Later, when Hurbex leaves the beta: `"beta": false` in `content/site.json`.

## Folders

| Folder | Content |
|---|---|
| `src/pages/` | one file per page: `Home`, `Download`, `Stats`, `News`, `Article`, `Legal`, `Changelog`, `NotFound` |
| `src/components/` | pieces shared by the pages: header and footer (`Layout`), 3D tilt cards, cover wall, download button… |
| `src/i18n/` | the texts (`fr.json`, `en.json`) and the `useT()` hook that gives them to the pages |
| `src/lib/` | reading the news files (`news.ts`), looking up the GitHub release (`release.ts`) |
| `src/styles/global.css` | all the styles |
| `src/fonts/` | Anybody, Rubik and Oxanium fonts (SIL Open Font License 1.1) |
| `content/` | `site.json` (settings), `news/` and `legal/` (Markdown) |
| `public/` | images served as they are (WebP), favicon |
| `sources/` | original images (PNG/JPG), not served; `public/` is made from them |
| `maquette/` | the validated mockup (reference only, not served) |
| `scripts/` | `prepare_images.py` (images), `spa-404.mjs` (copies `index.html` to `404.html` so GitHub Pages opens every address) |

## Rights

- The code of this website is under the [MIT licence](LICENSE).
- The **game covers and banners** (`sources/jaquettes`, `sources/amis/cv`, `public/jaquettes`,
  `public/amis/cv`) and the games visible in the **screenshots** belong to the publishers of these
  games. The **avatars** of the "Friends" demo (`sources/amis/av`, `public/amis/av`) show characters
  that belong to their authors. These pictures only illustrate what Hurbex does and are not under
  the MIT licence. The `sources/amis/av-libres` avatars are CC0 (see their `LICENCE.md`).
- Fonts: SIL Open Font License 1.1 (`src/fonts/OFL-*.txt`).
