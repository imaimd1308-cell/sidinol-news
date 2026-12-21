import asyncio, sys
from playwright.async_api import async_playwright


async def main():
    path = sys.argv[1]
    out = sys.argv[2]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        await pg.goto("file://" + path, wait_until="load")
        await pg.wait_for_timeout(600)
        info = await pg.evaluate("""() => {
          const out = [];
          document.querySelectorAll('article').forEach((a, i) => {
            const h2 = a.querySelector('h2');
            const pp = a.querySelector('p');
            const link = a.querySelector('.src-link');
            const head = a.querySelector('.card-head');
            const lh = parseFloat(getComputedStyle(h2).lineHeight);
            const plh = parseFloat(getComputedStyle(pp).lineHeight);
            out.push({
              n: i + 1, title: h2.textContent,
              titleLines: Math.round(h2.getBoundingClientRect().height / lh),
              titleW: Math.round(h2.getBoundingClientRect().width),
              sumLines: Math.round(pp.getBoundingClientRect().height / plh),
              sum: pp.textContent,
              linkH: Math.round(link.getBoundingClientRect().height),
              headH: Math.round(head.getBoundingClientRect().height),
              articleH: Math.round(a.getBoundingClientRect().height)
            });
          });
          return out;
        }""")
        for r in info:
            print(r)
        await pg.screenshot(path=out, full_page=False)
        await pg.screenshot(path=out.replace(".png", "-full.png"), full_page=True)
        await b.close()

asyncio.run(main())
