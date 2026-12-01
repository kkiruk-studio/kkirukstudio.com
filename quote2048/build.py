#!/usr/bin/env python3
"""Quote 2048 landing — the game sells itself.
One screen: an animated merge on a real board, one line of copy, done.
Usage: python3 build.py
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
BASE_URL = "https://www.kkirukstudio.com/quote2048/"
APP_STORE_URL = "https://apps.apple.com/app/id6788598686"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.game.kkiruk.quote2048"
LANG_LABELS = [("", "EN"), ("ko/", "한국어"), ("ja/", "日本語"), ("zh-hans/", "简体"), ("zh-hant/", "繁體")]


def play_cta(o):
    """App Store 버튼 문구와 짝을 맞춘 Google Play 버튼 문구."""
    if o["cta"] == "Download on the App Store":
        return "Get it on Google Play"
    return o["cta"].replace("App Store", "Google Play")

L = {
 "en": dict(play_web="Play today's quote puzzle free in your browser", demo_tap="Tap to play", demo_hint="swipe or arrow keys", demo_toast="It goes much further in the app — free on the App Store and Google Play.", dir="", lang="en", fontlink="""<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">""", serif="\'Instrument Serif\',Georgia,serif",
    title="Quote 2048 — merge tiles, collect quotes",
    desc="The classic 2048 — but every tile is a quote. Merge two matching lines and a greater quote takes their place. The ones you love stay in your collection, and you can even build a pack of your own.",
    h1="Merge tiles,<br>collect <em>quotes</em>.",
    sub="Merge two of the same line, and a deeper quote takes its place.",
    reveal="Quotes you can discover on a 2048 tile.", tease="Browse author packs to find writers you enjoy.",
    collect="Quotes you love stay in your collection — and you can build a pack of your own.",
    cta="Download on the App Store", note="iOS · Android · Free",
    tile_a="Well begun<br>is half done", tile_b="Well begun<br>is half done",
    tile_m="A journey of a thousand<br>miles starts with one step",
    crown="Hope is the thing with feathers<br>that perches in the soul",
    crown_meta="— Emily Dickinson",
    f_privacy="Privacy", f_terms="Terms", f_contact="Contact"),
 "ko": dict(play_web="브라우저에서 오늘의 퍼즐 무료로 하기", demo_tap="탭하여 플레이", demo_hint="스와이프나 방향키로 움직여요", demo_toast="이다음은 앱에서 이어져요 — App Store와 Google Play에서 무료.", dir="ko/", lang="ko", fontlink="""<link href="https://hangeul.pstatic.net/hangeul_static/css/maru-buri.css" rel="stylesheet">""", serif="\'MaruBuri\',Georgia,serif",
    title="명언 2048 — 명언을 모으는 2048",
    desc="알던 그 2048 — 그런데 타일이 전부 명언입니다. 같은 문장 두 개를 합치면 한 단계 위의 명언이 나오고, 마음에 든 문장은 도감에 남습니다. 좋아하는 작가의 팩을 모으고, 나만의 팩도 만들 수 있어요.",
    h1="명언을 모으는<br><em>2048.</em>",
    sub="같은 문장 두 개를 합치면, 한 단계 위의 명언이 돼요.",
    reveal="2048 타일에서 만날 문장들이에요.", tease="작가별 팩에서 좋아하는 작가의 문장을 찾아보세요.",
    collect="마음에 든 문장은 도감에 남아요. 나만의 팩을 만들 수도 있고요.",
    cta="App Store에서 받기", note="iOS · Android · 무료",
    tile_a="시작이<br>반이다", tile_b="시작이<br>반이다",
    tile_m="천 리 길도<br>한 걸음부터",
    crown="희망은 깃털 달린 것,<br>영혼에 내려앉는다",
    crown_meta="— 에밀리 디킨슨",
    f_privacy="개인정보", f_terms="이용약관", f_contact="문의"),
 "ja": dict(play_web="ブラウザで今日のパズルを無料で遊ぶ", demo_tap="タップしてプレイ", demo_hint="スワイプまたは矢印キー", demo_toast="この先はアプリで — App Store・Google Playで無料。", dir="ja/", lang="ja", fontlink="""<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@500;600&display=swap" rel="stylesheet">""", serif="\'Noto Serif JP\',serif",
    title="名言2048 — 名言を集める2048",
    desc="おなじみの2048 — ただしタイルはすべて名言。同じ文をふたつ合わせると、ひとつ上の名言が現れます。気に入った文章はコレクションに残り、自分だけのパックも作れます。",
    h1="名言を集める<br><em>2048。</em>",
    sub="同じ文をふたつ合わせると、ひとつ上の名言が現れます。",
    reveal="2048のタイルで出会える言葉たち。", tease="作家別のパックから、好きな作家の言葉を探してみよう。",
    collect="気に入った文章はコレクションに残ります。自分だけのパックも作れます。",
    cta="App Storeで入手", note="iOS · Android · 無料",
    tile_a="始まりは<br>半分の成功", tile_b="始まりは<br>半分の成功",
    tile_m="千里の行も<br>足下に始まる",
    crown="希望とは羽をもつもの、<br>魂にとまる",
    crown_meta="— エミリー・ディキンソン",
    f_privacy="プライバシー", f_terms="利用規約", f_contact="お問い合わせ"),
 "zh-hans": dict(play_web="在浏览器免费玩今日名言谜题", demo_tap="点按开始", demo_hint="滑动或方向键", demo_toast="更远的旅程在应用中 — App Store 和 Google Play 免费下载。", dir="zh-hans/", lang="zh-Hans", fontlink="""<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@500;600&display=swap" rel="stylesheet">""", serif="\'Noto Serif SC\',serif",
    title="名言2048 — 收集名言的2048",
    desc="熟悉的2048 — 但每个方块都是一句名言。合并两句相同的话，出现更高一级的名言；喜欢的句子会留在图鉴里，还能做一个自己的合集。",
    h1="收集名言的<br><em>2048。</em>",
    sub="合并两句相同的话，出现更高一级的名言。",
    reveal="这些句子，可以在2048方块上遇见。", tease="浏览作家合集，找找你喜欢的作家。",
    collect="喜欢的句子会留在图鉴里，还能做一个自己的合集。",
    cta="在 App Store 下载", note="iOS · Android · 免费",
    tile_a="好的开始<br>是成功的一半", tile_b="好的开始<br>是成功的一半",
    tile_m="千里之行<br>始于足下",
    crown="希望是长着羽毛的东西，<br>栖息在灵魂里",
    crown_meta="— 艾米莉·狄金森",
    f_privacy="隐私政策", f_terms="服务条款", f_contact="联系"),
 "zh-hant": dict(play_web="在瀏覽器免費玩今日名言謎題", demo_tap="點按開始", demo_hint="滑動或方向鍵", demo_toast="更遠的旅程在應用中 — App Store 和 Google Play 免費下載。", dir="zh-hant/", lang="zh-Hant", fontlink="""<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;600&display=swap" rel="stylesheet">""", serif="\'Noto Serif TC\',serif",
    title="名言2048 — 收集名言的2048",
    desc="熟悉的2048 — 但每個方塊都是一句名言。合併兩句相同的話，出現更高一級的名言；喜歡的句子會留在圖鑑裡，還能做一個自己的合集。",
    h1="收集名言的<br><em>2048。</em>",
    sub="合併兩句相同的話，出現更高一級的名言。",
    reveal="這些句子，可以在2048方塊上遇見。", tease="瀏覽作家合集，找找你喜歡的作家。",
    collect="喜歡的句子會留在圖鑑裡，還能做一個自己的合集。",
    cta="在 App Store 下載", note="iOS · Android · 免費",
    tile_a="好的開始<br>是成功的一半", tile_b="好的開始<br>是成功的一半",
    tile_m="千里之行<br>始於足下",
    crown="希望是長著羽毛的東西，<br>棲息在靈魂裡",
    crown_meta="— 艾米莉·狄金森",
    f_privacy="隱私政策", f_terms="服務條款", f_contact="聯絡"),
}


