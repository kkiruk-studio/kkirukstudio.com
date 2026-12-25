#!/usr/bin/env python3
"""「우리 집 교체·청소 주기 총정리」(ko/cycle/index.html) 생성기.

Usage: python3 everykeep/build_cycles.py
Input : DATA (everykeep 앱 저장소의 care-cycles.json, 읽기 전용)
Output: ./ko/cycle/index.html — 직접 수정하지 말고 이 스크립트를 고쳐 다시 생성한다.

confidence 가 high·medium 인 품목만 싣는다. 스토어 URL·SVG 는 build.py 에서 읽어 온다
(build.py 는 import 하면 전 로케일을 다시 생성하므로 실행하지 않고 상수만 파싱).
"""
import ast
import json
import pathlib
from html import escape

ROOT = pathlib.Path(__file__).parent
DATA = pathlib.Path("/Users/kkiruk_yoon/everykeep/data/care-cycles.json")
OUT = ROOT / "ko" / "cycle" / "index.html"

SITE = "https://www.kkirukstudio.com/everykeep/"
URL = SITE + "ko/cycle/"
OG_IMAGE = SITE + "og.png"
TITLE = "교체 주기 총정리 — 칫솔부터 에어컨 필터까지 한눈에 | everykeep"
DESC = "칫솔·수세미 교체 주기, 에어컨·공기청정기 필터 교체 주기, 가습기·세탁기 청소 주기를 출처와 함께 한 표로 정리했어요."
REL = "../../"

# (데이터의 room, 섹션 제목, 앵커)
ROOMS = [
    ("욕실", "욕실", "bath"),
    ("주방", "주방", "kitchen"),
    ("침실", "침실", "bedroom"),
    ("거실·가전", "거실·가전", "living"),
    ("세탁", "세탁", "laundry"),
    ("자동차", "자동차", "car"),
    ("기타", "기타", "etc"),
]

# (제목, 보충 설명, recommended_days 상한)
BUCKETS = [
    ("매주", "2주 이내, 더 자주 하는 것 포함", 14),
    ("매달", "1~2개월", 60),
    ("3개월", "", 179),
    ("6개월~1년", "", 365),
    ("그 이상", "", None),
]

# 출처는 기본적으로 앞에서부터 발행처가 겹치지 않게 2개. 아래 품목은 앞 2개만으로는
# 표의 주기 범위가 뒷받침되지 않아 sources 의 index 를 직접 고른다.
SOURCE_PICK = {
    "aircon-filter-cleaning": (0, 2),  # 4주
    "air-purifier-hepa": (0, 2),       # 6개월
    "humidifier-cleaning": (0, 1),     # 1주
    "car-cabin-filter": (0, 2),        # 15,000km
}


def build_constants(*names):
    tree = ast.parse((ROOT / "build.py").read_text(encoding="utf-8"))
    found = {
        node.targets[0].id: ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in names
    }
    return [found[n] for n in names]


APP_STORE_URL, APPLE_SVG, PLAY_URL, PLAY_SVG = build_constants(
    "APP_STORE_URL", "APPLE_SVG", "PLAY_URL", "PLAY_SVG")


def cta(suffix):
    return f"""<p class="pitch"><strong>이 주기, 외우지 않아도 돼요.</strong> everykeep 이 날짜를 대신 기억하고 알려드려요. 무료, 광고 없음.</p>
<div class="cta">
<a class="store-badge" id="storeLink{suffix}" href="{APP_STORE_URL}" aria-label="App Store의 everykeep">{APPLE_SVG}<span class="txt"><small>다운로드는</small><strong>App Store</strong></span></a>
<a class="store-badge" id="storeLinkPlay{suffix}" href="{PLAY_URL}" aria-label="Google Play의 everykeep">{PLAY_SVG}<span class="txt"><small>다운로드는</small><strong>Google Play</strong></span></a>
</div>"""


def source_links(item):
    sources = item["sources"]
    if item["id"] in SOURCE_PICK:
        picked = [sources[i] for i in SOURCE_PICK[item["id"]]]
    else:
        by_publisher = {}
        for s in sources:
            by_publisher.setdefault(s["publisher"], s)
        picked = list(by_publisher.values())[:2]
    return "".join(
        f'<li><a href="{escape(s["url"])}" target="_blank" rel="noopener nofollow">{escape(s["publisher"])}'
        f'<span class="sr"> ({escape(item["name_ko"])} 출처, 새 탭)</span></a></li>'
        for s in picked
    )


