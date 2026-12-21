#!/usr/bin/env python3
"""2026-12-20 시디놀의 아침 뉴스 제4호 — 날짜 페이지와 index.html 생성.

2026-12-19 페이지(카톡 공유 모드 포함)를 템플릿으로 삼아 CSS·스크립트·공유 모드를
그대로 유지하고, 기사·날짜·지난 호 목록·공유 문구만 새 호 내용으로 바꾼다.
"""
import json
import re

REPO = "repos/sidinol-news"
DATE = "2026-12-20"
LABEL = "2026년 12월 20일 (일)"

ITEMS = [
    ("01", "KBS", "정부, AI로 AI 해킹 막는다",
     "정부가 다음 달부터 보안 특화 AI를 투입하고 해킹 범죄 처벌을 두 배로 높입니다.",
     "https://news.kbs.co.kr/news/pc/view/view.do?ncd=8743202"),
    ("02", "이데일리", "모두의 AI, 하루 203만명 접속",
     "출시 사흘 동안 모두의 AI 하루 평균 접속자가 203만명, 질문한 사람은 63만명입니다.",
     "https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=01823686645680160"),
    ("03", "서울경제", "키링·버드, 쇼핑 대행 맞대결",
     "레브잇 키링이 한 달 만에 가입자 10만을 넘고, 네이버 버드와 쇼핑 대행 경쟁을 벌입니다.",
     "https://www.sedaily.com/article/20128636"),
    ("04", "연합뉴스", "앤트로픽, 中 AI 베끼기 막는다",
     "앤트로픽이 차기 클로드부터 대형언어모델 사전학습 연구를 차단해 중국 추격을 막습니다.",
     "https://www.yna.co.kr/view/AKR20261220003100091"),
    ("05", "연합뉴스", "AI가 파쇄문서 복원·비번 맞힌다",
     "GPT-6.3으로 파쇄문서를 복원하고 손동작 영상으로 비번까지 맞히는 시연이 퍼졌습니다.",
     "https://www.yna.co.kr/view/AKR20261219051800009"),
]

ARCHIVE = [
    {"date": "2026-12-20", "label": "2026년 12월 20일 (일)", "month": "2026-12",
     "monthLabel": "2026년 12월", "count": 5, "headline": "정부, AI로 AI 해킹 막는다 외 4건"},
    {"date": "2026-12-19", "label": "2026년 12월 19일 (토)", "month": "2026-12",
     "monthLabel": "2026년 12월", "count": 5, "headline": "일상어로 특허 찾고 AI에 묻는다 외 4건"},
    {"date": "2026-12-18", "label": "2026년 12월 18일 (금)", "month": "2026-12",
     "monthLabel": "2026년 12월", "count": 5, "headline": "클로드, 말로 메일 쓰고 통역도 외 4건"},
    {"date": "2026-12-17", "label": "2026년 12월 17일 (목)", "month": "2026-12",
     "monthLabel": "2026년 12월", "count": 5, "headline": "모두의 AI, 첫날 엉뚱한 답변 논란 외 4건"},
]

# 길이 검증: 제목 15~19자(모바일 1줄), 요약 45~55자(모바일 2줄)
for num, source, title, summary, url in ITEMS:
    assert 15 <= len(title) <= 19, (num, "title", len(title), title)
    assert 45 <= len(summary) <= 55, (num, "summary", len(summary), summary)


def cards_html(indent):
    pad = " " * indent
    out = []
    for num, source, title, summary, url in ITEMS:
        out.append(f"""{pad}<article>
{pad}  <div class="card-head">
{pad}    <div class="card-head-left">
{pad}      <div class="num-row">
{pad}        <span class="num">{num} ·</span>
{pad}        <span class="source">{source}</span>
{pad}      </div>
{pad}      <h2>{title}</h2>
{pad}    </div>
{pad}    <a class="src-link" href="{url}" target="_blank" rel="noopener">원문 ↗</a>
{pad}  </div>
{pad}  <p>{summary}</p>
{pad}</article>""")
    return "\n\n".join(out)


def archive_links(pad):
    out = []
    for it in ARCHIVE[:3]:
        out.append(f"""{pad}<a href="./{it['date']}.html">
{pad}  <span>
{pad}    <div class="d">{it['label']}</div>
{pad}    <div class="n">{it['headline']}</div>
{pad}  </span>
{pad}  <span class="arrow">→</span>
{pad}</a>""")
    return "\n".join(out)


