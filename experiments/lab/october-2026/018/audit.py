"""Deterministic protocol audit, NOT an aesthetic judge."""
import json,re,unittest,pathlib
P=pathlib.Path(__file__).with_name('trials.json')
CASES={c['id']:c for c in json.loads(P.read_text())['cases']}

def sentences(x):
    # Deliberately coarse; periods inside quotes are treated as boundaries.
    return [s for s in re.split(r'[.!?]+(?:[’”"\']*)\s*',x) if s.strip()]

def words(x): return len(re.findall(r"\b[\w]+(?:['’][\w]+)*\b",x))

class Protocol(unittest.TestCase):
    def test_4_cases(self): self.assertEqual(len(CASES),4)
    def test_each_2_to_4_sentences(self):
        for c in CASES.values():
            for v in ('baseline','intervention'):
                self.assertTrue(2<=len(sentences(c[v]))<=4,(c['id'],v,sentences(c[v])))
    def test_both_versions_exist(self):
        for c in CASES.values(): self.assertTrue(c['baseline'] and c['intervention'])
    def test_explicit_decision_and_caveats(self):
        for c in CASES.values():
            self.assertTrue(c['decision'] and c['critique']['loss_risk'] and c['critique']['preference'])
    def test_social_warning(self):
        for v in ('baseline','intervention'):
            x=CASES['A-social-action'][v].lower()
            for s in ('seal','imani','noor','warning','team'): self.assertIn(s,x)
    def test_flight_is_schedule_not_arrival(self):
        for v in ('baseline','intervention'):
            x=CASES['B-reclassified-indicator'][v].lower()
            for s in ('flight 86','green','schedule file'): self.assertIn(s,x)
            self.assertNotIn('crash',x)
    def test_factual_numerical_values(self):
        for v in ('baseline','intervention'):
            x=CASES['C-factual-brief'][v].lower()
            for s in ('six-week','18,000','15,000','safety'): self.assertIn(s,x)
    def test_useful_derived_percentage_retained_after_review(self):
        self.assertIn("20 percent", CASES["C-factual-brief"]["intervention"])
        self.assertIn("first_intervention", CASES["C-factual-brief"])
    def test_failed_intermediates_kept(self):
        for key in ("A-social-action","B-reclassified-indicator","C-factual-brief"):
            self.assertIn("first_intervention", CASES[key])
    def test_pool_no_edit_indeed(self):
        c=CASES['D-pool-no-edit']; self.assertEqual(c['baseline'],c['intervention'])
    def test_no_long_fiction(self):
        for c in CASES.values():
            for v in ('baseline','intervention'):
                self.assertLessEqual(words(c[v]),65)
    def test_3_distinct_transformations_and_abstention(self):
        self.assertEqual(sum(c['baseline'] != c['intervention'] for c in CASES.values()),3)

if __name__=='__main__': unittest.main(verbosity=2)
