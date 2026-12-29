"""EXP-016 P1 pilot: mechanistic checks only, not a literary judge.

Reads nine staged draft files and three same-assistant perception reports.
Checks anchor provenance, declared source facts, finite-state process records,
text lengths and exact diffs. Produces descriptive results with NO quality score.
"""
from __future__ import annotations
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ARM_PATHS = {"B0": ROOT/"arms"/"B0_one_shot", "B1": ROOT/"arms"/"B1_generic_polish", "B2": ROOT/"arms"/"B2_perceptual"}
SCENES = ("S", "J", "N")
DATA = json.loads((ROOT/"perception"/"B2_perceptual_returns.json").read_text())
CONTRACTS = json.loads((ROOT/"briefs"/"contracts.json").read_text())

def content(arm,scene): return (ARM_PATHS[arm]/f"{scene}.md").read_text(encoding="utf-8").strip()
def tokenize(text): return re.findall(r"\b[\w’'-]+\b",text)
def normalize(text): return re.sub(r"\s+"," ",text).casefold()
def witnessed(quote, text): return normalize(quote) in normalize(text)
def literal_accuracy(text):
    # Explicit source fixture checks only; no invented semantic entailment classifier.
    low = normalize(text)
    return {
      "ridership_24_present": bool(re.search(r"24\s*(?:percent|%)",low)),
      "punctuality_81_present": bool(re.search(r"81\s*(?:percent|%)",low)),
      "punctuality_72_present": bool(re.search(r"72\s*(?:percent|%)",low)),
      "three_routes_present": bool(re.search(r"\bthree\s+(?:extra\s+|evening\s+)?routes\b",low)),
      "trial_six_weeks_present": bool(re.search(r"\bsix.week\b",low)),
      "quote_exact": "People don't stop working when the buses do." in text,
      "cake_box_present": "cake box" in low,
      "unsupported_stat_suspected": any(x in low for x in ("31 percent","92 percent","11 routes")),
    }

def compare(before,after):
    a,b=tokenize(before),tokenize(after)
    matcher=SequenceMatcher(None,a,b,autojunk=False)
    return {"ratio_not_quality":round(matcher.ratio(),3),"word_delta":len(b)-len(a),
      "changed_spans":[{"before":" ".join(a[i:j]),"after":" ".join(b[k:l]),"opcode":kind}
                       for kind,i,j,k,l in matcher.get_opcodes() if kind!='equal']}

def self_annotated_events(scene):
    report=DATA["returns"][scene]
    return [
      {"kind":"INTEND","intention":report["initial_intention"]},
      {"kind":"ENACT","arm":"B0","words":len(tokenize(content("B0",scene)))},
      {"kind":"ENACT","arm":"B1","words":len(tokenize(content("B1",scene))),"branch":"generic_polish"},
      {"kind":"OBSERVE_DIFF","comparison":"B0_to_B1","diff":compare(content("B0",scene),content("B1",scene))},
      {"kind":"PERCEIVE","same_model_context":True,"earlier_arms_visible":["B0","B1"],"observations":report["witnesses"],"counterreadings":report["counterreadings"]},
      {"kind":"REFRAME","intention":report["revised_intention"],"selected":report["selected"]},
      {"kind":"ENACT","arm":"B2","words":len(tokenize(content("B2",scene)))},
      {"kind":"OBSERVE_DIFF","comparison":compare(content("B0",scene),content("B2",scene))},
      {"kind":"EVALUATION_PENDING","reader_evidence":False,"independent_critic":False}
    ]

