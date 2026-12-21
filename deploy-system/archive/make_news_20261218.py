#!/usr/bin/env python3
"""2026-12-18 시디놀의 아침 뉴스 — 날짜 페이지와 index.html 생성.
12-17 페이지의 CSS를 그대로 가져와 디자인을 유지한다.
"""
import re

REPO = "repos/sidinol-news"
DATE = "2026-12-18"
LABEL = "2026년 12월 18일 (금)"
MONTH = "2026-12"
MONTH_LABEL = "2026년 12월"
CARD = "https://imaimd1308-cell.github.io/sidinol-news/2026-12-18-card.png"
OG_TITLE = "오늘의 AI 뉴스 5선 바로 보기"
OG_DESC = "AI 에이전트 전문강사가 매일 아침 7시 30분 엄선해 정리합니다."

ITEMS = [
    ("01", "앤트로픽", "클로드, 말로 메일 쓰고 통역도",
     "앤트로픽이 클로드에 말로 메일 초안을 쓰고 외국어 대화를 통역하는 기능을 붙였습니다.",
     "https://www.ddaily.co.kr/page/view/2026121806132646451"),
    ("02", "연합뉴스", "구글, 보안 AI '티타늄' 공개",
     "구글이 프로그램의 보안 허점을 찾아 고치는 AI를 공개했지만 일반에는 열지 않습니다.",
     "https://www.yna.co.kr/view/AKR20261217068100091"),
    ("03", "파이낸셜뉴스", "정부, 자율주행차 3000대 투입",
     "정부가 내년 5~6개 도시에 자율주행차 3000대를 투입하고 2028년 로보택시로 전환합니다.",
     "https://www.fnnews.com/news/202612170902242751"),
    ("04", "구글 공식 블로그", "제미나이 노트북, 자료를 오디오로",
     "제미나이 노트북이 내가 올린 자료에 음악과 효과음을 얹어 오디오 방송을 만들어 줍니다.",
     "https://blog.google/innovation-and-ai/products/gemini-notebook/immersive-audio-overviews-gemini-notebook/"),
    ("05", "연합뉴스", "98세까지 1만명 AI 교육",
     "서울AI재단이 올해 1만306명에게 AI를 가르쳤고, 최고령 수강생은 98세였습니다.",
     "https://www.yna.co.kr/view/AKR20261217172700004"),
]

ARCHIVE = [
    {"date": "2026-12-18", "label": "2026년 12월 18일 (금)", "month": "2026-12",
     "monthLabel": "2026년 12월", "count": 5},
    {"date": "2026-12-17", "label": "2026년 12월 17일 (목)", "month": "2026-12",
     "monthLabel": "2026년 12월", "count": 5},
]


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
    for it in ARCHIVE:
        out.append(f"""{pad}<a href="./{it['date']}.html">
{pad}  <span>
{pad}    <div class="d">{it['label']}</div>
{pad}    <div class="n">오늘의 AI 소식 {it['count']}건</div>
{pad}  </span>
{pad}  <span class="arrow">→</span>
{pad}</a>""")
    return "\n".join(out)


FALLBACK = "\n".join(
    '        { date: "%s", label: "%s", month: "%s", monthLabel: "%s", count: %d }%s'
    % (it["date"], it["label"], it["month"], it["monthLabel"], it["count"],
       "," if i < len(ARCHIVE) - 1 else "")
    for i, it in enumerate(ARCHIVE)
)

DAY_OPTIONS = "\n".join(
    '            <option value="%s">%s · %d건</option>'
    % (it["date"], it["label"].replace("2026년 ", ""), it["count"])
    for it in ARCHIVE
)

prev = open(f"{REPO}/2026-12-17.html", encoding="utf-8").read()
style_date = re.search(r"<style>.*?</style>", prev, re.S).group(0)
prev_idx = open(f"{REPO}/index.html", encoding="utf-8").read()
style_index = re.search(r"<style>.*?</style>", prev_idx, re.S).group(0)


def head(title, og_url, style):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="theme-color" content="#101f38" />
  <title>{title}</title>
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{OG_TITLE}" />
  <meta property="og:description" content="{OG_DESC}" />
  <meta property="og:url" content="{og_url}" />
  <meta property="og:image" content="{CARD}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="시디놀의 아침 뉴스 2026년 12월 18일 — 오늘의 AI 소식 5선 카드" />
  {style}
