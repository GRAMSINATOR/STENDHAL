# Do cold readers stop where the author stopped?

29 December 2026. A probe, not the controlled trial. [EXP-019](../../../019-blind-competition/README.md) and [PROPOSAL-020](../PROPOSAL-020.md) are untouched and nothing here uses their materials.

## Why

Every reading in this lab so far was made by the person who wrote or revised the text, or by Guilhem. [CORRECTIONS.md](../CORRECTIONS.md) records where Guilhem stopped. Nobody else has been handed only the page. Before building anything on "an unbriefed reader", we should find out what an unbriefed model reader actually reports, and whether it has anything in common with the one reader whose stops we have on record.

Three questions, in order of how much rests on them:

1. Given only the page, does a fresh model reader stop where Guilhem stopped?
2. Does a short statement of the Five Faces of Appeal change where it stops? Does the latest workshop instruction?
3. Do Haiku, Sonnet and Opus differ?

## What each participant received

**Readers.** Eighteen fresh model sessions, one per cell: two packets × three conditions × three models. Each received one prompt file and nothing else: the task, a condition preamble (or none) and the passages, numbered, without titles, file names or version labels. They were told to open no other file. The prompts are assembled by [build.py](build.py). The passages are in [packets/x.txt](packets/x.txt) and [packets/y.txt](packets/y.txt).

| Packet | Passages, in the order read |
|---|---|
| X | Breakfast B8 · piano P8 · Olarc, Writer B's opening · the library essay from EXP-001 · the staircase |
| Y | Breakfast B7 · piano P12 · Olarc, the opening of Guilhem's own passage · The protest |

No reader sees two versions of the same piece. B7 and P12 are the comparison versions for one objection each: Guilhem found "tried Christmas" economical in B7 and a puzzle in B8, and P12 was written to repair the sentence he stopped on in P8. Guilhem's own Olarc passage is there to show how often these readers stop in prose he did not object to.

| Condition | Preamble |
|---|---|
| N | none |
| F | a 356-word summary of the Five Faces, mostly in Guilhem's wording |
| W | the body of [workshop/practice/SKILL.md](../workshop/practice/SKILL.md), 416 words |

The Faces summary is drawn from an unpublished manuscript in a private repository and is not committed here. Its SHA-256 is `3d7067e7863968c128df3659fce9b8060df503aee9d79fc7148f8c310125220f`. The workshop instruction addresses a writer more than a reader. It is used as it stands because it is what the lab would hand an agent today.

**The task**, identical in every condition: say what happens; give up to three places where the reading stopped, each with the exact words, what the reader was trying to work out, and a severity; say whether they wanted the next sentence and why; name one change. "Nothing stopped me" and "change nothing" are allowed answers.

**The editor** (the model session that designed this) had read CORRECTIONS.md and both of Guilhem's repositories. It wrote the Faces summary, fixed [targets.json](targets.json) and wrote [PREDICTIONS.md](PREDICTIONS.md) before any reader ran. Those three files and this one were committed first so that the commit history shows the order. A second sitting was added after the first returns were read: nine readers, no preamble, a forced ranking and a direct question about each situation ([build2.py](build2.py)). Its predictions were committed before it ran. Results are in [RESULTS.md](RESULTS.md).

**The author** has not seen this design. His objections are used as recorded, in paraphrase, in CORRECTIONS.md. That is thin ground: about a dozen locatable objections from one reader, some of them reported at second hand.

## Scoring

For each target in targets.json a reader's report is marked:

- **same place, same trouble**: a quoted stop overlaps the target's words and the reader's account of what they were working out is compatible with Guilhem's;
- **same place, other trouble**: the quote overlaps but the reason differs;
- **missed**.

The overlap is computed by [score.py](score.py). Compatibility of reasons is a judgement made by the editor, who knows the conditions. The two targets without a quotable location (the staircase as a whole, the premise of The protest) are judged from the reader's whole report on the passage. Every judged mark is listed beside the reader's words in RESULTS.md so that it can be overturned.

## What this cannot show

It cannot show that a passage is good, or that Guilhem is right. A model reader that stops where he stopped agrees with one reader. One session per cell gives no measure of chance variation, so a difference between two cells is a reason to run more, not a finding. Readers read several passages in one sitting and in one fixed order. The editor's scoring is not blind. Model readers may share the habits of the model writers, which would hide exactly the faults this lab is about.
