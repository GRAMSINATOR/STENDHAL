from pathlib import Path
from tempfile import TemporaryDirectory
import re, json, unittest
from collections import Counter
import desk
from edition import load,build,ROOT

class Tests(unittest.TestCase):
    def test_inventory(self):
        items=load()
        self.assertEqual(len(items),6)
        self.assertEqual(sum(len(x['variants']) for x in items),48)
    def test_move(self):
        a,b=[desk.read_leaf(x).split('\n\n') for x in ('f9','f10')]
        self.assertEqual(a[:-2]+a[-2:][::-1],b)
        self.assertNotEqual(a,b)
    def test_displace(self):
        a,b=[re.findall(r'\w+',desk.read_leaf(x)) for x in ('h3','h6')]
        self.assertNotEqual(a,b)
        self.assertEqual(Counter(a),Counter(b))
    def test_cut(self):
        self.assertEqual(desk.read_leaf('h4').replace('bloody ',''),desk.read_leaf('h5'))
    def test_spans(self):
        self.assertEqual(desk.read_leaf('p8').split('\n\n')[:-1],desk.read_leaf('p9').split('\n\n')[:-1])
        self.assertEqual(desk.read_leaf('c1').split('\n\n',1)[1],desk.read_leaf('c2'))
    def test_packet(self):
        with TemporaryDirectory() as td:
            out=Path(td)/'reader'
            desk.pair('p8','p9',out)
            self.assertEqual({x.name for x in out.iterdir()},{'A.txt','B.txt'})
            self.assertEqual({x.read_text(encoding='utf-8').strip() for x in out.iterdir()},{desk.read_leaf('p8'),desk.read_leaf('p9')})
            with self.assertRaises(FileExistsError):desk.fork('p8',out)
            with self.assertRaises(ValueError):desk.pair('p8','p8',out)
            desk.fork('p8',Path(td)/'next')
            v='@'+str(Path(td)/'next'/'working.txt')
            self.assertEqual(desk.compare(v,'p8'),'')
    def test_portable(self):
        page=build()
        self.assertNotIn('@@',page)
        self.assertEqual(json.loads(page.split('id="data">')[1].split('</script>')[0]),load())
        self.assertEqual(page.count('<article id='),6)
        self.assertNotIn('<script src=',page)
        self.assertNotIn('href="file:',page)
        self.assertEqual(page.count('<details>'),12)

if __name__=='__main__':unittest.main()