</head>"""


SCRIPT_COMMON = f"""    (function () {{
      /* 발행 목록. archive.json을 읽지 못할 때(오프라인·file:// 등) 쓰는 대비값입니다. */
      var FALLBACK = [
{FALLBACK}
      ];
      var monthSelect = document.getElementById("monthSelect");
      var daySelect = document.getElementById("daySelect");
      var recentList = document.getElementById("recentList");
      var cache = FALLBACK;

      function shortLabel(item) {{
        return item.label.replace(/^\\d{{4}}년\\s*/, "");
      }}

      function fillDays(items, month) {{
        daySelect.innerHTML = "";
        items.filter(function (it) {{ return it.month === month; }})
          .sort(function (a, b) {{ return a.date < b.date ? 1 : -1; }})
          .forEach(function (it, i) {{
            var opt = document.createElement("option");
            opt.value = it.date;
            opt.textContent = shortLabel(it) + " · " + it.count + "건";
            if (i === 0) {{ opt.selected = true; }}
            daySelect.appendChild(opt);
          }});
      }}

      function monthsOf(items) {{
        var seen = [];
        items.forEach(function (it) {{
          if (seen.indexOf(it.month) === -1) {{ seen.push(it.month); }}
        }});
        return seen.sort().reverse();
      }}

      function fillMonths(items) {{
        var months = monthsOf(items);
        monthSelect.innerHTML = "";
        months.forEach(function (month, i) {{
          var found = items.filter(function (it) {{ return it.month === month; }})[0];
          var opt = document.createElement("option");
          opt.value = month;
          opt.textContent = found.monthLabel;
          if (i === 0) {{ opt.selected = true; }}
          monthSelect.appendChild(opt);
        }});
        fillDays(items, months[0]);
      }}

      function fillRecent(items) {{
        var latest = items.slice().sort(function (a, b) {{ return a.date < b.date ? 1 : -1; }}).slice(0, 3);
        if (!latest.length) {{ return; }}
        recentList.innerHTML = "";
        latest.forEach(function (it) {{
          var a = document.createElement("a");
          a.href = "./" + it.date + ".html";
          var box = document.createElement("span");
          var d = document.createElement("div");
          d.className = "d";
          d.textContent = it.label;
          var n = document.createElement("div");
          n.className = "n";
          n.textContent = "오늘의 AI 소식 " + it.count + "건";
          box.appendChild(d);
          box.appendChild(n);
          var arrow = document.createElement("span");
          arrow.className = "arrow";
          arrow.textContent = "→";
          a.appendChild(box);
          a.appendChild(arrow);
          recentList.appendChild(a);
        }});
      }}

      function render(items) {{
        var list = (items || []).filter(function (it) {{ return it && it.date && it.month; }});
        if (!list.length) {{ list = FALLBACK; }}
        cache = list;
        fillMonths(list);
        fillRecent(list);
      }}

      monthSelect.addEventListener("change", function () {{
        fillDays(cache, monthSelect.value);
      }});

      daySelect.addEventListener("change", function () {{
        if (daySelect.value) {{
          window.location.href = "./" + daySelect.value + ".html";
        }}
      }});

      render(FALLBACK);

      fetch("./archive.json", {{ cache: "no-cache" }})
        .then(function (res) {{ return res.ok ? res.json() : Promise.reject(new Error("no archive")); }})
        .then(function (data) {{
          render(data);
        }})
        .catch(function () {{
          /* 대비값 유지 */
        }});
    }})();"""

TODAY_LINK_CHECK = f"""
    /* 이 호가 archive.json의 최신 호가 아닐 때만 상단에 ← 오늘 뉴스 버튼을 보여 줍니다. */
    (function () {{
      var link = document.getElementById("todayNewsLink");
      if (!link) {{ return; }}
      fetch("./archive.json", {{ cache: "no-cache" }})
        .then(function (res) {{ return res.ok ? res.json() : Promise.reject(new Error("no archive")); }})
        .then(function (data) {{
          var list = (data || []).filter(function (it) {{ return it && it.date; }});
          if (!list.length) {{ return; }}
          var latest = list.reduce(function (a, b) {{ return a.date > b.date ? a : b; }}).date;
          if (latest !== "{DATE}") {{ link.hidden = false; }}
        }})
        .catch(function () {{
          /* 확인하지 못하면 숨긴 채로 둡니다. */
        }});
    }})();"""

HERO = f"""  <header class="hero">
    <div class="wrap">
      <div class="hero-top">
        <a class="back-link" href="https://imaimd1308-cell.github.io/instructor-page/">포트폴리오</a>"""

date_page = head(
    f"시디놀의 아침 뉴스 · {LABEL}", f"https://imaimd1308-cell.github.io/sidinol-news/{DATE}.html",
    style_date) + f"""
