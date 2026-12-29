"""Small offline workroom. Never calls a model or writes into the source files."""
import argparse, pathlib, secrets
from edition import load

def read_leaf(x):
    for c in load():
        for v in c['variants']:
            if x.lower()==v['id']:
                return v['text']
    if x.startswith('@'):
        return pathlib.Path(x[1:]).read_text(encoding='utf-8').strip()
    raise ValueError('Give a leaf ID or @path to a UTF-8 draft')

def pair(a,b,destination):
    a,b=read_leaf(a),read_leaf(b)
    if not a or not b or a==b: raise ValueError('Use two distinct, nonempty texts')
    paths=pathlib.Path(destination)
    paths.mkdir(exist_ok=False)
    if secrets.randbelow(2): a,b=b,a
    for name,value in [('A',a),('B',b)]:
        (paths/(name+'.txt')).write_text(value+'\n',encoding='utf-8')

def fork(x,destination):
    original=read_leaf(x)
    paths=pathlib.Path(destination)
    paths.mkdir(exist_ok=False)
    for name in ['before','working']:
        (paths/(name+'.txt')).write_text(original+'\n',encoding='utf-8')
    (paths/'margin.md').write_text('# From '+x+'\n\n## Promise to keep\n\n## What surprised me\n\n## What I miss after the cut\n\n## Material to bring back, if any\n\n## What the next reader has actually seen\n',encoding='utf-8')

def compare(x,y):
    from difflib import unified_diff
    return ''.join(unified_diff((read_leaf(x)+'\n').splitlines(True),(read_leaf(y)+'\n').splitlines(True),fromfile=x,tofile=y))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sp=parser.add_subparsers(dest='cmd',required=True)
    for name,fields in [('list',[]),('read',['x']),('fork',['x','directory']),('pair',['x','y','directory']),('compare',['x','y'])]:
        sub=sp.add_parser(name)
        for f in fields: sub.add_argument(f)
    a=parser.parse_args()
    if a.cmd=='list':
        for c in load():
            print(c['title'])
            for v in c['variants']:print(' ',v['id'],v['name'])
    elif a.cmd=='fork': fork(a.x,a.directory)
    elif a.cmd=='pair': pair(a.x,a.y,a.directory)
    elif a.cmd=='read': print(read_leaf(a.x))
    else: print(compare(a.x,a.y),end='')
if __name__=='__main__':main()
