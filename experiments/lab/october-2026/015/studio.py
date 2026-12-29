"""STENDHAL P0.3 — versioned, re-orderable decision strategies + primitive operations.

Honest scope: explicit answers, world rules and suggested effects are provided by a
human fixture. The engine checks question-order dependencies, applies a physical
text operation and reports *conditional* consequences; it is not autonomous
literary perception, quality judgment or a cognitive model of the author.

Run `python studio.py` or `python -m unittest discover -s . -p 'test_*.py'`.
"""
from __future__ import annotations
from copy import deepcopy
from difflib import SequenceMatcher
from pathlib import Path
import json
import re

HERE = Path(__file__).parent
SOURCE = "Her hands raced over the keys. The piano trembled beneath them."
RAW = "Her hands trembled beneath them. The piano raced over the keys."
STRUCTURED = "Her hands trembled over the keys. The piano raced beneath them."


def load_config(path: Path | None = None) -> dict:
    return json.loads((path or HERE / "decision_tree.json").read_text(encoding="utf-8"))


def verify_strategy(config: dict, name: str) -> list[str]:
    qbank = config["questions"]
    order = config["strategies"][name]
    seen = set()
    for question in order:
        if question not in qbank:
            raise ValueError(f"Unknown question: {question}")
        if question in seen:
            raise ValueError(f"Question repeated: {question}")
        missing = set(qbank[question].get("depends_on", [])) - seen
        if missing:
            raise ValueError(f"Invalid order: {question} precedes {sorted(missing)}")
        seen.add(question)
    return order


def walk(config: dict, strategy: str, answers: dict) -> list[dict]:
    """Record real routing; guarded questions skipped rather than invented."""
    visits = []
    for key in verify_strategy(config, strategy):
        q = config["questions"][key]
        active = all(answers.get(dep) in accepted
                     for dep, accepted in q.get("when", {}).items())
        if not active:
            visits.append({"node": key, "state": "skipped", "why": q.get("when")})
            continue
        if key not in answers:
            raise ValueError(f"Question {key} needs an explicit answer")
        if answers[key] not in q["choices"]:
            raise ValueError(f"Unknown answer to {key}: {answers[key]}")
        visits.append({"node": key, "state": "answered", "choice": answers[key]})
    return visits


def invert_actor_predicates(text: str, structured: bool) -> str:
    """A deterministic actual transform with bounded witness; no semantic model."""
    if text != SOURCE:
        raise ValueError("Demo inversion requires exact SOURCE; no silent patching")
    return STRUCTURED if structured else RAW


def transform(text: str, operation: str, realization: str | None = None) -> str:
    if operation == "INVERT":
        if realization not in ("raw", "structured"):
            raise ValueError("INVERT requires an explicit realization")
        return invert_actor_predicates(text, realization == "structured")
    if operation == "REPEAT":
        return text + " " + text.split(". ")[0] + "."
    if operation == "FRACTURE":
        return text.replace(". The piano", ". And then. The piano", 1)
    if operation == "TRANSFER":
        if text != SOURCE:
            raise ValueError("TRANSFER demo expects witnessed piano source")
        return "Her hands raced cold across the keys. The piano beating faster beneath them."
    if operation == "NO_EDIT":
        return text
    raise ValueError("Unknown operator: " + operation)


def diff(before: str, after: str) -> list[dict]:
    a, b = before.split(), after.split()
    return [{"operation": op, "removed": " ".join(a[i:j]), "introduced": " ".join(b[k:l])}
            for op, i, j, k, l in SequenceMatcher(a=a, b=b).get_opcodes() if op != "equal"]


def conditional_effects(produced: str, answers: dict, layers: dict, witnesses: list) -> list[dict]:
    """Conditional constraints are external commitments; no autonomous aesthetic verdict."""
    effects = []
    for w in witnesses:
        fragment = w["span"]
        if fragment.casefold() not in produced.casefold():
            effects.append({"type": "unsupported_witness", "span": fragment})
            continue
        if w["kind"] == "physically_impossible_actor_motion":
            strict = layers.get("world.physics") == "strict"
            if strict and answers["claim_status"] == "literal":
                effects.append({"type": "world_contract_collision", "span": fragment,
                                "scope": "literal physical event", "status": "conditional_on_annotated_world_rules"})
            else:
                effects.append({"type": "world_contract_not_automatically_breached", "span": fragment,
                                "claim_status": answers["claim_status"],
                                "status": "interpretive possibility; independently unverified"})
        else:
            effects.append({"type": "candidate_noticed", "span": fragment, "kind": w["kind"]})
    if answers.get("stylistic_colouring") == "yes":
        effects.append({"type": "stylistic_intention", "layer": answers.get("expressive_layer"),
                        "status": "declared external decision, not a detected property"})
    if layers.get("character.Jax.voice") == "absurd_deadpan":
        effects.append({"type": "character_voice_permission", "status": "scoped, not global reality"})
    return effects


def execute(config: dict, strategy: str, scenario: dict) -> dict:
    answers = scenario["answers"]
    trace = walk(config, strategy, answers)
    performed = transform(scenario.get("source", SOURCE), answers["operator"], answers.get("realization"))
    interpretation = conditional_effects(performed, answers, scenario["layers"], scenario.get("witnesses", []))
    declared_physics = scenario["layers"].get("world.physics")
    if answers["constrain"] == "yes" and declared_physics in ("strict", "permissive") and answers["world_rules"] != declared_physics:
        interpretation.insert(0, {"type": "decision_world_model_conflict", "decision": answers["world_rules"],
                                  "world_model": declared_physics, "status": "unresolved; must reconcile before asserting constraint"})
    reaction = answers["response"]
    aim_before = scenario["intention"]
    aim_after = (scenario.get("reframed_intention", aim_before) if reaction == "reframe_intention" else aim_before)
    return {"scenario": scenario["id"], "workflow": strategy, "version": config["version"],
            "question_trace": trace, "layered_world_model": scenario["layers"],
            "intention_before": aim_before, "source": scenario.get("source", SOURCE),
            "operation": answers["operator"], "output": performed,
            "material_diff": diff(scenario.get("source", SOURCE), performed),
            "perceptual_return": interpretation,
            "response": reaction, "intention_after": aim_after,
            "choices_available": ["preserve", "reframe_intention", "prepare_context", "branch", "stop"],
            "aesthetic_verdict": None,
            "limitation": "All decisions and interpretive premises supplied in source fixtures."}


def main() -> None:
    config = load_config()
    fixtures = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    results = [execute(config, f["strategy"], f) for f in fixtures]
    print(json.dumps(results, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
