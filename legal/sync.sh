#!/bin/sh
# /legal/ 의 약관·개인정보 문서는 통합 문서(github.io 두 repo)의 사본이다.
# 원본을 고친 뒤 이 스크립트를 돌려 도메인 쪽 사본을 맞춘다.
# github.io 쪽도 계속 살아 있다 — 기존 앱들의 스토어·인앱 링크가 거기를 가리킨다.
#   원본 위치: LEGAL_SRC 환경변수로 변경 가능
set -e
SRC="${LEGAL_SRC:-$HOME/Find Local/LegalPages}"
HERE=$(cd "$(dirname "$0")" && pwd)

cp "$SRC/terms-of-service-app/index.html" "$HERE/terms/index.html"
cp "$SRC/privacy-policy-app/index.html" "$HERE/privacy/index.html"

# 도메인 안에서는 도메인 문서끼리 잇는다 (문서 간 상호 링크)
sed -i '' 's|https://kkiruk-studio.github.io/privacy-policy-app/|/legal/privacy/|g' "$HERE/terms/index.html"
sed -i '' 's|https://kkiruk-studio.github.io/terms-of-service-app/|/legal/terms/|g' "$HERE/privacy/index.html"

# 검색용 태그는 사본에만 둔다(canonical 이 도메인 주소라 원본에는 넣지 않음). cp 로 지워지므로 다시 넣는다
add_seo() {
  file="$1"; desc="$2"; url="$3"
  grep -q 'rel="canonical"' "$file" && return 0
  awk -v d="<meta name=\"description\" content=\"$desc\">" \
      -v c="<link rel=\"canonical\" href=\"$url\">" \
      '{ print } !done && /<\/title>/ { print d; print c; done = 1 } END { exit !done }' \
      "$file" > "$file.tmp" || { rm -f "$file.tmp"; echo "<title> 줄 없음: $file" >&2; exit 1; }
  mv "$file.tmp" "$file"
}
add_seo "$HERE/terms/index.html" "Terms of Service for kkiruk studio apps and games." "https://www.kkirukstudio.com/legal/terms/"
add_seo "$HERE/privacy/index.html" "Privacy Policy for kkiruk studio apps and games." "https://www.kkirukstudio.com/legal/privacy/"

echo "synced from $SRC"
