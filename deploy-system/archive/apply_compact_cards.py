#!/usr/bin/env python3
"""2026-12-17.html / index.html — 컴팩트 카드 + 정사각형 og:image(v3) 반영"""
import re
import sys

FILES = ["repos/sidinol-news/2026-12-17.html", "repos/sidinol-news/index.html"]

CSS_ARTICLE_OLD = """    article {
      background: var(--paper);
      border: 1px solid var(--line);
      border-left: 3px solid var(--gold);
      border-radius: 14px;
      padding: 18px 18px 16px;
      box-shadow: 0 10px 24px rgba(16, 31, 56, 0.07);
    }"""
CSS_ARTICLE_NEW = """    article {
      background: var(--paper);
      border: 1px solid var(--line);
      border-left: 3px solid var(--gold);
      border-radius: 12px;
      padding: 11px 14px 12px;
      box-shadow: 0 8px 20px rgba(16, 31, 56, 0.07);
    }"""

CSS_NUMROW_OLD = """    .num-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
    }"""
CSS_NUMROW_NEW = """    .num-row {
      display: flex;
      align-items: center;
      gap: 7px;
      margin-bottom: 5px;
    }"""

CSS_LINKBTN_OLD = """    .link-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 9px 14px;
      border-radius: 8px;
      background: var(--navy);
      color: var(--ivory);
      font-size: 14px;
      font-weight: 700;
      text-decoration: none;
      transition: background 0.2s ease;
    }
    .link-btn:hover { background: var(--navy-2); }
    .link-btn:active { opacity: 0.82; }"""
CSS_LINKBTN_NEW = """    .src-link {
      display: inline-flex;
      flex: none;
      align-items: center;
      margin-left: auto;
      padding: 3px 10px;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: #fffaf0;
      color: var(--gold-deep);
      font-size: 11.5px;
      font-weight: 800;
      letter-spacing: 0.01em;
      text-decoration: none;
      white-space: nowrap;
      transition: background 0.2s ease;
    }
    .src-link:hover,
    .src-link:active { background: #f6efe0; }"""

H2_OLD = """    h2 {
      margin: 0 0 10px;
      color: var(--navy);
      font-size: 18px;
      font-weight: 800;
      line-height: 1.42;
      letter-spacing: -0.01em;
    }"""
H2_NEW = """    h2 {
      margin: 0 0 5px;
      color: var(--navy);
      font-size: 17.5px;
      font-weight: 800;
      line-height: 1.38;
      letter-spacing: -0.01em;
    }"""

P_OLD = """    p { margin: 0 0 14px; color: var(--muted); font-size: 15px; line-height: 1.7; }"""
P_NEW = """    p { margin: 0; color: var(--muted); font-size: 14.5px; line-height: 1.62; }"""

CARDS_OLD = """    .cards {
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-top: 22px;
    }"""
CARDS_NEW = """    .cards {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-top: 16px;
    }"""

CARD_RE = re.compile(
    r'(?P<ind>[ \t]*)<div class="num-row">\n'
    r'(?P=ind)  <span class="num">(?P<num>[^<]+)</span>\n'
    r'(?P=ind)  <span class="source">(?P<src>[^<]+)</span>\n'
    r'(?P=ind)</div>\n'
    r'(?P=ind)<h2>(?P<h2>.*?)</h2>\n'
    r'(?P=ind)<p>(?P<p>.*?)</p>\n'
    r'(?P=ind)<a class="link-btn" href="(?P<href>[^"]+)" target="_blank" rel="noopener">원문 기사 보기 ↗</a>\n'
)


def card_sub(m):
    ind = m.group("ind")
    return (
        f'{ind}<div class="num-row">\n'
        f'{ind}  <span class="num">{m.group("num")}</span>\n'
        f'{ind}  <span class="source">{m.group("src")}</span>\n'
        f'{ind}  <a class="src-link" href="{m.group("href")}" target="_blank" rel="noopener">원문 ↗</a>\n'
        f'{ind}</div>\n'
        f'{ind}<h2>{m.group("h2")}</h2>\n'
        f'{ind}<p>{m.group("p")}</p>\n'
    )


for path in FILES:
    s = open(path, encoding="utf-8").read()
    before = s
    for old, new in [
        (CSS_ARTICLE_OLD, CSS_ARTICLE_NEW),
        (CSS_NUMROW_OLD, CSS_NUMROW_NEW),
        (CSS_LINKBTN_OLD, CSS_LINKBTN_NEW),
        (H2_OLD, H2_NEW),
        (P_OLD, P_NEW),
        (CARDS_OLD, CARDS_NEW),
    ]:
        if old not in s:
            print("MISSING block in", path, "->", old.splitlines()[0])
        s = s.replace(old, new)
    s, n = CARD_RE.subn(card_sub, s)
    print(path, "cards rewritten:", n)
    s = s.replace("2026-12-17-card-v2.png", "2026-12-17-card-v3.png")
    s = s.replace('<meta property="og:image:width" content="1200" />', '<meta property="og:image:width" content="1000" />')
    s = s.replace('<meta property="og:image:height" content="630" />', '<meta property="og:image:height" content="1000" />')
    if s == before:
        print("NO CHANGE", path)
    open(path, "w", encoding="utf-8").write(s)
