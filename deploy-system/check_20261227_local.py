import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/"


def probe(pg):
    return pg.evaluate("""() => {
      const sb = document.querySelector('.share-bar');
      const btn = document.getElementById('shareBtn');
      const bar = sb ? sb.getBoundingClientRect() : null;
      const b = btn ? btn.getBoundingClientRect() : null;
      const arts = [...document.querySelectorAll('article')].map(a => {
        const h = a.querySelector('h2'), p = a.querySelector('p');
        const lh = parseFloat(getComputedStyle(h).lineHeight), plh = parseFloat(getComputedStyle(p).lineHeight);
        return {title: h.textContent.trim(),
                titleLines: Math.round(h.getBoundingClientRect().height / lh),
                sumLines: Math.round(p.getBoundingClientRect().height / plh),
                sum: p.textContent.trim(),
                src: a.querySelector('.source').textContent.trim(),
                href: a.querySelector('.src-link').getAttribute('href')};
      });
      return {
        shareMode: document.documentElement.classList.contains('share-mode'),
        barDisplay: sb ? getComputedStyle(sb).display : null,
        btnText: btn ? btn.textContent.trim() : null,
        btnRect: b ? {w: Math.round(b.width), h: Math.round(b.height), bottom: Math.round(window.innerHeight - b.bottom)} : null,
        status: (document.getElementById('shareStatus')||{}).textContent || '',
        kakao: typeof window.Kakao !== 'undefined',
        kakaoInit: (typeof window.Kakao !== 'undefined' && window.Kakao.isInitialized) ? window.Kakao.isInitialized() : null,
        shareDesc: (typeof window.Kakao !== 'undefined' && window.Kakao.Share) ? 'ShareReady' : 'noShare',
        ogTitle: (document.querySelector('meta[property="og:title"]')||{}).content,
        ogDesc: (document.querySelector('meta[property="og:description"]')||{}).content,
        ogUrl: (document.querySelector('meta[property="og:url"]')||{}).content,
        ogImage: (document.querySelector('meta[property="og:image"]')||{}).content,
        recent: [...document.querySelectorAll('#recentList a')].map(a => a.innerText.replace(/\\n/g,' | ')),
        days: [...document.querySelectorAll('#daySelect option')].map(o => o.textContent),
        arts,
        todayLinkHidden: document.getElementById('todayNewsLink') ? document.getElementById('todayNewsLink').hidden : null,
        footer: (document.querySelector('footer')||{}).innerText || '',
        scrollW: document.documentElement.scrollWidth,
        innerW: window.innerWidth,
      };
    }""")


out = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)

    for name, url in [("day_normal", BASE + "2026-12-27.html"), ("day_share", BASE + "2026-12-27.html?share=1"),
                      ("index_normal", BASE + "index.html"), ("index_share", BASE + "index.html?share=1")]:
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        pg.goto(url, wait_until="load")
        pg.wait_for_timeout(1500)
        r = probe(pg)
        r["errors"] = errs
        out[name] = r
        if name == "day_normal":
            pg.screenshot(path="work/local_20261227_top.png", full_page=True)
        pg.close()

    # 지난 호(12-25)에서 ← 오늘 뉴스 버튼이 나타나는지
    pg = ctx.new_page()
    pg.goto(BASE + "2026-12-26.html", wait_until="load")
    pg.wait_for_timeout(1200)
    out["prev_1226_todayLinkHidden"] = pg.evaluate("document.getElementById('todayNewsLink').hidden")
    pg.close()
    b.close()

print(json.dumps(out, ensure_ascii=False, indent=1))
