#!/usr/bin/env python3
"""화면에 보이는 <section class="faq"> 의 질문·답으로 FAQPage JSON-LD 주입 (멱등).

질문·답은 페이지의 <details><summary> 텍스트를 그대로 쓴다. 새 카피를 만들지 않는다.
⚠️ 랜딩 build.py 재생성 후에는 refresh_seo.py 를 다시 돌려야 복원된다.

Usage: python3 gen/gen_faq_jsonld.py
"""
import json, pathlib, re
from html import unescape

ROOT = pathlib.Path(__file__).resolve().parent.parent
BEGIN, END = "<!-- jsonld:faq:begin -->", "<!-- jsonld:faq:end -->"
SKIP = {"drafts", "gen", "shots", ".git"}


def text(fragment):
    # 블록 태그 경계만 공백으로 (인라인 태그에 공백을 넣으면 일본어·중국어 문장이 벌어진다)
    fragment = re.sub(r"<br\s*/?>|</(?:p|li|div|ul|ol)>", " ", fragment)
    return " ".join(unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def build(html):
    questions = []
    for section in re.findall(r'<section class="faq".*?</section>', html, re.S):
        for q, a in re.findall(r"<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>", section, re.S):
            questions.append({"@type": "Question", "name": text(q),
                              "acceptedAnswer": {"@type": "Answer", "text": text(a)}})
    if not questions:
        return None
    canon = unescape(re.search(r'<link\s+rel="canonical"\s+href="(.*?)"', html, re.I)[1])
    lang = re.search(r'<html\s+[^>]*lang="(.*?)"', html, re.I)[1]
    data = {"@context": "https://schema.org", "@type": "FAQPage", "@id": canon + "#faq",
            "inLanguage": lang, "mainEntity": questions}
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'{BEGIN}\n<script type="application/ld+json">\n{body}\n</script>\n{END}\n'


def main():
    done = []
    for p in sorted(ROOT.rglob("*.html")):
        if SKIP & set(p.relative_to(ROOT).parts):
            continue
        html = p.read_text(encoding="utf-8")
        if re.search(r'http-equiv=["\x27]refresh', html, re.I):
            continue
        block = build(html)
        old = re.search(re.escape(BEGIN) + ".*?" + re.escape(END) + r"\n?", html, re.S)
        if old:
            new = html[:old.start()] + (block or "") + html[old.end():]
        elif block:
            # gen_jsonld.py 는 자기 블록을 </head> 직전에 다시 넣으므로, 그 앞에 두어야 순서가 고정된다
            marker = "<!-- jsonld:app:begin -->" if "<!-- jsonld:app:begin -->" in html else "</head>"
            new = html.replace(marker, block + marker, 1)
        else:
            continue
        if new != html:
            p.write_text(new, encoding="utf-8")
        if block:
            done.append(str(p.relative_to(ROOT)))
    print(f"FAQPage JSON-LD: {len(done)} pages — {', '.join(done)}")


if __name__ == "__main__":
    main()
