# 시디놀의 아침 뉴스

매일 아침 오늘의 주요 AI 뉴스 5건을 날짜별 페이지로 올리는 아카이브 저장소입니다. GitHub Pages로 배포됩니다.

- 메인(목록): https://imaimd1308-cell.github.io/sidinol-news/
- 오늘의 호 예: https://imaimd1308-cell.github.io/sidinol-news/2026-12-16.html

## 구조

- `YYYY-MM-DD.html` — 그날의 뉴스레터. 한 번 올린 날짜 파일은 **절대 수정하지 않습니다**(영구 보관).
- `index.html` — 최신 호 안내 카드와 날짜별 아카이브 목록. 새 호가 올라올 때마다 최신 호 카드와 목록 맨 위만 갱신합니다.
- 각 날짜 페이지의 CSS는 파일 안에 포함되어 있어, 나중에 다른 파일을 고쳐도 지난 호의 모습이 바뀌지 않습니다.
- 각 날짜 페이지 `<head>`에는 카톡·SNS 링크 미리보기용 Open Graph 태그(`og:type`, `og:title`, `og:description`, `og:url`)를 넣습니다. `og:description`에는 그날 기사 핵심 키워드를 요약해 넣습니다.

## 새 호 추가 순서

1. `YYYY-MM-DD.html`을 새로 만든다(기존 날짜 파일은 건드리지 않는다). 오늘의 주요 AI 소식 5선으로 구성한다.
2. `index.html`의 최신 호 카드(`#latest`)를 새 날짜로 바꾸고, 5건 제목을 모두 넣고 아카이브 목록 맨 위에 새 날짜를 추가한다.
3. `main` 브랜치에 commit & push한다.
