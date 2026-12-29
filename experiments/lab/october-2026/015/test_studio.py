import json
from copy import deepcopy
from pathlib import Path
import unittest
from studio import load_config, verify_strategy, walk, execute, transform, SOURCE, RAW, STRUCTURED

P = Path(__file__).parent
C = load_config()
S = json.loads((P/'scenarios.json').read_text(encoding='utf-8'))

class TestDecisionHarness(unittest.TestCase):
 def test_orders_respect_dependencies(self):
  for name in C['strategies']:
   self.assertEqual(verify_strategy(C, name), C['strategies'][name])
 def test_order_is_reconfigurable_without_code_change(self):
  a = execute(C, 'constraints_first', S[0])
  b = execute(C, 'voice_first', S[0])
  self.assertNotEqual(a['question_trace'][0]['node'], b['question_trace'][0]['node'])
  self.assertEqual(a['output'], b['output'])
 def test_invalid_order_refused(self):
  broken = deepcopy(C)
  broken['strategies']['bad'] = ['scope', 'constrain']
  with self.assertRaisesRegex(ValueError,'precedes'):
   verify_strategy(broken,'bad')
 def test_no_scope_when_no_constraints(self):
  t = execute(C, 'constraints_first', S[4])['question_trace']
  self.assertEqual(next(x for x in t if x['node']=='scope')['state'], 'skipped')
 def test_no_colour_layer_when_deferred(self):
  t = execute(C, 'constraints_first', S[4])['question_trace']
  self.assertEqual(next(x for x in t if x['node']=='expressive_layer')['state'],'skipped')
 def test_hard_scifi_metaphor_no_physical_reality_breach(self):
  r = execute(C,'constraints_first',S[0])
  self.assertFalse(any(x['type']=='world_contract_collision' for x in r['perceptual_return']))
 def test_report_literal_breach_recorded_not_vetoed(self):
  r = execute(C,'constraints_first',S[1])
  self.assertTrue(any(x['type']=='world_contract_collision' for x in r['perceptual_return']))
  self.assertEqual(r['output'], RAW)
  self.assertIsNone(r['aesthetic_verdict'])
 def test_magic_world_literal_no_hard_physics_breach(self):
  r = execute(C,'voice_first',S[2])
  self.assertFalse(any(x['type']=='world_contract_collision' for x in r['perceptual_return']))
 def test_tragic_rupture_not_auto_rejected(self):
  r = execute(C,'voice_first',S[3])
  self.assertEqual(r['output'], RAW)
  self.assertEqual(r['response'],'prepare_context')
 def test_local_character_tone_not_universal_law(self):
  r = execute(C,'voice_first',S[2])
  self.assertIn('character.Jax.voice',r['layered_world_model'])
 def test_explicit_intention_refactoring(self):
  r = execute(C,'constraints_first',S[0])
  self.assertNotEqual(r['intention_before'],r['intention_after'])
 def test_preserving_intention(self):
  r = execute(C,'voice_first',S[2])
  self.assertEqual(r['intention_before'],r['intention_after'])
 def test_bounded_raw_and_structured_versions(self):
  self.assertEqual(transform(SOURCE,'INVERT','raw'),RAW)
  self.assertEqual(transform(SOURCE,'INVERT','structured'),STRUCTURED)
 def test_transfer_actually_alters_text(self):
  self.assertIn('raced cold',transform(SOURCE,'TRANSFER'))
 def test_unknown_option_refused(self):
  broken = deepcopy(S[0]);broken['answers']['scope']='planetary'
  with self.assertRaisesRegex(ValueError,'Unknown answer'):
   execute(C,broken['strategy'],broken)
 def test_unwitnessed_anomaly_not_counted(self):
  broken = deepcopy(S[0]);broken['witnesses'][0]['span']='unseen teapot swallowed Mars'
  r = execute(C,broken['strategy'],broken)
  self.assertTrue(any(x['type']=='unsupported_witness' for x in r['perceptual_return']))
 def test_question_insertable_with_declared_dependencies(self):
  conf = deepcopy(C)
  conf['questions']['should_we_pause']={'question':'Pause?','choices':['yes','no'],
     'depends_on':['stylistic_colouring']}
  conf['strategies']['constraints_first'].insert(5,'should_we_pause')
  scenario=deepcopy(S[0]);scenario['answers']['should_we_pause']='no'
  self.assertTrue(any(v['node']=='should_we_pause' for v in execute(conf,'constraints_first',scenario)['question_trace']))
 def test_conflicting_decision_and_world_model_flagged(self):
  case=deepcopy(S[0]);case['answers']['world_rules']='permissive'
  r=execute(C,'constraints_first',case)
  self.assertTrue(any(x['type']=='decision_world_model_conflict' for x in r['perceptual_return']))
 def test_question_precedence_after_context(self):
  broken=deepcopy(C)
  broken['strategies']['bad']=['claim_status','constrain','stylistic_colouring']
  with self.assertRaisesRegex(ValueError,'precedes'):
   verify_strategy(broken,'bad')
 def test_duplicate_question_rejected(self):
  conf = deepcopy(C);conf['strategies']['constraints_first'].append('constrain')
  with self.assertRaisesRegex(ValueError,'repeated'):
   verify_strategy(conf,'constraints_first')

if __name__ == '__main__': unittest.main()
