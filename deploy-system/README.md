# deploy-system — 시디놀의 아침 뉴스 생성·배포 스크립트

`imaimd1308-cell/sidinol-news` 저장소에 발행되는 「시디놀의 아침 뉴스」를 만들고 검증하는 소스와 재료를 모아 둔 폴더입니다. 발행 규칙은 저장소 루트의 [`../README.md`](../README.md)를 따릅니다.

## 현재 쓰는 파일 (최신 2026-12-25 기준)

| 파일 | 역할 |
| --- | --- |
| `build_20261225.py` | 2026-12-25 호 생성. 전날 페이지(`2026-12-24.html`)와 `index.html`을 틀으로 삼아 기사 5건·날짜·`archive.json`·공유 정보를 바꿔 `2026-12-25.html`, `index.html`, `archive.json`을 씁니다. |
| `make_card_20261225.py` | 2026-12-25 공유 카드(`1200×630`, `2026-12-25-card.png`) 생성. 배경 위에 네이비 오버레이·골드 테두리·제목·날짜 배지를 그립니다. |
| `check_20261225_local.py` | 로컬 검증. `2026-12-25.html`·`index.html`의 일반/`?share=1` 화면을 390×844 뷰포트로 열어 카드 줄 수·공유바·OG 태그·지난 호 목록·콘솔 오류를 확인합니다. |
| `og_bg_navy_gold.png` | 카드 배경 원본(`1344×756`). `make_card_*.py`가 1200×630 비율로 잘라 씁니다. |

## `archive/` — 지난 호·이전 시안 스크립트

| 파일 | 역할 |
| --- | --- |
| `build_20261222.py` ~ `build_20261224.py`, `make_news_20261218.py` ~ `make_news_20261221.py` | 12-18 ~ 12-24 호 뉴스 페이지·`index.html`·`archive.json` 생성 스크립트. |
| `make_card_20261218.py` ~ `make_card_20261224.py` | 12-18 ~ 12-24 카드 이미지 생성 스크립트. |
| `make_card.py`, `make_banner*.py` | 12-16·12-17 호에 쓰던 초기 OG 카드·배너 시안 스크립트. |
| `apply_compact_cards.py` | 12-17 호와 `index.html`에 컴팩트 카드 CSS를 반영하던 일회성 스크립트. |
| `check_news_20261218.py`, `check_share_20261220.py`, `check_20261221_local.py` ~ `check_20261224_local.py` | 12-18·12-20·12-21 ~ 12-24 호 로컬 검증 스크립트. |
| `live_verify.py`, `verify_20261220_live.py`, `verify_20261221_live.py` | GitHub Pages에 올라간 실제 페이지 검증 스크립트. |
| `preview_check.py`, `measure.py` | 미리보기 캡처·카드 글자 폭 측정용 보조 스크립트. |
| `news_candidates_20261217.md` | 12-17 첫 호 발행 때 쓰려고 옮겨 둔 후보 기사 5건 메모. |
| `fonts/NotoSansKR-var.ttf` | 초기 배너·카드 스크립트가 쓰던 가변 폰트. |

## 실행 시 경로 의존성

모든 스크립트는 **작업공간 루트 기준 상대경로**를 씁니다. 루트에서 실행하세요.

- `build_2026122x.py`는 `repos/sidinol-news/`의 직전 호 HTML(예: `2026-12-22.html`)과 `index.html`, `archive.json`을 읽고 같은 폴더에 씁니다.
- `make_card_2026122x.py`는 `work/og_bg_navy_gold.png`(이 폴더의 `og_bg_navy_gold.png`와 같은 파일)와 시스템 폰트 `/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf`를 쓰고 `repos/sidinol-news/YYYY-MM-DD-card.png`로 저장합니다.
- `check_2026122x_local.py`는 `http://127.0.0.1:8765/`로 로컬 서버가 떠 있어야 합니다. `repos/sidinol-news/`를 루트로 `python3 -m http.server 8765`를 띄운 뒤 실행하고, 결과 JSON을 `work/check_2026122x_local.out.json`으로 받습니다. 화면 캡처는 `work/`에 저장됩니다.
- `archive/make_card.py`·`make_banner*.py`·`measure.py`는 `work/fonts/NotoSansKR-var.ttf`를 참조합니다. 필요하면 이 폴더의 `archive/fonts/NotoSansKR-var.ttf`를 쓰면 됩니다.
- `archive/live_verify.py`·`preview_check.py`는 캡처를 `/workspace/work/`에 저장합니다.

## 새 호 추가할 때

1. 직전 호 스크립트(`build_YYYYMMDD.py`, `make_card_YYYYMMDD.py`)를 복사해 날짜·기사 5건·카드 문구를 바꿉니다. 기사 제목은 15~19자, 요약은 45~55자로 맞추는 검사(`assert`)가 들어 있습니다.
2. 작업공간 루트에서 빌드 → 카드 생성 → 로컬 서버로 검증 순서로 실행합니다.
3. 저장소 루트에서 `deploy-system/`의 스크립트도 새 날짜 버전으로 바꿔 커밋합니다. 지난 날짜 스크립트는 `archive/`로 옮깁니다.

## 보안 메모

이 폴더의 스크립트에는 비밀번호·토큰·API 키가 없습니다. 카카오 JavaScript 키(`fc69733a584ccb30ce1853f29b4a49c8`)는 저장소 루트의 발행 HTML에 들어 있는 공개 클라이언트 키로, 스크립트에는 없습니다.
