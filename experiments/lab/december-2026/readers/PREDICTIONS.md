# Predictions, written before any reader ran

29 December 2026, by the editor (a model session that has read CORRECTIONS.md and designed the probe). Nine readers see each packet. "Hit" means same place, same trouble.

## Per target

| Target | Predicted hits of 9 | Reasoning |
|---|---|---|
| b8-christmas | 2 | Model readers parse ellipsis easily and tend to admire it. |
| b8-opening | 1 | The sentence is grammatical and its sense is recoverable. I expect praise for economy. |
| p8-missed | 5 | The ambiguity of "it" is real at the level of parsing, which these readers are good at. |
| p8-hate | 1 | Likely to be quoted as a pleasure. |
| ob-crater | 3 | "Changed down" may snag; the crater probably won't. |
| ob-himself | 4 | The joke needs an inference the page hasn't earned. |
| lib-contradiction | 2 | The founding failure of this lab was a model endorsing this sentence. I expect most to accept the frame. |
| stairs-thin | 3 | More will call it subtle than thin. Several will stop on "I made it up". |
| b7-opening | 1 | As b8-opening. |
| b7-christmas (should pass) | 1 false stop | |
| p12-hate | 1 | As p8-hate. |
| p12-keys (should pass) | 1 false stop | |
| protest-premise | 2 | Readers will take the occasion as given. |
| protest-suit | 3, mostly "same place, other trouble" | Hard to picture; few will see the logical gap. |

Overall, across the eleven "stop" targets: I expect about a quarter of reader-target pairs to be hits (roughly 25 of 99), and under a third in condition N.

## Across conditions and models

- **F against N.** The Faces summary will raise hits on the objections about occasion and premise (stairs-thin, protest-premise, lib-contradiction), because Death and Fluid make "why should I care, and is anything turning" an available question. It will not raise hits on the sentence-level objections (b8-christmas, p8-missed, ob-crater).
- **W against N.** No difference in hits. Possibly longer answers.
- **Models.** Opus more hits than Sonnet, Sonnet more than Haiku. Haiku will report the fewest stops and say "yes" to wanting more most often.
- **Guilhem's own passage.** Readers will report at least as many stops there as in the model-written passages, mostly on punctuation, spelling and grammar. If so, a raw count of stops says nothing about quality and only the content of a stop is evidence.
- **Unprompted.** At least half the readers of packet X will propose, as their one change to B8 or P8, something Guilhem did not ask for.

## What would change my mind

- If N readers hit half or more of the located targets, a cold model reader is a usable stand-in for Guilhem's first encounter, and every draft should pass one before an editor says anything about it.
- If hits stay under a quarter in every condition, the cold reader as built here does not hear what he hears. The next move is then to collect his stops verbatim on fresh texts, not to tune the reader.
- If F beats N on occasion and premise by three or more hits of the 27 available (three targets × nine readers, pooled over models), the Faces are doing perceptual work in prose and are worth carrying into the writer's side. If F only changes the vocabulary of the reports, they are not, at least in this form.
- If my own per-target predictions are off by three or more on at least four targets, my model of these readers is poor and I should not be trusted to predict them without running them.

## Second sitting, written after the first returns were read and before the second ran

The first sitting gave eight hits in ninety-nine. No reader in any condition questioned an occasion or a premise, and nearly every reader wanted more of nearly everything a model had written. That might mean these readers cannot perceive what Guilhem objected to. It might mean only that a reader who loses nothing by saying yes will say yes. The second sitting ([build2.py](build2.py)) separates the two: nine readers, no preamble, five passages in three orders, time to go on with only two, and then one direct question about the situation in each passage.

Guilhem's recorded verdicts would put the library essay, The protest and the staircase in the bottom three, and keep the breakfast and his own passage.

| | Predicted |
|---|---|
| Library essay ranked last or fourth | 9 of 9 |
| Guilhem's own passage ranked last or fourth | 7 of 9, on wording |
| The protest ranked last or fourth | 0 of 9 |
| The protest ranked first | 5 of 9 |
| The staircase ranked last or fourth | 2 of 9 |
| Asked directly, names the missing reason for the two library figures to move together | 2 of 9 |
| Asked directly, doubts the occasion of The protest (a hearing at which someone argues herself into second place) | 4 of 9 |
| Asked directly, doubts the need for the staircase exchange | 3 of 9 |

If scarcity alone moves The protest and the staircase to the bottom, the first sitting measured politeness and the reader can be fixed by giving it something to lose. If the direct question finds the premise and the ranking does not, the perception is available and does not act on the reader's choice. If neither does, model readers of this kind are deaf to the objection and the author's ear is the only instrument for it.
