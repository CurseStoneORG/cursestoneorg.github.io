// Download pickers on the home page: one for the server, one for the plugin SDK.
// Both are built from data.json, which tools/fetch_data.py writes from the GitHub API. Release files are matched
// by their platform suffix (for example "-linux-x86_64.zip"); a file with "sdk" in its name belongs to the SDK.
// Without data.json the server button links to the releases page and the SDK button to the sdk folder.
(function () {
    const SDK_FOLDER = "https://github.com/CurseStoneORG/CurseStone/tree/stable/sdk";
    const PLATFORMS = [
        {key: "linux-x86_64", os: "linux", label: "Linux", arch: "x86_64"},
        {key: "linux-arm64", os: "linux", label: "Linux", arch: "ARM64"},
        {key: "windows-x86_64", os: "windows", label: "Windows", arch: "x86_64"},
        {key: "android-arm64", os: "android", label: "Android", arch: "ARM64"}
    ];

    function detectPlatform() {
        const agent = navigator.userAgent;
        // Android reports Linux as well, so it is checked first.
        if (/Android/.test(agent))
            return "android-arm64";
        if (/Windows/.test(agent))
            return "windows-x86_64";
        if (/Linux/.test(agent) && !/Macintosh/.test(agent))
            return /aarch64|arm/i.test(agent) ? "linux-arm64" : "linux-x86_64";
        return null;
    }

    function findAsset(release, platform, sdk) {
        if (!release || !Array.isArray(release.assets))
            return null;
        const suffix = new RegExp("-" + platform.key + "(\\.zip)?$");
        return release.assets.find((asset) => suffix.test(asset.name) && /sdk/i.test(asset.name) === sdk) || null;
    }

    // A picker is a group of radio buttons, one per platform, that points a button at the chosen file.
    function picker(config) {
        const group = document.getElementById(config.options);
        const button = document.getElementById(config.button);
        const detected = detectPlatform();
        let current = config.platforms.find((p) => p.key === detected) || config.platforms[0];

        function show() {
            for (const option of group.children)
                option.setAttribute("aria-checked", String(option.dataset.key === current.key));
            const asset = config.assets[current.key];
            button.href = asset ? asset.browser_download_url : config.fallback;
            button.textContent = config.text(current, asset);
        }

        group.textContent = "";
        for (const platform of config.platforms) {
            const option = document.createElement("button");
            option.type = "button";
            option.className = "option";
            option.setAttribute("role", "radio");
            option.dataset.key = platform.key;
            const icon = document.createElement("span");
            icon.className = "os-icon";
            // A url() inside a custom property resolves against the stylesheet, so the address is made absolute here.
            icon.style.setProperty("--icon", "url(" + new URL("assets/os/" + platform.os + ".svg", document.baseURI).href + ")");
            const name = document.createElement("span");
            name.textContent = platform.label;
            const arch = document.createElement("small");
            arch.textContent = platform.arch;
            name.append(arch);
            option.append(icon, name);
            option.addEventListener("click", () => {
                current = platform;
                show();
            });
            group.append(option);
        }
        show();
    }

    function setup(release) {
        const assets = (sdk) => Object.fromEntries(PLATFORMS.map((p) => [p.key, findAsset(release, p, sdk)]));
        const server = assets(false);
        const sdk = assets(true);
        const available = (found) => {
            const list = PLATFORMS.filter((p) => found[p.key]);
            return list.length ? list : PLATFORMS;
        };

        if (release)
            document.getElementById("server-version").textContent = release.tag_name;
        picker({
            options: "server-options", button: "download", platforms: available(server), assets: server,
            fallback: "https://github.com/CurseStoneORG/CurseStone/releases/latest",
            text: (p, asset) => asset ? "Download for " + p.label + " " + p.arch : "Download"
        });
        picker({
            options: "sdk-options", button: "sdk", platforms: available(sdk), assets: sdk, fallback: SDK_FOLDER,
            text: (p, asset) => asset ? "Download SDK for " + p.label : "Get the SDK"
        });
    }

    setup(null);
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
            if (data.release)
                setup(data.release);
        })
        .catch(() => {});
})();
