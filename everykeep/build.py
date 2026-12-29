#!/usr/bin/env python3
"""Generate index.html for every locale from one template (everykeep).

Usage: python3 build.py
Output: ./index.html (en), ./ko/index.html, ./ja/index.html
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).parent
BASE_URL = "https://www.kkirukstudio.com/everykeep/"
OG_IMAGE = "https://www.kkirukstudio.com/everykeep/og.png"  # TODO: custom everykeep OG 1200x630
APP_STORE_URL = "https://apps.apple.com/app/id6781988992"  # live 2026-06-24

APPLE_SVG = '<svg viewBox="0 0 384 512" aria-hidden="true"><path d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>'
PLAY_URL = "https://play.google.com/store/apps/details?id=com.app.kkiruk.everykeep"
PLAY_SVG = '<svg viewBox="0 0 512 512" aria-hidden="true"><path d="M325.3 234.3L104.6 13l280.8 161.2-60.1 60.1zM47 0C34 6.8 25.3 19.2 25.3 35.3v441.3c0 16.1 8.7 28.5 21.7 35.3l256.6-256L47 0zm425.2 225.6l-58.9-34.1-65.7 64.5 65.7 64.5 60.1-34.1c18-14.3 18-46.5-1.2-60.8zM104.6 499l280.8-161.2-60.1-60.1L104.6 499z"/></svg>'

LANG_LABELS = [("", "EN"), ("ko/", "한국어"), ("ja/", "日本語"), ("zh/", "繁體中文"), ("zh-hans/", "简体中文")]

LOCALES = {
    "en": {
        "dir": "", "lang": "en", "font": None, "shots": "en-US",
        "title": "everykeep — Home &amp; car upkeep reminders",
        "desc": "Filter and supply changes, cleaning cycles, warranties, and car upkeep like engine oil and tires — everykeep remembers the easy-to-forget upkeep of everything you own, and reminds you before it's due. Free; your records stay on your device.",
        "og_title": "everykeep — Remembers when you can't",
        "og_desc": "The easy-to-forget upkeep of your home and your car, in one place. Free.",
        "kicker_num": "HOME &amp; CAR",
        "h1": "Filters, cleaning, car maintenance —<br>everykeep <em>remembers</em> when you can't.",
        "pairs": [["Water filter", "Replace · 5 days"], ["Aircon filter", "Clean · 12 days"], ["Laptop warranty", "Ends · 340 days"], ["Purifier filter", "Replace · today"], ["Engine oil", "Change · 21 days"]],
        "sub": "Filters, cleaning cycles, warranties, car maintenance — the easy-to-forget upkeep of your home and your car, in one place. everykeep remembers when it's due and quietly reminds you. Free, and your records stay on your device.",
        "note": "FREE · IPHONE, IPAD &amp; ANDROID",
        "badge_small": "Download on the", "badge_aria": "everykeep on the App Store",
        "chips": [["↻", "Replace"], ["✦", "Clean"], ["🛡", "Warranty"], ["✓", "Register"]],
        "hero_alt": "everykeep home screen showing upcoming upkeep and the Keepy character",
        "marquee": ["WATER FILTER", "AIRCON", "AIR PURIFIER", "TOOTHBRUSH HEAD", "CONTACT LENS", "WARRANTY", "REGISTRATION", "CLEANING", "ENGINE OIL", "TIRES", "WIPER BLADES"],
        "how_kicker": "HOW IT WORKS",
        "how_h2": "From <em>“when did I last…?”</em> to handled.",
        "steps": [
            ["REGISTER", "Add a thing", "Register an item and how often it needs care — a filter every 3 months, a warranty that ends next year."],
            ["REMIND", "everykeep remembers", "It tracks the date and nudges you before it's due — 30, 7, 1 days ahead, your choice."],
            ["DONE", "One tap, done", "Mark it done and the next date is set automatically. Keepy grows a little."],
        ],
        "keepy_kicker": "KEEPY", "keepy_num": "GROWS WITH YOU",
        "keepy_h2": "A keeper that <em>grows</em> as you keep up.",
        "keepy_lede": "Keepy grows whenever you add an item or finish a maintenance task, from a seed to a full bloom. Check in after each task to see how much it has grown.",
        "keepy": [["Seed", "Just planted", "START"], ["Sprout", "Starting to grow", "30 PT"], ["Leaf", "Coming along", "70 PT"], ["Bloom", "Fully grown", "150 PT"]],
        "status_kicker": "STATUS", "status_num": "AT A GLANCE",
        "status_h2": "You'll <em>see</em> it coming.",
        "status_lede": "Every item carries a simple traffic-light. Plenty of time, due soon, or overdue — no digging, no spreadsheet.",
        "status": [["Plenty of time", "Logged and on track."], ["Due soon", "Within your reminder window."], ["Overdue", "Time to take care of it."]],
        "shots_kicker": "SCREENS", "shots_num": "iOS",
        "shots_h2": "Everything you're tracking, <em>at a glance</em>.",
        "shots_caps": ["TODAY'S UPKEEP", "KEEPY GROWS", "CALENDAR TIMELINE"],
        "feat_kicker": "DETAILS", "feat_num": "06",
        "feat_h2": "Tools for <em>everyday upkeep.</em>",
        "feats": [
            ["Your records stay on your device", "The items, notes and photos you add are stored only on your device. No account needed."],
            ["Notifications that fit", "Choose 30 / 7 / 1 / day-of reminders per item. Only the nudges you want."],
            ["Keepy grows with you", "A hand-drawn keeper that levels up every time you log or finish a task."],
            ["Calendar timeline", "See what's due this week or month, laid out on a clean timeline."],
            ["Lifespan at a glance", "The inventory shows each item's remaining life as a ring — green, amber, done."],
            ["Photos &amp; warranties", "Attach a photo, store warranty and registration dates, find the receipt later."],
        ],
        "final_h2": "Set a reminder for the next replacement.", "final_lede": "Free on iPhone, iPad and Android.",
        "f_contact": "Contact", "f_privacy": "Privacy", "f_terms": "Terms",
    },
    "ko": {
        "dir": "ko/", "lang": "ko", "font": '"Apple SD Gothic Neo", "Pretendard"', "shots": "ko",
        "title": "everykeep — 살림·자동차 관리 주기 알림",
        "desc": "필터·소모품 교체, 청소 주기, 보증 만료, 엔진오일·타이어 같은 자동차 관리까지. everykeep에 등록해 두면 관리할 때 알림을 받을 수 있어요. 무료, 기록은 내 기기에 저장.",
        "og_title": "everykeep — 대신 기억해 주는 살림·자동차 관리",
        "og_desc": "잊기 쉬운 살림과 자동차 관리를 한곳에. 무료.",
        "kicker_num": "살림 · 자동차",
        "h1": "필터 교체부터 청소, 자동차 소모품까지,<br>everykeep이 <em>대신 기억</em>해요.",
        "pairs": [["정수기 필터", "교체 · 5일"], ["에어컨 필터", "청소 · 12일"], ["노트북 보증", "만료 · 340일"], ["공기청정기 필터", "교체 · 오늘"], ["엔진오일", "교체 · 21일"]],
        "sub": "필터 교체, 청소 주기, 보증 만료, 자동차 소모품 — 잊어버리기 쉬운 살림과 자동차 관리를 한곳에. 교체하거나 관리할 때가 되면 everykeep이 알려줘요. 무료, 그리고 내가 적은 기록은 내 기기에만 저장돼요.",
        "note": "무료 · iPhone, iPad, Android",
        "badge_small": "다운로드는", "badge_aria": "App Store의 everykeep",
        "chips": [["↻", "교체"], ["✦", "청소"], ["🛡", "보증"], ["✓", "정품"]],
        "hero_alt": "everykeep 홈 화면 — 다가오는 관리 일정과 키프이 캐릭터",
        "marquee": ["정수기 필터", "에어컨", "공기청정기", "칫솔모", "콘택트렌즈", "보증서", "정품등록", "청소 주기", "엔진오일", "타이어", "와이퍼"],
        "how_kicker": "사용 방법",
        "how_h2": "<em>“마지막에 언제 했더라?”</em>에서 해결까지.",
        "steps": [
            ["등록", "물건을 추가", "물건과 주기를 등록해요 — 3개월마다 필터, 내년에 끝나는 보증처럼."],
            ["알림", "키프이가 기억", "날짜를 추적하다가 때가 오기 전에 알려줘요 — 30·7·1일 전, 원하는 대로."],
            ["완료", "한 탭이면 끝", "완료를 누르면 다음 날짜가 자동으로. 키프이도 한 뼘 자라요."],
        ],
        "keepy_kicker": "키프이", "keepy_num": "함께 자라요",
        "keepy_h2": "기록할수록 <em>자라는</em> 정리 동반자.",
        "keepy_lede": "물건을 등록하거나 할 일을 끝낼 때마다 키프이가 돌봄을 얻어 한 단계씩 자라요 — 씨앗에서 활짝까지. 관리할 일을 마칠 때마다 키프이가 얼마나 자랐는지 확인해 보세요.",
        "keepy": [["씨앗", "갓 심은", "시작"], ["새싹", "자라기 시작", "30 P"], ["잎새", "한창 크는 중", "70 P"], ["활짝", "활짝 핀", "150 P"]],
        "status_kicker": "상태", "status_num": "한눈에",
        "status_h2": "<em>미리</em> 보여요.",
        "status_lede": "모든 물건에 신호등 하나. 여유 있음·곧 임박·지남 — 목록에서 바로 확인할 수 있어요.",
        "status": [["여유 있음", "다음 관리일까지 여유가 있어요."], ["곧 임박", "알림 범위 안에 들어왔어요."], ["지남", "이제 챙길 때예요."]],
        "shots_kicker": "화면", "shots_num": "iOS",
        "shots_h2": "챙길 일 전부, <em>한눈에</em> 보여요.",
        "shots_caps": ["오늘 챙길 일", "자라는 키프이", "캘린더 타임라인"],
        "feat_kicker": "디테일", "feat_num": "06",
        "feat_h2": "살림과 자동차 관리에 필요한 <em>기능들.</em>",
        "feats": [
            ["기록은 내 기기에만", "적어 둔 물건·메모·사진은 내 기기에만 저장돼요. 계정도 필요 없어요."],
            ["딱 맞는 알림", "물건마다 30·7·1일·당일 알림을 골라서. 원하는 만큼만 챙겨요."],
            ["자라는 키프이", "물건을 등록하고 관리를 마칠 때마다 자라는 손그림 캐릭터예요."],
            ["캘린더 타임라인", "이번 주·이번 달 챙길 일을 깔끔한 타임라인으로."],
            ["한눈에 수명", "보관함에서 물건별 남은 수명을 링으로. 초록·앰버·완료."],
            ["사진 · 보증", "사진 첨부, 보증·정품 등록일 저장, 영수증도 나중에 바로."],
        ],
        "final_h2": "다음 교체일을 미리 등록해 두세요.", "final_lede": "iPhone, iPad, Android 모두 무료.",
        "cycle_link": "칫솔부터 에어컨 필터까지, 교체·청소 주기 총정리 보기 →",
        "f_contact": "문의", "f_privacy": "개인정보 처리방침", "f_terms": "이용약관",
    },
    "ja": {
        "dir": "ja/", "lang": "ja", "font": '"Hiragino Kaku Gothic ProN", "Hiragino Sans", "Yu Gothic"', "shots": "ja",
        "title": "everykeep — 家事と車のお手入れ通知",
        "desc": "フィルターや消耗品の交換、掃除の周期、保証、エンジンオイルやタイヤなど車のメンテナンスまで — 忘れがちな管理をeverykeepが覚えて、その時が来たら知らせます。無料、記録は端末に保存されます。",
        "og_title": "everykeep — 代わりに覚えておく家事と車の管理",
        "og_desc": "忘れがちな家事と車のお手入れをひとつに。無料。",
        "kicker_num": "家事と車",
        "h1": "<span class=\"nb\">フィルター交換から</span><span class=\"nb\">掃除、</span><span class=\"nb\">車の消耗品まで、</span><br><span class=\"nb\">everykeepが</span><span class=\"nb\"><em>覚えて</em>おきます。</span>",
        "pairs": [["浄水フィルター", "交換 · 5日"], ["エアコンフィルター", "清掃 · 12日"], ["ノートPC保証", "満了 · 340日"], ["空気清浄機フィルター", "交換 · 今日"], ["エンジンオイル", "交換 · 21日"]],
        "sub": "フィルター交換、掃除の周期、保証の満了、車の消耗品 — 忘れがちな家事と車のお手入れをひとつに。その時が来たらeverykeepが覚えていて、そっと知らせます。無料。入力した記録は端末にだけ保存されます。",
        "note": "無料 · iPhone・iPad・Android",
        "badge_small": "ダウンロードは", "badge_aria": "App Store の everykeep",
        "chips": [["↻", "交換"], ["✦", "清掃"], ["🛡", "保証"], ["✓", "登録"]],
        "hero_alt": "everykeepのホーム画面 — これからのお手入れとキープイ",
        "marquee": ["浄水フィルター", "エアコン", "空気清浄機", "歯ブラシ", "コンタクト", "保証書", "正規登録", "清掃周期", "エンジンオイル", "タイヤ", "ワイパー"],
        "how_kicker": "使い方",
        "how_h2": "<em><span class=\"nb\">「前に</span><span class=\"nb\">やったの</span></em><span class=\"nb\"><em>いつ？」</em>から</span><span class=\"nb\">解決まで。</span>",
        "steps": [
            ["登録", "モノを追加", "モノと周期を登録 — 3か月ごとのフィルター、来年切れる保証のように。"],
            ["通知", "キープイが記憶", "日付を追って、その時が来る前に知らせます — 30・7・1日前、お好みで。"],
            ["完了", "ワンタップで完了", "完了を押すと次の日付が自動で。キープイも少し育ちます。"],
        ],
        "keepy_kicker": "キープイ", "keepy_num": "一緒に育つ",
        "keepy_h2": "<span class=\"nb\">記録するほど</span><span class=\"nb\"><em>育つ</em></span><span class=\"nb\">整理パートナー。</span>",
        "keepy_lede": "モノを登録したり、お手入れを終えたりすると、キープイがタネから満開へと育ちます。完了するたびに成長を見てみてください。",
        "keepy": [["タネ", "植えたばかり", "スタート"], ["芽", "育ち始め", "30 P"], ["葉", "成長中", "70 P"], ["満開", "満開", "150 P"]],
        "status_kicker": "ステータス", "status_num": "ひと目で",
        "status_h2": "<span class=\"nb\"><em>前もって</em></span><span class=\"nb\">見えます。</span>",
        "status_lede": "すべてのモノに信号がひとつ。余裕あり・もうすぐ・期限切れ — 探す手間も、表計算もなし。",
        "status": [["余裕あり", "記録済みで順調。"], ["もうすぐ", "通知の範囲に入りました。"], ["期限切れ", "そろそろお手入れを。"]],
        "shots_kicker": "画面", "shots_num": "iOS",
        "shots_h2": "<span class=\"nb\">やることが</span><span class=\"nb\">全部、</span><span class=\"nb\"><em>ひと目で</em></span><span class=\"nb\">わかります。</span>",
        "shots_caps": ["今日のお手入れ", "育つキープイ", "カレンダー"],
        "feat_kicker": "こだわり", "feat_num": "06",
        "feat_h2": "<span class=\"nb\">家事と</span><span class=\"nb\">車の管理に</span><span class=\"nb\">役立つ<em>機能。</em></span>",
        "feats": [
            ["記録は端末の中に", "登録したモノ・メモ・写真は、あなたの端末にだけ保存されます。アカウントも不要です。"],
            ["ちょうどいい通知", "モノごとに30・7・1日・当日の通知を選べます。必要な分だけ。"],
            ["育つキープイ", "記録して完了するたびに一段ずつ育つ、手描きの整理パートナー。"],
            ["カレンダー", "今週・今月のやることを、すっきりしたタイムラインで。"],
            ["寿命がひと目で", "収納庫でモノごとの残り寿命をリングで。緑・アンバー・完了。"],
            ["写真 · 保証", "写真を添付、保証・正規登録日を保存、レシートも後ですぐ。"],
        ],
        "final_h2": "<span class=\"nb\">次の</span><span class=\"nb\">交換日を、</span><span class=\"nb\">今のうちに</span><span class=\"nb\">登録しよう。</span>", "final_lede": "iPhone・iPad・Android で無料。",
        "f_contact": "お問い合わせ", "f_privacy": "プライバシーポリシー", "f_terms": "利用規約",
    },
    "zh": {
        "dir": "zh/", "lang": "zh-Hant", "font": '"PingFang TC"', "shots": "ja",
        "title": "everykeep — 居家與愛車保養提醒",
        "desc": "濾芯與耗材更換、清潔週期、保固到期，還有機油、輪胎等愛車保養 — 容易忘記的大小事，everykeep 幫你記住，時間到了就提醒。免費，你的紀錄只存在裝置上。",
        "og_title": "everykeep — 你忘記的，它替你記得",
        "og_desc": "家裡和愛車容易忘記的保養，通通收在一起。免費。",
        "kicker_num": "居家與愛車",
        "h1": "濾芯更換、打掃、愛車耗材，<br>everykeep <em>替你記得</em>。",
        "pairs": [["淨水器濾芯", "更換 · 5天後"], ["冷氣濾網", "清潔 · 12天後"], ["筆電保固", "到期 · 340天後"], ["空氣清淨機濾芯", "更換 · 就是今天"], ["機油", "更換 · 21天後"]],
        "sub": "濾芯更換、清潔週期、保固到期、愛車耗材 — 家裡和愛車容易忘記的保養，通通收在一起。時間快到了，everykeep 會替你記得，靜靜地提醒你。免費，你記下的紀錄只存在你的裝置上。",
        "note": "免費 · iPhone、iPad、Android",
        "badge_small": "立即下載", "badge_aria": "App Store 上的 everykeep",
        "chips": [["↻", "更換"], ["✦", "清潔"], ["🛡", "保固"], ["✓", "註冊"]],
        "hero_alt": "everykeep 首頁畫面，顯示即將到來的保養事項與 Keepy",
        "marquee": ["淨水器濾芯", "冷氣", "空氣清淨機", "牙刷頭", "隱形眼鏡", "保固卡", "產品註冊", "清潔週期", "機油", "輪胎", "雨刷"],
        "how_kicker": "使用方法",
        "how_h2": "從<em>「上次是什麼時候做的？」</em>到搞定為止。",
        "steps": [
            ["註冊", "新增一件物品", "登記物品和保養週期 — 像是每 3 個月換一次濾芯，或明年到期的保固。"],
            ["提醒", "everykeep 幫你記得", "追蹤日期，快到的時候提前提醒你 — 30、7、1 天前，都由你決定。"],
            ["完成", "點一下就搞定", "按下完成，下一次日期自動排好。Keepy 也會跟著長大一點。"],
        ],
        "keepy_kicker": "KEEPY", "keepy_num": "陪你一起成長",
        "keepy_h2": "越常保養，Keepy 就<em>長得越大</em>。",
        "keepy_lede": "每次登記物品或完成保養，Keepy 都會慢慢長大，從種子一路成長到開花。完成任務後，看看它長大了多少吧。",
        "keepy": [["種子", "剛種下", "起點"], ["新芽", "開始發芽", "30 點"], ["嫩葉", "慢慢長大", "70 點"], ["盛開", "完全長大", "150 點"]],
        "status_kicker": "狀態", "status_num": "一目瞭然",
        "status_h2": "<em>提前</em>看得到。",
        "status_lede": "每件物品都有一個簡單的燈號。時間還早、快到期、已逾期 — 不用翻找，也不用做表格。",
        "status": [["時間還早", "已登記，進度正常。"], ["快到期", "進入提醒範圍內。"], ["已逾期", "該處理了。"]],
        "shots_kicker": "畫面", "shots_num": "iOS",
        "shots_h2": "所有保養事項，<em>一眼看清</em>。",
        "shots_caps": ["今天要做的保養", "成長中的 Keepy", "行事曆時間軸"],
        "feat_kicker": "細節", "feat_num": "06",
        "feat_h2": "居家保養用得上的<em>功能。</em>",
        "feats": [
            ["紀錄只存在你的裝置", "你記下的物品、備註和照片只儲存在你的裝置上。不需要帳號。"],
            ["剛剛好的通知", "每件物品都能選擇 30 / 7 / 1 天前或當天提醒，只收到你需要的提醒。"],
            ["Keepy 陪你成長", "每次登記或完成保養，這位手繪的保養夥伴就會跟著升一級。"],
            ["行事曆時間軸", "本週、本月要做的保養，用清爽的時間軸一次看清。"],
            ["剩餘壽命一目瞭然", "收藏庫用圓環顯示每件物品的剩餘壽命 — 綠、橘、完成。"],
            ["照片與保固", "附上照片，保存保固與註冊日期，之後要找收據也方便。"],
        ],
        "final_h2": "先把下次更換的日期記下來吧。", "final_lede": "iPhone、iPad、Android 皆可免費使用。",
        "f_contact": "聯絡我們", "f_privacy": "隱私權政策", "f_terms": "使用條款",
    },
    "zh-hans": {
        "dir": "zh-hans/", "lang": "zh-Hans", "font": '"PingFang SC"', "shots": "ja",
        "title": "everykeep — 居家与爱车保养提醒",
        "desc": "滤芯与耗材更换、清洁周期、保修到期，还有机油、轮胎等爱车保养 — 容易忘记的大小事，everykeep 帮你记住，时间到了就提醒。免费，你的记录只存在设备上。",
        "og_title": "everykeep — 你忘记的，它替你记得",
        "og_desc": "家里和爱车容易忘记的保养，通通收在一起。免费。",
        "kicker_num": "居家与爱车",
        "h1": "滤芯更换、打扫、爱车耗材，<br>everykeep <em>替你记得</em>。",
        "pairs": [["净水器滤芯", "更换 · 5天后"], ["空调滤网", "清洁 · 12天后"], ["笔电保修", "到期 · 340天后"], ["空气净化器滤芯", "更换 · 就是今天"], ["机油", "更换 · 21天后"]],
        "sub": "滤芯更换、清洁周期、保修到期、爱车耗材 — 家里和爱车容易忘记的保养，通通收在一起。时间快到了，everykeep 会替你记得，静静地提醒你。免费，你记下的记录只存在你的设备上。",
        "note": "免费 · iPhone、iPad、Android",
        "badge_small": "立即下载", "badge_aria": "App Store 上的 everykeep",
        "chips": [["↻", "更换"], ["✦", "清洁"], ["🛡", "保修"], ["✓", "注册"]],
        "hero_alt": "everykeep 首页画面，显示即将到来的保养事项与 Keepy",
        "marquee": ["净水器滤芯", "空调", "空气净化器", "牙刷头", "隐形眼镜", "保修卡", "产品注册", "清洁周期", "机油", "轮胎", "雨刷"],
        "how_kicker": "使用方法",
        "how_h2": "从<em>「上次是什么时候做的？」</em>到搞定为止。",
        "steps": [
            ["注册", "添加一件物品", "登记物品和保养周期 — 像是每 3 个月换一次滤芯，或明年到期的保修。"],
            ["提醒", "everykeep 帮你记得", "追踪日期，快到的时候提前提醒你 — 30、7、1 天前，都由你决定。"],
            ["完成", "点一下就搞定", "按下完成，下一次日期自动排好。Keepy 也会跟着长大一点。"],
        ],
        "keepy_kicker": "KEEPY", "keepy_num": "陪你一起成长",
        "keepy_h2": "越常保养，Keepy 就<em>长得越大</em>。",
        "keepy_lede": "每次登记物品或完成保养，Keepy 都会慢慢长大，从种子一路成长到开花。完成任务后，看看它长大了多少吧。",
        "keepy": [["种子", "刚种下", "起点"], ["新芽", "开始发芽", "30 点"], ["嫩叶", "慢慢长大", "70 点"], ["盛开", "完全长大", "150 点"]],
        "status_kicker": "状态", "status_num": "一目了然",
        "status_h2": "<em>提前</em>看得到。",
        "status_lede": "每件物品都有一个简单的灯号。时间还早、快到期、已逾期 — 不用翻找，也不用做表格。",
        "status": [["时间还早", "已登记，进度正常。"], ["快到期", "进入提醒范围内。"], ["已逾期", "该处理了。"]],
        "shots_kicker": "画面", "shots_num": "iOS",
        "shots_h2": "所有保养事项，<em>一眼看清</em>。",
        "shots_caps": ["今天要做的保养", "成长中的 Keepy", "行事历时间轴"],
        "feat_kicker": "细节", "feat_num": "06",
        "feat_h2": "居家保养用得上的<em>功能。</em>",
        "feats": [
            ["记录只存在你的设备", "你记下的物品、备注和照片只保存在你的设备上。不需要账号。"],
            ["刚刚好的通知", "每件物品都能选择 30 / 7 / 1 天前或当天提醒，只收到你需要的提醒。"],
            ["Keepy 陪你成长", "每次登记或完成保养，这位手绘的保养伙伴就会跟着升一级。"],
            ["行事历时间轴", "本周、本月要做的保养，用清爽的时间轴一次看清。"],
            ["剩余寿命一目了然", "收藏库用圆环显示每件物品的剩余寿命 — 绿、橘、完成。"],
            ["照片与保修", "附上照片，保存保修与注册日期，之后要找收据也方便。"],
        ],
        "final_h2": "先把下次更换的日期记下来吧。", "final_lede": "iPhone、iPad、Android 均可免费使用。",
        "f_contact": "联系我们", "f_privacy": "隐私权政策", "f_terms": "使用条款",
    },
}


def hreflang_block():
    lines = [f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}">']
    for key, loc in LOCALES.items():
        lines.append(f'<link rel="alternate" hreflang="{loc["lang"]}" href="{BASE_URL}{loc["dir"]}">')
    return "\n".join(lines)


def lang_nav(cur_dir, rel):
    out = []
    for d, label in LANG_LABELS:
        cls = ' class="cur"' if d == cur_dir else ""
        href = (rel + d) if d else (rel if rel else "./")
        out.append(f'<a href="{href}"{cls}>{label}</a>')
    return "".join(out)


def badge(loc, el_id):
    href = APP_STORE_URL or "#"
    return (f'<a class="store-badge" id="{el_id}" href="{href}" aria-label="{loc["badge_aria"]}">{APPLE_SVG}'
            f'<span class="txt"><small>{loc["badge_small"]}</small><strong>App Store</strong></span></a>')


def play_badge(loc, el_id):
    """Google Play 버튼 — App Store 버튼과 같은 store-badge 모양, 문구는 짝을 맞춘다."""
    small = "Get it on" if loc["badge_small"] == "Download on the" else loc["badge_small"]
    aria = (loc["badge_aria"].replace("Download on the App Store", "Get it on Google Play")
            .replace("on the App Store", "on Google Play").replace("App Store", "Google Play"))
    return (f'<a class="store-badge" id="{el_id}" href="{PLAY_URL}" aria-label="{aria}">{PLAY_SVG}'
            f'<span class="txt"><small>{small}</small><strong>Google Play</strong></span></a>')


REDIRECT_SCRIPT = """<script>
/* Auto-detect browser language on first visit (root/en only). Respects a prior manual choice. */
(function(){
  try{
    if(/bot|crawl|spider|slurp|yeti|preview|lighthouse|headless/i.test(navigator.userAgent)) return;
    if(localStorage.getItem('ek_lang')) return;            // already chose/auto-routed before
    var n=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase();
    var hans=n.indexOf('zh')===0&&(n.indexOf('hans')>-1||/^zh-(cn|sg|my)/.test(n))&&n.indexOf('hant')<0;
    var d=n.indexOf('ko')===0?'ko/':n.indexOf('ja')===0?'ja/':hans?'zh-hans/':n.indexOf('zh')===0?'zh/':null;
    if(d){ localStorage.setItem('ek_lang', d==='ko/'?'ko':d==='ja/'?'ja':d==='zh-hans/'?'zh-hans':'zh'); location.replace(d); }
    else { localStorage.setItem('ek_lang','en'); }
  }catch(e){}
})();
</script>
"""

LANG_PERSIST_SCRIPT = """<script>
/* Remember the visitor's manual language choice so the root won't auto-redirect again. */
(function(){
  document.querySelectorAll('.lang a').forEach(function(a){
    a.addEventListener('click', function(){
      var h=a.getAttribute('href')||'';
      var c=h.indexOf('ko')>-1?'ko':h.indexOf('ja')>-1?'ja':h.indexOf('zh')>-1?'zh':'en';
      try{ localStorage.setItem('ek_lang', c); }catch(e){}
    });
  });
})();
</script>
"""


def render(key):
    loc = LOCALES[key]
    rel = "../" if loc["dir"] else ""
    redirect_script = REDIRECT_SCRIPT if loc["dir"] == "" else ""
    font_override = f'<style>body{{font-family:-apple-system,BlinkMacSystemFont,{loc["font"]},"Segoe UI",sans-serif}}</style>' if loc["font"] else ""
    chips = "".join(
        f'<div class="chip c{i+1}"><span class="g">{g}</span>{label}</div>'
        for i, (g, label) in enumerate(loc["chips"])
    )
    marquee = "".join(f"<span>{m}</span>" for m in loc["marquee"] * 2)
    steps = "".join(
        f'<div class="step"><span class="n">0{i+1}</span><span class="tag">{tag}</span><h3>{h}</h3><p>{p}</p></div>'
        for i, (tag, h, p) in enumerate(loc["steps"])
    )
    keepy_imgs = ["seed", "sprout", "leaf", "bloom"]
    keepy_rotations = ["-2deg", "1.5deg", "-1.5deg", "2deg"]
    keepy = "".join(
        f'<div class="keepy" style="--rot:{rot}"><img src="{rel}assets/keepy-{img}.png" alt="{name}" loading="lazy"><h3>{name}</h3><p>{cap}</p><span class="pt">{pt}</span></div>'
        for rot, img, (name, cap, pt) in zip(keepy_rotations, keepy_imgs, loc["keepy"])
    )
    growth_rotations = ["-5deg", "4deg", "-3deg", "5deg"]
    growth_tags = []
    for i, (img, rot) in enumerate(zip(keepy_imgs, growth_rotations)):
        name = loc["keepy"][i][0]
        growth_tags.append(f'<div class="g-tag punch" style="--rot:{rot}"><img src="{rel}assets/keepy-{img}.png" alt="{name}" loading="lazy"><span>{name}</span></div>')
        if i < len(keepy_imgs) - 1:
            growth_tags.append('<div class="g-arrow">→</div>')
    growth_strip = "".join(growth_tags)
    status_cls = ["green", "amber", "red"]
    status = "".join(
        f'<div class="status {c}"><span class="dot"></span><h3>{h}</h3><p>{p}</p></div>'
        for c, (h, p) in zip(status_cls, loc["status"])
    )
    shot_files = ["home", "keepy", "calendar"]
    shots = "".join(
        f'<figure><img class="shot-flat" src="{rel}assets/shot-{loc["shots"]}-{f}.png" alt="{cap}" loading="lazy"></figure>'
        for f, cap in zip(shot_files, loc["shots_caps"])
    )
    feats = "".join(f'<div class="feat"><h3>{h}</h3><p>{p}</p></div>' for h, p in loc["feats"])
    pairs_json = json.dumps(loc["pairs"], ensure_ascii=False)
    canonical = f"{BASE_URL}{loc['dir']}"
    # 주기 총정리 페이지는 한국어판만 있다 — 키가 없는 로케일은 빈 출력.
    cycle_link = f'\n    <p class="lede" style="margin-top:36px"><a href="cycle/">{loc["cycle_link"]}</a></p>' if "cycle_link" in loc else ""

    html = f"""<!doctype html>
