# cursestoneorg.github.io

Official CurseStone website: the landing page, the documentation and the release pages. Everything is generated
from `src/` and `tools/releases-data.json` by `build.py`, which only needs Python 3.

## Preview locally

```
python3 build.py
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Set `SITE_URL=http://localhost:8000/` to get local canonical links.

## Layout

| Path | Purpose |
| --- | --- |
| `src/home.html` | The landing page. |
| `src/docs/NN-slug.md` | One documentation page each. `NN` sets the order in the sidebar. |
| `assets/` | Stylesheet, logo and the download button script. |
| `tools/fetch_data.py` | Writes `data.json` and `tools/releases-data.json` from the GitHub releases. |
| `build.py` | The generator. |
| `.github/workflows/deploy.yml` | Rebuilds and commits the generated pages. |
| `AGENTS.md` | Rules for AI agents that edit this repository. |

`index.html`, `404.html`, `docs/`, `releases/`, `discord/`, `data.json`, `sitemap.xml` and `robots.txt` are
generated. Do not edit them by hand.

## Branches

| Branch | Content |
| --- | --- |
| `main` | The documentation of the latest release. |
| `development` | The documentation of the next release, updated while the software is developed. |

Merging `development` into `main` only moves the Markdown. The `Deploy` workflow does not run on a merge: the
release workflow of the software repository starts it after a release, or it can be started by hand.

## Documentation pages

A page starts with a header, then a `---` line:

```
title: My page
section: Server
path: server/my-page
---
Text of the page.
```

`path` is the address below `docs/`. A path that ends in `index` becomes a folder address. Link to another page
with `[text](@slug)`, where `slug` is the file name without its `NN-` prefix. Supported Markdown: `#` headings,
paragraphs, `-` and `1.` lists, `>` notes, fenced code, tables, `code`, **bold** and links.

## Settings

| Variable | Purpose |
| --- | --- |
| `SITE_URL` | Public address of the site, used for canonical links and the sitemap. Defaults to `https://cursestoneorg.github.io/`. |
| `DISCORD_URL` | Discord invite. Defaults to the project invite. |

## Search engines

`build.py` writes `sitemap.xml` with every public page and release, and `robots.txt` pointing to it. The Google
Search Console verification tag is set in `build.py` and printed on the home page.

## License

LGPL-3.0-or-later, like CurseStone.
