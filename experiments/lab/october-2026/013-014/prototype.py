"""STENDHAL P0: a tiny runnable process laboratory, not an autonomous writer.

Only lexical observation, annotated discourse moves, evidence matching, and process
branching are implemented. New prose and semantic annotations in cases.json are
researcher-authored; do not present those as model-generated observations.
"""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

WORD = re.compile(r"[\w]+(?:['’][\w]+)?", flags=re.UNICODE)
STOP = set("the a an of in is was were be been and or but that this it her his he she they their to on with at for by from as if so than then had have has who which what when while into over across up down not no its".split())


def words(s: str) -> list[str]:
    return [w.lower() for w in WORD.findall(s)]


def lexical_observations(s: str) -> dict[str, Any]:
    tokens = words(s)
    significant = [w for w in tokens if len(w) > 3 and w not in STOP]
    freq = Counter(significant)
    repeated = {w: n for w, n in sorted(freq.items()) if n >= 3}
    # Cheap literal redundancy signal; does not detect semantic paraphrase.
    shingles = list(zip(tokens, tokens[1:], tokens[2:]))
    triple_counts = Counter(shingles)
    repeated_triples = [" ".join(p) for p, n in triple_counts.items() if n >= 2 and any(w not in STOP for w in p)]
    return {"tokens": len(tokens), "repeated_content_words": repeated, "repeated_trigrams": repeated_triples[:12]}


def perceive(version: dict[str, Any]) -> dict[str, Any]:
    """Verify that annotations refer to real spans; never infer causes or reader response."""
    text = version["text"]
    low = text.casefold()
    anns = []
    errors = []
    seen: dict[str, tuple[str, str]] = {}
    flat = []
    movement = []
    for i, b in enumerate(version.get("beats", [])):
        evidence = b["evidence"]
        at = low.find(evidence.casefold())
        if at < 0:
            errors.append(f"beat[{i}] evidence missing: {evidence!r}")
            continue
        if b.get("requires"):
            for dep in b["requires"]:
                if dep not in version.get("established_premises", []):
                    errors.append(f"beat[{i}] UNWARRANTED premise '{dep}' required for '{evidence}'")
        concept = b["concept"]
        change = b.get("change", "unchanged")
        kind = b.get("kind", "assert")
        if concept in seen and seen[concept] == (change, kind):
            flat.append({"evidence": evidence, "concept": concept, "reason": "repeats contribution with no annotated change"})
        else:
            movement.append({"evidence": evidence, "concept": concept, "change": change, "kind": kind})
        seen[concept] = (change, kind)
        anns.append({"evidence": evidence, "start": at, "end": at + len(evidence), "concept": concept,
                     "change": change, "kind": kind, "role": b.get("role", "not specified")})
    lexical = lexical_observations(text)
    # This ratio is an annotation-density diagnostic only, NOT actual information density.
    ratio = round(len(movement) * 100 / max(lexical["tokens"], 1), 2)
    suggestions = []
    if flat:
        suggestions.extend(["COLLAPSE", "MAKE_REPETITION_PROGRESS", "PROTECT_INCANTATION"])
    if any("UNWARRANTED" in x for x in errors):
        suggestions.extend(["REMOVE_FALSE_PREMISE", "SUPPLY_EVIDENCE", "RETHINK_ANGLE"])
    if any(b.get("kind") == "surplus" for b in anns):
        suggestions.extend(["FUSE", "TRANSFER", "PROTECT_INCANTATION"])
    if any(b.get("kind") == "transferred" for b in anns):
        suggestions.extend(["SEED_CONTEXT", "TEST_AMBIGUITY", "LEAVE_OPEN"])
    if any(b.get("kind") == "new_question" for b in anns):
        suggestions.extend(["REFRAME_INTENTION", "HOLD_UNRESOLVED"])
    if any(b.get("role") in ("epistemic guard", "epistemic boundary") for b in anns):
        suggestions.extend(["REFRAME_INTENTION", "PROBE_MISSING_DATA", "LEAVE_ALONE"])
    suggestions.append("LEAVE_ALONE")
    return {"lexical": lexical, "beats_with_witness": anns, "movement": movement,
            "flat_recurrences": flat, "warrant_errors": errors,
            "annotated_new_or_changed_beats_per_100_words": ratio,
            "possible_next_acts": list(dict.fromkeys(suggestions)),
            "limits": ["Beat meanings, their kinds and changes were manually annotated; evidence match proves only exact text span.",
                       "No measured reader experience, creative merit, semantic inference, or LLM log-probabilities."]}


