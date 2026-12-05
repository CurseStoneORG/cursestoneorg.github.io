#!/usr/bin/env python3
"""Builds the CurseStone website from src/ using only the standard library.

    python3 build.py

    src/home.html          -> index.html
    src/docs/NN-slug.md    -> docs/<path>.html, where <path> comes from the page header
    tools/releases-data.json -> releases/index.html and releases/<tag>/index.html
    DISCORD_URL            -> discord/index.html, a redirect to the invite

Every Markdown file starts with "title: ...", "section: ...", "path: ..." and a "---" line. Files appear in
the sidebar in the order of their NN prefix. A "path" ending in "index" becomes a folder address.
Links between pages are written as (@slug), where slug is the file name without its NN prefix.

Markdown subset: # headings, paragraphs, - lists, 1. lists, > notes, ``` code, | tables,
`code`, **bold** and [links](url).

Settings come from the environment:
    SITE_URL     public address of the site, used for canonical links and the sitemap
    DISCORD_URL  Discord invite, defaults to the project invite
"""
import hashlib
import html
import json
import os
import pathlib
import re
import shutil
from datetime import datetime
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
SITE = os.environ.get("SITE_URL", "https://cursestoneorg.github.io/").rstrip("/") + "/"
BASE = urlparse(SITE).path
DISCORD = os.environ.get("DISCORD_URL", "https://discord.gg/h6TXynYC8p").strip()
REPO = "https://github.com/CurseStoneORG/CurseStone"
GOOGLE_VERIFICATION = "P1u87IMeJi1VSChB75rFF7ZxoOtfo-86W7kAqHWEe-c"
DESCRIPTION = "CurseStone is a modern, native, open source server for Minecraft: Pocket Edition. Lua and native plugins, vanilla-style worlds and full documentation."


def logo(prefix, css=""):
    return f'<img class="{css}" src="{prefix}assets/logo.svg" alt="CurseStone">'


def inline(text):
    """Renders inline code, bold text and links; everything else is escaped."""
    out = []
    for part in re.split(r"(`[^`]+`)", text):
        if len(part) > 1 and part.startswith("`"):
            out.append(f"<code>{html.escape(part[1:-1], quote=False)}</code>")
            continue
        part = html.escape(part, quote=False)
        part = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", part)
        part = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', part)
        out.append(part)
    return "".join(out)


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.replace("`", "").lower()).strip("-")


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [cell.strip().replace("\\|", "|") for cell in cells]


def render(markdown):
    """Converts the Markdown subset to HTML. Returns the HTML and the level 2 headings for the contents box."""
    lines = markdown.split("\n")
    out, toc, i = [], [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            i += 1
            code = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            out.append(f'<pre tabindex="0"><code>{html.escape(chr(10).join(code), quote=False)}</code></pre>')
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            text = line[level:].strip()
            anchor = slugify(text)
            if level == 2:
                toc.append((anchor, text))
            out.append(f'<h{level} id="{anchor}">{inline(text)}</h{level}>')
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in rows[2:])
            out.append(f'<div class="table"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif line.startswith("> "):
            note = []
            while i < len(lines) and lines[i].startswith("> "):
                note.append(lines[i][2:])
                i += 1
            out.append(f'<aside class="note">{inline(" ".join(note))}</aside>')
        elif re.match(r"(- |\d+\. )", line):
            tag = "ul" if line.startswith("- ") else "ol"
            items = []
            while i < len(lines) and re.match(r"(- |\d+\. |  )", lines[i]):
                if lines[i].startswith("  "):
                    items[-1] += " " + lines[i].strip()
                else:
                    items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(item)}</li>" for item in items) + f"</{tag}>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#|```|\||> |- |\d+\. )", lines[i]):
                para.append(lines[i])
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out), toc


def address(path):
    """The public address of a page: no .html, and a folder without its index.html."""
    path = re.sub(r"(^|/)index\.html$", r"\1", path)
    return re.sub(r"\.html$", "", path)


