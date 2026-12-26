#!/usr/bin/env python3
"""og:title 은 있고 twitter:card 가 없는 페이지에 og 값 그대로 twitter 메타를 넣는다 (멱등)."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"drafts", "gen", "shots", ".git"}
OG = re.compile(r'<meta\s+property="og:([\w:]+)"\s+content="([^"]*)"\s*/?>')


def main():
    updated = 0
    for p in sorted(ROOT.rglob("*.html")):
        if SKIP & set(p.relative_to(ROOT).parts):
            continue
        html = p.read_text(encoding="utf-8")
        if re.search(r'http-equiv=["\x27]refresh', html, re.I) or "twitter:card" in html:
            continue
        tags = list(OG.finditer(html))
        og = {m[1]: m[2] for m in tags}
        if "title" not in og:
            continue
        lines = [f'<meta name="twitter:card" content="{"summary_large_image" if og.get("image") else "summary"}">']
        lines += [f'<meta name="twitter:{k}" content="{og[k]}">'
                  for k in ("title", "description", "image") if og.get(k)]
        end = tags[-1].end()
        p.write_text(html[:end] + "\n" + "\n".join(lines) + html[end:], encoding="utf-8")
        updated += 1
    print(f"social meta — {updated}개 추가")


if __name__ == "__main__":
    main()
