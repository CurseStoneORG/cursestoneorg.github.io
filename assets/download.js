// Points the download button at the release archive for the visitor's system and shows the download count.
// Both come from data.json, which tools/fetch_data.py writes from the GitHub API. Without it the button
// keeps linking to the releases page.
(function () {
    const PLATFORMS = [
        {label: "Android", suffix: /-android-arm64(\.zip)?$/},
        {label: "Windows", suffix: /-windows-x86_64(\.zip)?$/},
        {label: "Linux", suffix: /-linux-x86_64(\.zip)?$/}
    ];

    function detectPlatform() {
        const agent = navigator.userAgent;
        // Android reports Linux as well, so it is checked first.
        if (/Android/.test(agent))
            return "Android";
        if (/Windows/.test(agent))
            return "Windows";
        if (/Linux/.test(agent) && !/Macintosh/.test(agent))
            return "Linux";
        return null;
    }

    fetch("data.json", {cache: "no-cache"})
        .then((response) => response.ok ? response.json() : null)
        .then((data) => {
            if (!data)
                return;

            if (typeof data.downloads === "number" && data.downloads > 0) {
                const item = document.getElementById("downloads");
                item.querySelector("b").textContent = data.downloads.toLocaleString("en-US");
                item.hidden = false;
            }

            const platform = PLATFORMS.find((entry) => entry.label === detectPlatform());
            const release = data.release;
            if (!platform || !release || !Array.isArray(release.assets))
                return;
            const asset = release.assets.find((candidate) => platform.suffix.test(candidate.name));
            if (!asset)
                return;
            const button = document.getElementById("download");
            button.href = asset.browser_download_url;
            button.textContent = "Download for " + platform.label;
            button.title = release.tag_name;
        })
        .catch(() => {});
})();
