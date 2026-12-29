import json
import unittest
from pathlib import Path
from prototype import lexical_observations, perceive, ProcessSession
from transforms import Actor, StructuredActor, TransformError, replace_once, cold_piano_transfer, invert_predicate_ownership, swap_predicative_cores, demo_repaired
CASES={c['id']:c for c in json.loads(Path(__file__).with_name('cases.json').read_text())['cases']}

class Probes(unittest.TestCase):
    def test_flat_semantic_loops(self):
        p=perceive(CASES['bus-report']['versions']['thin'])
        self.assertEqual(len(p['flat_recurrences']),4)
        self.assertIn('COLLAPSE',p['possible_next_acts'])
    def test_purposeful_repetition_not_globally_punished(self):
        p=perceive(CASES['pianist']['versions']['incantation'])
        self.assertEqual(len(p['flat_recurrences']),0)
        self.assertTrue(p['lexical']['repeated_content_words'].get('cold',0)>=3)
    def test_surplus_pianist_contains_repeat(self):
        p=perceive(CASES['pianist']['versions']['surplus'])
        self.assertEqual(len(p['flat_recurrences']),3)
        self.assertIn('FUSE',p['possible_next_acts'])
    def test_false_paradox_requires_missing_premise(self):
        p=perceive(CASES['bus-report']['versions']['false_paradox'])
        self.assertEqual(len(p['warrant_errors']),1)
        self.assertIn('REMOVE_FALSE_PREMISE',p['possible_next_acts'])
    def test_valid_directional_report(self):
        p=perceive(CASES['bus-report']['versions']['directional'])
        self.assertEqual(len(p['warrant_errors']),0)
        self.assertEqual(len(p['movement']),5)
    def test_creative_refrain_cannot_invent_nonfiction_events(self):
        p=perceive(CASES['bus-report']['versions']['refrain'])
        self.assertEqual(len(p['warrant_errors']),2)
    def test_missing_witness_detected(self):
        p=perceive({'text':'The room was cold.', 'beats':[{'evidence':'the warm room','concept':'temp'}]})
        self.assertTrue(any('evidence missing' in x for x in p['warrant_errors']))
    def test_intention_actually_refactored_in_trace(self):
        r=ProcessSession(CASES['pianist']).run()
        self.assertEqual(sum(e['kind']=='REVISE_INTENTION' for e in r['events']),2)
        self.assertIn('refusal to pause',r['end_intention'])
        self.assertIn('incantation',r['alternatives'])
    def test_nonfiction_claim_not_scored_by_prose_gloss(self):
        thin=perceive(CASES['bus-report']['versions']['thin'])
        factual=perceive(CASES['bus-report']['versions']['factual'])
        self.assertGreater(len(factual['movement']),len(thin['movement']))
        self.assertFalse(any('quality' in k for k in factual if k not in ('limits',)))
    def test_actual_primitive_swap_can_break_grammar(self):
        _,a=invert_predicate_ownership(Actor('The wind','was blowing'), Actor('The leaves','were rustling'))
        self.assertIn('wind were rustling',a)
    def test_structured_swap_repairs_grammatical_agreement(self):
        _,a=swap_predicative_cores(StructuredActor('The wind','blowing',auxiliary='was'), StructuredActor('The leaves','rustling',auxiliary='were'))
        self.assertEqual(a,'The wind was rustling. The leaves were blowing.')
    def test_structured_swap_preserves_spatial_attachment(self):
        _,a=swap_predicative_cores(StructuredActor('Her hands','raced','over the keys'),StructuredActor('The piano','trembled','beneath them'))
        self.assertEqual(a,'Her hands trembled over the keys. The piano raced beneath them.')
    def test_local_patch_emerges_from_recorded_change(self):
        t='Her heart beat faster as her hands raced across the cold keys.'
        self.assertIn('The piano beating faster',cold_piano_transfer(t))
        self.assertNotIn('Her heart beat faster',cold_piano_transfer(t))
    def test_exact_witness_required(self):
        with self.assertRaises(TransformError): replace_once('A. A.','A.','B.')
    def test_report_progression_implied_question_not_existing_data(self):
        v=CASES['bus-report']['versions']['directional']
        self.assertIn('next question',v['text'])
        self.assertIn('cannot answer',v['text'])
    def test_cases_have_two_different_genres(self):
        self.assertEqual(set(CASES),{'pianist','bus-report'})

if __name__=='__main__': unittest.main(verbosity=2)
