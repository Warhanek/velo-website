import sys
from playwright.sync_api import sync_playwright
url=sys.argv[1]; pre=sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    errs=[]
    for w,name in [(1200,'wide'),(400,'narrow')]:
        pg = b.new_page(viewport={'width':w,'height':900})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.goto(url)
        pg.wait_for_timeout(800)
        pg.screenshot(path=f'/home/claude/shots/{pre}_{name}.png', full_page=(name=='wide'))
        print(name, 'scrollWidth', pg.evaluate('document.documentElement.scrollWidth'))
        if name=='wide':
            m=pg.query_selector('.mapbox'); m.screenshot(path=f'/home/claude/shots/{pre}_map.png')
            pg.click('#bw'); pg.wait_for_timeout(200); m.screenshot(path=f'/home/claude/shots/{pre}_mapw.png')
            g=pg.query_selector('#lw .w'); g.hover(); pg.wait_for_timeout(300)
            pg.query_selector('#prof').screenshot(path=f'/home/claude/shots/{pre}_prof.png')
    print('errors', [e for e in errs if 'fonts.g' not in e][:5])
    b.close()