# A browser caches assets: their address carries a content hash so a page never runs an old file.
ASSET = re.compile(r'((?:href|src)="(?:(?:\.\./)*|/)assets/([a-z-]+\.(?:css|js)))"')


def versioned(document):
    def stamp(match):
        digest = hashlib.sha256((ROOT / "assets" / match.group(2)).read_bytes()).hexdigest()[:10]
        return f'{match.group(1)}?v={digest}"'
    return ASSET.sub(stamp, document)


def head(title, prefix, path, description=DESCRIPTION, verify=False, robots="index, follow"):
    """The document head. path is the page's address below the site root, empty for the home page."""
    title = html.escape(title)
    description = html.escape(description, quote=True)
    url = SITE + address(path)
    verification = f'<meta name="google-site-verification" content="{GOOGLE_VERIFICATION}">\n' if verify else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{verification}<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CurseStone">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta name="twitter:card" content="summary">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0a0d11">
<link rel="icon" href="{prefix}assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
"""


def topbar(prefix, active):
    docs = ' aria-current="page"' if active == "docs" else ""
    releases = ' aria-current="page"' if active == "releases" else ""
    discord = f'<a href="{DISCORD}">Discord</a>' if DISCORD else ""
    return f"""<header class="topbar"><div class="topbar-in">
<a class="brand" href="{prefix}index.html" aria-label="CurseStone home">{logo(prefix)}<span>CurseStone</span></a>
<nav aria-label="Main"><a href="{prefix}docs/index.html"{docs}>Docs</a><a href="{prefix}releases/index.html"{releases}>Releases</a><a href="{REPO}">GitHub</a>{discord}</nav>
</div></header>
"""


def footer(prefix=""):
    help_links = f'<a href="{REPO}/issues">GitHub</a>' + (f' or <a href="{DISCORD}">Discord</a>' if DISCORD else "")
    return f"""<footer class="footer"><div class="footer-in">
<p>Questions and bug reports on {help_links}. CurseStone is licensed under the
<a href="https://www.gnu.org/licenses/lgpl-3.0.html">LGPL-3.0-or-later</a>. Not affiliated with Mojang or Microsoft.
All brands and trademarks belong to their respective owners.</p>
</div></footer>
"""


def write_home():
    home = (ROOT / "src" / "home.html").read_text()
    home = home.replace("{{logo}}", logo("", "hero-logo"))
    home = home.replace("{{discord}}", f'<a class="button" href="{DISCORD}">Discord</a>')
    document = (head("CurseStone: a native server for Minecraft: Pocket Edition", "", "", verify=True)
                + "<body>\n" + topbar("", "home") + home + footer()
                + '<script src="assets/download.js"></script>\n</body>\n</html>\n')
    (ROOT / "index.html").write_text(versioned(document))


def load_pages():
    pages = []
    for source in sorted((ROOT / "src" / "docs").glob("*.md")):
        meta, body = source.read_text().split("\n---\n", 1)
        fields = dict(line.split(": ", 1) for line in meta.splitlines())
        pages.append({
            "title": fields["title"],
            "section": fields["section"],
            "slug": source.stem.split("-", 1)[1],
            "file": re.sub(r"(^|/)index$", r"\1index", fields["path"]) + ".html",
            "body": body,
        })
    return pages


def relative(target, origin):
    """The link from the page file `origin` to the page file `target`, both relative to docs/."""
    depth = origin.count("/")
    return "../" * depth + target


def menu(pages, active):
    out, section = [], None
    for page in pages:
        if page["section"] != section:
            if section is not None:
                out.append("</ul>")
            section = page["section"]
            out.append(f"<h2>{section}</h2><ul>")
        current = ' aria-current="page"' if page is active else ""
        out.append(f'<li><a href="{relative(page["file"], active["file"])}"{current}>{page["title"]}</a></li>')
    return "".join(out) + "</ul>"


def page_links(body, pages, origin):
    """Turns (@slug) page links into relative addresses."""
    files = {page["slug"]: page["file"] for page in pages}
    return re.sub(r"\]\(@([a-z-]+)\)", lambda m: f"]({relative(files[m.group(1)], origin)})", body)


def page_description(body):
    """The first paragraph of a page, as plain text for the meta description."""
    for block in body.strip().split("\n\n"):
        if block and block[0] not in "#|>`-0123456789":
            text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", block.replace("`", "").replace("**", ""))
            text = " ".join(text.split())
            return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + "..."
    return DESCRIPTION


def write_docs(pages):
    shutil.rmtree(ROOT / "docs", ignore_errors=True)
    for index, page in enumerate(pages):
        prefix = "../" * (page["file"].count("/") + 1)
        links = menu(pages, page)
        content, toc = render(page_links(page["body"], pages, page["file"]))
        contents = ""
        if len(toc) > 2:
            items = "".join(f'<li><a href="#{a}">{inline(t)}</a></li>' for a, t in toc)
            contents = f'<nav class="toc" aria-label="On this page"><h2>On this page</h2><ul>{items}</ul></nav>'
        pager = ""
        if index > 0:
            prev = pages[index - 1]
            pager += f'<a class="prev" href="{relative(prev["file"], page["file"])}"><span>Previous</span>{prev["title"]}</a>'
        if index + 1 < len(pages):
            nxt = pages[index + 1]
            pager += f'<a class="next" href="{relative(nxt["file"], page["file"])}"><span>Next</span>{nxt["title"]}</a>'
        document = (
            head(f'{page["title"]} - CurseStone docs', prefix, "docs/" + page["file"], page_description(page["body"]))
            + "<body>\n" + topbar(prefix, "docs")
            + f"""<details class="docs-menu"><summary>Docs menu<span>{page["title"]}</span></summary>
