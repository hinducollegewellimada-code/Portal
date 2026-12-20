import os,re,sys,glob,urllib.parse
from html.parser import HTMLParser
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));bad=0
class P(HTMLParser):
    def __init__(s): super().__init__(); s.links=[]; s.h1=0; s.title=''; s.desc=None; s.canon=None; s.intitle=False; s.ids=set(); s.imgs_noalt=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='h1': s.h1+=1
        if t=='title': s.intitle=True
        if t=='meta' and a.get('name')=='description': s.desc=a.get('content')
        if t=='link' and a.get('rel')=='canonical': s.canon=a.get('href')
        for k in ('href','src'):
            if k in a and t in('a','link','script','img'): s.links.append(a[k])
        if t=='img' and 'alt' not in a: s.imgs_noalt+=1
        if 'id' in a: s.ids.add(a['id'])
    def handle_data(s,d):
        if s.intitle: s.title+=d
    def handle_endtag(s,t):
        if t=='title': s.intitle=False
pages=[f for f in glob.glob(R+'/**/*.html',recursive=True) if '/tools/' not in f]
titles={}
for f in pages:
    rel=os.path.relpath(f,R); s=open(f,encoding='utf-8').read(); p=P(); p.feed(s)
    private='noindex' in s
    for l in p.links:
        if re.match(r'(https?:|mailto:|tel:|data:|#|/)',l) : continue
        path=urllib.parse.unquote(l.split('#')[0].split('?')[0])
        if not path: continue
        t=os.path.normpath(os.path.join(os.path.dirname(f),path))
        if not os.path.exists(t): print('BROKEN',rel,'->',l); bad+=1
    if not private:
        if p.h1!=1: print('H1 count',rel,p.h1); bad+=1
        if not p.desc or len(p.desc)>200: print('DESC',rel,len(p.desc or '')); bad+=1
        if not p.canon: print('NO CANON',rel); bad+=1
        titles.setdefault(p.title,[]).append(rel)
        if p.imgs_noalt: print('IMG ALT',rel); bad+=1
for t,v in titles.items():
    if len(v)>1: print('DUP TITLE',t,v); bad+=1
print(len(pages),'html files checked; problems:',bad)
