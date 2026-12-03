from pathlib import Path
from html.parser import HTMLParser
root=Path(__file__).resolve().parents[1]
class Check(HTMLParser):
    def __init__(self): super().__init__(); self.ids=set(); self.refs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, a['id']; self.ids.add(a['id'])
        for k in ('href','src'):
            if k in a:self.refs.append(a[k])
p=Check();p.feed((root/'index.html').read_text())
for r in p.refs:
    if r.startswith('#'): assert r[1:] in p.ids,r
    elif ':' not in r: assert (root/r).exists(),r
print('HTML IDs, anchors and local references passed.')