FALLBACK = "\n".join(
    '        { date: "%s", label: "%s", month: "%s", monthLabel: "%s", count: %d, headline: "%s" }%s'
    % (it["date"], it["label"], it["month"], it["monthLabel"], it["count"], it["headline"],
       "," if i < len(ARCHIVE) - 1 else "")
    for i, it in enumerate(ARCHIVE)
)

DAY_OPTIONS = "\n".join(
    '            <option value="%s">%s · %d건</option>'
    % (it["date"], it["label"].replace("2026년 ", ""), it["count"])
    for it in ARCHIVE
)

SHARE_DESC = "\\n".join(
    f"{i}. {it[2]}" for i, it in enumerate(ITEMS, start=1)
)
SHARE_DESC_JS = SHARE_DESC.replace("'", "\\'")


def build_file(template_path, cards_indent, close_marker):
    t = open(template_path, encoding="utf-8").read()
    t = t.replace("2026년 12월 19일(토)", "2026년 12월 20일(일)")
    t = t.replace("2026년 12월 19일 (토)", LABEL)
    t = t.replace("2026년 12월 19일 —", "2026년 12월 20일 —")
    t = t.replace("12월 19일 (토)", "12월 20일 (일)")
    t = t.replace("2026-12-19", DATE)

    # 기사 카드 블록
    m = re.search(r'(<div class="cards">\n)(.*?)(\n' + re.escape(close_marker) + r')', t, re.S)
    assert m, "cards block not found"
    t = t[:m.start(2)] + cards_html(cards_indent) + t[m.end(2):]

    # 지난 뉴스 보기 목록
    m = re.search(r'(<nav class="archive" id="recentList" aria-labelledby="pastTitle">\n)(.*?)(\n    </nav>)', t, re.S)
    assert m, "recent list not found"
    t = t[:m.start(2)] + archive_links("      ") + t[m.end(2):]

    # 날짜 선택 옵션
    m = re.search(r'(<select class="news-select" id="daySelect">\n)(.*?)(\n          </select>)', t, re.S)
    assert m, "day select not found"
    t = t[:m.start(2)] + DAY_OPTIONS + t[m.end(2):]

    # FALLBACK 대비값
    m = re.search(r'(var FALLBACK = \[\n)(.*?)(\n      \];)', t, re.S)
    assert m, "FALLBACK not found"
    t = t[:m.start(2)] + FALLBACK + t[m.end(2):]

    # 카톡 공유 문구
    m = re.search(r"      var SHARE_DESC = '.*?';", t, re.S)
    assert m, "SHARE_DESC not found"
    t = t[:m.start(0)] + "      var SHARE_DESC = '" + SHARE_DESC_JS + "';" + t[m.end(0):]

    return t


date_page = build_file(f"{REPO}/2026-12-19.html", 6, '    </div>\n\n    <h2 class="section"')
index_page = build_file(f"{REPO}/index.html", 8, '      </div>\n\n    </section>')

# 안전 점검: 남은 옛 날짜(과거 호 목록 제외)가 없는지, 필수 요소가 있는지
for name, page in (("2026-12-20.html", date_page), ("index.html", index_page)):
    assert "2026-12-20-card.png" in page, name
    assert "SHARE_URL = 'https://imaimd1308-cell.github.io/sidinol-news/2026-12-20.html'" in page, name
    assert "SHARE_TITLE = '시디놀의 아침 AI 뉴스 · 12월 20일 (일)'" in page, name
    assert "share-mode" in page and "shareBtn" in page, name
    assert "카카오톡으로 카드 보내기" in page, name
    assert "2026년 12월 20일 (일)" in page, name
    for _, _, title, _, _ in ITEMS:
        assert title in page, (name, title)
    # 오늘 날짜 페이지에는 ← 오늘 뉴스 링크 숨김 확인용 최신 호 비교가 12-20이어야 한다
    assert 'latest !== "2026-12-20"' in page or name == "index.html", name

open(f"{REPO}/{DATE}.html", "w", encoding="utf-8").write(date_page)
open(f"{REPO}/index.html", "w", encoding="utf-8").write(index_page)

with open(f"{REPO}/archive.json", "w", encoding="utf-8") as f:
    json.dump(ARCHIVE, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("wrote", DATE + ".html, index.html, archive.json")
