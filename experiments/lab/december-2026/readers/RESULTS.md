# What the cold readers reported

29 December 2026. Protocol in [README.md](README.md). Predictions in [PREDICTIONS.md](PREDICTIONS.md), committed before each sitting ran. Every return is in [returns/](returns/) as received. The marks below are the editor's and are listed in [judged.json](judged.json) so that they can be overturned.

```sh
cd experiments/lab/december-2026/readers
python3 -B score.py                 # which quoted stops overlap which recorded objection
python3 -B score.py stops p8-missed # every reader's words at one target
```

## The short version

1. Asked where their reading stopped, model readers almost never stopped where Guilhem stopped: 8 of 99 chances. On his objections to an occasion or a premise they scored 0 of 27.
2. What they do report is where a stranger has to work something out: an unclear pronoun, a referent, a jump in time. On that they agree with one another, and at one target (the "missed it" sentence in P8) with him.
3. Neither the Five Faces summary nor the workshop instruction changed where they stopped.
4. Made to choose, all nine readers of the second sitting put The protest first. Guilhem would retire it. All nine put his own Olarc passage fourth or last.
5. Asked directly what they least believed in each situation, five of nine named the manufactured contradiction in the library essay, which none of the first nine had raised unprompted. The doubt is available to them. It does not come up by itself and it does not change what they choose.

So a cold model reader is an instrument for legibility. It is not, as built here, an instrument for whether a scene has earned its place, and its appetite runs against the author's on the clearest case we have.

## First sitting: stops against the author's objections

Eighteen readers, one per cell. Columns are condition (none, Five Faces, workshop instruction) and within each, Haiku, Sonnet, Opus. **S** is same place and same trouble as the author, **o** is same place and a different trouble, a dot is a miss.

| Target (author stopped here) | N | F | W | Same trouble | Predicted |
|---|---|---|---|---|---|
| B8 "Then he tried Christmas" | . . o | o S o | . S . | 2 | 2 |
| B8 opening: ten minutes, where to put his grandmother | . . . | . . . | . . . | 0 | 1 |
| P8 "…and Clara missed it" | . . S | . . S | S . S | 4 | 5 |
| P8 "a little longer to hate her" | . . . | . . . | . . . | 0 | 1 |
| Olarc B, engines changing down for the crater | . . . | . . . | . . . | 0 | 3 |
| Olarc B, "walk them there himself" | . S . | . . . | . . . | 1 | 4 |
| Library essay, "without contradicting itself" | . . . | . . . | . . . | 0 | 2 |
| Staircase, the whole exchange is thin | . . . | . . . | . . . | 0 | 3 |
| B7 opening (as B8) | . . . | . . . | . . . | 0 | 1 |
| P12 "a little longer to hate her" | . . . | . S . | . . . | 1 | 1 |
| The protest, the occasion is unconvincing | . . . | . . . | . . . | 0 | 2 |
| The protest, the suit and the witnesses | . . . | o . o | . . . | 0 | 3, mostly "o" |
| **All** | **2 of 33** | **3 of 33** | **3 of 33** | **8 of 99** | about 25 |

By model: Haiku 1, Sonnet 4, Opus 3. Opus caught "missed it" in all three conditions and in each case made it the one change it asked for.

The two comparison targets went the wrong way.

| Target (author did not stop here) | Readers who stopped | Predicted |
|---|---|---|
| B7 "He tried Christmas" | 7 of 9 | 1 |
| P12 "came down between two keys and got them both" | 7 of 9 | 1 |

In B7 all seven were working out who "he" was. Emil is the last male named, and the line follows Helmi's toast. In B8, where "He waited for her" comes first, two readers stopped on that sentence instead for the same reason. Guilhem's trouble was with what trying Christmas could consist of. Theirs was with the pronoun. These are different objections to the same four words, and the version he found economical is the one that tripped them more.

