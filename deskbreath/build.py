#!/usr/bin/env python3
"""Generate index.html for every locale from one template.

Usage: python3 build.py
Output: ./index.html (en), ./ko/index.html, ./ja/index.html, ./zh/index.html
"""
import json, hashlib
import pathlib

ROOT = pathlib.Path(__file__).parent
CSS_V = hashlib.md5((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:8]
BASE_URL = "https://www.kkirukstudio.com/deskbreath/"

IOS_URL = "https://apps.apple.com/app/id6786591689"
MAC_URL = "https://apps.apple.com/app/id6786591689?platform=mac"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.app.kkiruk.deskbreath"

APPLE_SVG = '<svg viewBox="0 0 384 512" aria-hidden="true"><path d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>'

PLAY_SVG = '<svg viewBox="0 0 512 512" aria-hidden="true"><path d="M325.3 234.3L104.6 13l280.8 161.2-60.1 60.1zM47 0C34 6.8 25.3 19.2 25.3 35.3v441.3c0 16.1 8.7 28.5 21.7 35.3l256.6-256L47 0zm425.2 225.6l-58.9-34.1-65.7 64.5 65.7 64.5 60.1-34.1c18-14.3 18-46.5-1.2-60.8zM104.6 499l280.8-161.2-60.1-60.1L104.6 499z"/></svg>'

# (경로, 코드, 전체 라벨, 좁은 화면용 축약 라벨)
LANG_LABELS = [
    ("", "en", "EN", "EN"),
    ("ko/", "ko", "한국어", "한"),
    ("ja/", "ja", "日本語", "日"),
    ("zh/", "zh", "繁體中文", "繁"),
    ("zh-hans/", "zh-hans", "简体中文", "简"),
]

# 루트(en)로 들어온 방문자만 브라우저 언어에 맞는 로케일로 한 번 보낸다.
# 언어를 직접 고른 적이 있으면(localStorage) 그 선택이 항상 우선한다.
DETECT_JS = """<script>
(function(){
  try {
    if(/bot|crawl|spider|slurp|yeti|preview|lighthouse|headless/i.test(navigator.userAgent)) return;
    var pref = localStorage.getItem("db_lang");
    if (!pref) {
      var langs = navigator.languages || [navigator.language || ""];
      for (var i = 0; i < langs.length && !pref; i++) {
        var l = String(langs[i]).toLowerCase();
        if (l.indexOf("ko") === 0) pref = "ko";
        else if (l.indexOf("ja") === 0) pref = "ja";
        else if (l.indexOf("zh") === 0) pref = (l.indexOf("hant") < 0 && (l.indexOf("hans") > -1 || /^zh-(cn|sg|my)/.test(l))) ? "zh-hans" : "zh";
        else if (l.indexOf("en") === 0) pref = "en";
      }
    }
    if (pref && pref !== "en") {
      var base = location.pathname.replace(/[^\\/]*$/, "");
      location.replace(base + pref + "/" + location.search + location.hash);
    }
  } catch (e) {}
})();
</script>"""

LOCALES = {
    "en": {
        "dir": "", "lang": "en", "font": None, "shots": "en", "og_locale": "en_US", "alt_name": [],
        "title": "DeskBreath — A breathing circle in the corner of your screen",
        "desc": "One circle in your menu bar, counting four seconds in and six seconds out while you keep working. Stretch reminders you can skip, and a session that ends itself after ten hours. iPhone, Mac and Android, free to start, no subscription.",
        "og_title": "DeskBreath — Breathing timer for desk work",
        "og_desc": "A breathing circle that lives in the corner of your screen. iPhone, Mac and Android, free to start, no subscription.",
        "brand2": "Breathing timer",
        "h1": "It breathes in the<br>corner of your <em>screen</em>.",
        "sub": "One circle in the menu bar, counting four seconds in and six seconds out. You keep working; it keeps the rhythm.",
        "note": "Free to start · iPhone, Mac and Android · No subscription",
        "ios_cta": "App Store", "mac_cta": "Mac App Store",
        "orb_in": "Breathe in", "orb_out": "Breathe out",
        "rhythm_h2": "Four seconds in, <em>six seconds out</em>.",
        "rhythm_in": "<b>4s</b> in", "rhythm_out": "<b>6s</b> out",
        "rhythm_lede": "The default rhythm is four seconds in and six seconds out. You can switch to box breathing or 4-7-8, or set your own timings. Different haptics mark each phase so you can follow along without watching the screen.",
        "mac_h2": "On a Mac it just <em>stays on your screen</em>.",
        "mac_caps": [
            ["Or floating on top", "Track it out of the corner of your eye. It follows you across desktops."],
            ["Always up there", "Glance up mid-task and you can see whether you're on the in-breath or the out-breath."],
            ["Today's count", "Breaths and stretches for the day, without leaving what you were doing."],
        ],
        "phone_h2": "On iPhone it tells you with <em>haptics</em>, not the screen.",
        "phone_caps": [
            ["One tap to start", "Tap the circle to begin or pause. Distinct haptics mark inhale, hold and exhale."],
            ["Your rhythm", "Presets, or your own seconds. Reminder intervals in five-minute steps."],
            ["What you actually did", "Skipped reminders don't count. Only the ones you marked as done."],
        ],
        "plans_h2": "The basics are free. <em>Pro is one purchase.</em>",
        "plan_free_h": "Free", "plan_free_price": "Everything you need to start",
        "plan_free": [
            "The breathing circle, 4 in / 6 out",
            "Box breathing, 4-7-8, or your own seconds",
            "A different haptic for each phase",
            "Stretch reminders, any interval in 5-minute steps",
            "Skip a reminder when you can't stop",
            "The session ends itself after 10 hours",
            "Today's breaths and stretches",
        ],
        "plan_pro_h": "Pro", "plan_pro_price": "One purchase, no subscription",
        "plan_pro": [
            "7 shapes for the circle",
            "Your own colors, image and count direction",
            "Weekly stats and streaks",
            "Reminders only during your work hours",
            "iPhone and Mac in sync over iCloud",
        ],
        "final_h2": "Take a big breath, right now.",
        "f_contact": "Contact", "f_privacy": "Privacy", "f_terms": "Terms",
        "req": "iOS 17+ · macOS 14+",
    },
    "ko": {
        "dir": "ko/", "lang": "ko", "font": '"Apple SD Gothic Neo", "Pretendard"', "shots": "ko", "og_locale": "ko_KR", "alt_name": ["데스크브레스"],
        "title": "DeskBreath — 화면 한쪽에서 같이 숨 쉬는 호흡 원",
        "desc": "메뉴바 한 칸에 호흡 원 하나. 4초 들이쉬고 6초 내쉬는 리듬을 곁에서 세어줘요. 못 할 땐 건너뛰어도 되고, 세션은 10시간 뒤 알아서 끝나요. iPhone, Mac, Android 모두 무료로 시작하고 구독은 없어요.",
        "og_title": "DeskBreath — 업무용 호흡 타이머",
        "og_desc": "화면 한쪽에서 같이 숨 쉬는 호흡 원. iPhone, Mac, Android 모두 무료로 시작하고 구독은 없어요.",
        "brand2": "호흡 타이머",
        "h1": "화면 한쪽에서<br>같이 <em>숨 쉬어요</em>.",
        "sub": "메뉴바 한 칸에 호흡 원 하나. 4초 들이쉬고 6초 내쉬는 리듬을 곁에서 세어줘요. 하던 일은 그대로 두면 돼요.",
        "note": "무료로 시작 · iPhone, Mac, Android · 구독 없음",
        "ios_cta": "App Store", "mac_cta": "Mac App Store",
        "orb_in": "들숨", "orb_out": "날숨",
        "rhythm_h2": "4초 들이쉬고, <em>6초 내쉬고</em>.",
        "rhythm_in": "들숨 <b>4초</b>", "rhythm_out": "날숨 <b>6초</b>",
        "rhythm_lede": "기본 호흡은 4초 들숨, 6초 날숨으로 설정돼 있어요. 박스 호흡이나 4-7-8로 바꿔도 되고, 초를 직접 정해도 돼요. 단계가 바뀔 때마다 햅틱이 달라서 화면은 안 봐도 돼요.",
        "mac_h2": "맥에선 <em>하던 화면 위에</em> 그냥 둬요.",
        "mac_caps": [
            ["문서 위에 띄워도 돼요", "곁눈으로 리듬만 따라가면 돼요. 데스크톱을 옮겨 다녀도 따라와요."],
            ["늘 거기 있어요", "일하다 한 번 올려다보면 지금 들숨인지 날숨인지 바로 보여요."],
            ["오늘 얼마나 했는지", "숨 고른 횟수랑 스트레칭 기록을 하던 자리에서 바로 봐요."],
        ],
        "phone_h2": "iPhone에선 화면을 보지 않아도 <em>햅틱으로</em> 알려줘요.",
        "phone_caps": [
            ["탭 한 번으로", "호흡 원을 탭하면 시작하고 멈춰요. 들숨·멈춤·날숨이 각각 다른 햅틱으로 와요."],
            ["내 리듬대로", "프리셋을 쓰거나 초를 직접 정하고, 알림 주기는 5분 단위로 맞춰요."],
            ["완료한 것만 기록", "건너뛴 건 안 세요. \"했어요\"를 누른 것만 오늘 기록에 남아요."],
        ],
        "plans_h2": "기본 기능은 무료, <em>Pro는 한 번 결제</em>.",
        "plan_free_h": "무료", "plan_free_price": "시작하는 데 필요한 건 다 있어요",
        "plan_free": [
            "호흡 원과 4초 들숨 · 6초 날숨",
            "박스 호흡, 4-7-8, 직접 정한 초",
            "단계마다 다른 햅틱",
            "스트레칭 알림, 5분 단위로 주기 설정",
            "지금 못 하면 알림에서 바로 건너뛰기",
            "세션은 10시간 뒤 알아서 종료",
            "오늘의 호흡 · 스트레칭 횟수",
        ],
        "plan_pro_h": "Pro", "plan_pro_price": "평생 한 번 결제, 구독 없음",
        "plan_pro": [
            "호흡 원 모양 7종",
            "색과 이미지, 카운트 방향 바꾸기",
            "주간 통계와 스트릭",
            "정해둔 업무 시간에만 알림",
            "iCloud로 iPhone과 Mac 기록 동기화",
        ],
        "final_h2": "지금 크게 숨 쉬어보세요.",
        "f_contact": "문의", "f_privacy": "개인정보 처리방침", "f_terms": "이용약관",
        "req": "iOS 17+ · macOS 14+",
    },
    "ja": {
        "dir": "ja/", "lang": "ja", "font": '"Hiragino Maru Gothic ProN", "Hiragino Kaku Gothic ProN", "Yu Gothic"', "shots": "ja", "og_locale": "ja_JP", "alt_name": ["デスクブレス"],
        "title": "DeskBreath — 画面のすみで一緒に呼吸するオーブ",
        "desc": "メニューバーにオーブがひとつ。4秒吸って6秒吐くリズムをそばで数えます。できないときは飛ばせて、セッションは10時間で自動終了。iPhone・Mac・Android、どれも無料で始められてサブスクはありません。",
        "og_title": "DeskBreath — デスクワーク向け呼吸タイマー",
        "og_desc": "画面のすみで一緒に呼吸するオーブ。iPhone・Mac・Android、どれも無料で始められてサブスクなし。",
        "brand2": "呼吸タイマー",
        "h1": "画面のすみで<br>一緒に<em>呼吸します</em>。",
        "sub": "メニューバーにオーブがひとつ。4秒吸って6秒吐くリズムをそばで数えます。手を止めなくて大丈夫です。",
        "note": "無料で開始 · iPhone・Mac・Android · サブスクなし",
        "ios_cta": "App Store", "mac_cta": "Mac App Store",
        "orb_in": "吸う", "orb_out": "吐く",
        "rhythm_h2": "4秒吸って、<em>6秒吐く</em>。",
        "rhythm_in": "吸う <b>4秒</b>", "rhythm_out": "吐く <b>6秒</b>",
        "rhythm_lede": "基本は4秒吸って、6秒吐くリズムです。ボックス呼吸や4-7-8に切り替えたり、秒数を自分で決めたりできます。段階ごとに振動が変わるので、画面を見ずにリズムを確認できます。",
        "mac_h2": "Mac では<em>作業画面の上に</em>そのまま。",
        "mac_caps": [
            ["書類の上に浮かせても", "視界の端でリズムを追うだけ。デスクトップを移動しても最前面のままです。"],
            ["いつもそこに", "作業中にふと目を上げれば、いま吸うところか吐くところかがすぐ分かります。"],
            ["今日の回数", "呼吸とストレッチの記録を、作業していた場所でそのまま確認できます。"],
        ],
        "phone_h2": "iPhone では画面を見なくても<em>触覚で</em>知らせます。",
        "phone_caps": [
            ["タップひとつで", "オーブをタップすれば開始と一時停止。吸う・止める・吐くが違う触覚で届きます。"],
            ["自分のリズムで", "プリセットでも、秒数の自由設定でも。通知の間隔は5分刻みです。"],
            ["やった分だけ", "飛ばした分は数えません。「やった」を押した分だけ今日の記録に残ります。"],
        ],
        "plans_h2": "基本機能は無料、<em>Pro は買い切り</em>。",
        "plan_free_h": "無料", "plan_free_price": "始めるのに必要なものは全部",
        "plan_free": [
            "呼吸オーブと 吸う4秒・吐く6秒",
            "ボックス呼吸、4-7-8、秒数の自由設定",
            "段階ごとに違う触覚",
            "ストレッチ通知、5分刻みの間隔設定",
            "できないときは通知からそのままスキップ",
            "セッションは10時間で自動終了",
            "今日の呼吸とストレッチの回数",
        ],
        "plan_pro_h": "Pro", "plan_pro_price": "買い切り一回、サブスクなし",
        "plan_pro": [
            "オーブの形 7種類",
            "色と画像、カウントの向きの変更",
            "週間統計とストリーク",
            "決めた勤務時間だけ通知",
            "iPhone と Mac を iCloud でひとつに",
        ],
        "final_h2": "いまひとつ、深呼吸してみてください。",
        "f_contact": "お問い合わせ", "f_privacy": "プライバシーポリシー", "f_terms": "利用規約",
        "req": "iOS 17+ · macOS 14+",
    },
    "zh": {
        "dir": "zh/", "lang": "zh-Hant", "font": '"PingFang TC", "Heiti TC"', "shots": "en", "og_locale": "zh_TW", "alt_name": [],
        "title": "DeskBreath — 在螢幕角落陪你呼吸的圓",
        "desc": "選單列上一顆呼吸圓，替你數著吸氣 4 秒、吐氣 6 秒。忙的時候可以跳過，工作時段滿 10 小時會自動結束。iPhone、Mac 與 Android，免費開始，沒有訂閱。",
        "og_title": "DeskBreath — 專為辦公設計的呼吸計時器",
        "og_desc": "在螢幕角落陪你呼吸的圓。iPhone、Mac 與 Android，免費開始，沒有訂閱。",
        "brand2": "呼吸計時器",
        "h1": "在螢幕角落，<br>陪你<em>一起呼吸</em>。",
        "sub": "選單列上一顆呼吸圓，替你數著吸氣 4 秒、吐氣 6 秒。手邊的事照做就好。",
        "note": "免費開始 · iPhone、Mac 與 Android · 沒有訂閱",
        "ios_cta": "App Store", "mac_cta": "Mac App Store",
        "orb_in": "吸氣", "orb_out": "吐氣",
        "rhythm_h2": "吸氣 4 秒，<em>吐氣 6 秒</em>。",
        "rhythm_in": "吸氣 <b>4 秒</b>", "rhythm_out": "吐氣 <b>6 秒</b>",
        "rhythm_lede": "預設節奏是吸氣4秒、吐氣6秒。也可以切換成箱式呼吸、4-7-8，或自行設定秒數。每個階段都有不同的震動，不看螢幕也能跟上節奏。",
        "mac_h2": "在 Mac 上，就<em>留在你的畫面上</em>。",
        "mac_caps": [
            ["也可以浮在文件上", "用眼角餘光跟著節奏就好，換到別的桌面也依然在最上層。"],
            ["一直都在那裡", "工作到一半抬頭看一眼，就知道現在該吸還是該吐。"],
            ["今天做了多少", "呼吸與伸展的紀錄，就在你工作的地方直接看。"],
        ],
        "phone_h2": "在 iPhone 上不用看螢幕，用<em>震動</em>提醒。",
        "phone_caps": [
            ["輕點一下開始", "點一下呼吸圓就開始或暫停，吸氣、停頓、吐氣各有不同的震動。"],
            ["照你的節奏", "用預設或自訂秒數，提醒間隔以 5 分鐘為單位調整。"],
            ["只算真的做到的", "跳過的不計入，只有按下「完成」的才會留在今天的紀錄裡。"],
        ],
        "plans_h2": "基本功能免費，<em>Pro 只付一次</em>。",
        "plan_free_h": "免費", "plan_free_price": "開始需要的都在這裡",
        "plan_free": [
            "呼吸圓與 吸氣 4 秒、吐氣 6 秒",
            "箱式呼吸、4-7-8、自訂秒數",
            "每個階段不同的震動",
            "伸展提醒，間隔以 5 分鐘為單位",
            "忙的時候可以直接從通知跳過",
            "工作時段滿 10 小時自動結束",
            "今天的呼吸與伸展次數",
        ],
        "plan_pro_h": "Pro", "plan_pro_price": "一次付費，沒有訂閱",
        "plan_pro": [
            "7 種呼吸圓造型",
            "自訂顏色、圖片與倒數方向",
            "週統計與連續紀錄",
            "只在設定好的工作時段提醒",
            "iPhone 與 Mac 透過 iCloud 同步",
        ],
        "final_h2": "現在，先深深吸一口氣。",
        "f_contact": "聯絡我們", "f_privacy": "隱私權政策", "f_terms": "使用條款",
        "req": "iOS 17+ · macOS 14+",
    },
    "zh-hans": {
        "dir": "zh-hans/", "lang": "zh-Hans", "font": '"PingFang SC", "Heiti SC"', "shots": "en", "og_locale": "zh_CN", "alt_name": [],
        "title": "DeskBreath — 在屏幕角落陪你呼吸的圆",
        "desc": "菜单列上一颗呼吸圆，替你数着吸气 4 秒、吐气 6 秒。忙的时候可以跳过，工作时段满 10 小时会自动结束。iPhone、Mac 与 Android，免费开始，没有订阅。",
        "og_title": "DeskBreath — 专为办公设计的呼吸计时器",
        "og_desc": "在屏幕角落陪你呼吸的圆。iPhone、Mac 与 Android，免费开始，没有订阅。",
        "brand2": "呼吸计时器",
        "h1": "在屏幕角落，<br>陪你<em>一起呼吸</em>。",
        "sub": "菜单列上一颗呼吸圆，替你数着吸气 4 秒、吐气 6 秒。手边的事照做就好。",
        "note": "免费开始 · iPhone、Mac 与 Android · 没有订阅",
        "ios_cta": "App Store", "mac_cta": "Mac App Store",
        "orb_in": "吸气", "orb_out": "吐气",
        "rhythm_h2": "吸气 4 秒，<em>吐气 6 秒</em>。",
        "rhythm_in": "吸气 <b>4 秒</b>", "rhythm_out": "吐气 <b>6 秒</b>",
        "rhythm_lede": "默认节奏是吸气4秒、吐气6秒。也可以切换成箱式呼吸、4-7-8，或自行设置秒数。每个阶段都有不同的震动，不看屏幕也能跟上节奏。",
        "mac_h2": "在 Mac 上，就<em>留在你的画面上</em>。",
        "mac_caps": [
            ["也可以浮在文档上", "用眼角余光跟着节奏就好，换到别的桌面也依然在最上层。"],
            ["一直都在那里", "工作到一半抬头看一眼，就知道现在该吸还是该吐。"],
            ["今天做了多少", "呼吸与伸展的记录，就在你工作的地方直接看。"],
        ],
        "phone_h2": "在 iPhone 上不用看屏幕，用<em>震动</em>提醒。",
        "phone_caps": [
            ["轻点一下开始", "点一下呼吸圆就开始或暂停，吸气、停顿、吐气各有不同的震动。"],
            ["照你的节奏", "用默认或自订秒数，提醒间隔以 5 分钟为单位调整。"],
            ["只算真的做到的", "跳过的不计入，只有按下「完成」的才会留在今天的记录里。"],
        ],
        "plans_h2": "基本功能免费，<em>Pro 只付一次</em>。",
        "plan_free_h": "免费", "plan_free_price": "开始需要的都在这里",
        "plan_free": [
            "呼吸圆与 吸气 4 秒、吐气 6 秒",
            "箱式呼吸、4-7-8、自订秒数",
            "每个阶段不同的震动",
            "伸展提醒，间隔以 5 分钟为单位",
            "忙的时候可以直接从通知跳过",
            "工作时段满 10 小时自动结束",
            "今天的呼吸与伸展次数",
        ],
        "plan_pro_h": "Pro", "plan_pro_price": "一次付费，没有订阅",
        "plan_pro": [
            "7 种呼吸圆造型",
            "自订颜色、图片与倒数方向",
            "周统计与连续记录",
            "只在设置好的工作时段提醒",
            "iPhone 与 Mac 通过 iCloud 同步",
        ],
        "final_h2": "现在，先深深吸一口气。",
        "f_contact": "联系我们", "f_privacy": "隐私权政策", "f_terms": "使用条款",
        "req": "iOS 17+ · macOS 14+",
    },
}


def hreflang_block():
    lines = [f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}">']
    for key, loc in LOCALES.items():
        lines.append(f'<link rel="alternate" hreflang="{loc["lang"]}" href="{BASE_URL}{loc["dir"]}">')
    return "\n".join(lines)


def jsonld_block(loc):
    """SoftwareApplication 구조화 데이터 — 검색·AI 추천의 입력.
    Mac 이 주 무대인 앱이라 operatingSystem/downloadUrl 에 macOS 를 반드시 포함한다."""
    data = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "DeskBreath",
        "applicationCategory": "HealthApplication",
        "operatingSystem": "macOS 14.0 or later, iOS 17.0 or later, Android",
        "url": f"{BASE_URL}{loc['dir']}",
        "description": loc["desc"],
        "image": f"{BASE_URL}assets/icon-180.png",
        "inLanguage": loc["lang"],
        "softwareVersion": "1.0.1",
        "downloadUrl": MAC_URL,
        "installUrl": IOS_URL,
        "sameAs": [IOS_URL, MAC_URL, PLAY_URL],
        "featureList": loc["plan_free"],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "kkiruk studio",
                      "url": "https://www.kkirukstudio.com/"},
    }
    if loc["alt_name"]:
        data["alternateName"] = loc["alt_name"]
    body = json.dumps(data, ensure_ascii=False, indent=2)
    # 사이트 공용 마커 — 전역 JSON-LD 주입 도구가 이 블록을 중복 추가하지 않고 교체하도록 유지
    return ('<!-- jsonld:app:begin -->\n'
            f'<script type="application/ld+json">\n{body}\n</script>\n'
            '<!-- jsonld:app:end -->')


