import asyncio, sys
from playwright.async_api import async_playwright

PROBE = """() => {
  const out = {summaries:[], selects:[], recent: document.querySelectorAll('#recentList a').length};
  document.querySelectorAll('article p').forEach(p=>{
    const lh = parseFloat(getComputedStyle(p).lineHeight);
    const r = p.getBoundingClientRect();
    out.summaries.push({chars: p.textContent.length, lines: Math.round(r.height/lh), h: Math.round(r.height)});
  });
  ['monthSelect','daySelect'].forEach(id=>{
    const el=document.getElementById(id);
    if(!el) return;
    const r=el.getBoundingClientRect();
    out.selects.push({id, w: Math.round(r.width), h: Math.round(r.height),
                      text: el.options[el.selectedIndex] ? el.options[el.selectedIndex].textContent : null,
                      clipped: el.scrollWidth > el.clientWidth + 1});
  });
  return out;
}"""

async def main():
    url = sys.argv[1]
    tag = sys.argv[2] if len(sys.argv) > 2 else "index"
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, h, name in [(1440, 900, 'pc'), (390, 844, 'mobile')]:
            pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
            await pg.goto(url, wait_until='networkidle')
            await pg.wait_for_timeout(900)
            await pg.screenshot(path=f'/workspace/work/preview_{tag.replace(".", "_")}_{name}.png', full_page=True)
            print(name, await pg.evaluate(PROBE))
            await pg.close()
        await b.close()

asyncio.run(main())
