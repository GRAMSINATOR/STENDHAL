#!/usr/bin/env python3
"""An offline notebook for comparing ordered textual evidence. Python 3.10+."""
from pathlib import Path
import argparse, json, difflib, hashlib, re, sys

DEFAULT=Path(__file__).resolve().parents[1]/'works'/'clara'

def fingerprint(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

def paths(root):
    meta=json.loads((root/'studio/versions.json').read_text(encoding='utf-8'))
    for name in meta:
        if not re.fullmatch('[A-Za-z0-9_-]+',name):
            raise ValueError('Bad draft id')
    return meta

def read(root, name):
    if name not in paths(root):
        raise ValueError('Unknown draft '+name)
    return (root/'texts'/(name+'.txt')).read_bytes().decode('utf-8')

def relations(root):
    return json.loads((root/'studio/relations.json').read_text(encoding='utf-8'))

def anchor(text,spec):
    q=spec if isinstance(spec,str) else spec['quote']
    ordinal=None if isinstance(spec,str) else spec.get('occurrence')
    if not q: raise ValueError('Empty anchor')
    matches=[m.start() for m in re.finditer(re.escape(q),text)]
    if not matches: return None,'missing'
    if ordinal is None and len(matches)!=1: return None,'ambiguous'
    if ordinal is not None and not 1<=ordinal<=len(matches): return None,'bad occurrence'
    pos=matches[(ordinal or 1)-1]
    return (pos,pos+len(q)),None

def follow(text,route):
    spans=[]
    for clue in route['chain']:
        span,err=anchor(text,clue)
        if err: return None,err
        if spans and span[0]<spans[-1][1]: return None,'out of order or overlapping'
        spans.append(span)
    return spans,None

def views(text,item):
    return {r['name']:s for r in item['routes'] if (s:=follow(text,r)[0])}

def prefix(text,quote=None,n=None):
    if quote is None: return text
    span,err=anchor(text,{'quote':quote,'occurrence':n})
    if err: raise ValueError('Stopping point '+err)
    return text[:span[1]]

def validate(root):
    meta=paths(root)
    done=set()
    def visit(k,seen):
        if k in seen: raise ValueError('Cyclic ancestry')
        if k in done: return
        for b in meta[k]['basis']: visit(b,seen|{k})
        done.add(k)
    for k in meta: visit(k,set())
    texts={n:read(root,n) for n in meta}
    ids=[i['id'] for i in relations(root)]
    if len(ids)!=len(set(ids)): raise ValueError('Duplicate relation id')
    for item in relations(root):
        if set(item.get('related',[]))-set(ids): raise ValueError('Unknown cross-reference')
        if len(set(r['name'] for r in item['routes']))!=len(item['routes']): raise ValueError('Duplicate route')
        for r in item['routes']:
            if not any(follow(t,r)[0] for t in texts.values()):
                raise ValueError('No example for '+r['name'])
    return len(meta),len(ids)

def compare(root,a,b):
    # These are triggers for rereading. No verdicts travel with a matched string.
    before,after=read(root,a),read(root,b)
    out=[]
    for item in relations(root):
        x,y=views(before,item),views(after,item)
        if not x and not y: continue
        changes=[]
        for key in sorted(set(x)|set(y)):
            if key not in x: changes.append(key+' / newly matched')
            elif key not in y: changes.append(key+' / no longer matched')
            else:
                left,right=x[key],y[key]
                if before[:left[0][0]]!=after[:right[0][0]]: changes.append(key+' / different approach')
                if before[left[0][0]:left[-1][1]]!=after[right[0][0]:right[-1][1]]: changes.append(key+' / different intervening text')
                if before[left[-1][1]:]!=after[right[-1][1]:]: changes.append(key+' / different continuation')
        if changes: out.append(dict(id=item['id'],changes=changes,question=item['question'],revisit=item['return'],also=item.get('related',[])))
    return {'drafts':[a,b],'sha256':[fingerprint(before),fingerprint(after)],'reconsider':out}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work',type=Path,default=DEFAULT)
    modes=p.add_subparsers(dest='mode',required=True)
    modes.add_parser('check')
    modes.add_parser('list')
    for mode in ('read','study','compare','diff'):
        cmd=modes.add_parser(mode)
        cmd.add_argument('draft')
        if mode in ('compare','diff'): cmd.add_argument('other')
        if mode=='read':
            cmd.add_argument('--through')
            cmd.add_argument('--occurrence',type=int)
    arg=p.parse_args()
    root=arg.work
    try:
        if arg.mode=='read':
            if arg.occurrence is not None and not arg.through: raise ValueError('An occurrence needs a stopping point')
            t=prefix(read(root,arg.draft),arg.through,arg.occurrence)
            sys.stdout.buffer.write(t.encode('utf-8'))
            return
        if arg.mode=='diff':
            print(''.join(difflib.unified_diff(read(root,arg.draft).splitlines(True),read(root,arg.other).splitlines(True),fromfile=arg.draft,tofile=arg.other)),end='')
            return
        if arg.mode=='check': out=dict(zip(('drafts','relations'),validate(root)))
        elif arg.mode=='list': out=paths(root)
        elif arg.mode=='compare': out=compare(root,arg.draft,arg.other)
        else:
            t=read(root,arg.draft)
            out={'draft':arg.draft,'sha256':fingerprint(t),'possible_readings':[
                dict(item,matched_spans=spans) for item in relations(root) if (spans:=views(t,item))]}
        print(json.dumps(out,indent=2,ensure_ascii=False))
    except (ValueError,KeyError,OSError) as exc: p.error(str(exc))
if __name__=='__main__': main()
