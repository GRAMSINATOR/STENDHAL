# STENDHAL · The order of attention

**Private proposal · 28 December 2026.** No installation. Read the accompanying standalone HTML first if you want to encounter a scene before its interpretation. This folder is an experiment in how a workshop could remember its discoveries. All new writing and aesthetic judgements here are by one assistant. No independent reader, human preference test, fine-tuning or live model call is represented by the program. No changes to either repository.

## The portion worth implementing

Leave the vault, hypotheses, prior experiments and manuscript evidence in their own homes. Add a small work folder and give the writer and reader different views. The writer can discover something by moving through a work in either direction. A first reader encounters a particular sequence for the first time. Only the current public text and the actual circumstances of reading belong in that view.

| Supplied path | What to take from it |
| --- | --- |
| practice/SKILL.md | A possible entry point for the writing room. Entirely optional. |
| practice/turns.md | Several ways in, with occasions to choose a different method. |
| practice/disagreements.md | Research examples translated into rival ways of making something. |
| works/clara/texts/ | Twelve plain reading copies. Some are fragments, probes or predecessors. |
| works/clara/studio/brief.md | What came from the author, what the model added, what is free to change. |
| works/clara/studio/versions.json | Sources and compositional relationships. Ancestry can branch or recombine. |
| works/clara/studio/relations.json | Six deliberately selected questions with overlapping, ordered groups of cues and alternative interpretations. |
| works/clara/studio/decisions.md | A worked return to an earlier decision and a counterexample to the preferred reading. |
| tools/workshop.py | Local, read-only retrieval and comparisons. No external packages. |
| tests/test_workshop.py | Examples of what can be checked mechanically. |
| sources.md | Primary texts, source limits, repo paths pinned to commits and existing studio provenance. |

## Try it in the extracted folder with Python 3.10 or later

    python3 tools/workshop.py list
    python3 tools/workshop.py read both
    python3 tools/workshop.py read both --through '“Here?”' --occurrence 2
    python3 tools/workshop.py diff early12 late12
    python3 tools/workshop.py compare early12 late12
    python3 tools/workshop.py compare late12 late13
    python3 tools/workshop.py compare early12 ring
    python3 tools/workshop.py compare early12 missing
    python3 tools/workshop.py compare window both
    python3 tools/workshop.py study both
    python3 tools/workshop.py check
    python3 -m unittest discover -s tests

For a first encounter, pass only the output of read to a reader who has no prior context. A partial read can itself draw attention to its last word. Arrange an uninterrupted read separately. A fresh role in the same conversation cannot provide independence. None of these commands send the text anywhere.

## How to transfer it

Copy works/clara under a different name. Replace its texts and private sidecars, or just begin with prose and an empty list of relations. Use python3 tools/workshop.py --work works/your-copy check. A named version is a unique text file with a matching key in versions.json. Keep each version immutable, including spelling and line breaks. Give a change a new ID. For real work pin versions to immutable storage or Git. The demo reports hashes but leaves the files editable.

A relation groups the actual cues involved in one proposed reading. A route is one way those cues could work together. A second route might support part of the same reading by entirely different means. Chains require ordered non-overlapping literal matches. Across relations, the same word is free to do any number of things. If a quote repeats, identify its occurrence explicitly. The program checks examples, never the necessity, sufficiency or effectiveness of a cue. An ordinal can drift when another occurrence is inserted. Inspect the surrounding passage again.

Only the **draft ancestry** is acyclic. Question links can loop. Edits can change the apparent ambition, which can change the next operation or prompt an earlier opening to be rewritten. A single relation record is a convenient way to represent several participants together. This example is an ordered subset of the proposed hypergraph. It does not infer dependencies, propagate meaning, run an agent, or calculate quality. It reports broad differences anywhere before, inside and after a matched span. In a book that policy will over-report. See the reading document for a selective approach. Nothing being flagged can also mean nobody has thought of the right question.

## What I would keep outside the program

An editorial choice may reverse when the intended effect or the audience changes. Preserve the account of that event in the private notebook. Keep an open page for a useful impulse that has no explanation yet. Save a first reader’s original words separately with the version fingerprint, text shown, prior exposure and kind of reader. Distinguish a reader response from the writer's retrospective account of it. Human authorship, creative consent and third-party source rights need separate treatment before any future training use.