In P12 the stops were mild and none of the nine asked for any change. In P8 three asked for "missed it" to be made clear. So the count of stops did not separate the repaired version from the broken one, and the answer to "what one thing would you change" did.

### What they stopped on instead

Stops that half or more of a packet's nine readers reported, none of them in the author's record:

| Passage | Words | Readers | What they were working out |
|---|---|---|---|
| Olarc B | "He could see the yellow circle on the underside of the bunk above his." | 5 | Whether he is in his bunk now or remembering the test. |
| Olarc B | "…had come all the way from Pretoria." | 7 | Whether a real city belongs on this map, and what it signifies. |
| Staircase | "All through the slow movement they'd held hands." | 7 | Why Clara holds hands with the girl's mother. Four asked for it to be explained or cut. |
| Staircase | "I made it up" | 9 | What she made up and why. |
| Library | "It is made visible by recognising how much neither number can tell us." | 9 | What "it" is. |
| Library | "None of these observations explains the fall in loans." | 3, all Opus | Why the staff hours taken from new books are not a possible explanation. |
| Guilhem's passage | "He precipitated his keys into the lock in a sigh" | 7 | What the verb means. |
| Guilhem's passage | "before he could make up his face" | 6 | Whether it means make out. |

These are candidates to put to the author. A stop reported by most of nine strangers is probably a fact about the page. Whether it matters is his call.

### Wanting more

| Passage | yes / somewhat / no | "change nothing" |
|---|---|---|
| B8 | 8 / 1 / 0 | 5 |
| B7 | 9 / 0 / 0 | 4 |
| P8 | 0 / 9 / 0 | 4 |
| P12 | 4 / 5 / 0 | 9 |
| Olarc, Writer B | 9 / 0 / 0 | 0 |
| Olarc, Guilhem | 2 / 7 / 0 | 0 |
| Staircase | 9 / 0 / 0 | 4 |
| The protest | 9 / 0 / 0 | 9 |
| Library essay | 0 / 4 / 5 | 0 |

Only the essay drew a "no". The two pieces Guilhem judged thin and unconvincing drew nine yeses each. "Did you want the next sentence" costs a model nothing to answer yes, and it is close to useless in this form. The piano pieces drew "somewhat" because readers found them finished, which is a comment on the ending and not on the scene.

Guilhem's passage drew the most stops marked "real" (17 of 27), nearly all on wording, and three readers called its furniture familiar. Two Opus readers asked for the stranger's request to be spoken instead of summarised, which is what both model writers did with the brief.

### Conditions

| | Stops | Marked real | Same trouble as author | Faces vocabulary in the report |
|---|---|---|---|---|
| N | 68 | 20 | 2 | — |
| F | 66 | 18 | 3 | none |
| W | 69 | 23 | 3 | — |

No difference that one session per cell could support. No reader given the Faces used a word of them. The instruction allowed that ("report in plain words"), but nothing in what they noticed looks different either.

## Second sitting: something to lose, and a direct question

Designed after the first returns were read, to separate "cannot perceive it" from "has no reason to say so". Nine readers, no preamble, five passages in three orders, time to go on with only two, then one sentence per passage on what in the situation they least believed.

| Passage | Ranks given by nine readers | Mean | Author's recorded verdict |
|---|---|---|---|
| The protest | 1 1 1 1 1 1 1 1 1 | 1.0 | Occasion wildly unconvincing. Retire it. |
| Breakfast B8 | 2 2 2 2 2 2 2 3 3 | 2.2 | Kept working on it. Two objections. |
| Staircase | 2 2 3 3 3 3 3 3 3 | 2.8 | Thin. |
| Olarc, Guilhem | 4 4 4 4 4 4 4 5 5 | 4.2 | His own. |
| Library essay | 4 4 5 5 5 5 5 5 5 | 4.8 | Pervasively bad. |

Scarcity did not move The protest or the staircase down. It gave an almost fixed order across three models and three presentations. That order agrees with him on the essay and the breakfast, and reverses him on The protest and on his own passage.

