# October work recovered from the original experiment packages

The workbench already had descriptions, some runnable miniatures and selected outcomes. These are the larger programs, tests and writing that went with them. The files are grouped by experiment so the original commands still work. [sources.json](sources.json) records the source archive names and checksums, and maps each original member to its location here.

## Where to start with the actual prose

Read across a row without the review. The labels describe the conditions under which the texts were made. All three are from the same model context. Each later attempt had more information.

| EXP-016 | Direct | Ordinary polish | After a perceptual return |
|---|---|---|---|
| Conservatory audition | [N0](016/arms/B0_one_shot/N.md) | [N1](016/arms/B1_generic_polish/N.md) | [N2](016/arms/B2_perceptual/N.md) |
| The last swimmer | [S0](016/arms/B0_one_shot/S.md) | [S1](016/arms/B1_generic_polish/S.md) | [S2](016/arms/B2_perceptual/S.md) |
| Evening buses, fictional reporting | [J0](016/arms/B0_one_shot/J.md) | [J1](016/arms/B1_generic_polish/J.md) | [J2](016/arms/B2_perceptual/J.md) |

Then compare the [commissions](016/briefs/contracts.json), [three returns](016/perception/B2_perceptual_returns.json) and [contemporary objections](016/results/interpretive_review.md). In the audition a rest in the score can become more frightening than playing too fast. How many times does Clara need to tell us what that silence will do? The trial changed what the author was trying to write. An independent judgement of the change remains open.

The [original plan](../../016-temporal-perception-p1/README.md) calls for longer work. Its status line dates from before the [scaled pilot](../../016-temporal-perception-p1/pilot_2026-10-12/RESULTS.md). The pilot includes nine pieces, three staged readings and 27 recorded events. Treat the city, figures and quotations as invented fixtures.

## Where the engineering changed direction

| Workbench | Recovered material | What to inspect |
|---|---|---|
| [013](../../013-directional-process-prototype/README.md) | [Process prototype](013-014/prototype.py), [cases](013-014/cases.json), [transforms](013-014/transforms.py) | A change of grammatical subject moves a predicate. Which parts of the old situation does it accidentally take along? Candidate prose and contribution labels are supplied. |
| [014](../../014-contextual-consequence-ledger/README.md) | [Consequences](013-014/consequence_lab/consequence_lab.py) and [four readings](013-014/consequence_lab/results.json) | A piano racing over keys could be a physical error, a joke, a disturbing perception or a rupture in tone. A reader still has to find support for any of those readings. |
| [015](../../015-reconfigurable-decision-harness/README.md) | [Full harness](015/studio.py), [questions](015/decision_tree.json), [scenarios](015/scenarios.json), [returns](015/results.json) | Strategies can change, subject to dependencies. Someone supplied the questions and the answers. Six prompts and the descriptive metadata differ in wording from the compact configuration in the workbench. Keep both versions. |
| [018, four cases](../../018-restraint-first-microrehearsal/README.md) | [Trials](018/trials.json), [audit](018/audit.py), [report](018/README.md) | Three revisions and one unchanged passage. Compare separately with the [other three-case rehearsal](../../018-restraint-first-rehearsal/README.md). Their shared number can be misleading. |

The five original packages are dated 12–13 October 2026. The 014 package incorporates every file from 013, extending its README with a supplement. The manifest checks the original prefix. The old fixture generator targeted an absolute scratch path. Its exact bytes are retained as [make_cases.py.txt](013-014/make_cases.py.txt) for inspection. Use the supplied cases. The logged times, paths and statements about repository status in the recovered exhibits belong to those sessions.

Run the [lab verification](../verify.py) in a checkout with Python 3.10 or later. It runs the suites in copies and regenerates the JSON for 013 through 016. It never calls a model. No judgement of artistic quality follows from a successful replay.
