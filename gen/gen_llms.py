#!/usr/bin/env python3
"""llms.txt (llmstxt.org 형식) 생성 (멱등). URL·스토어 링크는 실제 페이지에서 읽는다."""
import json
import pathlib
import re
import sys
from html import unescape

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gen"))
from gen_jsonld import APPS, pages
from refresh_seo import SUMMARIES

RAIL = {"tetsulog", "raillog", "nyc-subway-log", "taiwan-rail-log", "stationlog", "bahnlog", "china-rail-log"}
HOMES = (("en.html", "English"), ("index.html", "Korean"), ("ja.html", "Japanese"),
         ("zh-hans.html", "Simplified Chinese"), ("zh-hant.html", "Traditional Chinese"))


def find(html, pattern):
    m = re.search(pattern, html, re.I | re.S)
    return unescape(m[1].strip()) if m else None


def canonical(html):
    return find(html, r'<link\s+rel="canonical"\s+href="([^"]+)"')


def app_line(slug):
    found = []
    for p in pages(slug):
        html = p.read_text(encoding="utf-8")
        if re.search(r'http-equiv=["\x27]refresh', html, re.I):
            continue
        lang = (find(html, r'<html[^>]*lang="([^"]+)"') or "").lower()
        found.append((lang.split("-")[0], p, html))
    english = [f for f in found if f[0] == "en"]
    default = [f for f in found if f[1] == ROOT / slug / "index.html"]
    _, _, html = (english or default)[0]
    app = None
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        obj = json.loads(raw)
        app = app or next((n for n in obj.get("@graph", [obj]) if n.get("@type") == "SoftwareApplication"), None)
    summary = SUMMARIES[slug][2]
    # 영문 이름: 영어 요약 첫머리의 앱 이름 (SUMMARIES 의 이름은 한국어/현지어일 수 있다)
    name = ENGLISH_NAMES.get(slug, SUMMARIES[slug][0])
    urls = app.get("sameAs") or [app["installUrl"]]
    stores = []
    for label, host in (("App Store", "apps.apple.com/"), ("Google Play", "play.google.com/")):
        url = next((u for u in urls if host in u), None)
        if url:
            stores.append(f"{label}: {url}")
    return f"- [{name}]({canonical(html)}): {summary} — {', '.join(stores)}"


ENGLISH_NAMES = {
    "thanyesterday": "Than Yesterday",
    "talkmemo": "Talk Memo",
    "cats-cute": "Cats are Cute",
    "cats-pop": "Cats are Cute: Pop Time!",
    "locallink": "Local Link",
    "tetsulog": "Tetsulog",
    "raillog": "Raillog",
    "taiwan-rail-log": "Taiwan Rail Log",
    "quote2048": "Quote 2048",
    "salarycharm": "Salary Charm",
    "newsmaker": "NewsMaker",
    "china-rail-log": "China Rail Log",
}


def main():
    intro = find((ROOT / "en.html").read_text(encoding="utf-8"), r'<meta\s+name="description"\s+content="([^"]*)"')
    groups = {"Games": [], "Apps": [], "Rail trip log apps": []}
    for slug, (_, _, category) in APPS.items():
        key = "Games" if category == "GameApplication" else "Rail trip log apps" if slug in RAIL else "Apps"
        groups[key].append(app_line(slug))
    out = ["# kkiruk studio", "",
           f"> {intro} Founded in 2016. Contact: kkirukstudio.help@gmail.com", "",
           'Each app page has an "About this app" section near the bottom with its platforms and official '
           "download links. Pages are available in several languages, including Korean (ko), English (en), "
           "Japanese (ja), Simplified Chinese (zh-Hans) and Traditional Chinese (zh-Hant); "
           "not every app has every language.", ""]
    for title, lines in groups.items():
        out += [f"## {title}", ""] + lines + [""]
    out += ["## Studio", ""]
    for filename, language in HOMES:
        url = canonical((ROOT / filename).read_text(encoding="utf-8"))
        out.append(f"- [kkiruk studio home ({language})]({url})")
    ten = ROOT / "10years" / "en.html"
    if ten.is_file():
        html = ten.read_text(encoding="utf-8")
        out.append(f"- [10 years]({canonical(html)}): {find(html, r'<title>(.*?)</title>')}")
    out.append("- [Sitemap](https://www.kkirukstudio.com/sitemap.xml)")
    text = "\n".join(out) + "\n"
    path = ROOT / "llms.txt"
    if not path.is_file() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")
    print(f"llms.txt — 앱 {sum(map(len, groups.values()))}개")


if __name__ == "__main__":
    main()