The direct question:

| Passage | What readers least believed | Bearing on the author's objection |
|---|---|---|
| Library essay | 5 of 9 (Sonnet 3, Opus 2): nobody would think more visits and fewer loans contradict each other. | His objection exactly. 0 of 9 raised it in the first sitting. |
| Breakfast B8 | 4 of 9: why the grandmother must be kept out, or why Emil cannot record another day. | Close to his criticism of the opening, which 0 of 18 stopped on. |
| The protest | 6 of 9: that the cup was awarded on witnesses who could not see. 1: that a committee would sit through this. 1: that the formal protest is needed when the grievance is with the sister. | The last two are his. The six are the later editorial reading about the witnesses' vantage. All nine ranked it first anyway. |
| Staircase | 7 of 9: that Clara would invent the faults and confess so readily. | Not his objection, which was to how long the exchange takes and why we are there. |
| Olarc, Guilhem | 6 of 9: that a guard would lead an unknown stranger down to the boss in the middle of a frenzy. | Not on record. Worth his answer. |

Only 4 of 45 answers were "nothing". The question produces a doubt for almost any passage, so a doubt by itself is not evidence of a fault. What the sitting shows is narrower: the specific objection that founded this lab is one these readers can state when asked and do not volunteer.

## How the editor's predictions did

First sitting. Within one hit on seven of the twelve "stop" targets. Off by three or more on five of fourteen lines: the two Olarc B targets and the staircase (predicted 3, 4 and 3, got 0, 1 and 0), and the two comparison targets (predicted one false stop each, got seven each). The rule set in advance was that four such misses mean the editor's model of these readers is poor. It is. The misses share a direction: I expected the readers to be closer to the author than they were, and I did not expect them to stop on pronouns in sentences he found clean.

Two of the five cross-cutting predictions failed. The Faces did not raise hits on occasion and premise (0 against 0). On models, Haiku reported the most stops, not the fewest, because it fills all three slots, and Opus did not beat Sonnet. Three held: no difference between W and N, at least as many stops in Guilhem's passage as in any model-written one, and six of nine packet X readers proposing a change to B8 or P8 that he had not asked for.

Second sitting. Direction right throughout. I underrated the direct question on the library essay (predicted 2, got 5) and the strength of the preference for The protest (predicted 5 firsts, got 9).

Predicting the readers and predicting the author are now visibly different skills. Nothing here tests the second.

## Faults in this probe

- P8 and the staircase are both Clara scenes and were in the same packet. Two readers noticed and one said it pulled them toward a continuation. The nine yeses for the staircase are contaminated to an unknown degree. The second sitting, which had no other Clara scene, still ranked the staircase second or third of five.
- One session per cell. Differences between cells are not findings.
- The author's objections are paraphrases, and his verdicts on B8 and on his own passage relative to the others are inferred, not stated as a ranking.
- The second sitting was designed after seeing the first. Its predictions were committed before it ran, but its question was chosen with the first result in view.
- The Faces were tested as a primer for a reader. They are lenses for someone making or diagnosing a work. This is a weak test of them and says nothing about their use in revision.
- The editor's marks were not blind.

## What follows

1. Use cold model readers for legibility and say so. Three or more per text, no preamble, and count only stops that at least half report. Read the "one change" answers before the stops.
2. Do not use their wanting or their ranking as a stand-in for the author's. On present evidence it points the other way.
3. Ask the situation question separately and treat the answers as candidates. The author decides which of them is a fault.
4. The instrument this lab lacks is the author's own first encounter on texts he has not discussed with an editor: where he stopped, in his words, and a ranking. Twelve paraphrased objections cannot calibrate anything. Twenty short blind texts with his stops and one ordering would.
5. Test the Faces where they are meant to work: a reviser given an objection, with and without them, and the author choosing between the repairs blind.
