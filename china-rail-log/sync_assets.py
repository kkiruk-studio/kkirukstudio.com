#!/usr/bin/env python3
"""Refresh assets/ from the app repo: icon + phone screenshots.

    python3 sync_assets.py <screenshot folder>

Files are named by role (shot-line / shot-stats / shot-stamps), so swapping in
the App Store screenshots only means pointing SHOTS at the new file names and
re-running; the HTML does not change. Uses macOS `sips` only.
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
ICON = ROOT.parents[1] / "CnraillogApp/Resources/Assets.xcassets/AppIcon.appiconset/icon-1024.png"

# role -> source file name; {lang} is the prefix used by the source folder
SHOTS = {
    "shot-stats": "{lang}-07-stats.png",
    "shot-line": "{lang}-05-jinghu-detail.png",
    "shot-stamps": "{lang}-06-stamps.png",
}
# assets/shots/<folder> -> source prefix
LANGS = {"zh-hans": "zh-Hans", "en": "en", "ja": "ja", "ko": "ko", "zh-hant": "zh-Hant"}
HEIGHT = 1304


def sips(*args):
    subprocess.run(["sips", *map(str, args)], check=True, stdout=subprocess.DEVNULL)


src = pathlib.Path(sys.argv[1]).expanduser()
for size in (180, 512):
    sips("-Z", size, ICON, "--out", ROOT / f"assets/icon-{size}.png")
for folder, lang in LANGS.items():
    out = ROOT / "assets/shots" / folder
    out.mkdir(parents=True, exist_ok=True)
    for role, name in SHOTS.items():
        sips("-s", "format", "jpeg", "-s", "formatOptions", 82, "-Z", HEIGHT,
             src / name.format(lang=lang), "--out", out / f"{role}.jpg")
