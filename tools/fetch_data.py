#!/usr/bin/env python3
"""Reads the CurseStone releases from the GitHub API and writes two files.

    python3 tools/fetch_data.py

    data.json                  latest release and download count, read by assets/download.js to point the
                               download button at the archive for the visitor's system
    tools/releases-data.json   every release, read by build.py to generate the releases pages

Without data.json the download button keeps linking to the releases page. Set GITHUB_TOKEN (or GH_TOKEN) to avoid
the anonymous API rate limit.
"""
import json
import os
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPOSITORY = "CurseStoneORG/CurseStone"


def request(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "cursestone-site"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def main():
    releases = request(f"https://api.github.com/repos/{REPOSITORY}/releases?per_page=100")
    published = [r for r in releases if not r["draft"]]
    # The project ships betas, so the newest published release is the one to download.
    latest = max(published, key=lambda r: r["published_at"], default=None)
    data = {
        "release": None if latest is None else {
            "tag_name": latest["tag_name"],
            "published_at": latest["published_at"],
            "html_url": latest["html_url"],
            "assets": [{"name": a["name"], "browser_download_url": a["browser_download_url"]}
                       for a in latest["assets"]],
        },
        "downloads": sum(a["download_count"] for r in published for a in r["assets"]),
    }
    snapshot = [{
        "tag": r["tag_name"],
        "name": r["name"] or r["tag_name"],
        "url": r["html_url"],
        "publishedAt": r["published_at"] or r["created_at"],
        "prerelease": bool(r["prerelease"]),
        "notes": r["body"] or "",
        "assets": [{"name": a["name"], "size": a["size"], "downloads": a["download_count"],
                    "url": a["browser_download_url"]} for a in r["assets"]],
    } for r in published]
    (ROOT / "tools" / "releases-data.json").write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n")
    (ROOT / "data.json").write_text(json.dumps(data, indent=2) + "\n")
    print("Wrote data.json" + (f" for {latest['tag_name']}" if latest else " (no releases yet)"))


if __name__ == "__main__":
    main()
