#!/usr/bin/env python3
"""앱 랜딩에 연결된 SoftwareApplication/WebPage JSON-LD 주입 (멱등).

왜: 2026-08-10 진단에서 135 페이지 중 구조화 데이터가 0개로 확인됐다.
    웹 검색 리치결과 + AI 모델이 앱을 인용할 때의 근거 양쪽에 쓰인다.

원칙 — 날조 금지:
  - name/description/url 은 **페이지에 이미 있는 title·description·canonical 에서 읽는다**.
    새 카피를 만들지 않는다.
  - aggregateRating 은 넣지 않는다. 평점·리뷰수는 시간에 따라 변하고, 구조화 데이터에
    박아두면 곧 사실과 어긋난다. 가시 카피의 소셜프루프로 충분.
  - offers(가격)도 넣지 않는다. 앱별·지역별로 다르고 검증 없이 넣으면 허위가 된다.

⚠️ 각 앱 build.py 재생성 후에는 이 스크립트를 다시 돌려야 한다
   (canonical 이 재생성 때 사라지던 것과 같은 함정 — website.md 참조).

Usage:
  python3 gen/gen_jsonld.py          # 주입/갱신
  python3 gen/gen_jsonld.py --check  # 미주입 페이지만 보고 (파일 수정 안 함)
"""
import json, pathlib, re, sys
from html import unescape
from urllib.parse import urljoin

ROOT = pathlib.Path(__file__).resolve().parent.parent
BEGIN, END = "<!-- jsonld:app:begin -->", "<!-- jsonld:app:end -->"

# dir → (App Store id, Play package|None, schema.org applicationCategory)
APPS = {
    "thanyesterday":  ("6761168631", None, "UtilitiesApplication"),
    "pinclip":        ("6761982511", "com.app.kkiruk.pinclip", "ProductivityApplication"),
    "sidefeed":       ("6762836653", None, "EntertainmentApplication"),
    "talkmemo":       ("6764329223", None, "ProductivityApplication"),
    "honestcamera":   ("6766827649", "com.app.kkiruk.honestcamera", "MultimediaApplication"),
    "cats-cute":      ("1395888987", "com.game.kkiruk.myadorablecats", "GameApplication"),
    "cats-pop":       ("1556403381", "com.game.kkiruk.catsarepop", "GameApplication"),
    "locallink":      ("6767477190", "com.app.kkiruk.findlocal", "TravelApplication"),
    "runnote":        ("6787010935", None, "HealthApplication"),
    "deskbreath":     ("6786591689", "com.app.kkiruk.deskbreath", "HealthApplication"),
    "tetsulog":       ("6787012765", None, "TravelApplication"),
    "raillog":        ("6794330967", None, "TravelApplication"),
    "nyc-subway-log": ("6795853224", None, "TravelApplication"),
    "taiwan-rail-log": ("6816993501", None, "TravelApplication"),
    "palette2048":    ("6767449110", "com.game.kkiruk.palette2048", "GameApplication"),
    "quote2048":      ("6788598686", "com.game.kkiruk.quote2048", "GameApplication"),
    "salarycharm":    ("6785930647", "com.app.kkiruk.salarycharm", "EntertainmentApplication"),
    "newsmaker":      ("6787015246", "com.app.kkiruk.anygoodnews", "EntertainmentApplication"),
    "everykeep":      ("6781988992", "com.app.kkiruk.everykeep", "UtilitiesApplication"),
    "cuttogether":    ("6802893677", "com.app.kkiruk.cuttogether", "MultimediaApplication"),
    "capbox":         ("6816986062", None, "UtilitiesApplication"),
    "stationlog":     ("6850967941", None, "TravelApplication"),
    "bahnlog":        ("6850967964", None, "TravelApplication"),
    "china-rail-log": ("6850561909", None, "TravelApplication"),
}

SITE = "https://www.kkirukstudio.com/"
ORG_ID = SITE + "#organization"
WEBSITE_ID = SITE + "#website"
PUBLISHER = {
    "@type": "Organization",
    "@id": ORG_ID,
    "name": "kkiruk studio",
    "url": SITE,
}

# 자기 build.py 가 이미 더 정확한 블록을 생성하는 앱 — 여기서 건드리면 오히려 후퇴한다.
# deskbreath: 맥/iOS 양 플랫폼 앱이라 operatingSystem 에 macOS 가 반드시 들어가야 하고,
#             featureList·검증된 offers·alternateName 까지 build.py 가 로케일별로 생성한다.
#             이 스크립트가 덮으면 operatingSystem 이 "iOS" 로 되돌아간다 (2026-08-25).
BUILD_OWNED = {"deskbreath"}


def _meta(html, pattern):
    m = re.search(pattern, html, re.I)
    return unescape(m.group(1).strip()) if m else None


