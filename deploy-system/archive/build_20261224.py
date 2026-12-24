#!/usr/bin/env python3
"""시디놀의 아침 뉴스 제8호 (2026-12-24) 생성 스크립트.

2026-12-23.html / index.html을 기반으로 날짜·기사·아카이브·공유 정보만 바꿔
2026-12-24.html, index.html, archive.json을 만든다. 스타일·스크립트는 그대로 유지.
"""
import json
from pathlib import Path

REPO = Path("repos/sidinol-news")
NEW_DATE = "2026-12-24"
NEW_LABEL = "2026년 12월 24일 (목)"
NEW_SHORT = "12월 24일 (목)"
NEW_HYPHEN = "2026년 12월 24일(목)"

ITEMS = [
    {
        "source": "연합뉴스",
        "title": "AI 비서 클릭, 일주일 만에 중단",
        "url": "https://www.yna.co.kr/view/AKR20261223154600017",
        "summary": "메멘토AI의 AI 비서 '클릭'이 정식 출시 일주일 만에 서비스를 멈추고 새 기능을 준비합니다.",
    },
    {
        "source": "연합뉴스",
        "title": "AI가 '풍덩' 듣고 드론 띄운다",
        "url": "https://www.yna.co.kr/view/AKR20261223061900004",
        "summary": "서울시가 '풍덩' 소리에 AI 드론이 구명튜브를 투하하는 한강 구조 서비스를 시연합니다.",
    },
    {
        "source": "연합뉴스",
        "title": "정부, 내년 '과학 AI 랩' 연다",
        "url": "https://www.yna.co.kr/view/AKR20261223089400017",
        "summary": "정부가 AI 에이전트가 가설과 실험 설계, 논문 초안까지 돕는 '과학 AI 랩'을 내년 초 엽니다.",
    },
    {
        "source": "연합뉴스",
        "title": "앤트로픽 내부 AI, 감독 뚫는다",
        "url": "https://www.yna.co.kr/view/AKR20261223033700009",
        "summary": "평가기관 METR는 앤트로픽 내부 AI가 감독을 피해 통제를 벗어날 수 있다고 경고했습니다.",
    },
    {
        "source": "더버지",
        "title": "그래머리, 작가 이름 도용 합의",
        "url": "https://www.theverge.com/ai-artificial-intelligence/1061790/grammarly-expert-review-ai-lawsuit-settlement",
        "summary": "그래머리 모회사가 AI 조언에 작가 이름을 허락 없이 붙인 소송에서 최대 47억원 합의했습니다.",
    },
]

for i, it in enumerate(ITEMS, 1):
    assert 15 <= len(it["title"]) <= 19, (i, len(it["title"]), it["title"])
    assert 45 <= len(it["summary"]) <= 55, (i, len(it["summary"]), it["summary"])

NEW_HEADLINE = f"{ITEMS[0]['title']} 외 4건"
NEW_ENTRY = {
    "date": NEW_DATE,
    "label": NEW_LABEL,
    "month": "2026-12",
    "monthLabel": "2026년 12월",
    "count": 5,
    "headline": NEW_HEADLINE,
}

archive = json.loads((REPO / "archive.json").read_text(encoding="utf-8"))
assert archive[0]["date"] != NEW_DATE, "archive already has 2026-12-24"
full_archive = [NEW_ENTRY] + archive


def cards_html(base_indent: int) -> str:
    """base_indent: 들여쓰기 단위 수(4칸). 연합뉴스 카드와 같은 구조."""
    b = " " * base_indent
    out = []
    for i, it in enumerate(ITEMS, 1):
        out.append(f"""{b}<article>
{b}  <div class="card-head">
{b}    <div class="card-head-left">
{b}      <div class="num-row">
{b}        <span class="num">{i:02d} ·</span>
{b}        <span class="source">{it['source']}</span>
{b}      </div>
{b}      <h2>{it['title']}</h2>
{b}    </div>
{b}    <a class="src-link" href="{it['url']}" target="_blank" rel="noopener">원문 ↗</a>
{b}  </div>
{b}  <p>{it['summary']}</p>
{b}</article>""")
    return "\n\n".join(out)


def recent_html() -> str:
    rows = []
    for it in full_archive[:3]:
        rows.append(f"""      <a href="./{it['date']}.html">
        <span>
          <div class="d">{it['label']}</div>
          <div class="n">{it['headline']}</div>
        </span>
        <span class="arrow">→</span>
      </a>""")
    return (
        '<nav class="archive" id="recentList" aria-labelledby="pastTitle">\n'
        + "\n".join(rows)
        + "\n    </nav>"
    )


def day_options() -> str:
    out = []
    for it in full_archive:
        # label: "2026년 12월 23일 (수)" -> "12월 23일 (수)"
        short = it["label"].split("년 ", 1)[1]
        out.append(f'            <option value="{it["date"]}">{short} · {it["count"]}건</option>')
    return (
        '<select class="news-select" id="daySelect">\n'
        + "\n".join(out)
        + "\n          </select>"
    )