<body>
{HERO}
        <a class="back-link" id="todayNewsLink" href="./index.html" hidden>← 오늘 뉴스</a>
      </div>
      <p class="eyebrow">SIDINOL · DAILY AI BRIEF</p>
      <h1>시디놀의 아침 뉴스</h1>
      <div class="meta">
        <span>{LABEL}</span>
        <span>오늘의 주요 AI 소식 5선</span>
      </div>
    </div>
  </header>

  <main class="wrap">
    <div class="cards">
{cards_html(6)}
    </div>

    <h2 class="section" id="pastTitle">지난 뉴스 보기</h2>
    <nav class="archive" id="recentList" aria-labelledby="pastTitle">
{archive_links(6)}
    </nav>
    <p class="note">최근 3일치만 목록으로 보여 드립니다. 그 이전 날짜는 아래에서 연·월을 고르고 날짜를 고르면 바로 열립니다.</p>

    <div class="picker">
      <p class="picker-title">지난 호 찾기</p>
      <div class="picker-row">
        <div class="field">
          <label class="field-label" for="monthSelect">연·월 선택</label>
          <select class="news-select" id="monthSelect">
            <option value="{MONTH}">{MONTH_LABEL}</option>
          </select>
        </div>
        <div class="field">
          <label class="field-label" for="daySelect">날짜 선택</label>
          <select class="news-select" id="daySelect">
{DAY_OPTIONS}
          </select>
        </div>
      </div>
      <p class="picker-note">실제로 발행된 연·월과 날짜만 나옵니다. 날짜를 고르면 그날 호가 바로 열립니다.</p>
    </div>

    <footer>
      <strong>시디놀의 아침 뉴스</strong> · 매일 아침 7시 30분 업데이트<br />
      기사의 핵심 사실만 요약해 원문 링크와 함께 전해 드립니다.<br />
      이 페이지는 2026년 12월 18일(금) 호로 영구 보관됩니다.
    </footer>
  </main>

  <script>
{SCRIPT_COMMON}
{TODAY_LINK_CHECK}
  </script>
</body>
</html>
"""

index_page = head(
    "시디놀의 아침 뉴스", "https://imaimd1308-cell.github.io/sidinol-news/",
    style_index) + f"""
<body>
{HERO}
      </div>
      <p class="eyebrow">SIDINOL · DAILY AI BRIEF</p>
      <h1>시디놀의 아침 뉴스</h1>
      <div class="meta">
        <span>{LABEL}</span>
        <span>오늘의 주요 AI 소식 5선</span>
      </div>
    </div>
  </header>

  <main class="wrap">
    <section aria-labelledby="todayTitle">
      <div class="today-head">
        <span class="badge">오늘의 호</span>
        <span class="today-date" id="todayTitle">{LABEL}</span>
      </div>
      <p class="today-sub">오늘의 주요 AI 소식 5선 · 기사의 핵심 사실만 요약했습니다.</p>

      <div class="cards">
{cards_html(8)}
      </div>

    </section>

    <h2 class="section" id="pastTitle">지난 뉴스 보기</h2>
    <nav class="archive" id="recentList" aria-labelledby="pastTitle">
{archive_links(6)}
    </nav>
    <p class="note">최근 3일치만 목록으로 보여 드립니다. 그 이전 날짜는 아래에서 연·월을 고르고 날짜를 고르면 바로 열립니다.</p>

    <div class="picker">
      <p class="picker-title">지난 호 찾기</p>
      <div class="picker-row">
        <div class="field">
          <label class="field-label" for="monthSelect">연·월 선택</label>
          <select class="news-select" id="monthSelect">
            <option value="{MONTH}">{MONTH_LABEL}</option>
          </select>
        </div>
        <div class="field">
          <label class="field-label" for="daySelect">날짜 선택</label>
          <select class="news-select" id="daySelect">
{DAY_OPTIONS}
          </select>
        </div>
      </div>
      <p class="picker-note">실제로 발행된 연·월과 날짜만 나옵니다. 날짜를 고르면 그날 호가 바로 열립니다.</p>
    </div>

    <footer>
      <strong>시디놀의 아침 뉴스</strong> · 매일 아침 7시 30분 업데이트<br />
      기사의 핵심 사실만 요약해 원문 링크와 함께 전해 드립니다.
    </footer>
  </main>

  <script>
{SCRIPT_COMMON}
  </script>
</body>
</html>
"""

open(f"{REPO}/{DATE}.html", "w", encoding="utf-8").write(date_page)
open(f"{REPO}/index.html", "w", encoding="utf-8").write(index_page)
print("wrote", DATE + ".html", "and index.html")