<div class="menu-in">{links}</div></details>
<div class="docs">
<nav class="sidebar" aria-label="Documentation"><div class="sidebar-in">{links}</div></nav>
<main class="doc"><p class="crumb">{page["section"]}</p><h1>{page["title"]}</h1>
{contents}
{content}
<div class="pager">{pager}</div>
</main>
</div>
""" + footer(prefix) + "</body>\n</html>\n")
        target = ROOT / "docs" / page["file"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(versioned(document))


def load_releases():
    """Releases from tools/releases-data.json, newest first. Written by tools/fetch_data.py."""
    source = ROOT / "tools" / "releases-data.json"
    if not source.exists():
        return []
    releases = json.loads(source.read_text())
    return sorted(releases, key=lambda release: release["publishedAt"], reverse=True)


def long_date(stamp):
    day = datetime.strptime(stamp[:10], "%Y-%m-%d")
    return f"{day.day} {day.strftime('%B %Y')}"


def size_label(size):
    return f"{size / 1048576:.1f} MB" if size >= 1048576 else f"{max(size // 1024, 1)} KB"


def write_releases(releases):
    shutil.rmtree(ROOT / "releases", ignore_errors=True)
    if not releases:
        return
    (ROOT / "releases").mkdir()
    items = "".join(
        f'<li><a href="{r["tag"]}/index.html"><h3>{html.escape(r["name"])}</h3>'
        f'<p>{long_date(r["publishedAt"])}{" · Pre-release" if r["prerelease"] else ""}</p></a></li>'
        for r in releases)
    listing = (head("Releases - CurseStone", "../", "releases/index.html",
                    f"Every published CurseStone release with notes and downloads. Latest: {releases[0]['name']}.")
               + "<body>\n" + topbar("../", "releases")
               + f"""<main class="home">
