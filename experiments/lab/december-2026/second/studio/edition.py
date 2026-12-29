"""Make the offline reading copy. Python 3.10+ and the standard library."""
from pathlib import Path
from html import escape as esc
import argparse, json, re, string

ROOT = Path(__file__).resolve().parents[1]
def index():
    return json.loads((ROOT/'index.json').read_text(encoding="utf-8"))

def manuscript(entry, code):
    if code not in entry['drafts']:
        raise KeyError(code)
    return (ROOT/'works'/entry['key']/(code+'.txt')).read_text(encoding='utf-8').strip()

def notes(key):
    body = (ROOT/'notes'/(key+'.md')).read_text(encoding="utf-8").strip()
    def block(s):
        tag = 'p'
        if s.startswith('## '):
            s,tag=s[3:],'h4'
        elif s.startswith('# '):
            s,tag=s[2:],'h3'
        return f'<{tag}>'+re.sub(r'\*([^*]+)\*',r'<em>\1</em>',esc(s))+f'</{tag}>'
    return '\n'.join(block(s) for s in body.split('\n\n'))

def passage(entry,code):
    def paragraph(p):
        if p=='⁂':
            return '<p class="break">⁂</p>'
        if code=='b31' and '  ' in p:
            who,s=p.split('  ',1)
            return f'<p class="said"><b>{esc(who)}</b>  {esc(s)}</p>'
        if p=='Oh, please, thought Clara. Go on.':
            return '<p><i>Oh, please,</i> thought Clara. <i>Go on.</i></p>'
        return '<p>'+esc(p)+'</p>'
    return '\n'.join(paragraph(p) for p in manuscript(entry,code).split('\n\n'))

def produce():
    entries=index()
    css=(ROOT/'studio'/'reading.css').read_text(encoding='utf-8')
    toc,stories,rules=[],[],[]
    for i,entry in enumerate(entries):
        k=entry['key']
        title=esc(entry['title'])
        head=f'<span class="num">0{i+1}</span> {title}'
        toc.append(f'<a href="#{k}">{head}</a>')
        picks,keys,copies=[],[],[]
        for n,code in enumerate(entry['display']):
            first=n==0
            c=string.ascii_uppercase[n]
            checked=" checked" if first else ""
            picks.append(f'<input type="radio" class="pick" name="{k}" id="{code}" aria-label="{title}, version {c}" aria-controls="page-{code}"{checked}>')
            keys.append(f'<label for="{code}">{c}</label>')
            copies.append(f'<div class="prose" id="page-{code}" data-ms="{code}">{passage(entry,code)}</div>')
            rules.append(f"""#{code}:checked~.choices [for="{code}"]{{color:var(--paper);background:var(--accent);border-color:var(--accent)}}
#{code}:focus-visible~.choices [for="{code}"]{{outline:2px solid var(--ink);outline-offset:3px}}
#{code}:checked~.pages #page-{code}{{display:block}}""")
        nxt=entries[i+1]['key'] if i+1<len(entries) else "after"
        where=entries[i+1]['title'] if i+1<len(entries) else "Afterword"
        stories.append(f"""<article id="{k}" aria-labelledby="name-{k}">
<div class="eyebrow">Piece 0{i+1} <span></span></div>
<h2 id="name-{k}">{title}</h2>
{''.join(picks)}
<div class="choices"><span>Version</span>{''.join(keys)}</div>
<div class="pages">{''.join(copies)}</div>
<details><summary>On the writing</summary><div class="margins">{notes(k)}</div></details>
<div class="next"><a href="#contents">Contents ↑</a><a href="#{nxt}">{esc(where)} →</a></div>
</article>""")
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Out of earshot · STENDHAL 02</title><style>{css}
{''.join(rules)}
</style></head>
<body><main><header id="contents">
<div class="mast"><span>STENDHAL <b>02</b></span><span>27 December 2026</span></div>
<h1>Out of earshot</h1>
<p class="subtitle">Four short pieces of fiction</p>
<nav aria-label="Contents">{''.join(toc)}<a href="#after"><span class="num">⁂</span> Afterword</a></nav>
<p class="intro">Read straight through for the four selected drafts. Switch letters to read another telling. Each piece ends with a folded note on the writing.</p>
</header>
<section>{''.join(stories)}
<footer id="after"><div class="eyebrow">Afterword <span></span></div>
{notes('after')}
<p class="colophon">A working edition for Guilhem · 27 December 2026<br>New fiction and editorial readings by ChatGPT, developed in conversation. The last alternate of <i>The page turner</i> is the earlier STENDHAL 01 text. The pieces and their readings are provisional. No independent reader has assessed these drafts.</p>
<div class="next"><a href="#contents">Contents ↑</a><span>STENDHAL &nbsp; 02</span></div></footer>
</section></main></body></html>"""

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",nargs="?",type=Path,default=Path("STENDHAL-02.html"))
    dest=parser.parse_args().output
    body=produce()
    with dest.open('x',encoding='utf-8',newline='\n') as f:
        f.write(body)
    print(dest)
