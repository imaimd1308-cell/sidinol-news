import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/"

def probe(pg):
    return pg.evaluate("""() => {
      const sb = document.querySelector('.share-bar');
      const btn = document.getElementById('shareBtn');
      const bar = sb ? sb.getBoundingClientRect() : null;
      const b = btn ? btn.getBoundingClientRect() : null;
      return {
        shareMode: document.documentElement.classList.contains('share-mode'),
        barDisplay: sb ? getComputedStyle(sb).display : null,
        btnText: btn ? btn.textContent.trim() : null,
        btnRect: b ? {w: Math.round(b.width), h: Math.round(b.height), bottom: Math.round(window.innerHeight - b.bottom)} : null,
        status: (document.getElementById('shareStatus')||{}).textContent || '',
        kakao: typeof window.Kakao !== 'undefined',
        kakaoInit: (typeof window.Kakao !== 'undefined' && window.Kakao.isInitialized) ? window.Kakao.isInitialized() : null,
        shareDesc: (typeof window.Kakao !== 'undefined') ? (window.Kakao.Share ? 'ShareReady' : 'noShare') : 'noKakao',
        recent: [...document.querySelectorAll('#recentList a')].map(a => a.innerText.replace(/\\n/g,' | ')),
        days: [...document.querySelectorAll('#daySelect option')].map(o => o.textContent),
        cards: [...document.querySelectorAll('article h2')].map(h => h.textContent.trim()),
        todayLinkHidden: document.getElementById('todayNewsLink') ? document.getElementById('todayNewsLink').hidden : null,
        title: document.title,
        scrollW: document.documentElement.scrollWidth,
      };
    }""")

out = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)

    for name, url in [("day_normal", BASE+"2026-12-20.html"), ("day_share", BASE+"2026-12-20.html?share=1"),
                      ("index_normal", BASE+"index.html"), ("index_share", BASE+"index.html?share=1")]:
        pg = ctx.new_page()
        errs = []
        pg.on("console", lambda m: errs.append(m.type+": "+m.text) if m.type=="error" else None)
        pg.on("pageerror", lambda e: errs.append("pageerror: "+str(e)))
        pg.goto(url, wait_until="load")
        pg.wait_for_timeout(1200)
        r = probe(pg)
        r["errors"] = errs
        out[name] = r
        pg.close()
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
