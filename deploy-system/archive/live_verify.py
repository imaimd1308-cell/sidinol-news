import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://imaimd1308-cell.github.io/sidinol-news/"

PROBE = """() => {
  const out = {};
  out.title = document.title;
  out.h1 = document.querySelector('h1') ? document.querySelector('h1').textContent.trim() : null;
  out.headerText = document.querySelector('.hero-top') ? document.querySelector('.hero-top').innerText.replace(/\\n/g, ' | ') : null;
  out.cards = [...document.querySelectorAll('article')].map(a => ({
    num: a.querySelector('.num').textContent.trim(),
    src: a.querySelector('.source').textContent.trim(),
    title: a.querySelector('h2').textContent.trim(),
    summary: a.querySelector('p').textContent.trim(),
    chars: a.querySelector('p').textContent.trim().length,
    link: a.querySelector('a.link-btn').getAttribute('href'),
    linkText: a.querySelector('a.link-btn').textContent.trim()
  }));
  out.recent = [...document.querySelectorAll('#recentList a')].map(a => a.innerText.replace(/\\n/g, ' · '));
  out.months = [...document.querySelectorAll('#monthSelect option')].map(o => o.textContent);
  out.days = [...document.querySelectorAll('#daySelect option')].map(o => o.textContent);
  const ms = document.getElementById('monthSelect'), ds = document.getElementById('daySelect');
  if (ms && ds) {
    out.selectGeom = [ms, ds].map(el => {
      const r = el.getBoundingClientRect();
      return {id: el.id, w: Math.round(r.width), h: Math.round(r.height), clipped: el.scrollWidth > el.clientWidth + 1};
    });
    const rr = ds.getBoundingClientRect(), rm = ms.getBoundingClientRect();
    out.sideBySide = Math.abs(rr.top - rm.top) < 2;
    out.overlap = !(rr.left >= rm.right - 1 || rm.left >= rr.right - 1 || Math.abs(rr.top - rm.top) >= 2);
  }
  out.summaryLines = [...document.querySelectorAll('article p')].map(p => {
    const lh = parseFloat(getComputedStyle(p).lineHeight);
    return Math.round(p.getBoundingClientRect().height / lh);
  });
  out.docWidth = document.documentElement.scrollWidth;
  return out;
}"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        errors = []

        # --- PC 1440x900 ---
        pc = await b.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
        pc.on('console', lambda m: errors.append(('pc', m.type, m.text)) if m.type == 'error' else None)
        pc.on('pageerror', lambda e: errors.append(('pc', 'pageerror', str(e))))
        await pc.goto(BASE, wait_until='networkidle')
        await pc.wait_for_timeout(1500)
        await pc.screenshot(path='/workspace/work/live_news_v2_pc.png', full_page=True)
        await pc.screenshot(path='/workspace/work/live_news_v2_pc_viewport.png')
        info_pc = await pc.evaluate(PROBE)
        arch = await pc.evaluate("() => fetch('./archive.json').then(r => r.status + ' ' + r.headers.get('content-type'))")
        print("ARCHIVE_FETCH", arch)
        print("PC", json.dumps(info_pc, ensure_ascii=False))

        # dropdown navigation test on PC
        await pc.select_option('#daySelect', '2026-12-16')
        try:
            await pc.wait_for_url('**/2026-12-16.html', timeout=8000)
            print("NAV_OK", pc.url)
        except Exception as e:
            print("NAV_FAIL", pc.url, e)
        await pc.screenshot(path='/workspace/work/live_news_v2_daypage_pc.png', full_page=True)
        day_info = await pc.evaluate("""() => ({
            buttons: [...document.querySelectorAll('.hero-top a')].map(a => a.innerText.trim() + ' -> ' + a.getAttribute('href')),
            order: [...document.querySelectorAll('.hero-top a')].map(a => a.innerText.trim()),
            summaries: [...document.querySelectorAll('article p')].map(p => p.textContent.trim().length),
            bottom: [...document.querySelectorAll('nav.bottom a')].map(a => a.innerText.trim()),
            og: [...document.querySelectorAll('meta[property^="og:"]')].map(m => m.getAttribute('property'))
        })""")
        print("DAYPAGE", json.dumps(day_info, ensure_ascii=False))
        await pc.close()

        # --- mobile 390x844 ---
        mb = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=1)
        mb.on('console', lambda m: errors.append(('mb', m.type, m.text)) if m.type == 'error' else None)
        mb.on('pageerror', lambda e: errors.append(('mb', 'pageerror', str(e))))
        await mb.goto(BASE, wait_until='networkidle')
        await mb.wait_for_timeout(1500)
        await mb.screenshot(path='/workspace/work/live_news_v2_mobile.png', full_page=True)
        await mb.screenshot(path='/workspace/work/live_news_v2_mobile_viewport.png')
        print("MOBILE", json.dumps(await mb.evaluate(PROBE), ensure_ascii=False))
        await mb.select_option('#daySelect', '2026-12-16')
        try:
            await mb.wait_for_url('**/2026-12-16.html', timeout=8000)
            print("NAV_OK_MOBILE", mb.url)
        except Exception as e:
            print("NAV_FAIL_MOBILE", mb.url, e)
        await mb.screenshot(path='/workspace/work/live_news_v2_daypage_mobile.png', full_page=True)
        print("MOBILE_DAY", json.dumps(await mb.evaluate("""() => ({
            buttons: [...document.querySelectorAll('.hero-top a')].map(a => a.innerText.trim()),
            docWidth: document.documentElement.scrollWidth
        })"""), ensure_ascii=False))
        await mb.close()
        await b.close()
        print("ERRORS", errors)

asyncio.run(main())