import json as _json
# quotes.json lives in the app repo (the old ROOT.parent.parent path dates from ~/Quote2048/LandingPage)
import os as _os
_QPATH = ROOT.parent.parent / "tools" / "quotes.json"
if not _QPATH.exists():
    _QPATH = pathlib.Path(_os.environ.get("QUOTE_REPO", pathlib.Path.home() / "Quote2048")) / "tools" / "quotes.json"
_QJ = _json.load(open(_QPATH, encoding="utf-8"))
_THEMES = {t["id"]: t["quotes"] for t in _QJ["themes"]}
_LKEY = {"en": "en", "ko": "ko", "ja": "ja", "zh-Hans": "zh_hans", "zh-Hant": "zh_hant"}
# 데모 사다리 = 베스트 앨범 (전부 실제 인게임 명언, 등급마다 최고 인지도)
_DEMO_LADDER = [
    ("beginning", 0),            # 2    시작이 반이다
    ("beginning", 1),            # 4    천 리 길도 한 걸음부터
    ("wisdom", 0),               # 8    아는 것이 힘이다
    ("wisdom", 4),               # 16   너 자신을 알라
    ("courage", 15),             # 32   나를 죽이지 못하는 것은
    ("courage", 5),              # 64   죽고자 하면 살고
    ("shakespeare", 10),         # 128  사느냐 죽느냐
    ("confucius_disciples", 10), # 256  기소불욕
    ("courage", 10),             # 512  열두 척
    ("beginning", 10),           # 1024 큰 나무도
    ("dickinson", 10),           # 2048 희망은 깃털 (아래 왕관 카드와 연결)
]
def demo_quotes(lang):
    key = _LKEY.get(lang, "en")
    out = {}
    for i, (tid, qi) in enumerate(_DEMO_LADDER):
        q = _THEMES[tid][qi]
        out[str(2 ** (i + 1))] = q.get(key) or q["en"]
    return out