def row(item):
    variance = f'<span class="variance">{escape(item["variance_ko"])}</span>' if item.get("variance_ko") else ""
    # 제휴 가입 후: item["repurchasable"] 인 행은 여기서 item["shop_query_ko"] 로 구매 링크를 만들어
    # 품목 칸(variance 아래)에 넣는다. 지금은 쇼핑 링크를 넣지 않는다.
    return f"""<tr role="row">
<th scope="row" role="rowheader" class="c-name"><span class="name">{escape(item["name_ko"])}</span>{variance}</th>
<td role="cell" class="c-action">{escape(item["action"])}</td>
<td role="cell" class="c-cycle">{escape(item["cycle_text_ko"])}</td>
<td role="cell" class="c-why">{escape(item["why_ko"])}</td>
<td role="cell" class="c-src"><span class="label" aria-hidden="true">출처</span><ul>{source_links(item)}</ul></td>
</tr>"""


def room_section(title, anchor, items):
    heads = "".join(f'<th scope="col" role="columnheader">{h}</th>' for h in ("품목", "할 일", "주기", "이유", "출처"))
    rows = "\n".join(row(i) for i in items)
    return f"""<section class="room" id="{anchor}" aria-labelledby="{anchor}-h">
<h2 id="{anchor}-h">{title}</h2>
<table role="table">
<caption class="sr">{title} 교체·청소 주기</caption>
<colgroup><col style="width:28%"><col style="width:8%"><col style="width:14%"><col style="width:30%"><col style="width:20%"></colgroup>
<thead role="rowgroup"><tr role="row">{heads}</tr></thead>
<tbody role="rowgroup">
{rows}
</tbody>
</table>
</section>"""


def summary(items):
    cards, low = [], 0
    for title, note, high in BUCKETS:
        names = [i["name_ko"] for i in sorted(items, key=lambda i: i["recommended_days"])
                 if i["recommended_days"] > low and (high is None or i["recommended_days"] <= high)]
        low = high
        if names:
            small = f"<small>{note}</small>" if note else ""
            lis = "".join(f"<li>{escape(n)}</li>" for n in names)
            cards.append(f'<div class="bucket"><h3>{title}{small}</h3><ul>{lis}</ul></div>')
    return "".join(cards)


def json_ld(items):
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "우리 집 교체·청소 주기 총정리",
        "url": URL,
        "numberOfItems": len(items),
        "itemListElement": [
            {"@type": "ListItem", "position": n, "name": i["name_ko"],
             "description": f'{i["action"]} 주기: {i["cycle_text_ko"]}'}
            for n, i in enumerate(items, 1)
        ],
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


STYLE = """
body{font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Segoe UI",sans-serif;word-break:keep-all;overflow-wrap:anywhere}
/* 본문 글자가 많은 페이지라 랜딩 토큰보다 진한 톤으로 대비 확보 */
:root{--ink2:#5f563f;--green-text:#12611f}
.sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
a:focus-visible{outline:3px solid var(--ink);outline-offset:3px;border-radius:4px}
.hero a:focus-visible,.final a:focus-visible,footer a:focus-visible{outline-color:#fff}
.hero,.final{background-image:linear-gradient(165deg,#19802f,#12611f)}
.hero .wrap{padding-top:44px;padding-bottom:44px}
.hero h1{margin-top:0;font-size:clamp(30px,5vw,52px)}
.hero .sub{margin-top:18px;color:#fff}
.pitch{margin-top:28px;max-width:40em}
.pitch strong{display:block;font-size:19px}
.hero .cta{margin:16px 0 0}
.final .pitch{margin:0 auto}
.final .cta{margin-top:18px}
section.overview{padding:40px 0 8px}
.overview h2,.room h2{margin:0 0 16px}
.toc{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0 0 40px}
.toc a{display:inline-block;padding:9px 16px;border:1.5px dashed var(--rule-dash);border-radius:99px;background:var(--paper);font-weight:800;font-size:14px;text-decoration:none}
.buckets{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.bucket{background:var(--paper);border:1.5px dashed var(--rule-dash);border-radius:14px;padding:16px}
.bucket h3{font-size:17px;color:var(--green-text);margin-bottom:10px}
.bucket h3 small{display:block;font-size:12px;font-weight:600;color:var(--ink2)}
.bucket ul{list-style:none;padding:0;font-size:14px}
.bucket li{padding:3px 0}
section.room{padding:40px 0 0;scroll-margin-top:60px}
section.room:last-of-type{padding-bottom:64px}
table{width:100%;table-layout:fixed;border-collapse:collapse;background:var(--paper);font-size:14px;text-align:left}
th,td{padding:14px 10px;vertical-align:top;text-align:left;border-bottom:1px dashed var(--rule-dash)}
thead th{font-size:12px;color:var(--ink2);background:var(--paper2)}
.name{display:block;font-size:16px;font-weight:800}
.variance{display:block;margin-top:6px;font-size:12.5px;font-weight:400;color:var(--ink2)}
.c-cycle{font-weight:800;color:var(--green-text)}
.c-src ul{list-style:none;padding:0}
.c-src li{margin-bottom:6px}
.c-src a{color:var(--green-text);text-underline-offset:.2em}
.c-src .label{display:none}
@media (max-width:860px){
  .buckets{grid-template-columns:repeat(2,1fr)}
  table,tbody,tr,th,td{display:block}
  colgroup{display:none}
  table{background:transparent}
  thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
  tr{display:flex;flex-wrap:wrap;align-items:center;column-gap:8px;background:var(--paper);border:1.5px dashed var(--rule-dash);border-radius:16px;padding:16px;margin-bottom:12px}
  th,td{border:0;padding:0}
  .c-name,.c-why,.c-src{width:100%}
  .c-action,.c-cycle{margin-top:10px;padding:3px 12px;border-radius:99px;background:var(--paper2);border:1px solid var(--rule)}
  .c-why{margin-top:10px}
  .c-src{margin-top:10px;padding-top:10px;border-top:1px dashed var(--rule-dash);display:flex;gap:10px;align-items:baseline}
  .c-src .label{display:inline;flex:none;font-size:12px;color:var(--ink2)}
  .c-src ul{display:flex;flex-wrap:wrap;column-gap:14px;min-width:0}
  .c-src li{margin:0}
  .c-src a{display:inline-block;padding:4px 0}
}
@media (max-width:420px){.buckets{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.store-badge{transition:none}}
"""


