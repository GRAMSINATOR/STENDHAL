"""Build the portable reader from plain text. Python 3.10+, standard library."""
from html import escape as e
from pathlib import Path
import re, json, sys

S=Path(__file__).resolve().parent
ROOT=S.parent

def load():
    items=json.loads((ROOT/'index.json').read_text(encoding="utf-8"))
    seen=set()
    for c in items:
        k=c['key']
        assert re.fullmatch('[a-z]+',k)
        assert len(c['parents'])==len(c['names'])
        c['variants']=[]
        for i,name in enumerate(c['names'],1):
            ident=f'{k}{i}'
            assert ident not in seen and all(0<j<i for j in c['parents'][i-1])
            seen.add(ident)
            t=(ROOT/'leaves'/f'{ident}.txt').read_text(encoding="utf-8").strip()
            assert t
            c['variants'].append(dict(id=ident, name=name, text=t))
        assert all(1<=n<=len(c['names']) for n in [c['pick']]+c['pair'])
        assert '[' not in c['variants'][c['pick']-1]['text']
    assert seen=={p.stem for p in (ROOT/'leaves').glob('*.txt')}
    return items

def inline(s):
    t=re.sub(r'\[([^\]]+)\]\((https://[^\s)]+)\)',r'<a href="\2" target="_blank" rel="noopener noreferrer">\1</a>',e(s))
    return re.sub(r'\*([^*\n]+)\*',r'<em>\1</em>',t).replace('\n','<br>')

def body(s):
    out=[]
    for p in s.strip().split('\n\n'):
        if p.startswith('## '):out.append('<h4>'+inline(p[3:])+'</h4>')
        elif p.startswith('> '):out.append('<blockquote>'+inline(p[2:].replace('\n> ','\n'))+'</blockquote>')
        else: out.append('<p>'+inline(p)+'</p>')
    return '\n'.join(out)

def build():
    items=load()
    nav=''.join(f'<a href="#{c["key"]}"><span>0{i}</span> {e(c["title"])}</a>' for i,c in enumerate(items,1))
    readings=[]
    for i,c in enumerate(items,1):
        k=c['key']
        main=c['variants'][c['pick']-1]
        notes=body((ROOT/'margins'/f'{k}.md').read_text(encoding='utf-8'))
        readings.append(f'''<article id="{k}"><header><span>0{i} &nbsp; / &nbsp; {main["id"].upper()}</span><a href="#contents">Contents ↑</a></header>
<h2>{e(c["title"])}</h2><div class="piece">{body(main["text"])}</div>
<div class="under">
<details class="tool" data-key="{k}"><summary>Compare &amp; rewrite <small>{len(c['names'])} versions</small></summary><div class="work"></div></details>
<details><summary>In the margins</summary><div class="essay">{notes}</div></details>
</div></article>''')
    research=[]
    for p in sorted((ROOT/'sources').glob('*.md')):
        title,s=p.read_text(encoding="utf-8").split('\n',1)
        research.append(f'<details><summary>{e(title[2:])}</summary><div class="essay">{body(s)}</div></details>')
    tmp=(S/'page.html').read_text(encoding="utf-8")
    fields=dict(nav=nav,articles='\n'.join(readings),research='\n'.join(research),
                data=json.dumps(items,ensure_ascii=False).replace('<',r'\u003c'),
                css=(S/'style.css').read_text(encoding="utf-8"),js=(S/'reader.js').read_text(encoding="utf-8"))
    return re.sub('@@([a-z]+)@@',lambda m:fields[m[1]],tmp)

if __name__=='__main__':
    dst=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'STENDHAL-01.html'
    if dst.exists(): raise SystemExit('Choose a new output path.')
    dst.write_text(build(),encoding='utf-8')
    print(dst)
