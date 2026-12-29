import difflib,unittest,sys,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import workshop as w
root=w.DEFAULT
def t(k):return w.read(root,k)
def matched(k):return {a['id']:set(w.views(t(k),a)) for a in w.relations(root)}
def changes(a,b):return {r['id']:r['changes'] for r in w.compare(root,a,b)['reconsider']}
class TestWorkshop(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(w.validate(root),(12,6))
        self.assertEqual(set(w.paths(root)),{p.stem for p in (root/'texts').glob('*.txt')})
    def test_one_move(self):
        for num in ('12','13'):
            a,b=t('early'+num),t('late'+num)
            self.assertNotEqual(a,b)
            self.assertEqual(a.replace('Bitch.\n\n',''),b.replace('Bitch.\n\n',''))
            self.assertEqual(a.split('The judges were')[1],b.split('The judges were')[1])
    def test_cue(self):
        for op in ('early','late','p'):
            a,b=[t(op+n).split('\n\n') for n in ('12','13')]
            self.assertEqual(len(a),len(b))
            self.assertEqual(sum(x!=y for x,y in zip(a,b)),1)
    def test_order(self):
        a,b=matched('early12'),matched('late12')
        self.assertEqual(a['pleasure'],{'after the playing'})
        self.assertEqual(b['pleasure'],{'after the smile'})
        self.assertTrue(a['risk'] and b['risk'])
        self.assertIn('different approach',' '.join(changes('early12','late12')['risk']))
    def test_delayed_return(self):
        self.assertIn('different continuation',' '.join(changes('early12','early13')['pleasure']))
        self.assertIn('different intervening text',' '.join(changes('early12','early13')['early-turn']))
        self.assertFalse(changes('early12','early12'))
    def test_relocated_and_missing(self):
        self.assertEqual(matched('ring')['risk'],{'the held note'})
        self.assertFalse(matched('missing')['risk'])
        self.assertEqual(matched('missing')['early-turn'],matched('early12')['early-turn'])
    def test_two_answers(self):
        with self.assertRaises(ValueError): w.prefix(t('both'),'“Here?”')
        with self.assertRaises(ValueError): w.prefix(t('both'),'“Here?”',3)
        self.assertNotIn('I made it up',w.prefix(t('both'),'“Here?”',2))
        self.assertEqual(w.prefix(t('both'),'“Here?”',2).count('“Here?”'),2)
        self.assertTrue(matched('both')['estimate'])
    def test_export_never_prints_private_notes(self):
        p=subprocess.run([sys.executable,w.__file__,'read','both','--through','“Where?”'],check=True,capture_output=True)
        self.assertEqual(p.stdout.decode(),t('both').split('“Where?”')[0]+'“Where?”')
    def test_exact_reader_text(self):
        p=subprocess.run([sys.executable,w.__file__,'read','p12'],check=True,capture_output=True)
        self.assertEqual(p.stdout,(root/'texts/p12.txt').read_bytes())
    def test_no_guess(self):
        with self.assertRaises(ValueError): w.read(root,'../studio/brief')
        self.assertEqual(w.anchor('a a','a')[1],'ambiguous')
        self.assertFalse(w.follow('two one',{'chain':['one','two']})[0])
if __name__=='__main__':unittest.main()
