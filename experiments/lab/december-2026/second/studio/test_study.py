"""Integrity checks for the study. They make no judgement of literary quality."""
from html.parser import HTMLParser
import json
from pathlib import Path
import tempfile
import unittest
from desk import SHELF,ENTRIES,THREAD,compare,fork,locate,pair,read,reading,trace
from edition import ROOT,produce

class CheckHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.controls={}
        self.targets=[]
        self.defaults=[]
        self.pages={}
        self.open_ms=None
        self.stack=[]
        self.in_paragraph=False
        self.labels=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if tag in ('script','iframe','video','audio','link','img'):
            raise ValueError(tag)
        if tag=='a':
            assert a['href'].startswith('#')
            self.targets.append(a['href'][1:])
        if tag=='label':
            self.labels.append(a['for'])
        if tag=='input':
            self.controls[a['id']]=a['aria-controls']
            if 'checked' in a:
                self.defaults.append(a['id'])
        if tag=='div' and 'data-ms' in a:
            self.open_ms=a['data-ms']
            self.pages[self.open_ms]=[]
        if tag=='p' and self.open_ms:
            self.in_paragraph=True
            self.pages[self.open_ms].append('')
        if tag not in ('input','br','meta'):
            self.stack.append(tag)
    def handle_endtag(self,tag):
        assert self.stack.pop()==tag
        if tag=='div':
            self.open_ms=None
        if tag=='p':
            self.in_paragraph=False
    def handle_data(self,data):
        if self.open_ms and self.in_paragraph:
            self.pages[self.open_ms][-1]+=data

class Studio(unittest.TestCase):
    def test_shelf(self):
        files=list((ROOT/'works').glob('*/*.txt'))
        self.assertEqual(len(files),len(SHELF))
        self.assertEqual({p.stem for p in files},set(SHELF))
        for key,e in SHELF.items():
            self.assertTrue(read(key))
            for parent in e['drafts'][key]['against']:
                self.assertIn(parent,e['drafts'])
                self.assertNotEqual(parent,key)
        self.assertEqual(len({read(i) for i in SHELF}),len(SHELF))
    def test_indexed_cues(self):
        for row in json.loads(THREAD.read_text(encoding="utf-8"))['observations']:
            self.assertEqual(read(row['draft']).count(row['cue']),1,row)
    def test_christmas(self):
        t=read('b7')
        self.assertEqual(t.replace('He tried Christmas.','He waited for her.\n\nThen he tried Christmas.'),read('b8'))
        self.assertEqual(t.replace('He tried Christmas.','He waited for her.\n\nHe tried Christmas.'),read('b12'))
        self.assertEqual(t.replace('He tried Christmas.','Then he tried Christmas.'),read('b13'))
        self.assertIn('The approach changed',trace('b7','b8'))
        self.assertIn('What follows changed',trace('b7','b8'))
    def test_interview(self):
        t=read('b25')
        self.assertIn('Onni glanced at him. Emil bent over his list.',t)
        self.assertEqual(t.replace('Onni glanced at him.', 'Onni gave him a cold look.'),read('b26'))
        self.assertEqual(t.replace('Emil leaned a little closer to the microphone.\n\n“With what?”','“With what?” asked Emil.'),read('b27'))
        self.assertNotIn('glanced',read('b31'))
    def test_two_times(self):
        a,b=read('w14'),read('w15')
        self.assertEqual(a.split('⁂')[1],b.split('⁂')[1])
        self.assertEqual(a.replace(' She was looking at the women when she called to me.',''),b)
        self.assertEqual(a.replace('It was the second time in my life she’d called me that.\n\n',''), read('w12'))
        self.assertEqual(a.split('⁂')[0].strip(),read('w9'))
    def test_swap(self):
        self.assertEqual(read('p12').replace('At the top the girl took','At the top Clara took').replace('and Clara waited for her.', 'and the girl waited for her.'),read('p13'))
        self.assertEqual(read('s8').split('\n\n')[:-1],read('s10').split('\n\n')[:-1])
        self.assertEqual(sum(a!=b for a,b in zip(read('s8').splitlines(),read('s9').splitlines())),1)
    def test_trace(self):
        self.assertIn('Both', locate('A B C','X B Y','B'))
        self.assertIn('absent',locate('A B C','A C','B'))
        self.assertIn('Several',locate('x y','x x y','x'))
        self.assertIn('Identical',locate('a','a','a'))
        with self.assertRaises(ValueError):
            locate('a a','a','a')
    def test_new_reader(self):
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/'reader.txt'
            cue='Emil bent over his list.'
            reading('b25',out,cue)
            part=out.read_text(encoding="utf-8").strip()
            self.assertTrue(part.endswith(cue))
            self.assertTrue(read('b25').startswith(part))
            self.assertNotIn('With what?',part)
            with self.assertRaises(FileExistsError):
                reading('p12',out)
            for x in ('Emil','not present',''):
                with self.assertRaises(ValueError):
                    reading('b25',Path(td)/'invalid.txt',x)
            self.assertFalse((Path(td)/'invalid.txt').exists())
    def test_fork_and_pair(self):
        with tempfile.TemporaryDirectory() as td:
            folder=Path(td)/'two'
            pair('w14','w15',folder)
            self.assertEqual({f.name for f in folder.iterdir()},{'A.txt','B.txt'})
            self.assertEqual({read('@'+str(f)) for f in folder.iterdir()},{read('w14'),read('w15')})
            with self.assertRaises(FileExistsError):
                pair('w14','w15',folder)
            with self.assertRaises(ValueError):
                pair('w14','w14',Path(td)/'invalid')
            br=Path(td)/'branch'
            fork('p12',br)
            new='@'+str(br/'working.txt')
            self.assertEqual(read('p12'),read(new))
            self.assertNotIn('reading',read(new))
            with self.assertRaises(FileExistsError):
                fork(new,br)
            self.assertIn('glanced at him',compare('b25','b26'))
    def test_offline_edition(self):
        content=produce()
        p=CheckHTML()
        p.feed(content)
        p.close()
        self.assertFalse(p.stack)
        self.assertTrue(set(p.targets).issubset(p.ids))
        self.assertEqual(p.defaults,['b25','w14','s8','p12'])
        self.assertEqual(p.labels,[n for e in ENTRIES for n in e['display']])
        self.assertEqual(len(p.labels),18)
        self.assertEqual(set(p.labels),set(p.pages))
        self.assertEqual(set(p.controls),set(p.pages))
        for code,blocks in p.pages.items():
            self.assertEqual('\n\n'.join(blocks),read(code),code)
            self.assertIn(p.controls[code],p.ids)
            self.assertIn(f'#{code}:checked~.pages #page-{code}{{display:block}}',content)
        self.assertNotIn('private.md',content)
        self.assertNotIn('thread.json',content)
        self.assertNotIn('github.com',content)
        self.assertEqual(content,produce())

if __name__=='__main__':
    unittest.main(verbosity=2)