<html lang="{loc['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{redirect_script}<title>{loc['title']}</title>
<meta name="description" content="{loc['desc']}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{loc['og_title']}">
<meta property="og:description" content="{loc['og_desc']}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:secure_url" content="{OG_IMAGE}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{loc['og_title']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="kkiruk studio">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{loc['og_title']}">
<meta name="twitter:description" content="{loc['og_desc']}">
<meta name="twitter:image" content="{OG_IMAGE}">
{hreflang_block()}
<link rel="icon" type="image/png" href="{rel}assets/icon-180.png">
<link rel="apple-touch-icon" href="{rel}assets/icon-180.png">
<link rel="stylesheet" href="{rel}assets/style.css">
{font_override}
<script src="/ga.js"></script>
</head>
<body>

<nav>
  <div class="wrap">
    <a class="wordmark" href="{rel if rel else './'}"><img src="{rel}assets/icon-180.png" alt=""><span>everykeep</span></a>
    <div class="lang">{lang_nav(loc['dir'], rel)}</div>
  </div>
</nav>

<header class="hero">
  <div class="ghost">e·k</div>
  <div class="wrap">

    <div class="grow-band">
      <div class="kicker light"><span>{loc['keepy_kicker']}</span><span class="rule"></span><span class="num">{loc['keepy_num']}</span></div>
      <div class="growth-strip">
        <div class="strip-line" aria-hidden="true"></div>
        {growth_strip}
      </div>
    </div>

    <div class="hero-grid">
      <div>
        <div class="kicker light"><span>everykeep</span><span class="rule"></span><span class="num">{loc['kicker_num']}</span></div>
        <h1>{loc['h1']}</h1>
        <div class="tag-demo punch">
          <span class="src" id="demoSrc">{loc['pairs'][0][0]}</span>
          <span class="arrow">→</span>
          <span class="dst" id="demoDst">{loc['pairs'][0][1]}</span>
        </div>
        <p class="sub">{loc['sub']}</p>
        <div class="cta">
          {badge(loc, 'storeLink')}
          {play_badge(loc, 'storeLinkPlay')}
          <span class="note">{loc['note']}</span>
        </div>
      </div>
      <div class="phone-col">
        {chips}
        <img class="shot-flat hero-shot" src="{rel}assets/shot-{loc['shots']}-home.png" alt="{loc['hero_alt']}">
      </div>
    </div>
  </div>
