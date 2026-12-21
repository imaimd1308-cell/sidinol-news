import json, time
from playwright.sync_api import sync_playwright

BASE = "https://imaimd1308-cell.github.io/sidinol-news/"
CB = "?cb=live" + str(int(time.time() * 1000))
out = {}

def snap(pg, name, full=False):
    pg.screenshot(path=f"work/{name}.png", full_page=full)

def info(pg):
    return pg.evaluate("""() => {
      const sb = document.querySelector('.share-bar');
      const btn = document.getElementById('shareBtn');
      const b = btn ? btn.getBoundingClientRect() : null;
      const arts = [...document.querySelectorAll('article')].map(a => {
        const h = a.querySelector('h2'), p = a.querySelector('p');
        const lh = parseFloat(getComputedStyle(h).lineHeight), plh = parseFloat(getComputedStyle(p).lineHeight);
        return {title: h.textContent.trim(),
                titleLines: Math.round(h.getBoundingClientRect().height / lh),
                sumLines: Math.round(p.getBoundingClientRect().height / plh),
                sum: p.textContent.trim(),
                href: a.querySelector('.src-link').getAttribute('href')};
      });
      return {
        url: location.href,
        title: document.title,
        ogTitle: (document.querySelector('meta[property="og:title"]')||{}).content,
        ogDesc: (document.querySelector('meta[property="og:description"]')||{}).content,
        ogUrl: (document.querySelector('meta[property="og:url"]')||{}).content,
        ogImage: (document.querySelector('meta[property="og:image"]')||{}).content,
        shareMode: document.documentElement.classList.contains('share-mode'),
        barDisplay: sb ? getComputedStyle(sb).display : null,
        btnRect: b ? {w: Math.round(b.width), h: Math.round(b.height), bottom: Math.round(window.innerHeight - b.bottom), left: Math.round(b.left)} : null,
        btnVisible: !!(b && b.height > 0 && getComputedStyle(btn).visibility !== 'hidden'),
        kakaoInit: (typeof window.Kakao !== 'undefined' && window.Kakao.isInitialized) ? window.Kakao.isInitialized() : null,
        status: (document.getElementById('shareStatus')||{}).textContent || '',
        arts,
        recent: [...document.querySelectorAll('#recentList a')].map(a => a.innerText.replace(/\\n/g,' | ')),
        days: [...document.querySelectorAll('#daySelect option')].map(o => o.textContent),
        todayLinkHidden: document.getElementById('todayNewsLink') ? document.getElementById('todayNewsLink').hidden : null,
        footer: (document.querySelector('footer')||{}).innerText || '',
        scrollW: document.documentElement.scrollWidth,
        innerW: window.innerWidth,
      };
    }""")

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)

    # 1) 날짜 페이지 일반 화면
    pg = ctx.new_page(); errs = []
    pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.goto(BASE + "2026-12-21.html" + CB, wait_until="load"); pg.wait_for_timeout(1500)
    r = info(pg); r["errors"] = list(errs)
    r["cardImg"] = pg.evaluate("""() => new Promise(res => { const i = new Image(); i.onload = () => res({w:i.naturalWidth,h:i.naturalHeight}); i.onerror = () => res(null); i.src = 'https://imaimd1308-cell.github.io/sidinol-news/2026-12-21-card.png?cb=' + Date.now(); })""")
    out["day_normal"] = r
    snap(pg, "live_20261221_top")
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(400)
    snap(pg, "live_20261221_bottom_normal")
    pg.close()

    # 2) 날짜 페이지 ?share=1
    pg = ctx.new_page(); errs = []
    pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.goto(BASE + "2026-12-21.html?share=1&cb=" + CB[1:], wait_until="load"); pg.wait_for_timeout(1500)
    r = info(pg); r["errors"] = list(errs)
    out["day_share"] = r
    snap(pg, "live_20261221_share_top")
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(400)
    snap(pg, "live_20261221_share_bottom")
    pg.close()

    # 3) index 일반
    pg = ctx.new_page(); errs = []
    pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.goto(BASE + "?cb=" + CB[1:], wait_until="load"); pg.wait_for_timeout(1500)
    r = info(pg); r["errors"] = list(errs)
    out["index_normal"] = r
    snap(pg, "live_20261221_index_top")
    pg.close()

    # 4) index ?share=1
    pg = ctx.new_page(); errs = []
    pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.goto(BASE + "?share=1&cb=" + CB[1:], wait_until="load"); pg.wait_for_timeout(1500)
    r = info(pg); r["errors"] = list(errs)
    out["index_share"] = r
    pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(400)
    snap(pg, "live_20261221_index_share_bottom")
    pg.close()

    # 5) 지난 호(12-19)에서 ← 오늘 뉴스 버튼이 나타나는지
    pg = ctx.new_page(); errs = []
    pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.goto(BASE + "2026-12-20.html?cb=" + CB[1:], wait_until="load"); pg.wait_for_timeout(1500)
    out["prev_1219"] = pg.evaluate("""() => ({
      todayLinkHidden: document.getElementById('todayNewsLink').hidden,
      recent: [...document.querySelectorAll('#recentList a')].map(a => a.innerText.replace(/\\n/g,' | ')),
    })""")
    out["prev_1219"]["errors"] = list(errs)
    pg.close()
    b.close()

print(json.dumps(out, ensure_ascii=False, indent=1))