# 왕관 카드 로테이션 — 로케일 공통 좌표(전부 실제 상위 등급 문장), 표기만 로케일
# 주 타겟(글귀·명언 애호가) 결에 맞춘 선정 — 첫 카드는 정적 crown 텍스트와 동일해야 함
_ROTATION = [
    ("dickinson", 10),    # 디킨슨 — 희망은 깃털 (초기 카드)
    ("wilde", 10),        # 와일드 — 시궁창에서도 별을
    ("courage", 15),      # 니체 — 나를 죽이지 못하는 것은
    ("woolf", 10),        # 울프 — 자기만의 방
]
def rotation_cards(lang):
    key = _LKEY.get(lang, "en")
    akey = "author_" + ("zh_hans" if key == "zh_hans" else "zh_hant" if key == "zh_hant" else key)
    cards = []
    for tid, qi in _ROTATION:
        q = _THEMES[tid][qi]
        cards.append({"q": q.get(key) or q["en"], "a": q.get(akey) or q.get("author_en", "")})
    return cards
def author_names(lang):
    key = "author_" + ("zh_hans" if lang == "zh-Hans" else "zh_hant" if lang == "zh-Hant" else _LKEY.get(lang, "en"))
    seen, out = set(), []
    for t in _QJ["themes"]:
        if t["kind"] != "author":
            continue
        q = t["quotes"][10]
        name = q.get(key) or q.get("author_en", "")
        if name and name not in seen:
            seen.add(name); out.append(name)
    return out

def hreflang():
    t=[f'<link rel="alternate" hreflang="{l}" href="{BASE_URL}{d}">' for d,l in [("","en"),("ko/","ko"),("ja/","ja"),("zh-hans/","zh-Hans"),("zh-hant/","zh-Hant")]]
    t.append(f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}">')
    return "\n".join(t)

def nav(active, rel):
    out=[]
    for d,label in LANG_LABELS:
        href=f"{rel}{d}" if d else (rel if rel else "./")
        out.append(f'<a{" class=on" if d==active else ""} href="{href}">{label}</a>')
    return '<nav class="langs">'+" ".join(out)+"</nav>"