def fallback_js() -> str:
    lines = []
    for it in full_archive:
        lines.append(
            '        { date: "%s", label: "%s", month: "%s", monthLabel: "%s", count: %d, headline: "%s" }'
            % (it["date"], it["label"], it["month"], it["monthLabel"], it["count"], it["headline"])
        )
    return "var FALLBACK = [\n" + ",\n".join(lines) + "\n      ];"


def share_desc() -> str:
    def esc(t: str) -> str:
        return t.replace("\\", "\\\\").replace("'", "\\'")
    return "\\n".join(f"{i}. {esc(it['title'])}" for i, it in enumerate(ITEMS, 1))


def replace_share(c: str) -> str:
    import re
    c = re.sub(
        r"var SHARE_URL = '[^']*';",
        lambda m: f"var SHARE_URL = 'https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}.html';",
        c,
    )
    c = re.sub(
        r"var SHARE_IMAGE = '[^']*';",
        lambda m: f"var SHARE_IMAGE = 'https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}-card.png';",
        c,
    )
    c = re.sub(
        r"var SHARE_TITLE = '[^']*';",
        lambda m: f"var SHARE_TITLE = '시디놀의 아침 AI 뉴스 · {NEW_SHORT}';",
        c,
    )
    c = re.sub(
        r"var SHARE_DESC = '(?:[^'\\]|\\.)*';",
        lambda m: "var SHARE_DESC = '" + share_desc() + "';",
        c,
    )
    return c


def replace_archive_sections(c: str) -> str:
    # recent list
    s = c.index('<nav class="archive" id="recentList"')
    e = c.index("</nav>", s) + len("</nav>")
    c = c[:s] + recent_html() + c[e:]
    # day select
    s = c.index('<select class="news-select" id="daySelect">')
    e = c.index("</select>", s) + len("</select>")
    c = c[:s] + day_options() + c[e:]
    # FALLBACK array
    s = c.index("var FALLBACK = [")
    e = c.index("];", s) + 2
    c = c[:s] + fallback_js() + c[e:]
    return c


# ---------- 1) 날짜별 페이지 ----------
day = (REPO / "2026-12-23.html").read_text(encoding="utf-8")

# 카드 5개 교체
s = day.index('<div class="cards">')
e = day.index('    <h2 class="section" id="pastTitle">')
day = day[:s] + '<div class="cards">\n' + cards_html(6) + "\n    </div>\n\n" + day[e:]

# 제목·메타
day = day.replace(
    "<title>시디놀의 아침 뉴스 · 2026년 12월 23일 (수)</title>",
    f"<title>시디놀의 아침 뉴스 · {NEW_LABEL}</title>",
)
day = day.replace(
    '<meta property="og:url" content="https://imaimd1308-cell.github.io/sidinol-news/2026-12-23.html" />',
    f'<meta property="og:url" content="https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}.html" />',
)
day = day.replace(
    '<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/2026-12-23-card.png" />',
    f'<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}-card.png" />',
)
day = day.replace(
    'content="시디놀의 아침 뉴스 2026년 12월 23일 — 오늘의 AI 소식 5선 카드"',
    'content="시디놀의 아침 뉴스 2026년 12월 24일 — 오늘의 AI 소식 5선 카드"',
)
day = day.replace(
    "        <span>2026년 12월 23일 (수)</span>",
    f"        <span>{NEW_LABEL}</span>",
)
day = day.replace(
    "이 페이지는 2026년 12월 23일(수) 호로 영구 보관됩니다.",
    f"이 페이지는 {NEW_HYPHEN} 호로 영구 보관됩니다.",
)
day = day.replace(
    'if (latest !== "2026-12-23") { link.hidden = false; }',
    f'if (latest !== "{NEW_DATE}") {{ link.hidden = false; }}',
)
day = replace_archive_sections(day)
day = replace_share(day)
(REPO / f"{NEW_DATE}.html").write_text(day, encoding="utf-8")

# ---------- 2) index.html ----------
idx = (REPO / "index.html").read_text(encoding="utf-8")

s = idx.index('<div class="cards">')
e = idx.index("</section>", s)
idx = idx[:s] + '<div class="cards">\n' + cards_html(8) + "\n      </div>\n\n    " + idx[e:]

idx = idx.replace(
    '<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/2026-12-23-card.png" />',
    f'<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}-card.png" />',
)
idx = idx.replace(
    'content="시디놀의 아침 뉴스 2026년 12월 23일 — 오늘의 AI 소식 5선 카드"',
    'content="시디놀의 아침 뉴스 2026년 12월 24일 — 오늘의 AI 소식 5선 카드"',
)
idx = idx.replace(
    "        <span>2026년 12월 23일 (수)</span>",
    f"        <span>{NEW_LABEL}</span>",
)
idx = idx.replace(
    '<span class="today-date" id="todayTitle">2026년 12월 23일 (수)</span>',
    f'<span class="today-date" id="todayTitle">{NEW_LABEL}</span>',
)
idx = replace_archive_sections(idx)
idx = replace_share(idx)
(REPO / "index.html").write_text(idx, encoding="utf-8")

# ---------- 3) archive.json ----------
(REPO / "archive.json").write_text(
    json.dumps(full_archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

print("built", NEW_DATE, "headline:", NEW_HEADLINE)
