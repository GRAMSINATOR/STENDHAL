# STENDHAL P0 — Directional Process Studio (2026-10-12)

**Executed prototype, not an autonomous creative-writing model.** The deterministic process engine runs over researcher-authored draft candidates and researcher-annotated discourse beats; it checks whether evidence strings exist in the text, traces repeated contributions, emits candidate next operations and records externally stated changes of intention. It includes a deliberately primitive **real transformation** generator, and tests showing why raw predicate swaps require grammatical/contextual repair.

## Reproduce

```bash
python prototype.py --cases cases.json --out results.json
python -m unittest discover -p 'test_*.py' -v
python -c 'from transforms import demo_repaired; print(demo_repaired())'
```

Python 3.10+ standard library only.

## What was actually executed

- **16 unit tests passed** locally on 2026-10-12, including false-premise detection, deliberate repetition not mistaken for dead recurrence, intent revisions appearing in trace, and two real predicate-transfer tests.
- **2 different-genre process runs:** fictional cold-pianist scene; factual transit report on ridership and punctuality. Five variants for each case; **13 recorded events** in each scripted process; two end-intention changes each.
- **Primitive swaps:** raw inversion produces *The wind were rustling* and *The leaves was blowing* (grammatical failure), and *Her hands trembled beneath them. The piano raced over the keys* (attachment failure). A structured predicative-core swap, preserving each subject's auxiliary and spatial complement, produces *The wind was rustling. The leaves were blowing.* and *Her hands trembled over the keys. The piano raced beneath them.* Both are mechanically generated; literary appropriateness remains unmeasured.
- **An explicit local rewrite** transfers *Her heart beat faster as her hands raced across the cold keys* into *Her hands raced cold across the keys. The piano beating faster and faster beneath them.* The patch really runs; a context-sensitive evaluation has not.

## Comparison results (annotated, not reader-measured)

| Scenario | Candidate | Words | Distinct *annotated* contributions | Flat repetitions | Unwarranted/missing evidence |
|---|---|---:|---:|---:|---:|
| Pianist | Surplus | 46 | 6 | 3 | 0 |
| Pianist | Direct | 40 | 5 | 0 | 0 |
| Pianist | Fusion | 37 | 5 | 0 | 0 |
| Pianist | Reframed | 52 | 7 | 0 | 0 |
| Pianist | Incantation | 31 | 6 | 0 | 0 |
| Bus | Thin restatement | 28 | 1 | 4 | 0 |
| Bus | Manufactured paradox | 33 | 4 | 0 | **1** |
| Bus | Factual | 33 | 4 | 0 | 0 |
| Bus | Directional | 47 | 5 | 0 | 0 |
| Bus | Anaphoric refrain (ungrounded events) | 27 | 4 | 0 | **2** |

**Crucial limitation:** the number of contributions is based on **human-provided concept IDs and changed-role labels**. This is NOT a machine measurement of actual semantic information per word, literary quality, or reader momentum. A malicious or mistaken annotator can inflate the apparent novelty. The current engine only checks presence of evidence spans and declared premise dependencies. In the bus refrain, *more people waited* and *more people called* each introduce unverified external-world claims, and are flagged **only because the annotator explicitly supplied those requirements**. This is a major limitation: the harness will not discover undocumented factual hallucinations independently. `lexical_observations` mechanically identifies repeated surface words/trigrams, but cannot by itself adjudicate whether recurrence advances, stalls or intentionally builds pressure.

**Substantive insight:** for a process rather than a greedy writing polisher, there is a difference between *provisional surplus*, *dead explanatory loop*, *purposeful rhythmic recurrence*, and *repetition that undergoes a new transformation*. A passage may have zero new propositional facts while advancing expectancy or time; conversely many fresh words may leave the reader stationary. A writer needs directional aims that change with what the page actually does.

## Next meaningful development

1. Replace manual beat annotations with independently generated **candidate observations** linked to exact spans; require contradiction checks and adversarial rival readings.
2. Add an independent **intent reviser / chooser** that can receive observations and choose a new aim, then produce a new passage. At present the trajectory and new aims are specified in the fixture.
3. Record generated alternatives and run **human blind reception** rather than predicting quality from annotations or word frequency.
4. Run fair **one-pass versus revision-loop** comparisons with matched total tokens and the option to preserve useful redundancy.
5. Expand observation beyond word-level into acoustic, grammatical, focalisation, nonlocal echo and pacing. Do not collapse into a monolithic quality score.

## File inventory

- `prototype.py`: deterministic process/orientation witness and JSON trace
- `transforms.py`: actual primitive operations and hand-structured grammatical repair
- `cases.json`: source texts, variants and explicit annotation facts
- `test_prototype.py`: 15 executed tests
- `results.json`: detailed recorded event traces and diagnostics
- `transform_results.json`: raw swap examples
- `make_cases.py`: fixture-building helper

No universal ontology of craft or production LLM integration is assumed. Keep `main` untouched.

## P0.2 supplement — Contextual consequences, not binary aesthetic errors (2026-10-12)

After reviewing the mechanically odd output **“The piano raced over the keys”**, the author pointed out it can be absurd comedy, psychologically estranged experience, or a deliberately jarring break in a grave work. P0's “inappropriate spatial complement” is therefore limited to a literal ordinary-world scene contract, *not* a statement about all writing quality.

The new `consequence_lab/` folder includes:

- `consequence_lab.py`: a traceable, four-regime consequence ledger preserving the raw mutation and the spatially repaired alternative;
- `test_consequence_lab.py`: ten deterministic tests;
- `results.json`: output for physical realism, deadpan absurdist comedy, psychological disturbance and serious tonal rupture.

This has **no automatic aesthetic classifier**: each possibility and counterreading is authored as a hypothesis; we did not sample human readers or run independent multi-agent generations. Context can license a deviation without proving its literary quality. An initially impossible image might legitimately alter the author's next intention and motivate rebuilding the surrounding work.

Run from this folder:

```
python -m unittest -q test_prototype.py
cd consequence_lab && python -m unittest -q test_consequence_lab.py
python consequence_lab.py > results.json
```

All **16 existing and 10 new** test cases were executed and passed after correcting a first-run typo in a test's expected aim string. Research notes and the smaller self-contained engine are also in the project branch at `research/10-giono-cosmic-rupture-tonal-consequence.md` and `experiments/014-contextual-consequence-ledger/`.
