# What was reproduced on 29 December 2026

Run `python3 -B experiments/lab/verify.py` from the repository root with Python 3.10 or later. This checks archived bytes, replays the specified tools in temporary copies and compares their output to the records. There is no model endpoint or generated literary judgement. EXP-019 is outside this command.

## What was the reader actually switching between?

The controls in [the second edition](reading/STENDHAL-02.html) select 18 texts across four works. Its larger [draft index](second/index.json) contains 72. [evidence.py](evidence.py) groups the exact first paragraphs between blank lines, trimming only outer whitespace. [Full group membership](evidence.json) and the [first differences between related texts](../viscious-revisions/COMPARISONS.md) answer different questions.

| Work | Retained | Different openings | Largest group with one opening | Displayed versions | Openings visible through those controls |
|---|---:|---:|---:|---:|---:|
| Ten minutes | 30 | 6 | 22 | 6 | 2 |
| The bakery | 17 | 3 | 15 | 4 | 1 |
| The protest | 11 | 2 | 10 | 4 | 1 |
| The page turner | 14 | 1 | 14 | 4 | 1 |

A reader comparing just the displayed openings of the last three pieces could reasonably wonder whether the switches had done anything. In the first piece the transcript is the exception. These counts establish what stayed fixed. They cannot establish whether the author reconsidered it. A useful counterexample is the new importance the opening of *The page turner* acquired after the later musical exchange changed. A useful objection to that defence is that the opening continued to be hard to understand.

The first studio has 48 indexed texts. The second has 72 and the workshop has twelve. The 132 paths contain 129 distinct byte sequences. First-studio P8 reappears as second-studio P0. Second-studio P12 and P13 reappear under their own names in the workshop. The separate B14 and B15 have no place in that denominator. Several texts are fragments or constructed contrasts. None of these numbers is a count of independent judgements.

## Two different ways a program can miss a change

### A supplied reading stays fixed

The [pace essay](reading/STENDHAL-Who-sets-the-pace.html) embeds four pairs of passages. Within each pair, the word and punctuation inventories match, and the sequence differs. Each has four deliberately coarse cues. [EXP-013’s compact observer](../../013-directional-process-prototype/mini.py) was given the same annotation sequence for both members. It returned identical full objects in all four cases. Removing each cue separately produced the expected missing-witness error 16 times in 16 attempts.

| Pair | Order of the same cues after editing | What changed when we supplied the new order |
|---|---|---|
| Olarc, the chair and the walk | 1 2 3 4 | Nothing |
| Clara and the listener at the table | 1 3 4 2 | Movement list |
| The baker and his mother | 1 3 4 2 | Movement list |
| Emil leaning towards the microphone | 3 1 2 4 | Movement list |

The observer still offered `LEAVE_ALONE` throughout. The test deliberately passes it a reading. The procedure checks for supplied evidence and follows the supplied order. A finer cue such as “lowered it slowly” would notice an exchange of adverbs. Somebody would still have to ask whose slowness costs effort. These results concern the compact observer in this use. The full [October process studio](../october-2026/013-014/README.md) has a different interface.

### There is no prior reading to retrieve

Run `python3 -B replay.py` in this directory. The [four comparisons](replay.json) use a temporary copy of the Clara workshop. In an unindexed passage Clara has heard every note. Invited to say how much she heard, she answers “Most of it.” Place the first fact before the answer, move it afterwards, remove it altogether. Then move an added detail about Thursday.

Moving the disclosure, deleting it and moving the weekday all returned empty reconsideration lists. In the indexed comparison, moving the private insult between early12 and late12 returned three questions about pleasure, risk and the early page turn. The tool can point back into earlier editorial knowledge. Its silence cannot distinguish harmless movement from a disclosure that has just disappeared. Even the weekday could matter in a different story.

This leaves two separate research problems. Can a writer notice an opportunity without an existing cue? If somebody points it out, can the writer use it to produce a better passage? The [gallery proposal](PROPOSAL-020.md) can be challenged on both questions.

## Reproduction record

| Group | Automated checks |
|---|---|
| Full October 013, 014, 015, 016 and the four-case 018 | 16 + 10 + 20 + 16 + 12 = 74 tests |
| December study, second studio and Clara workshop | 7 + 10 + 10 = 27 tests and the workshop consistency check |
| Original packages | 48 October and 183 December members, including files shared between packages |
| Output | Six replays across the two periods. Both regenerated studio editions match the saved HTML byte for byte. |

The archive manifests preserve the original source paths and hashes. [Additional hashes](../exhibits.sha256) include the reading pages, set-aside drafts, Olarc exports and the compact observer used in the test. The tests verify specified behaviour and the relationship between the records. They supply no evidence that one draft is artistically superior. The author’s responses, one editor’s interpretations and future first readings have different standing.