@dataclass
class Event:
    seq: int
    kind: str
    version: str | None
    body: dict[str, Any]


class ProcessSession:
    def __init__(self, case: dict[str, Any]):
        self.case = case
        self.events: list[Event] = []
        self.current_intention = case["initial_intention"]

    def log(self, kind: str, version: str | None, body: dict[str, Any]) -> None:
        self.events.append(Event(len(self.events), kind, version, body))

    def run(self) -> dict[str, Any]:
        self.log("INTEND", None, {"text": self.current_intention, "provenance": "explicit fixture brief"})
        for i, turn in enumerate(self.case["trajectory"]):
            name = turn["version"]
            v = self.case["versions"][name]
            self.log("ENACT", name, {"text": v["text"], "operation_from_fixture": turn.get("operation", "START"),
                                     "note": "human-authored candidate, not autonomous generation"})
            report = perceive(v)
            self.log("PERCEIVE", name, report)
            chosen = turn.get("operation", "START")
            if i:
                prior_name = self.case["trajectory"][i - 1]["version"]
                prev_suggestions = perceive(self.case["versions"][prior_name])["possible_next_acts"]
                supported = chosen in prev_suggestions
                self.log("REACT", name, {"selected_operation": chosen, "prior_suggestions": prev_suggestions,
                                          "prior_diagnostics_support_operation": supported,
                                          "status": "supported by narrow rules" if supported else "researcher intervention; no automatic justification"})
            if "new_intention" in turn:
                old = self.current_intention
                self.current_intention = turn["new_intention"]
                self.log("REVISE_INTENTION", name, {"before": old, "after": self.current_intention,
                                                     "origin": "explicit researcher-selected alternate aim"})
        alternatives = {}
        for name in self.case.get("alternatives", []):
            alternatives[name] = perceive(self.case["versions"][name])
            self.log("PRESERVE_BRANCH", name, {"not_ranked_as_worse": True, "observations": alternatives[name]})
        return {"case": self.case["id"], "initial_intention": self.case["initial_intention"],
                "end_intention": self.current_intention, "events": [asdict(e) for e in self.events],
                "alternatives": list(alternatives), "unresolved": "No human reader evidence; no claim of quality superiority"}


def compare_versions(case: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for name, v in case["versions"].items():
        r = perceive(v)
        rows.append({"version": name, "word_count": r["lexical"]["tokens"],
                     "witnessed_distinct_contributions": len(r["movement"]),
                     "annotated_flat_recurrences": len(r["flat_recurrences"]),
                     "warrant_errors": len(r["warrant_errors"]),
                     "repeated_words": r["lexical"]["repeated_content_words"],
                     "potential_acts": r["possible_next_acts"], "note": v.get("purpose", "")})
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", default=str(Path(__file__).with_name("cases.json")))
    parser.add_argument("--out", default=str(Path(__file__).with_name("results.json")))
    args = parser.parse_args()
    cases = json.loads(Path(args.cases).read_text(encoding="utf8"))["cases"]
    data = []
    for case in cases:
        data.append({"case": case["id"], "comparison": compare_versions(case),
                     "process": ProcessSession(case).run()})
    Path(args.out).write_text(json.dumps({"method": "executable deterministic process + human-authored candidate/beat annotations", "runs": data}, indent=2, ensure_ascii=False)+"\n", encoding="utf8")
    for x in data:
        print(f"CASE: {x['case']}")
        for row in x["comparison"]:
            print(f"  {row['version']:<20} {row['word_count']:>3} words  {row['witnessed_distinct_contributions']} distinct annotated moves  {row['annotated_flat_recurrences']} flat repeats  {row['warrant_errors']} premise/witness errors")
        print(f"  Trace events: {len(x['process']['events'])} | final intention: {x['process']['end_intention']}")
    print(f"RESULTS: {args.out}")


if __name__ == "__main__":
    main()