def lang_nav(cur_dir, rel):
    out = []
    for d, code, label, abbr in LANG_LABELS:
        cls = ' class="cur"' if d == cur_dir else ""
        href = (rel + d) if d else (rel if rel else "./")
        out.append(f'<a href="{href}" data-lang="{code}"{cls}>'
                   f'<span class="lg-full">{label}</span><span class="lg-abbr">{abbr}</span></a>')
    return "".join(out)


def badges(loc, suffix):
    ios = (f'<a class="store-badge" id="storeLink{suffix}" href="{IOS_URL}" target="_blank" rel="noopener">'
           f'{APPLE_SVG}<span>{loc["ios_cta"]}</span></a>')
    mac = (f'<a class="store-badge" id="storeLink{suffix}-mac" href="{MAC_URL}" target="_blank" rel="noopener">'
           f'{APPLE_SVG}<span>{loc["mac_cta"]}</span></a>')
    play = (f'<a class="store-badge" id="storeLink{suffix}-play" href="{PLAY_URL}" target="_blank" rel="noopener">'
            f'{PLAY_SVG}<span>Google Play</span></a>')
    return ios + mac + play


def render(key):
    loc = LOCALES[key]
    rel = "../" if loc["dir"] else ""
    detect = DETECT_JS if not loc["dir"] else ""
    font_override =(f'<style>body{{font-family:ui-rounded,"SF Pro Rounded",-apple-system,{loc["font"]},system-ui,sans-serif}}</style>'
                     if loc["font"] else "")

    mac_shots = "".join(
        f'<figure class="shot{cls}"><img src="{rel}assets/macreal-{name}-{loc["shots"]}.png" alt="" width="{w}" height="{ht}" loading="lazy">'
        f'<figcaption><b>{h}</b>{p}</figcaption></figure>'
        for (name, w, ht, cls), (h, p) in zip(
            [("orb", 750, 440, " wide"), ("menubar", 528, 932, ""), ("stats", 840, 1000, "")], loc["mac_caps"]
        )
    )
    phone_files = ["01-main-active", "02-settings", "03-stats"]
    phone_shots = "".join(
        f'<figure><img src="{rel}assets/shot-{loc["shots"]}-{f}.png" alt="" width="396" height="860" loading="lazy">'
        f'<figcaption><b>{h}</b>{p}</figcaption></figure>'
        for f, (h, p) in zip(phone_files, loc["phone_caps"])
    )
    free_items = "".join(f"<li>{t}</li>" for t in loc["plan_free"])
    pro_items = "".join(f"<li>{t}</li>" for t in loc["plan_pro"])
    orb_labels_json = json.dumps({"in": loc["orb_in"], "out": loc["orb_out"]}, ensure_ascii=False)

    html = f"""<!doctype html>
<html lang="{loc['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{detect}
<title>{loc['title']}</title>
<meta name="description" content="{loc['desc']}">
<meta property="og:title" content="{loc['og_title']}">
<meta property="og:description" content="{loc['og_desc']}">
<meta property="og:image" content="{BASE_URL}assets/icon-180.png">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE_URL}{loc['dir']}">
<meta property="og:site_name" content="DeskBreath">
<meta property="og:locale" content="{loc['og_locale']}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{loc['og_title']}">
<meta name="twitter:description" content="{loc['og_desc']}">
<meta name="twitter:image" content="{BASE_URL}assets/icon-180.png">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#E8EAEE">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#16181D">
<link rel="canonical" href="{BASE_URL}{loc['dir']}">
{hreflang_block()}
<link rel="icon" type="image/png" href="{rel}assets/icon-180.png">
<link rel="apple-touch-icon" href="{rel}assets/icon-180.png">
<link rel="stylesheet" href="{rel}assets/style.css?v={CSS_V}">
{font_override}
{jsonld_block(loc)}
</head>
<body>

<nav>
  <div class="wrap">
    <a class="wordmark" href="{rel if rel else './'}">
      <img src="{rel}assets/icon-180.png" alt="">
      <span>DeskBreath</span><span class="l2">{loc['brand2']}</span>
    </a>
    <div class="lang">{lang_nav(loc['dir'], rel)}</div>
  </div>
</nav>

<header class="hero">
  <div class="wrap">
    <div>
      <h1>{loc['h1']}</h1>
      <p class="sub">{loc['sub']}</p>
      <div class="cta">{badges(loc, '1')}</div>
      <p class="note">{loc['note']}</p>
    </div>
    <div class="orb-stage">
      <div class="orb-wrap">
        <div class="orb" id="orb"></div>
        <div class="orb-count" id="orbCount">4</div>
      </div>
      <div class="orb-label" id="orbLabel">{loc['orb_in']}</div>
    </div>
  </div>
</header>

<section class="rhythm">
  <div class="wrap">
    <h2>{loc['rhythm_h2']}</h2>
    <div class="bar"><span class="in"></span><span class="out"></span></div>
    <div class="bar-keys"><span>{loc['rhythm_in']}</span><span>{loc['rhythm_out']}</span></div>
    <p class="lede">{loc['rhythm_lede']}</p>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>{loc['mac_h2']}</h2>
    <div class="shelf mac">{mac_shots}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>{loc['phone_h2']}</h2>
    <div class="shelf phone">{phone_shots}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>{loc['plans_h2']}</h2>
    <div class="plans">
      <div class="plan">
        <h3>{loc['plan_free_h']}</h3>
        <p class="price">{loc['plan_free_price']}</p>
        <ul>{free_items}</ul>
      </div>
      <div class="plan pro">
        <h3>{loc['plan_pro_h']}</h3>
        <p class="price">{loc['plan_pro_price']}</p>
        <ul>{pro_items}</ul>
      </div>
    </div>
  </div>
</section>

<section class="final">
  <div class="wrap">
    <h2>{loc['final_h2']}</h2>
    <div class="cta">{badges(loc, '2')}</div>
    <p class="note">{loc['req']}</p>
  </div>
</section>

<footer>
  <div class="wrap">
    <div>© 2026 kkiruk studio</div>
    <div class="f-links">
      <a href="mailto:kkirukstudio.help@gmail.com">{loc['f_contact']}</a>
      <a href="/legal/privacy/">{loc['f_privacy']}</a>
      <a href="/legal/terms/">{loc['f_terms']}</a>
    </div>
  </div>
</footer>

<button class="dock" id="dock" aria-label="{loc['orb_in']} / {loc['orb_out']}" aria-pressed="false">
  <span class="dock-orb" id="dockOrb"></span><span class="dock-count" id="dockCount">4</span>
</button>

<script>
  // 직접 고른 언어는 기억해서, 다음에 루트로 들어와도 자동 감지보다 우선한다.
  document.querySelectorAll(".lang a").forEach(function (a) {{
    a.addEventListener("click", function () {{
      try {{ localStorage.setItem("db_lang", a.dataset.lang); }} catch (e) {{}}
    }});
  }});

  // 앱과 같은 리듬: 들숨 4초에 커지고, 날숨 6초에 작아진다.
  const labels = {orb_labels_json};
  const orb = document.getElementById("orb");
  const orbCount = document.getElementById("orbCount");
  const orbLabel = document.getElementById("orbLabel");
  const dock = document.getElementById("dock");
  const dockOrb = document.getElementById("dockOrb");
  const dockCount = document.getElementById("dockCount");
  const css = getComputedStyle(document.documentElement);
  const IN = css.getPropertyValue("--inhale").trim();
  const OUT = css.getPropertyValue("--exhale").trim();

  let paused = false;
  dock.addEventListener("click", () => {{
    paused = !paused;
    dock.classList.toggle("paused", paused);
    dock.setAttribute("aria-pressed", String(paused));
  }});

  // 히어로를 지나가면 화면 구석에 도킹해 계속 호흡한다 (맥 플로팅 호흡 원과 같은 동작)
  const hero = document.querySelector(".hero");
  if ("IntersectionObserver" in window) {{
    new IntersectionObserver(
      ([e]) => dock.classList.toggle("on", !e.isIntersecting),
      {{ threshold: 0 }}
    ).observe(hero);
  }}

  if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {{
    const sleep = (ms) => new Promise(r => setTimeout(r, ms));
    const phase = async (n, seconds, scale, color, label) => {{
      orbLabel.textContent = label;
      for (const el of [orb, dockOrb]) {{
        el.style.transition = "transform " + seconds + "s linear, background-color " + seconds + "s linear";
        el.style.transform = "scale(" + scale + ")";
        el.style.backgroundColor = color;
      }}
      const step = seconds * 1000 / (n + 1);
      for (let i = n; i >= 0; i--) {{
        orbCount.textContent = i;
        dockCount.textContent = i;
        await sleep(step);
      }}
    }};
    (async function loop() {{
      for (;;) {{
        while (paused) await sleep(200);
        await phase(4, 4, 1, IN, labels.in);
        while (paused) await sleep(200);
        await phase(6, 6, 0.62, OUT, labels.out);
      }}
    }})();
  }}
</script>
<script src="/ga.js"></script>
</body>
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
