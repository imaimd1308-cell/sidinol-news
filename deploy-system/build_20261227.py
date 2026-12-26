#!/usr/bin/env python3
"""시디놀의 아침 뉴스 제11호 (2026-12-27) 생성 스크립트.

2026-12-26.html / index.html을 기반으로 날짜·기사·아카이브·공유 정보만 바꿔
2026-12-27.html, index.html, archive.json을 만든다. 스타일·스크립트는 그대로 유지.
"""
import json
from pathlib import Path

REPO = Path("repos/sidinol-news")
NEW_DATE = "2026-12-27"
NEW_LABEL = "2026년 12월 27일 (일)"
NEW_SHORT = "12월 27일 (일)"
NEW_HYPHEN = "2026년 12월 27일(일)"

ITEMS = [
    {
        "source": "연합뉴스",
        "title": "SOOP, 방송 돕는 로봇 수퍼스",
        "url": "https://www.yna.co.kr/view/AKR20261226045600017",
        "summary": "SOOP이 스트리머 방송을 돕고 별풍선 후원에 맞춰 춤도 추는 AI 로봇 수퍼스를 공개했습니다.",
    },
    {
        "source": "연합뉴스TV",
        "title": "이 대통령, 주권 AI 필요성 강조",
        "url": "https://www.yna.co.kr/view/MYH20261226009300038",
        "summary": "이재명 대통령이 해외 무료 AI에 의존하지 않고 주권 AI를 확보해야 한다고 강조했습니다.",
    },
    {
        "source": "연합뉴스",
        "title": "北해커, AI 얼굴로 가상화폐 탈취",
        "url": "https://www.yna.co.kr/view/AKR20261226038100009",
        "summary": "북한 해커들이 AI로 얼굴을 위장한 가짜 화상통화로 5천억원대 가상화폐를 훔쳤습니다.",
    },
    {
        "source": "연합뉴스TV",
        "title": "은행 AI가 기업 대출 앞당긴다",
        "url": "https://www.yna.co.kr/view/MYH20261226010500038",
        "summary": "우리·하나·신한은행이 기업 대출과 신용평가에 AI 에이전트를 투입해 처리 시간을 줄였습니다.",
    },
    {
        "source": "연합뉴스",
        "title": "코딩 AI 노린 악성 스킬 1만개",
        "url": "https://www.yna.co.kr/view/AKR20261224138800017",
        "summary": "AI 코딩 에이전트용 스킬 1만개에 악성 명령이 심겨 개발자 PC의 비밀번호가 털릴 수 있습니다.",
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
assert archive[0]["date"] != NEW_DATE, "archive already has 2026-12-27"
full_archive = [NEW_ENTRY] + archive


def cards_html(base_indent: int) -> str:
    """base_indent: 들여쓰기 단위 수(4칸). 연합뉴스 카드와 같은 구조."""
    b = " " * base_indent
    out = []
    for i, it in enumerate(ITEMS, 1):
        out.append(f"""<article>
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
        # label: "2026년 12월 26일 (토)" -> "12월 26일 (토)"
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
day = (REPO / "2026-12-26.html").read_text(encoding="utf-8")

# 카드 5개 교체
s = day.index('<div class="cards">')
e = day.index('    <h2 class="section" id="pastTitle">')
day = day[:s] + '<div class="cards">\n' + cards_html(6) + "\n    </div>\n\n" + day[e:]

# 제목·메타
day = day.replace(
    "<title>시디놀의 아침 뉴스 · 2026년 12월 26일 (토)</title>",
    f"<title>시디놀의 아침 뉴스 · {NEW_LABEL}</title>",
)
day = day.replace(
    '<meta property="og:url" content="https://imaimd1308-cell.github.io/sidinol-news/2026-12-26.html" />',
    f'<meta property="og:url" content="https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}.html" />',
)
day = day.replace(
    '<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/2026-12-26-card.png" />',
    f'<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}-card.png" />',
)
day = day.replace(
    'content="시디놀의 아침 뉴스 2026년 12월 26일 (토) — 오늘의 AI 소식 5선 카드"',
    f'content="시디놀의 아침 뉴스 {NEW_LABEL} — 오늘의 AI 소식 5선 카드"',
)
day = day.replace(
    "        <span>2026년 12월 26일 (토)</span>",
    f"        <span>{NEW_LABEL}</span>",
)
day = day.replace(
    "이 페이지는 2026년 12월 26일(토) 호로 영구 보관됩니다.",
    f"이 페이지는 {NEW_HYPHEN} 호로 영구 보관됩니다.",
)
day = day.replace(
    'if (latest !== "2026-12-26") { link.hidden = false; }',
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
    '<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/2026-12-26-card.png" />',
    f'<meta property="og:image" content="https://imaimd1308-cell.github.io/sidinol-news/{NEW_DATE}-card.png" />',
)
idx = idx.replace(
    'content="시디놀의 아침 뉴스 2026년 12월 26일 (토) — 오늘의 AI 소식 5선 카드"',
    f'content="시디놀의 아침 뉴스 {NEW_LABEL} — 오늘의 AI 소식 5선 카드"',
)
idx = idx.replace(
    "        <span>2026년 12월 26일 (토)</span>",
    f"        <span>{NEW_LABEL}</span>",
)
idx = idx.replace(
    '<span class="today-date" id="todayTitle">2026년 12월 26일 (토)</span>',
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
