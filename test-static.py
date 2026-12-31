from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import re
root=Path(__file__).parent
html=(root/'public/index.html').read_text()
class Doc(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.ids=[]; self.hrefs=[]; self.h1=0; self.scripts=0; self.resource=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='script':self.scripts+=1
        if tag=='a':self.hrefs.append(a['href'])
        if tag=='link':self.resource.append(a['href'])
d=Doc();d.feed(html)
assert d.h1==1 and d.scripts==0
assert len(d.ids)==len(set(d.ids))
assert all(x[1:] in d.ids for x in d.hrefs if x.startswith('#'))
assert all((root/'public'/x).is_file() for x in d.resource)
assert all(urlparse(x).scheme=='https' for x in d.hrefs if not x.startswith('#'))
assert 'Not yet released.' in html
assert 'viewport' in html and '@media(max-width:740px)' in (root/'public/style.css').read_text()
print(f'PASS: {len(d.ids)} unique anchors, {len(d.hrefs)} links, {len(d.resource)} local assets; no JS or external assets')

assert 'id="dark-mode"' in html and 'for="dark-mode"' in html
assert ':root:has(#dark-mode:checked)' in (root/'public/style.css').read_text()
print('PASS: native dark mode toggle and CSS theme; no JavaScript')

assert 'gradient(' not in (root/'public/style.css').read_text()
assert 'blog-2026-12-31' in html
print('PASS: flat palette and dated blog entry')