def render(key):
    o=L[key]; rel="../" if o["dir"] else ""
    html=f"""<!DOCTYPE html>
<html lang="{o['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{o['title']}</title>
<meta name="description" content="{o['desc']}">
<meta property="og:title" content="{o['title']}">
<meta property="og:description" content="{o['desc']}">
<meta property="og:image" content="{BASE_URL}assets/icon-512.png">
<meta property="og:type" content="website">
<link rel="canonical" href="{BASE_URL}{o['dir']}">
{hreflang()}
<link rel="icon" type="image/png" href="{rel}assets/icon-180.png">
<link rel="apple-touch-icon" href="{rel}assets/icon-180.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
{o.get("fontlink","")}
<link rel="stylesheet" href="{rel}assets/style.css?v=4">
<style>:root{{--serif:{o.get("serif","Georgia,serif")}}}</style>
<script defer src="/ga.js"></script>
</head>
<body>
<header class="top">
  <a class="mark" href="{rel if rel else './'}"><img src="{rel}assets/icon-180.png" alt=""><span>QUOTE·2048</span></a>
  {nav(o['dir'], rel)}
</header>

<main>
  <h1>{o['h1']}</h1>
  <p class="sub">{o['sub']}</p>
  <a class="play-web" href="/quote2048/play/{o['dir']}"><span class="pw-dot" aria-hidden="true"></span>{o['play_web']}<span aria-hidden="true"> →</span></a>

  <div class="pwrap">
    <div class="pboard" id="pboard">
      <div class="pgrid">{''.join('<i></i>' for _ in range(16))}</div>
    </div>
    <p class="phint" id="phint">{o['demo_hint']}</p>
  </div>
  <script id="qdata" type="application/json">{_json.dumps({"quotes": demo_quotes(o["lang"]), "tap": o["demo_tap"], "toast": o["demo_toast"]}, ensure_ascii=False)}</script>
  <script defer src="{rel}assets/demo.js"></script>

  <p class="reveal">{o['reveal']}</p>

  <blockquote class="crown" id="crown">
    <p id="cq">{o['crown']}</p>
    <cite id="ca">{o['crown_meta']}</cite>
    <span class="badge">👑 2048</span>
  </blockquote>
  <script id="qrot" type="application/json">{_json.dumps(rotation_cards(o["lang"]), ensure_ascii=False)}</script>

  <p class="tease">{o['tease']}</p>
  <div class="authors" aria-hidden="true"><div class="atrack">{'　·　'.join(author_names(o["lang"]) * 2)}</div></div>

  <p class="tease collect">{o['collect']}</p>

  <p class="cta"><a href="{APP_STORE_URL}">{o['cta']}</a> <a href="{PLAY_URL}">{play_cta(o)}</a></p>
  <p class="note">{o['note']}</p>
</main>

<footer>
  <span>© kkiruk studio</span>
  <a href="https://www.kkirukstudio.com/legal/privacy/">{o['f_privacy']}</a>
  <a href="https://www.kkirukstudio.com/legal/terms/">{o['f_terms']}</a>
  <a href="mailto:kkirukstudio@gmail.com">{o['f_contact']}</a>
</footer>
<script>(function(){{var el=document.getElementById('qrot');if(!el)return;var cards=JSON.parse(el.textContent);var i=0;
var cq=document.getElementById('cq'),ca=document.getElementById('ca'),box=document.getElementById('crown');
setInterval(function(){{i=(i+1)%cards.length;box.classList.add('fade');
setTimeout(function(){{cq.innerHTML=cards[i].q;ca.textContent='— '+cards[i].a;box.classList.remove('fade');}},350);}},4200);}})();</script>
</body>
</html>"""
    out=ROOT/o["dir"] if o["dir"] else ROOT
    out.mkdir(exist_ok=True)
    # Preserve the approved Korean landing refinements on regeneration.
    if key == "ko":
        html = html.replace("</head>", "<link rel=\"stylesheet\" href=\"/landing-refinements.css?v=20260907\">\n<script defer src=\"/landing-refinements.js?v=20260907\"></script>\n</head>")
    (out/"index.html").write_text(html, encoding="utf-8")
    print("wrote", (out/"index.html").relative_to(ROOT))

if __name__ == "__main__":
    for k in L: render(k)

# Preserve discovery metadata and visible product facts after regeneration.
if __name__ == "__main__":
    import runpy as _seo_runpy
    from pathlib import Path as _SeoPath
    _seo_runpy.run_path(str(_SeoPath(__file__).resolve().parent.parent / "gen" / "refresh_seo.py"), run_name="__main__")
