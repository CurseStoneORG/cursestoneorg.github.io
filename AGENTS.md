# AGENTS.md

Rules for AI agents that edit this repository. Everything an agent needs is in this file.

## What this repository is

The CurseStone website. It holds the landing page, the documentation and the release pages. The documentation
describes the current stable behavior of CurseStone, a server for Minecraft: Pocket Edition. The software lives
in another repository; this one only documents it.

## Layout

| Path | Purpose |
| --- | --- |
| `src/home.html` | Landing page. |
| `src/docs/NN-slug.md` | One documentation page each. `NN` sets the sidebar order. |
| `assets/` | Stylesheet, logo, download script. |
| `tools/` | `fetch_data.py` and the release snapshot it writes. |
| `build.py` | The generator. |

Generated, never edited by hand and never staged by an agent: `index.html`, `404.html`, `docs/`, `releases/`,
`discord/`, `data.json`, `sitemap.xml`, `robots.txt`, `tools/releases-data.json`. The deploy workflow rebuilds them.

A documentation task changes files in `src/docs/` and nothing else, unless the user asks for a site change.

## Branches

- `main` holds the documentation of the latest release.
- `development` holds the documentation of the next release. Documentation work happens here.

A merge from `development` into `main` only moves Markdown and never starts a build. The deploy workflow runs only
when started by hand or by the release workflow of the software repository. Do not start it, edit it or push to
`main` unless the user asks.

## Update from a code diff

When asked to update the documentation from a range of commits:

1. Read the diff from the last release tag to the last commit.
2. Keep only changes a reader can see: installation and start-up, `server.properties` and `cursestone.yml`
   options, console commands, worlds, diagnostics, the Lua plugin API, the native plugin API and events.
3. Ignore the rest: internal refactors, bug fixes, performance work, tests, tooling, build scripts and file
   moves. A bug fix is documented only when it changes how a documented feature is used.
4. For each visible change, find the page and the sentence, table row or code sample that states it, and
   rewrite that text so it is true now.

## Describe the present, never the past

- Write what is true in the current version. Replace the old text; do not add to it.
- Never write "previously", "formerly", "used to", "now", "no longer", "new", "renamed", "replaced",
  "deprecated", "since vX" or "in version X" in a page.
- When a name changes, the new name replaces the old one everywhere. Search all of `src/` for the old name and
  fix every hit. The old name must not remain, not even as a remark.
- Code samples use the real current names and signatures. Check them against the software source before writing
  them. Never invent an API, an option or a default.
- Version history is not documentation. The changelog page is edited only when the user asks, one line per
  user-visible change, and no other page mentions history.

## Do not grow the documentation

- Never create a section, note or page about the change itself: no "Recent changes", "Update", "What's new",
  "Development notes" or "Migration" parts.
- Put each fact where a reader looks for it, inside the page and section that already cover the topic.
- A small change gets a small edit. Do not add bold text, notes or warnings to stress it. A note is only for data
  loss or a security risk.
- Add a new page only for a new feature area, in the right folder: `server/`, `plugin/`, `lua/` or `native/`.
- Do not document internals, test plugins, test clients or anything that only the development team uses. Examples
  never depend on them.

## Language

Everything written in this repository is English: pages, tables, code samples, comments inside samples and
commit messages. Never mix Spanish into a file, even when the user writes in Spanish. Replies to the user may
follow the language of the user.

## Page format

A page starts with a header and a `---` line:

```
title: Page title
section: Server
path: server/page-name
---
```

- `section` is the sidebar group: `Server`, `Plugins` or `Project`.
- `path` is the address below `docs/`. A path that ends in `index` becomes a folder address.
- Link to another page with `[text](@slug)`, where `slug` is the file name without its `NN-` prefix.
- Supported Markdown: `#` headings, paragraphs, `-` and `1.` lists, `>` notes, fenced code, tables, `code`,
  **bold** and links. Nothing else renders.
- Do not state a Minecraft client version or a network protocol number anywhere.

## Commits

Every commit message starts with one of these prefixes, followed by a short imperative summary in lower case:

- `feat:` new documentation for a new feature
- `fix:` a correction of wrong or outdated text
- `improved:` a clearer or better organized page
- `feat-experimental:`, `fix-experimental:` and `improved-experimental:` for documentation of experimental
  features

Examples: `feat: document the world format option`, `fix: correct the default view distance`.

The message never quotes the user's request and never retells the conversation.

## Before finishing

1. Run `python3 build.py`. It must finish without errors.
2. Do not stage the generated files it wrote. Stage only what you changed in `src/`.
3. Search `src/` for Spanish words, the words listed in "Describe the present, never the past" and any old
   names that were changed.
4. Re-read the changed pages as a new reader would. Every sentence must be true for the current version.
