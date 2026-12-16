# 시디놀의 아침 뉴스

매일 아침 오늘의 주요 AI 뉴스 5건을 날짜별 페이지로 올리는 아카이브 저장소입니다. GitHub Pages로 배포됩니다.

- 메인(목록): https://imaimd1308-cell.github.io/sidinol-news/
- 오늘의 호 예: https://imaimd1308-cell.github.io/sidinol-news/2026-12-16.html

## 구조

- `YYYY-MM-DD.html` — 그날의 뉴스레터. 한 번 올린 날짜 파일은 **절대 수정하지 않습니다**(영구 보관).
- `YYYY-MM-DD-card.png` — 그날의 카톡·SNS 공유용 카드 이미지. 크기는 **1200 × 630 px**로 매일 함께 생성합니다.
- `index.html` — 최신 호 안내 카드와 날짜별 아카이브 목록. 새 호가 올라올 때마다 최신 호 카드와 목록 맨 위만 갱신합니다.
- 각 날짜 페이지의 CSS는 파일 안에 포함되어 있어, 나중에 다른 파일을 고쳐도 지난 호의 모습이 바뀌지 않습니다.
- 각 날짜 페이지 `<head>`에는 카톡·SNS 링크 미리보기용 Open Graph 태그(`og:type`, `og:title`, `og:description`, `og:url`, `og:image`, `og:image:width`, `og:image:height`)를 넣습니다. `og:description`에는 그날 기사 핵심 키워드를 요약해 넣고, `og:image`는 그날의 카드 이미지 절대 주소(`https://imaimd1308-cell.github.io/sidinol-news/YYYY-MM-DD-card.png`)를 씁니다.

## 카드 이미지 만들기

그날의 카드(`YYYY-MM-DD-card.png`)는 같은 디자인 규칙을 지켜 매일 새로 만듭니다.

- 크기 1200 × 630 px(카톡 링크 미리보기와 단톡방 사진 첨부에 모두 잘 맞습니다).
- 내용: 상단 배지 `DAILY AI BRIEF · YYYY.MM.DD (요일)` + 제목 `시디놀의 아침 뉴스`, 가운데 오늘의 소식 5건 번호와 핵심 헤드라인 한 줄씩, 하단에 `요약 · 원문 링크 전체 보기 →`.
- 색: 포인트 `#4c3fb1`(딥 퍼플·인디고) + 따뜻한 오프화이트 배경.
- 글씨는 크고 또렷하게, 어떤 줄도 겹치거나 잘리지 않아야 합니다. 만든 뒤에는 이미지를 직접 열어 한글 깨짐·잘림이 없는지 확인합니다.
- 기존 날짜의 카드도 고치지 않고 그대로 보관합니다.

## 새 호 추가 순서

1. `YYYY-MM-DD.html`을 새로 만든다(기존 날짜 파일은 건드리지 않는다). 오늘의 주요 AI 소식 5선으로 구성한다.
2. `YYYY-MM-DD-card.png` 카드 이미지를 만들어 저장소 폴더에 함께 넣고, 새 날짜 페이지와 `index.html`의 `og:image`를 새 카드로 바꾼다(위 '카드 이미지 만들기' 참고).
3. `index.html`의 최신 호 카드(`#latest`)를 새 날짜로 바꾸고, 5건 제목을 모두 넣고 아카이브 목록 맨 위에 새 날짜를 추가한다.
4. `main` 브랜치에 commit & push하고, GitHub Pages에서 `YYYY-MM-DD-card.png`가 200 OK로 열리는지 확인한다.
