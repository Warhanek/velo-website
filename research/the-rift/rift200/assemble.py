"""Assemble index.html from template.html, css.txt, page_data.json and rift_script.js."""
import os
H = os.path.dirname(os.path.abspath(__file__))
r = lambda f: open(os.path.join(H, f), encoding='utf-8').read()
t = r('template.html').replace('__CSS__', r('css.txt') + '\n#prof{height:210px}').replace('__DATA__', r('page_data.json')).replace('__SCRIPT__', r('rift_script.js'))
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(t)
print('index.html', len(t))
