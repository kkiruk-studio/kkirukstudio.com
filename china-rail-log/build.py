#!/usr/bin/env python3
"""Build the 铁迹 / China Rail Log landing page (zh-Hans root, en / ja / ko / zh-hant).

Never edit the generated HTML. Change this file and re-run:

    python3 build.py

Replacing the screenshots (e.g. with the 9:41 App Store set): files are named
by role under assets/shots/<zh-hans|en|ja|ko|zh-hant>/ as shot-line.jpg,
shot-stats.jpg and shot-stamps.jpg. Either overwrite those files (600x1304), or edit SHOTS in
sync_assets.py and run `python3 sync_assets.py <screenshot folder>`.

assets/og-image.png is a 1200x630 headless-Chrome render of _src/og.html.

Copy source of truth: CnraillogApp/fastlane/metadata/<locale>/.
Seed facts: 461 lines, 3,360 stations, 京沪高速线 = cn-r356778.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
BASE_URL = "https://www.kkirukstudio.com/china-rail-log/"

# Fill in after App Store approval. While empty, both badges render as a
# non-clickable "coming soon" pill.
APP_STORE_URL = "https://apps.apple.com/app/id6850561909"

MAIL = "kkirukstudio.help@gmail.com"
PRIVACY_URL = "https://www.kkirukstudio.com/legal/privacy/"
TERMS_URL = "https://www.kkirukstudio.com/legal/terms/"

APPLE_SVG = ('<svg viewBox="0 0 384 512" aria-hidden="true"><path d="M318.7 268.7c-.2-36.7 '
             '16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 '
             '20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 '
             '81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 '
             '17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm'
             '-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 '
             '19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>')

# seed.json line cn-r356778, in order: (name, romanized name)
STATIONS = [
    ("北京南", "Beijingnan"), ("廊坊", "Langfang"), ("天津南", "Tianjinnan"), ("沧州西", "Cangzhouxi"),
    ("德州东", "Dezhoudong"), ("济南西", "Jinanxi"), ("泰安", "Tai'an"), ("曲阜东", "Qufudong"),
    ("滕州东", "Tengzhoudong"), ("枣庄", "Zaozhuang"), ("徐州东", "Xuzhoudong"), ("宿州东", "Suzhoudong"),
    ("蚌埠南", "Bengbunan"), ("定远", "Dingyuan"), ("滁州", "Chuzhou"), ("南京南", "Nanjingnan"),
    ("镇江南", "Zhenjiangnan"), ("丹阳北", "Danyangbei"), ("常州北", "Changzhoubei"), ("无锡东", "Wuxidong"),
    ("苏州北", "Suzhoubei"), ("昆山南", "Kunshannan"), ("上海虹桥", "Shanghai-Hongqiao"),
]
LINE_KM = "1309.6"

RED, VIOLET, COBALT = "#da0442", "#6b4ba0", "#1f5fa8"
# Real line names from the seed, the same in every locale. The two darker
# class colours use the app's dark-mode values so they read on navy.
MARQUEE = [
    ("京广高速线", "#e8527a"), ("青藏线", "#5a94d1"), ("沪昆高速线", "#e8527a"), ("京津城际线", "#9680c4"),
    ("成昆线", "#5a94d1"), ("西成客专线", "#e8527a"), ("陇海线", "#5a94d1"), ("海南东环高速线", "#e8527a"),
    ("沪宁城际线", "#9680c4"), ("兰新线", "#5a94d1"), ("贵广客运专线", "#e8527a"), ("京九线", "#5a94d1"),
    ("青荣城际铁路", "#9680c4"), ("广深港高速线", "#e8527a"), ("包兰线", "#5a94d1"), ("合福高速线", "#e8527a"),
]

SHOTS = ["shot-line", "shot-stats", "shot-stamps"]

# "legs": the demo's three rides as (index of the arrival station, note).
LOCALES = {
    "zh-hans": {
        "dir": "", "lang": "zh-Hans", "label": "简体中文", "shots": "zh-hans", "latin": False,
        "title": "铁迹 - 铁路乘车记录｜高铁动车打卡，点亮中国线路地图",
        "desc": "记下坐过的高铁、动车和普速列车，线路在地图上一段段亮起来。收录 461 条线路、3,360 个车站，按线路和省份查看完乘进度，收集车站印章与徽章。",
        "og_title": "铁迹 - 铁路乘车记录", "og_desc": "坐过的线路，在地图上一段段亮起来。461 条线路，3,360 个车站。",
        "brand": "铁迹",
        "h1": "坐过的线路，<br>一段段亮起来。",
        "sub": "出差的高铁、回家的动车、专程去坐的普速列车，记下乘车区间，它们就会连成你自己的铁路版图。",
        "note": "iPhone 与 iPad，iOS 18 及以上。免费下载。", "soon": "即将上架", "live": "下载",
        "line": "京沪高速线", "count": "{n} / 23 站，1309.6 km", "seal": "完乘",
        "legs": [(5, "出差"), (15, "返乡"), (22, "周末打卡")],
        "demo_alt": "演示：分三次记录京沪高速线的乘车区间，进度从 0% 升到 100%，线路完乘。",
        "strip": "京沪高速线，全线 23 站", "replay": "再看一次",
        "how_k": "使用方法", "how_n": "3 步",
        "how_h2": "选好出发站和到达站，<em>这一段就亮了。</em>",
        "steps": [
            ("记录区间", "打开一条线路，选择出发站和到达站，中间的车站会一并记下。"),
            ("点亮地图", "坐过的区间在地图上着色，线路的完乘率随之上升。还差哪几站，一看便知。"),
            ("收进集章册", "到访过的车站化作印章，收进车站集章册；坐得越多，解锁的徽章也越多。"),
        ],
        "val_k": "收录范围", "val_n": "国铁",
        "val_h2": "从京沪高铁到青藏线，<em>全国国铁一本记完。</em>",
        "val_p": "每年春运走的那条线、出差坐熟的那条线、一直想去完乘的那条线，都在这里。高铁、动车、普速列车不必分开记。",
        "stats": ["条线路", "个车站", "个省级行政区的进度"],
        "classes": [("高速铁路", "京沪高速线、京广高速线、沪昆高速线、京哈高速线"),
                    ("城际铁路", "京津城际线、沪宁城际线、长珲城际线、青荣城际铁路"),
                    ("普速铁路", "京广线、陇海线、青藏线、成昆线、包兰线")],
        "shots_k": "界面", "shots_n": "iPhone", "shots_h2": "你的铁路版图，<em>随身带着。</em>",
        "caps": ["每条线路的完乘率和车站", "里程和完乘率，一眼看清", "到访过的车站，收进集章册"],
        "feat_k": "更多功能", "feat_n": "6 项", "feat_h2": "给认真记录的人。",
        "feats": [
            ("完乘卡片", "", "全线完乘的那一刻会生成一张纪念卡片，可以直接分享给同好。"),
            ("省级行政区热力图", "Pro", "用颜色深浅看清 32 个省级行政区各走了多少，下一趟去哪儿心里有数。"),
            ("车辆图鉴", "", "坐过哪些车型，也能一辆辆收集起来。"),
            ("桌面小组件", "", "不用打开 App，在主屏幕上就能看到进度。"),
            ("iCloud 同步", "", "换了新 iPhone，记录照样接着写。同步免费。"),
            ("CSV 导入与导出", "", "以前记在表格里的行程可以带进来，记录也随时可以带走。"),
        ],
        "plan": "记录、地图、区间输入和 iCloud 同步都可以免费使用。想看得更细，可以订阅 Pro：包月或包年，包年可免费试用 7 天。",
        "fin_h2": "下一趟车，<br>就从这一段开始。", "fin_p": "出差、返乡，或者只是想把一条线坐完。先记下最近坐过的那一段。",
        "fin_soon": "铁迹即将在 App Store 上架。",
        "contact": "联系我们", "privacy": "隐私政策", "terms": "使用条款",
        "disclaimer": "铁迹是独立开发的应用，并非 12306 或中国国家铁路集团有限公司的官方应用，与其无任何关联。地图数据 © OpenStreetMap contributors。",
    },
    "en": {
        "dir": "en/", "lang": "en", "label": "EN", "shots": "en", "latin": True,
        "title": "China Rail Log - Train & HSR Map Stamp Book",
        "desc": "Log the trains you ride across China and watch the map fill in. High-speed and conventional lines: 461 lines, 3,360 stations, station stamps, badges and completion cards.",
        "og_title": "China Rail Log", "og_desc": "Ride it, log it, watch the line fill in. 461 lines and 3,360 stations across China.",
        "brand": "China Rail Log",
        "h1": "Ride China by train.<br>Watch the map fill in.",
        "sub": "Beijing to Shanghai at high speed, a sleeper out west, one more line for the list. Log each stretch you ride and it lights up on your own map of China’s railway.",
        "note": "iPhone and iPad, iOS 18 or later. Free to download.", "soon": "Coming soon to the", "live": "Download on the",
        "line": "京沪高速线", "count": "{n} / 23 stations, 1309.6 km", "seal": "完乘",
        "legs": [(7, "Confucius’s hometown"), (15, "Two days in Nanjing"), (22, "On to Shanghai")],
        "demo_alt": "Demo: three rides are logged on the Beijing–Shanghai high-speed line, and progress climbs from 0% to 100%.",
        "strip": "Beijing–Shanghai high-speed line, all 23 stations", "replay": "Play again",
        "how_k": "HOW IT WORKS", "how_n": "3 steps",
        "how_h2": "Pick two stations. <em>The stretch between them lights up.</em>",
        "steps": [
            ("Log the ride", "Open a line and choose where you got on and off. Every station in between is recorded with it."),
            ("See it on the map", "The stretch is colored in and the line’s completion rate goes up, so you can see exactly what’s left."),
            ("Fill the stamp book", "Stations you’ve visited turn into stamps, and badges unlock as you cover more of the network."),
        ],
        "val_k": "COVERAGE", "val_n": "China’s national railway",
        "val_h2": "From the Beijing–Shanghai bullet train <em>to the line into Tibet.</em>",
        "val_p": "Two weeks between big cities or years of chasing complete lines: high-speed, intercity and conventional trains all go in the same log.",
        "stats": ["lines", "stations", "province-level regions to track"],
        "classes": [("High-speed", "Beijing–Shanghai, Beijing–Guangzhou, Shanghai–Kunming, Beijing–Harbin"),
                    ("Intercity", "Beijing–Tianjin, Shanghai–Nanjing, Changchun–Hunchun, Qingdao–Rongcheng"),
                    ("Conventional", "Beijing–Guangzhou, Longhai, Qinghai–Tibet, Chengdu–Kunming, Baotou–Lanzhou")],
        "shots_k": "SCREENS", "shots_n": "iPhone", "shots_h2": "Your trip, <em>line by line.</em>",
        "caps": ["Completion rate and stations for each line", "Distance and completion at a glance", "Visited stations, kept in a stamp book"],
        "feat_k": "ALSO INSIDE", "feat_n": "6 features", "feat_h2": "Made for people who keep a list.",
        "feats": [
            ("Completion cards", "", "Finish a line and you get a card to mark it, ready to share."),
            ("Province heatmap", "Pro", "See how much of each of 32 province-level regions you’ve covered, shaded by progress."),
            ("Train guide", "", "Keep track of the types of train you’ve ridden, too."),
            ("Home Screen widget", "", "Check your progress without opening the app."),
            ("iCloud sync", "", "Get a new iPhone and carry on where you left off. Sync is free."),
            ("CSV import and export", "", "Bring in the spreadsheet you already keep, and take your records out whenever you like."),
        ],
        "plan": "Logging, the map, segment entry and iCloud sync are free. Pro adds more detail as a monthly or yearly subscription, and the yearly plan starts with a 7-day free trial.",
        "fin_h2": "Your next train<br>is the first stretch.", "fin_p": "Start with the ride you just took, or the one you’ve already planned.",
        "fin_soon": "China Rail Log is coming soon to the App Store.",
        "contact": "Contact", "privacy": "Privacy", "terms": "Terms",
        "disclaimer": "China Rail Log (铁迹) is an independent app. It is not an official app of 12306 or China State Railway Group and is not affiliated with them. Map data © OpenStreetMap contributors.",
    },
    "ja": {
        "dir": "ja/", "lang": "ja", "label": "日本語", "shots": "ja", "latin": False,
        "title": "铁迹 - 中国鉄道の乗車記録｜高速鉄道の乗りつぶし地図・駅スタンプ帳",
        "desc": "中国鉄道の乗りつぶしに。乗った区間を記録すると、路線が地図の上で色づきます。高速鉄道から在来線まで461路線・3,360駅を収録。達成率、駅スタンプ、完乗カードも。",
        "og_title": "铁迹 - 中国鉄道の乗車記録", "og_desc": "中国鉄道、どこまで乗った？ 461路線・3,360駅の乗りつぶし記録アプリ。",
        "brand": '<span lang="zh-Hans">铁迹</span>',
        "h1": "中国鉄道、<br>どこまで乗った？",
        "sub": "乗った区間を記録すると、路線が少しずつ色づいていきます。高速鉄道の長い一本も、在来線の未乗区間も、一枚の乗りつぶし地図に。",
        "note": "iPhone・iPad対応、iOS 18以降。無料でダウンロード。", "soon": "近日公開", "live": "ダウンロード",
        "line": "京沪高速线", "count": "{n} / 23駅、1309.6 km", "seal": "完乗",
        "legs": [(5, "1日目"), (15, "2日目"), (22, "3日目")],
        "demo_alt": "デモ：京滬高速線の乗車区間を3回に分けて記録し、達成率が0%から100%になって完乗します。",
        "strip": "京滬高速線、全23駅", "replay": "もう一度見る",
        "how_k": "使い方", "how_n": "3ステップ",
        "how_h2": "乗った駅と降りた駅を選べば、<em>その区間に色がつく。</em>",
        "steps": [
            ("区間を記録", "路線を開いて出発駅と到着駅を選ぶだけ。あいだの駅もまとめて記録されます。"),
            ("地図が色づく", "乗った区間に色がつき、路線の達成率が上がります。未乗区間がどこに残っているかもすぐわかります。"),
            ("スタンプ帳に集める", "訪れた駅はスタンプになって駅スタンプ帳へ。乗るほどにバッジも増えていきます。"),
        ],
        "val_k": "収録路線", "val_n": "中国の国有鉄道",
        "val_h2": "京滬高速線から青蔵線まで、<em>中国の国鉄をまるごと。</em>",
        "val_p": "出張で何度も通った路線も、休みをとって乗りに行く長大路線も。高速鉄道、都市間鉄道、在来線をまとめて記録できます。",
        "stats": ["路線", "駅", "省級行政区ごとの進捗"],
        "classes": [("高速鉄道", "京滬高速線、京広高速線、滬昆高速線、京哈高速線"),
                    ("都市間鉄道", "京津城際線、滬寧城際線、長琿城際線、青栄城際線"),
                    ("在来線", "京広線、隴海線、青蔵線、成昆線、包蘭線")],
        "shots_k": "画面", "shots_n": "iPhone", "shots_h2": "未乗区間が、<em>次の旅になる。</em>",
        "caps": ["路線ごとの達成率と駅の一覧", "走行距離と完乗率をひと目で", "訪れた駅をスタンプ帳に"],
        "feat_k": "そのほかの機能", "feat_n": "6つ", "feat_h2": "乗りつぶしを、最後まで。",
        "feats": [
            ("完乗カード", "", "全線を乗り終えると記念のカードが登場。そのままシェアできます。"),
            ("省級行政区ヒートマップ", "Pro", "32の省級行政区をどれだけ巡ったか、色の濃さで見渡せます。"),
            ("車両図鑑", "", "乗った車両の形式もコレクションできます。"),
            ("ウィジェット", "", "アプリを開かなくても、ホーム画面で進捗がわかります。"),
            ("iCloud同期", "", "機種変更をしても記録はそのまま。同期は無料です。"),
            ("CSVの読み込みと書き出し", "", "表計算ソフトにつけてきた記録を取り込めます。書き出しもいつでも。"),
        ],
        "plan": "乗車記録、地図、区間入力、iCloud同期は無料で使えます。さらに詳しく見たい方にはPro（月額・年額）を用意しました。年額プランは7日間無料で試せます。",
        "fin_h2": "次に乗る列車から、<br>地図を塗りはじめよう。", "fin_p": "旅行でも、出張でも、駐在先の週末でも。まずは最近乗った一区間から。",
        "fin_soon": "App Storeで近日公開。",
        "contact": "お問い合わせ", "privacy": "プライバシーポリシー", "terms": "利用規約",
        "disclaimer": "铁迹（China Rail Log）は個人開発の独立したアプリです。12306および中国国家鉄路集団の公式アプリではなく、一切関係ありません。地図データ © OpenStreetMap contributors",
    },
    "ko": {
        "dir": "ko/", "lang": "ko", "label": "한국어", "shots": "ko", "latin": True,
        "title": "铁迹 - 중국 철도 승차 기록｜고속철 기차여행 완주 지도·역 도장",
        "desc": "중국 고속철 여행에서 탄 구간을 기록하면 지도 위 노선이 색으로 채워집니다. 고속철부터 일반열차까지 461개 노선, 3,360개 역. 완주율, 역 도장, 배지, 완주 카드까지.",
        "og_title": "铁迹 - 중국 철도 승차 기록", "og_desc": "중국에서 탄 기차가 지도에 남습니다. 461개 노선, 3,360개 역.",
        "brand": '<span lang="zh-Hans">铁迹</span>',
        "h1": "중국에서 탄 기차,<br>지도에 남기세요.",
        "sub": "베이징에서 톈진으로 당일치기, 쑤저우를 거쳐 상하이까지. 탄 구간을 기록할 때마다 노선이 색으로 채워지고, 여행이 끝나면 나만의 중국 철도 지도가 남습니다.",
        "note": "iPhone·iPad, iOS 18 이상. 무료 다운로드.", "soon": "곧 출시", "live": "다운로드",
        "line": "京沪高速线", "count": "{n} / 23역, 1309.6 km", "seal": "完乘",
        "legs": [(2, "톈진 당일치기"), (20, "쑤저우 여행"), (22, "상하이에서 귀국")],
        "demo_alt": "데모: 베이징–상하이 고속선의 승차 구간을 세 번에 나눠 기록하자 완주율이 0%에서 100%로 올라갑니다.",
        "strip": "베이징–상하이 고속선, 전체 23역", "replay": "다시 보기",
        "how_k": "사용 방법", "how_n": "3단계",
        "how_h2": "탄 역과 내린 역만 고르면 <em>그 구간이 칠해집니다.</em>",
        "steps": [
            ("구간 기록", "노선을 열고 출발역과 도착역을 고르세요. 사이에 있는 역까지 한 번에 기록됩니다."),
            ("지도 채우기", "탄 구간에 색이 칠해지고 노선 완주율이 올라갑니다. 어디가 남았는지도 바로 보여요."),
            ("역 도장 모으기", "방문한 역은 도장이 되어 스탬프북에 쌓이고, 많이 탈수록 새로운 배지가 열립니다."),
        ],
        "val_k": "수록 범위", "val_n": "중국 국철",
        "val_h2": "베이징–상하이 고속철부터 티베트로 가는 칭짱선까지, <em>한 권에.</em>",
        "val_p": "주말 여행에서 탄 고속철도, 출장길에 자주 타는 노선도, 언젠가 타 보고 싶은 장거리 열차도 모두 한곳에 기록할 수 있습니다.",
        "stats": ["노선", "역", "성급 행정구별 진행률"],
        "classes": [("고속철도", "베이징–상하이, 베이징–광저우, 상하이–쿤밍, 베이징–하얼빈"),
                    ("도시간 철도", "베이징–톈진, 상하이–난징, 창춘–훈춘, 칭다오–룽청"),
                    ("일반철도", "베이징–광저우, 룽하이선, 칭짱선, 청두–쿤밍, 바오터우–란저우")],
        "shots_k": "화면", "shots_n": "iPhone", "shots_h2": "사진첩 옆에 두는 <em>기차 여행 기록.</em>",
        "caps": ["노선별 완주율과 역 목록", "거리와 완승률을 한눈에", "방문한 역을 모으는 스탬프북"],
        "feat_k": "더 있는 기능", "feat_n": "6가지", "feat_h2": "다녀온 길을 오래 남기는 방법.",
        "feats": [
            ("완주 카드", "", "노선 하나를 끝까지 타면 기념 카드가 나옵니다. 바로 공유할 수 있어요."),
            ("성급 행정구 히트맵", "Pro", "32개 성급 행정구를 얼마나 다녔는지 색의 짙기로 보여 줍니다."),
            ("차량 도감", "", "어떤 열차를 타 봤는지도 하나씩 모을 수 있습니다."),
            ("홈 화면 위젯", "", "앱을 열지 않아도 진행률이 보입니다."),
            ("iCloud 동기화", "", "iPhone을 바꿔도 기록이 그대로 이어집니다. 동기화는 무료예요."),
            ("CSV 가져오기·내보내기", "", "표로 정리해 둔 지난 여행을 불러오고, 기록은 언제든 꺼내 가세요."),
        ],
        "plan": "승차 기록, 지도, 구간 입력, iCloud 동기화는 무료입니다. 더 자세히 보고 싶다면 Pro를 월간 또는 연간으로 구독할 수 있고, 연간 구독은 7일 동안 무료로 체험할 수 있습니다.",
        "fin_h2": "다음 기차부터<br>칠해 보세요.", "fin_p": "지난 여행에서 탄 한 구간부터 시작해도 좋습니다.",
        "fin_soon": "App Store에 곧 출시됩니다.",
        "contact": "문의", "privacy": "개인정보 처리방침", "terms": "이용약관",
        "disclaimer": "铁迹(China Rail Log)는 독립 개발 앱이며 12306 및 중국국가철로그룹의 공식 앱이 아니고, 이들과 무관합니다. 지도 데이터 © OpenStreetMap contributors",
    },
    "zh-hant": {
        "dir": "zh-hant/", "lang": "zh-Hant", "label": "繁體中文", "shots": "zh-hant", "latin": False,
        "title": "铁迹 - 中國鐵路乘車紀錄｜大陸高鐵旅行地圖・車站集章冊",
        "desc": "搭高鐵玩大陸，把每一段都記下來。搭過的路線會在地圖上亮起，收錄 461 條路線、3,360 個車站，按路線和省份查看完乘進度，收集車站印章與徽章。",
        "og_title": "铁迹 - 中國鐵路乘車紀錄", "og_desc": "搭高鐵玩大陸，一段一段點亮地圖。461 條路線，3,360 個車站。",
        "brand": '<span lang="zh-Hans">铁迹</span>',
        "h1": "搭高鐵玩大陸，<br>一段一段點亮。",
        "sub": "從北京搭到泰山，在南京停兩天，最後一路到上海。記下每一段乘車區間，旅程結束時，地圖上就是你走過的路。",
        "note": "iPhone 與 iPad，iOS 18 以上。免費下載。", "soon": "即將上架", "live": "下載",
        "line": "京沪高速线", "count": "{n} / 23 站，1309.6 km", "seal": "完乘",
        "legs": [(6, "登泰山"), (15, "南京兩日"), (22, "上海收尾")],
        "demo_alt": "示範：分三次記錄京滬高速線的乘車區間，進度從 0% 升到 100%，路線完乘。",
        "strip": "京滬高速線，全線 23 站", "replay": "再看一次",
        "how_k": "使用方式", "how_n": "3 步驟",
        "how_h2": "選好出發站和到達站，<em>這一段就亮了。</em>",
        "steps": [
            ("記錄區間", "打開一條路線，選擇出發站和到達站，中間的車站會一併記下。"),
            ("點亮地圖", "搭過的區間在地圖上著色，路線的完乘率跟著上升，還沒搭的路段一目了然。"),
            ("收進集章冊", "造訪過的車站化作印章，收進車站集章冊；搭得越多，解鎖的徽章也越多。"),
        ],
        "val_k": "收錄範圍", "val_n": "中國國鐵",
        "val_h2": "從京滬高鐵到青藏線，<em>一趟一趟慢慢搭。</em>",
        "val_p": "從香港搭廣深港高鐵北上，或是飛到北京、上海再轉火車，高鐵、動車、普速列車都能記在同一本裡。",
        "stats": ["條路線", "個車站", "個省級行政區的進度"],
        "classes": [("高速鐵路", "京滬高速線、京廣高速線、廣深港高速線、滬昆高速線"),
                    ("城際鐵路", "京津城際線、滬寧城際線、廣珠城際鐵路、青榮城際鐵路"),
                    ("普速鐵路", "京廣線、隴海線、青藏線、成昆線、包蘭線")],
        "shots_k": "畫面", "shots_n": "iPhone", "shots_h2": "回家以後，<em>還能再走一遍。</em>",
        "caps": ["每條路線的完乘率與車站", "里程與完乘率，一目了然", "造訪過的車站，收進集章冊"],
        "feat_k": "更多功能", "feat_n": "6 項", "feat_h2": "把旅程好好留下來。",
        "feats": [
            ("完乘卡片", "", "搭完一整條路線，就會產生一張紀念卡片，可以直接分享給朋友。"),
            ("省級行政區熱力圖", "Pro", "用顏色深淺看 32 個省級行政區各走了多少，下一趟去哪裡更好決定。"),
            ("車輛圖鑑", "", "搭過哪些車型，也能一一收集。"),
            ("主畫面小工具", "", "不用打開 App，在主畫面就能看到進度。"),
            ("iCloud 同步", "", "換了新 iPhone，紀錄照樣接著寫。同步免費。"),
            ("CSV 匯入與匯出", "", "以前記在試算表裡的行程可以帶進來，紀錄也隨時可以帶走。"),
        ],
        "plan": "紀錄、地圖、區間輸入和 iCloud 同步都可以免費使用。想看得更細，可以訂閱 Pro：月繳或年繳，年繳可免費試用 7 天。",
        "fin_h2": "下一趟旅程，<br>從這一段開始。", "fin_p": "先記下上次在大陸搭過的那一段，再想想下一趟要去哪裡。",
        "fin_soon": "铁迹即將在 App Store 上架。",
        "contact": "聯絡我們", "privacy": "隱私權政策", "terms": "使用條款",
        "disclaimer": "铁迹為獨立開發的 App，並非 12306 或中國國家鐵路集團的官方 App，亦無任何關聯。地圖資料 © OpenStreetMap contributors。",
    },
}

SCRIPT = """
(function () {
  // The HTML ships in its finished state (100%), so no-JS and reduced-motion
  // visitors see the completed line. Otherwise rewind and play the rides once.
  var hero = document.getElementById("demo"), btn = document.getElementById("replay");
  if (!hero || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var stops = [].slice.call(hero.querySelectorAll(".stops li"));
  var legs = [].slice.call(hero.querySelectorAll(".log li"));
  var fill = hero.querySelector(".fill"), pct = document.getElementById("pct");
  var count = document.getElementById("count"), seal = hero.querySelector(".seal");
  var last = stops.length - 1, STEP = 230, timer;
  function show(i) {               // i = index of the last ridden stop, -1 = none
    stops.forEach(function (s, k) { s.classList.toggle("wait", k > i); });
    fill.style.width = Math.max(0, i) / last * 100 + "%";
    pct.textContent = Math.round((i + 1) / stops.length * 100);
    count.textContent = count.dataset.t.replace("{n}", i + 1);
  }
  function play() {
    clearTimeout(timer);
    btn.hidden = true;
    seal.classList.add("off");
    legs.forEach(function (l) { l.classList.add("wait"); });
    fill.style.transition = "none";
    show(-1);
    void fill.offsetWidth;
    fill.style.transition = "width " + STEP + "ms linear";
    var i = -1, leg = 0;
    function startLeg() { legs[leg].classList.remove("wait"); timer = setTimeout(tick, 600); }
    function tick() {
      show(++i);
      if (i === last) {
        timer = setTimeout(function () { seal.classList.remove("off"); btn.hidden = false; }, 450);
      } else if (i === +legs[leg].dataset.to) {
        leg++; timer = setTimeout(startLeg, 700);
      } else { timer = setTimeout(tick, STEP); }
    }
    timer = setTimeout(startLeg, 700);
  }
  btn.addEventListener("click", play);
  play();
})();
"""


def head_links():
    rows = [f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}">']
    rows += [f'<link rel="alternate" hreflang="{l["lang"]}" href="{BASE_URL}{l["dir"]}">' for l in LOCALES.values()]
    return "\n".join(rows)


def lang_nav(cur, rel):
    out = []
    for loc in LOCALES.values():
        attrs = ' class="cur" aria-current="page"' if loc is cur else ""
        out.append(f'<a href="{(rel + loc["dir"]) or "./"}" hreflang="{loc["lang"]}" lang="{loc["lang"]}"{attrs}>{loc["label"]}</a>')
    return "".join(out)


def kicker(word, num):
    return f'<div class="kicker"><span>{word}</span><span class="rule"></span><span class="num">{num}</span></div>'


def badge(loc):
    if APP_STORE_URL:
        return (f'<a class="store-badge" href="{APP_STORE_URL}">{APPLE_SVG}'
                f'<span class="txt"><small>{loc["live"]}</small><strong>App Store</strong></span></a>')
    return f'<span class="store-badge disabled"><span class="txt"><small>{loc["soon"]}</small><strong>App Store</strong></span></span>'


def station(i, loc):
    zh, latin = STATIONS[i]
    return latin if loc["latin"] else f'<span lang="zh-Hans">{zh}</span>'


def demo_log(loc):
    rows, start = [], 0
    for end, note in loc["legs"]:
        rows.append(f'<li data-to="{end}"><span>{station(start, loc)} → {station(end, loc)}</span><span>{note}</span></li>')
        start = end
    return "".join(rows)


def render(loc):
    rel = "../" if loc["dir"] else ""
    url = BASE_URL + loc["dir"]
    n = len(STATIONS)
    stops = "".join(f'<li style="--x:{i / (n - 1) * 100:.3f}%"><span{"" if loc["latin"] else chr(32) + "lang=" + chr(34) + "zh-Hans" + chr(34)}>'
                    f'{latin if loc["latin"] else zh}</span></li>' for i, (zh, latin) in enumerate(STATIONS))
    marquee = "".join(f'<span><i style="--c:{c}"></i>{name}</span>' for name, c in MARQUEE * 2)
    steps = "".join(f'<li><div class="n">{i}</div><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(loc["steps"], 1))
    stats = "".join(f'<div><div class="n">{v}</div><div class="l">{l}</div></div>' for v, l in zip(("461", "3,360", "32"), loc["stats"]))
    classes = "".join(f'<div style="--c:{c}"><dt>{name}</dt><dd>{lines}</dd></div>'
                      for c, (name, lines) in zip((RED, VIOLET, COBALT), loc["classes"]))
    shots = "".join(f'<figure><div class="phone"><img src="{rel}assets/shots/{loc["shots"]}/{f}.jpg" alt="{cap}" width="600" height="1304" loading="lazy">'
                    f'<div class="island"></div></div><figcaption>{cap}</figcaption></figure>' for f, cap in zip(SHOTS, loc["caps"]))
    feats = "".join(f'<div class="feat"><h3>{h}{f"<span class={chr(34)}pill{chr(34)}>{tag}</span>" if tag else ""}</h3><p>{p}</p></div>'
                    for h, tag, p in loc["feats"])
    final_p = loc["fin_p"] if APP_STORE_URL else f'{loc["fin_soon"]}{" " if loc["latin"] else ""}{loc["fin_p"]}'

    html = f"""<!doctype html>
<html lang="{loc['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{loc['title']}</title>
<meta name="description" content="{loc['desc']}">
<link rel="canonical" href="{url}">
{head_links()}
<meta property="og:type" content="website">
<meta property="og:site_name" content="kkiruk studio">
<meta property="og:title" content="{loc['og_title']}">
<meta property="og:description" content="{loc['og_desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000f63">
<link rel="icon" type="image/png" href="{rel}assets/icon-180.png">
<link rel="apple-touch-icon" href="{rel}assets/icon-180.png">
<link rel="stylesheet" href="{rel}assets/style.css">
<script src="/ga.js"></script>
</head>
<body>

<nav>
  <div class="wrap">
    <a class="wordmark" href="./" aria-label="China Rail Log"><img src="{rel}assets/icon-180.png" alt="" width="30" height="30"><span>{loc['brand']}</span></a>
    <div class="lang">{lang_nav(loc, rel)}</div>
  </div>
</nav>

<main>
<header class="hero" id="demo">
  <div class="wrap">
    <div class="top">
      <div>
        <h1>{loc['h1']}</h1>
        <p class="sub">{loc['sub']}</p>
        <div class="cta">{badge(loc)}<span class="note">{loc['note']}</span></div>
      </div>
      <div class="meter" role="img" aria-label="{loc['demo_alt']}">
        <div class="pct"><span id="pct">100</span><small>%</small></div>
        <div class="seal" lang="{'ja' if loc['lang'] == 'ja' else 'zh-Hans'}">{loc['seal']}</div>
        <div class="line"><b lang="zh-Hans">{loc['line']}</b><span id="count" data-t="{loc['count']}">{loc['count'].format(n=n)}</span></div>
        <ul class="log">{demo_log(loc)}</ul>
      </div>
    </div>
    <div class="strip{' latin' if loc['latin'] else ''}">
      <div class="bar" aria-hidden="true"><div class="track"><div class="fill"></div><ol class="stops">{stops}</ol></div></div>
      <div class="names"></div>
      <div class="stripfoot"><span>{loc['strip']}</span><button class="replay" id="replay" type="button" hidden>{loc['replay']}</button></div>
    </div>
  </div>
</header>

<div class="marquee" aria-hidden="true" lang="zh-Hans"><div class="run">{marquee}</div></div>

<section>
  <div class="wrap">
    {kicker(loc['how_k'], loc['how_n'])}
    <h2>{loc['how_h2']}</h2>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="value">
  <div class="ghost" aria-hidden="true">461</div>
  <div class="wrap">
    {kicker(loc['val_k'], loc['val_n'])}
    <h2>{loc['val_h2']}</h2>
    <p class="lede">{loc['val_p']}</p>
    <div class="stats">{stats}</div>
    <dl class="classes">{classes}</dl>
  </div>
</section>

<section class="shots">
  <div class="wrap">
    {kicker(loc['shots_k'], loc['shots_n'])}
    <h2>{loc['shots_h2']}</h2>
    <div class="row">{shots}</div>
  </div>
</section>

<section class="value">
  <div class="wrap">
    {kicker(loc['feat_k'], loc['feat_n'])}
    <h2>{loc['feat_h2']}</h2>
    <div class="grid6">{feats}</div>
    <p class="plan">{loc['plan']}</p>
  </div>
</section>

<section class="final">
  <div class="wrap">
    <h2>{loc['fin_h2']}</h2>
    <p class="lede">{final_p}</p>
    <div class="cta">{badge(loc)}</div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <div class="row">
      <div class="brand"><img src="{rel}assets/icon-180.png" alt="" width="26" height="26">kkiruk studio</div>
      <div class="links">
        <a href="mailto:{MAIL}">{loc['contact']}</a>
        <a href="{PRIVACY_URL}">{loc['privacy']}</a>
        <a href="{TERMS_URL}">{loc['terms']}</a>
      </div>
      <div>© 2026 kkiruk studio</div>
    </div>
    <p class="disclaimer">{loc['disclaimer']}</p>
  </div>
</footer>

<script>{SCRIPT}</script>
</body>
</html>
"""
    out = ROOT / loc["dir"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    for locale in LOCALES.values():
        render(locale)
