import os
import json,sys,asyncio
from playwright.async_api import async_playwright
t=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tokens.json')))
def css(mode):
    v=[f"--{c['name']}:{c['value'][mode]}" for c in t['color']['tokens']]
    v+=["--font-sans:'Tajawal',sans-serif","--space-2:8px","--space-3:12px","--space-4:16px","--space-6:24px","--radius-md:8px","--radius-lg:12px","--radius-pill:999px","--shadow-popover:0 8px 24px rgba(15,27,61,.16)","--shadow-card:0 1px 3px rgba(15,27,61,.08)"]
    return ':root{'+';'.join(v)+'}'
names=sys.argv[1:]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for mode in ['light','dark']:
      for n in names:
        pg=await b.new_page(viewport={'width':680,'height':420},reduced_motion='reduce')
        msgs=[];pg.on('pageerror',lambda e:msgs.append(str(e)))
        h=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','components',n,'preview.html')).read().replace('<head>','<head><style>'+css(mode)+'</style>',1)
        await pg.set_content(h);await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{n}-{mode}.png',full_page=True)
        if msgs:print(n,mode,msgs)
        await pg.close()
    await b.close()
asyncio.run(main())
