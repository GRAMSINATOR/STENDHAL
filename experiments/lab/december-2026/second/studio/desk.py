"""Private, offline desk for reading, branching and comparing manuscripts."""
import argparse
import difflib
import json
from pathlib import Path
import secrets
from edition import ROOT, index, manuscript

ENTRIES=index()
SHELF={code:e for e in ENTRIES for code in e["drafts"]}
THREAD=ROOT/'studio'/'thread.json'

def read(spec):
    if spec.startswith('@'):
        text=Path(spec[1:]).read_text(encoding="utf-8").strip()
    elif spec.lower() in SHELF:
        text=manuscript(SHELF[spec.lower()],spec.lower())
    else:
        raise ValueError(f'No such draft {spec!r}. Use an ID or @path.')
    if not text:
        raise ValueError('Empty draft')
    return text

def once(text,cue):
    if not cue or text.count(cue)!=1:
        raise ValueError(f'Choose a passage that occurs exactly once. Found {text.count(cue)} times for {cue!r}.')
    return text.index(cue)

def excerpt(text,through=None):
    if through is None:
        return text
    return text[:once(text,through)+len(through)]

def put(path,text):
    with path.open('x',encoding='utf-8',newline='\n') as f:
        f.write(text+'\n')

def reading(spec,dest,through=None):
    put(Path(dest),excerpt(read(spec),through))

def pair(x,y,folder):
    a,b=read(x),read(y)
    if a==b:
        raise ValueError('The drafts have identical reading text.')
    d=Path(folder)
    d.mkdir()
    if secrets.randbelow(2):
        a,b=b,a
    put(d/'A.txt',a)
    put(d/'B.txt',b)

def entries(spec):
    data=json.loads(THREAD.read_text(encoding='utf-8'))
    return [r for r in data["observations"] if r["draft"]==spec.lower()]

def fork(spec,folder):
    text=read(spec)
    d=Path(folder)
    d.mkdir()
    for name in ('before','working'):
        put(d/(name+'.txt'),text)
    note=('# '+spec+'\n\n## What matters to the author\n\n## What this attempt might discover\n\n'
          '## If I cut it, what do I still want to keep?\n\n## Where the reader can find it now\n\n'
          '## What remains a guess\n\n## Where a change might reach')
    put(d/'private.md',note)
    put(d/'inherited.json',json.dumps(entries(spec),ensure_ascii=False,indent=2))

def compare(x,y):
    return ''.join(difflib.unified_diff((read(x)+'\n').splitlines(True),
          (read(y)+'\n').splitlines(True),fromfile=x,tofile=y))

def locate(old,new,cue):
    i=once(old,cue)
    count=new.count(cue)
    if count==0:
        return 'Wording absent. Its work may have moved.'
    if count>1:
        return 'Several occurrences. Choose a longer phrase.'
    j=new.index(cue)
    left=old[:i]!=new[:j]
    right=old[i+len(cue):]!=new[j+len(cue):]
    if left and right:
        return 'Wording present. Both the approach and what follows changed.'
    if left:
        return 'Wording present. The approach changed.'
    if right:
        return 'Wording present. What follows changed.'
    return 'Identical reading text.'

def trace(x,y,cues=None):
    before,after=read(x),read(y)
    if not cues:
        cues=[r['cue'] for r in entries(x)]
    if not cues:
        raise ValueError('Add --cue with a unique passage from the first text.')
    return '\n'.join(f'{cue}\n  {locate(before,after,cue)}' for cue in cues)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sp=p.add_subparsers(dest='command',required=True)
    for name,fields in [('list',[]),('read',['x']),('compare',['x','y']),('reader',['x','output']),
                        ('pair',['x','y','folder']),('fork',['x','folder']),('trace',['x','y'])]:
        sub=sp.add_parser(name)
        for f in fields:
            sub.add_argument(f)
        if name=='reader':
            sub.add_argument('--through',metavar='LAST_WORDS')
        if name=='trace':
            sub.add_argument('--cue',action='append')
    a=p.parse_args()
    try:
        if a.command=='list':
            for e in ENTRIES:
                print(e['title'])
                for code,d in e['drafts'].items():
                    mark='*' if code==e['display'][0] else ' '
                    print(f'{mark} {code.upper():<5} {d["note"]}')
        elif a.command=='read':
            print(read(a.x))
        elif a.command=='compare':
            print(compare(a.x,a.y),end='')
        elif a.command=='fork':
            fork(a.x,a.folder)
        elif a.command=='reader':
            reading(a.x,a.output,a.through)
        elif a.command=='pair':
            pair(a.x,a.y,a.folder)
        elif a.command=='trace':
            print(trace(a.x,a.y,a.cue))
    except (ValueError,OSError) as exc:
        p.error(str(exc))

if __name__=='__main__':
    main()