def build_results():
    result={"study":"EXP-016 P1 LIVE SAME-MODEL PILOT","claims":"Three scenarios x 3 actual prose versions; NO blind independent models/readers.",
            "scenario_descriptions":{},"arms":{},"source_checks":{},"perception":{},"events":{},"external_preferences":None,
            "reliability_limits":["All prose, observations and arm selection produced in one assistant conversational context.",
              "B0, B1, B2 are sequential, not independently randomised or compute budget-matched.",
              "Narrative and journalistic facts are synthetic fixtures; B2 reporter is not real reporting.",
              "Text witness and string checks do not establish semantic or artistic quality."]}
    for scene in SCENES:
        result["scenario_descriptions"][scene]=CONTRACTS["scenarios"][scene]["contract"]
        result["arms"][scene]={a:{"words":len(tokenize(content(a,scene))),"characters":len(content(a,scene)),
            "paragraphs":len(content(a,scene).split("\n\n"))} for a in ARM_PATHS}
        result["perception"][scene]={"witnesses_in_B0":[w["quote"] for w in DATA["returns"][scene]["witnesses"]],
            "all_witnesses_found":all(witnessed(w["quote"],content("B0",scene)) for w in DATA["returns"][scene]["witnesses"]),
            "selected_action":DATA["returns"][scene]["selected"],"intent_changed":DATA["returns"][scene]["initial_intention"]!=DATA["returns"][scene]["revised_intention"],
            "caveat":"Same model wrote the perceptual return with earlier arms visible."}
        result["events"][scene]=self_annotated_events(scene)
        if scene=="J":result["source_checks"][scene]={a:literal_accuracy(content(a,scene)) for a in ARM_PATHS}
    return result

class ExperimentChecks(unittest.TestCase):
    def test_all_nine_texts_exist(self):
        for a in ARM_PATHS:
            for s in SCENES:self.assertTrue(content(a,s))
    def test_perception_witnesses_original_text(self):
        for s in SCENES:
            for w in DATA["returns"][s]["witnesses"]:
                self.assertTrue(witnessed(w["quote"],content("B0",s)), (s,w["quote"]))
    def test_three_distinct_arms(self):
        for s in SCENES:self.assertEqual(len(set(content(a,s) for a in ARM_PATHS)),3)
    def test_source_statistics_protected(self):
        for a in ARM_PATHS:
            checked=literal_accuracy(content(a,"J"))
            for field in ("ridership_24_present","punctuality_81_present","punctuality_72_present", "three_routes_present", "trial_six_weeks_present"):
                self.assertTrue(checked[field],(a,field))
    def test_quote_exact_in_all_articles(self):
        for a in ARM_PATHS: self.assertTrue(literal_accuracy(content(a,"J"))["quote_exact"])
    def test_synthetic_article_character_anchor(self):
        for a in ARM_PATHS: self.assertTrue(literal_accuracy(content(a,"J"))["cake_box_present"])
    def test_article_no_obvious_fake_new_stats(self):
        for a in ARM_PATHS:self.assertFalse(literal_accuracy(content(a,"J"))["unsupported_stat_suspected"])
    def test_rewrite_novel_real_world_physics(self):
        for a in ARM_PATHS:
            txt=normalize(content(a,"N"))
            self.assertIn("keys",txt)
            self.assertIn("rest",txt)
            self.assertIn("cough",txt)
            self.assertIn("cold",txt)
    def test_body_to_piano_transfer_enacted(self):
        b2=normalize(content("B2","N"))
        self.assertIn("piano beating faster and faster beneath them",b2)
        self.assertNotIn("the piano raced over the keys",b2)
    def test_short_paragraph_within_target(self):
        for a in ARM_PATHS:
            n=len(tokenize(content(a,"S")))
            self.assertTrue(110<=n<=170,(a,n))
    def test_long_briefs_marked_as_scaled_pilot(self):
        self.assertIn("same-assistant", DATA["status"])
    def test_no_fabricated_external_ratings(self):
        self.assertIsNone(build_results()["external_preferences"])
    def test_process_contains_refactoring(self):
        for s in SCENES:self.assertEqual([x["kind"] for x in self_annotated_events(s)][5],"REFRAME")
    def test_all_intentions_revised(self):
        self.assertTrue(all(build_results()["perception"][s]["intent_changed"] for s in SCENES))
    def test_string_witness_negative_control(self):
        self.assertFalse(witnessed("an imaginary astronaut appeared", content("B0","J")))
    def test_full_archive_json_serializable(self):
        json.dumps(build_results())

if __name__ == '__main__':
    import sys
    if '--test' in sys.argv:
        sys.argv.remove('--test');unittest.main(verbosity=2)
    else:
        print(json.dumps(build_results(),indent=2,ensure_ascii=False))