<div class="hero"><div class="hero-text"><h1>Releases</h1>
<p class="lead">Every published version of CurseStone, newest first.</p>
<div class="buttons"><a class="button primary" href="{REPO}/releases">Releases on GitHub</a></div></div></div>
<section><h2>All versions</h2><ul class="features releases">{items}</ul></section>
</main>
""" + footer("../") + "</body>\n</html>\n")
    (ROOT / "releases" / "index.html").write_text(versioned(listing))
    for release in releases:
        notes = re.sub(r"(?m)^(#{1,3}) ", lambda m: "#" + m.group(1) + " ", release["notes"] or "")
        body, _ = render(notes)
        rows = "".join(
            f'<tr><td><a href="{a["url"]}">{html.escape(a["name"])}</a></td><td>{size_label(a["size"])}</td>'
            f'<td>{a["downloads"]:,}</td></tr>' for a in release["assets"])
        downloads = (f'<section><h2>Downloads</h2><div class="table"><table><thead><tr><th>File</th><th>Size</th>'
                     f'<th>Downloads</th></tr></thead><tbody>{rows}</tbody></table></div></section>') if rows else ""
        badge = '<span class="badge">Pre-release</span>' if release["prerelease"] else ""
        title = html.escape(release["name"])
        description = page_description(notes) if notes.strip() else f"CurseStone {release['name']}."
        page = (head(f'{release["name"]} - CurseStone releases', "../../", f'releases/{release["tag"]}/index.html', description)
                + "<body>\n" + topbar("../../", "releases")
                + f"""<main class="home">
<div class="hero"><div class="hero-text"><h1>{title}</h1>
<p class="lead">Published on {long_date(release["publishedAt"])} {badge}</p>
<div class="buttons"><a class="button primary" href="{release["url"]}">View on GitHub</a>
<a class="button" href="../index.html">All releases</a></div></div></div>
<section><h2>Notes</h2>{body or "<p>No notes.</p>"}</section>
{downloads}
</main>
""" + footer("../../") + "</body>\n</html>\n")
        folder = ROOT / "releases" / release["tag"]
        folder.mkdir()
        (folder / "index.html").write_text(versioned(page))


def write_404():
    document = (head("Page not found - CurseStone", BASE, "404.html", robots="noindex")
                + "<body>\n" + topbar(BASE, "") + """<main class="home">
<div class="hero"><div class="hero-text"><h1>Page not found</h1>
<p class="lead">This page does not exist. Go back to the home page, the documentation or the releases.</p>
<div class="buttons"><a class="button primary" href="%s">Home</a><a class="button" href="%sdocs/">Docs</a>
<a class="button" href="%sreleases/">Releases</a></div></div></div>
</main>
""" % (BASE, BASE, BASE) + footer(BASE) + "</body>\n</html>\n")
    (ROOT / "404.html").write_text(versioned(document))


def write_discord():
    """A short /discord address that forwards to the invite."""
    folder = ROOT / "discord"
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>CurseStone Discord</title>
<link rel="canonical" href="{DISCORD}">
<meta http-equiv="refresh" content="0; url={DISCORD}">
<meta name="robots" content="noindex">
</head>
<body>
<p><a href="{DISCORD}">Join the CurseStone Discord</a></p>
</body>
</html>
""")


def write_search_files(pages, releases):
    """sitemap.xml lists every public page once, at its canonical address; robots.txt points to it."""
    entries = [("", None), ("docs/index.html", None), *(("docs/" + p["file"], None) for p in pages),
               ("releases/index.html", releases[0]["publishedAt"][:10] if releases else None),
               *((f'releases/{r["tag"]}/index.html', r["publishedAt"][:10]) for r in releases)]
    seen = {}
    for path, modified in entries:
        seen.setdefault(SITE + address(path), modified)
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in sorted(seen):
        node = ET.SubElement(sitemap, "url")
        ET.SubElement(node, "loc").text = url
        if seen[url]:
            ET.SubElement(node, "lastmod").text = seen[url]
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(ROOT / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")


def main():
    pages = load_pages()
    releases = load_releases()
    write_home()
    write_docs(pages)
    write_releases(releases)
    write_404()
    write_discord()
    write_search_files(pages, releases)
    print(f"Built index.html, {len(pages)} docs pages and {len(releases)} releases for {SITE}")


if __name__ == "__main__":
    main()