def build(html, ios_id, play_id, category):
    title = _meta(html, r"<title>(.*?)</title>")
    desc = _meta(html, r'<meta\s+name="description"\s+content="(.*?)"')
    canon = _meta(html, r'<link\s+rel="canonical"\s+href="(.*?)"')
    lang = _meta(html, r'<html\s+[^>]*lang="(.*?)"')
    image = _meta(html, r'<link\s+rel="icon"[^>]*href="(.*?)"')
    if not (title and canon):
        return None
    # "everykeep — 소모품 교체·관리 알림" → 앱 이름만
    name = re.split(r"\s+[—–|:]\s+", title)[0].strip()
    # 철도 3앱 제목은 "Stationlog: …" · "铁迹 - …｜…" 형식이라 브랜드만 자른다
    if ios_id in ("6850967941", "6850967964", "6850561909"):
        name = re.split(r":\s+|\s+-\s+|｜", title)[0].strip()
    stores = [f"https://apps.apple.com/app/id{ios_id}"]
    os_list = ["iOS"]
    if ios_id == "6764329223":
        os_list.append("watchOS")
    if play_id:
        stores.append(f"https://play.google.com/store/apps/details?id={play_id}")
        os_list.append("Android")
    app_id = SITE + "#app-" + ios_id
    page_id = canon + "#webpage"
    app = {
        "@type": "SoftwareApplication",
        "@id": app_id,
        "name": name,
        "url": canon,
        "applicationCategory": category,
        "operatingSystem": ", ".join(os_list),
        "publisher": {"@id": ORG_ID},
        "sameAs": stores,
        "installUrl": stores[0],
        "mainEntityOfPage": {"@id": page_id},
    }
    if desc:
        app["description"] = desc
    if lang:
        app["inLanguage"] = lang
    if image:
        app["image"] = urljoin(canon, image)
    page = {
        "@type": "WebPage",
        "@id": page_id,
        "url": canon,
        "name": title,
        "isPartOf": {"@id": WEBSITE_ID},
        "about": {"@id": app_id},
        "mainEntity": {"@id": app_id},
        "publisher": {"@id": ORG_ID},
    }
    if desc:
        page["description"] = desc
    if lang:
        page["inLanguage"] = lang
    data = {
        "@context": "https://schema.org",
        "@graph": [
            PUBLISHER,
            {
                "@type": "WebSite",
                "@id": WEBSITE_ID,
                "url": SITE,
                "name": "kkiruk studio",
                "publisher": {"@id": ORG_ID},
            },
            page,
            app,
        ],
    }
    return (BEGIN + '\n<script type="application/ld+json">\n'
            + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            + "\n</script>\n" + END + "\n")


def pages(d):
    base = ROOT / d
    for p in sorted(list(base.glob("*.html")) + list(base.glob("*/index.html"))):
        if "drafts" in p.parts or p.name in {"og.html", "og-src.html"}:
            continue
        # 자체 생성기가 구조화 데이터를 소유하는 하위 페이지 (예: palette2048/play/build.py 의
        # 웹 퍼즐·팔레트 페이지) — 앱 랜딩용 SoftwareApplication/product-facts 주입 대상 아님.
        if "<!-- seo:build-owned" in p.read_text(encoding="utf-8")[:2000]:
            continue
        yield p


def main(check_only=False):
    injected = missing = skipped = 0
    for d, (ios_id, play_id, cat) in APPS.items():
        if d in BUILD_OWNED:
            print(f"  ⏭  {d} — 자체 build.py 가 생성함(더 정확), 건너뜀")
            skipped += 1
            continue
        if not (ROOT / d).is_dir():
            print(f"  ⚠️  디렉토리 없음: {d}")
            continue
        for p in pages(d):
            html = p.read_text(encoding="utf-8")
            if re.search(r'http-equiv=[\"\x27]refresh', html, re.I):
                skipped += 1          # 리다이렉트 스텁
                continue
            block = build(html, ios_id, play_id, cat)
            if block is None:
                print(f"  ⚠️  title/canonical 없음, 건너뜀: {p.relative_to(ROOT)}")
                skipped += 1
                continue
            if check_only:
                if BEGIN not in html:
                    missing += 1
                    print(f"  미주입: {p.relative_to(ROOT)}")
                continue
            # 멱등: 기존 블록 제거 후 </head> 앞에 삽입
            html = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?",
                          "", html, flags=re.S)
            if "</head>" not in html:
                print(f"  ⚠️  </head> 없음: {p.relative_to(ROOT)}")
                skipped += 1
                continue
            html = html.replace("</head>", block + "</head>", 1)
            if p.read_text(encoding="utf-8") != html:
                p.write_text(html, encoding="utf-8")
            injected += 1
    if check_only:
        print(f"\n미주입 {missing}개 · 대상외 {skipped}개")
    else:
        print(f"\n✅ 주입 {injected}개 · 대상외 {skipped}개")


if __name__ == "__main__":
    main(check_only="--check" in sys.argv)