</header>

<div class="marquee" aria-hidden="true"><div class="track">{marquee}</div></div>

<section>
  <div class="wrap">
    <div class="kicker"><span>{loc['how_kicker']}</span><span class="rule"></span><span class="num">01–03</span></div>
    <h2>{loc['how_h2']}</h2>
    <div class="steps">{steps}</div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="kicker"><span>{loc['keepy_kicker']}</span><span class="rule"></span><span class="num">{loc['keepy_num']}</span></div>
    <h2>{loc['keepy_h2']}</h2>
    <p class="lede">{loc['keepy_lede']}</p>
    <div class="keepy-row">{keepy}</div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="kicker"><span>{loc['status_kicker']}</span><span class="rule"></span><span class="num">{loc['status_num']}</span></div>
    <h2>{loc['status_h2']}</h2>
    <p class="lede">{loc['status_lede']}</p>
    <div class="status-grid">{status}</div>
  </div>
</section>

<section class="shots">
  <div class="wrap">
    <div class="kicker"><span>{loc['shots_kicker']}</span><span class="rule"></span><span class="num">{loc['shots_num']}</span></div>
    <h2>{loc['shots_h2']}</h2>
    <div class="row">{shots}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="kicker"><span>{loc['feat_kicker']}</span><span class="rule"></span><span class="num">{loc['feat_num']}</span></div>
    <h2>{loc['feat_h2']}</h2>
    <div class="grid6">{feats}</div>{cycle_link}
  </div>
