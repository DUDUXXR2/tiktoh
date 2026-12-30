import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
START = "<!-- BEGIN RELEASE DOWNLOADS -->"
END = "<!-- END RELEASE DOWNLOADS -->"
TIKTOH = "DUDUXXR2/tiktoh"
QUIET = "thx853068675-dev/QSStore"
AUTO = "likuai2010/auto-installer"
HOKIT = "yabi-zzh/HoKit"

def api(repo, endpoint):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "TikToh-release-links"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and repo.lower() == TIKTOH.lower():
        headers["Authorization"] = "Bearer " + token
    with urlopen(Request(f"https://api.github.com/repos/{repo}/{endpoint}", headers=headers),
                 timeout=30) as response:
        return json.load(response)

def asset(repo, release, pattern):
    for item in release.get("assets", []):
        name = item.get("name", "")
        url = item.get("browser_download_url", "")
        parts = urlsplit(url)
        if (item.get("state") == "uploaded" and item.get("size", 0) > 0
                and re.fullmatch(pattern, name, re.I)
                and re.fullmatch(r"[\w.+-]+", name, re.ASCII)
                and parts.scheme == "https" and parts.netloc == "github.com"
                and parts.path.lower().startswith(f"/{repo.lower()}/releases/download/")
                and not parts.query and not parts.fragment
                and not any(c in url for c in " ()[]<>|\r\n")):
            return f"[{name}]({url})"
    return None

def cell(repo, release, pattern):
    return asset(repo, release, pattern) or f"[最新 Release](https://github.com/{repo}/releases/latest)（暂无匹配安装包）"

def android_cell(latest):
    pattern = r".*android.*\.apk"
    if found := asset(AUTO, latest, pattern):
        return found
    for page in range(1, 6):
        releases = api(AUTO, f"releases?per_page=100&page={page}")
        for release in releases:
            if not release.get("draft") and not release.get("prerelease"):
                if found := asset(AUTO, release, pattern):
                    return found
        if len(releases) < 100:
            break
    return f"[历史 Releases](https://github.com/{AUTO}/releases)（暂无匹配 APK）"

def render():
    t, q, a, h = (api(repo, "releases/latest") for repo in (TIKTOH, QUIET, AUTO, HOKIT))
    rows = [
        ("TikToh", "HarmonyOS", cell(TIKTOH, t, r"TikToh-[\w.+-]+-unsigned\.(?:app\.hap|hap|app)")),
        ("轻启商店", "HarmonyOS", cell(QUIET, q, r"quietstart-installer-[\w.+-]+-unsigned\.hap")),
        ("小白调试助手", "Windows", cell(AUTO, a, r"hap_instal+er-windows-[\w.+-]+\.zip")),
        ("小白调试助手", "macOS", cell(AUTO, a, r"hap_instal+er-mac-[\w.+-]+\.zip")),
        ("小白调试助手", "Android（最近有 APK 的稳定版本）", android_cell(a)),
        ("HoKit", "Windows x64", cell(HOKIT, h, r"HoKit-win-x64-[\w.+-]+\.exe")),
        ("HoKit", "macOS Apple 芯片（arm64）", cell(HOKIT, h, r"HoKit-mac-arm64-[\w.+-]+\.dmg")),
        ("HoKit", "macOS Intel（x64）", cell(HOKIT, h, r"HoKit-mac-x64-[\w.+-]+\.dmg")),
        ("HoKit", "Linux x86_64（AppImage）", cell(HOKIT, h, r"HoKit-linux-x86_64-[\w.+-]+\.AppImage")),
        ("HoKit", "Linux amd64（Debian/Ubuntu）", cell(HOKIT, h, r"HoKit-linux-amd64-[\w.+-]+\.deb")),
    ]
    return "\n".join(["| 软件 | 平台 | 最新下载直链 |", "| --- | --- | --- |"]
                     + ["| " + " | ".join(row) + " |" for row in rows])

def main():
    path = ROOT / "README.md"
    content = path.read_text(encoding="utf-8")
    if content.count(START) != 1 or content.count(END) != 1:
        raise ValueError("README 必须有唯一的下载表标记")
    before, remainder = content.split(START)
    _, after = remainder.split(END)
    updated = before + START + "\n\n" + render() + "\n\n" + END + after
    if updated != content:
        path.write_text(updated, encoding="utf-8", newline="\n")
        print("Updated release download table.")
    else:
        print("Download table is up to date.")

if __name__ == "__main__":
    main()
