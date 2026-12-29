# STENDHAL EXP-015 — Reconfigurable craft-decision harness (P0.3)

**Executed 2026-10-12**. A Python standard-library-only experiment that can move decision questions and entire strategies by editing JSON, while preserving prerequisite order. This is a runnable *strategic routing skeleton*, not an autonomous writing model, tonal embedding, or a reader experiment.

## Run

```bash
python -m unittest discover -v
python studio.py > results.json
```

Files: `decision_tree.json` (reusable questions and two workflows), `studio.py` (checks routing and applies tiny text mutations), `scenarios.json` (five conditional world/voice cases), `test_studio.py` (20 passing tests), `results.json` (full observed run traces), and `test_output.txt` (test log).

## What it proves narrowly

- The *same* physically odd “piano raced over the keys” survives in strict physics, magical/absurd physics, character-perception and serious rupture contexts.
- A **literal hard-physics contract** gives a declared **conditional world collision**, but metaphor or character perception in the same physics does not automatically rewrite physical laws.
- `character.Jax.voice: absurd_deadpan` can coexist with `world.physics: strict` and `emotion.expression: metaphorical`.
- Two viable orderings (`constraints_first` and `voice_first`) ask the same reusable questions in a different sequence; no Python changes needed.
- Attempted dependency violation is refused. A new question can be inserted in JSON with declared prerequisites. Deferred/no-constraint paths skip dependent questions.
- Primitive operation `INVERT` makes a **real witnessed change** in the text; `TRANSFER`, `FRACTURE`, `REPEAT` and `NO_EDIT` are present as very small experimental tools.
- Explicit intention refactoring is logged when an externally provided decision requests it. No aesthetic verdict is generated.

## What it cannot yet do

Everything semantic is still provided by **human-constructed fixtures**. The system cannot determine which literary strategy to choose by observing a text, infer metaphor versus literal claims autonomously, build its own multi-scale context model, or empirically establish humour, distress or literary excellence. Question order is validated by explicit dependencies; it is not discovered as universally “correct.” This is not proof that the order causes a better result, and each alternative workflow currently produces identical final prose given identical explicit answers.

## Hypothesis for the next stage

Give an independent model the full passage and competing possible writer aims, have it return **span-anchored perceptions and scope-qualified consequences**, then select/branch a strategy. Measure whether the loop makes consequential progress over solo one-shot and repeated-polish baselines at matched cost. Allow runtime questions and entire strategies to be refactored in versioned copies, retaining outcomes and counterexamples.