</section>

<section class="final">
  <div class="wrap">
    <h2>{loc['final_h2']}</h2>
    <p class="lede">{loc['final_lede']}</p>
    <div class="cta">{badge(loc, 'storeLink2')}{play_badge(loc, 'storeLinkPlay2')}</div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="brand"><img src="{rel}assets/icon-180.png" alt=""><strong>kkiruk studio</strong></div>
    <div class="links">
      <a href="mailto:kkirukstudio.help@gmail.com">{loc['f_contact']}</a>
      <a href="/legal/privacy/">{loc['f_privacy']}</a>
      <a href="/legal/terms/">{loc['f_terms']}</a>
    </div>
    <div>© 2026 kkiruk studio</div>
  </div>
</footer>

<script>
  // After App Store approval, set the real URL here (e.g. https://apps.apple.com/app/id1234567890)
  const APP_STORE_URL = "https://apps.apple.com/app/id6781988992";
  if (APP_STORE_URL) {{
    document.getElementById("storeLink").href = APP_STORE_URL;
    document.getElementById("storeLink2").href = APP_STORE_URL;
  }}

  const pairs = {pairs_json};
  const srcEl = document.getElementById("demoSrc");
  const dstEl = document.getElementById("demoDst");
  if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {{
    let i = 0;
    const sleep = (ms) => new Promise(r => setTimeout(r, ms));
    (async function loop() {{
      for (;;) {{
        const [src, dst] = pairs[i % pairs.length];
        dstEl.textContent = "";
        srcEl.textContent = "";
        for (const ch of src) {{ srcEl.textContent += ch; await sleep(70); }}
        await sleep(350);
        dstEl.textContent = dst;
        await sleep(2200);
        i++;
      }}
    }})();
  }}
</script>
{LANG_PERSIST_SCRIPT}</body>
</html>
"""
    out = ROOT / loc["dir"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)} ({len(html)} bytes)")


for key in LOCALES:
    render(key)

# Preserve discovery metadata and visible product facts after regeneration.
if __name__ == "__main__":
    import runpy as _seo_runpy
    from pathlib import Path as _SeoPath
    _seo_runpy.run_path(str(_SeoPath(__file__).resolve().parent.parent / "gen" / "refresh_seo.py"), run_name="__main__")