def render():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    items = [i for i in data["items"] if i["confidence"] in ("high", "medium")]
    unknown = {i["room"] for i in items} - {r for r, _, _ in ROOMS}
    if unknown:
        raise SystemExit(f"ROOMS 에 없는 room: {unknown}")
    groups = [(title, anchor, [i for i in items if i["room"] == room]) for room, title, anchor in ROOMS]
    groups = [g for g in groups if g[2]]
    ordered = [i for _, _, g in groups for i in g]
    toc = "".join(f'<li><a href="#{anchor}">{title}</a></li>' for title, anchor, _ in groups)
    sections = "\n".join(room_section(*g) for g in groups)
    year, month = data["generated"].split("-")[:2]

    html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:secure_url" content="{OG_IMAGE}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="everykeep — 대신 기억해 주는 물건 관리">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}">
<meta property="og:site_name" content="kkiruk studio">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{OG_IMAGE}">
<link rel="icon" type="image/png" href="{REL}assets/icon-180.png">
<link rel="apple-touch-icon" href="{REL}assets/icon-180.png">
<link rel="stylesheet" href="{REL}assets/style.css">
<style>{STYLE}</style>
<script src="/ga.js"></script>
<script type="application/ld+json">{json_ld(ordered)}</script>
</head>
<body>

<nav>
  <div class="wrap">
    <a class="wordmark" href="../" aria-label="everykeep 한국어 홈"><img src="{REL}assets/icon-180.png" alt=""><span>everykeep</span></a>
    <div class="lang"><a href="../">everykeep 앱 소개</a></div>
  </div>
</nav>

<header class="hero">
  <div class="wrap">
    <h1>우리 집 교체·청소 주기 총정리</h1>
    <p class="sub">칫솔·수세미·필터처럼 때가 되면 바꾸거나 닦아야 하는 것들의 주기를 출처와 함께 정리했어요. 일반적인 기준이며 제품 설명서와 사용 환경에 따라 달라집니다.</p>
    {cta("")}
  </div>
</header>

<main>
<section class="overview">
  <div class="wrap">
    <div role="navigation" aria-label="공간별 바로가기"><ul class="toc">{toc}</ul></div>
    <h2>주기별로 보기</h2>
    <div class="buckets">{summary(ordered)}</div>
  </div>
</section>
<div class="wrap">
{sections}
</div>
</main>

<section class="final">
  <div class="wrap">
    {cta("2")}
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="brand"><img src="{REL}assets/icon-180.png" alt=""><strong>kkiruk studio</strong></div>
    <div class="links">
      <a href="mailto:kkirukstudio.help@gmail.com">문의</a>
      <a href="/legal/privacy/">개인정보 처리방침</a>
      <a href="/legal/terms/">이용약관</a>
    </div>
    <div>© 2026 kkiruk studio</div>
    <p style="width:100%">출처는 각 항목의 링크를 참고하세요. 기준은 {year}년 {int(month)}월에 확인했습니다.</p>
  </div>
</footer>
</body>
</html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(ordered)} items, {len(groups)} sections)")


if __name__ == "__main__":
    render()
