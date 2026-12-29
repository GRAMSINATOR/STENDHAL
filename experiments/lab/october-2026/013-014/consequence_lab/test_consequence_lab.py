import unittest
from consequence_lab import CONTEXTS, RAW_SOURCE, RAW_MUTATION, REPAIRED_MUTATION, inspect, run

class ConsequenceTests(unittest.TestCase):
    def test_raw_swapped_text_retained(self):
        self.assertIn('The piano raced over the keys.', run()['raw_primitive_output'])
    def test_mechanical_repaired_variant_also_preserved(self):
        self.assertNotEqual(RAW_MUTATION, REPAIRED_MUTATION)
    def test_all_regimes_preserved(self):
        self.assertEqual(len(run()['cases']),4)
    def test_no_binary_wrong_answer(self):
        self.assertEqual({x['verdict'] for x in run()['cases']},
                         {'undetermined; real consequences require situated judgment'})
    def test_witness_checked(self):
        self.assertTrue(all(not x['evidence_warnings'] for x in run()['cases']))
    def test_unwarranted_reading_flagged(self):
        r = inspect('Her hands raced over the keys.', CONTEXTS[1])
        self.assertTrue(r['evidence_warnings'])
        self.assertEqual(r['possible_effects'],[])
    def test_diff_exists(self):
        self.assertTrue(inspect(RAW_MUTATION,CONTEXTS[2])['version_diff'])
    def test_opposed_outcomes_are_genuinely_distinct(self):
        effects = [x['possible_effects'][0]['possible_effect'] for x in run()['cases']]
        self.assertEqual(len(set(effects)),4)
    def test_existing_intention_not_automatically_overridden(self):
        r=inspect(RAW_MUTATION, CONTEXTS[0])
        self.assertIn('physical',r['generative_intention'])
    def test_stop_option_present(self):
        self.assertIn('TRY_NO_INTERVENTION', run()['cases'][0]['next_acts'])

if __name__=='__main__': unittest.main(verbosity=2)
