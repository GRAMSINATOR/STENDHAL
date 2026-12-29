# STENDHAL research lab

| Evidence | Start here | Scope |
|---|---|---|
| Human revision | [Viscious](viscious-revisions/README.md) | 381 manuscript entries and 174 chapter entries. Overlapping records of visible changes, often grouped. The author describes highly deliberate decisions. A log alone cannot recover their order or motive. |
| October 2026 | [Recovered programs and writing](october-2026/README.md) | The larger prototypes, cases, all nine writing samples from the scaled pilot, perceptual returns, both versions of the decision configuration and the four-case restraint rehearsal. |
| December 2026 | [Writing, reading and revision](december-2026/README.md) | Three studios, 132 indexed text files, two set-aside variants, five reading editions, two responses to a common Olarc brief, manuscript comparisons, criticism and an unrun proposal. |

[Research map](../../RESEARCH.md) · [The author’s corrections](december-2026/CORRECTIONS.md) · [Do cold readers stop where the author stopped?](december-2026/readers/RESULTS.md) · [Where the research stands, one editor's reading](december-2026/STATE.md) · [What the tools missed](december-2026/RESULTS.md) · [Open questions about judgement](december-2026/JUDGEMENT.md)

## Reproduce the records

From the repository root, with Python 3.10 or later and the standard library, run

```sh
python3 -B experiments/lab/verify.py
```

[verify.py](verify.py) works in temporary copies. It checks hashes for the recovered files, runs eight test suites, validates the Clara relations, regenerates the first two studio editions and repeats six comparisons with stored output. The [December results](december-2026/RESULTS.md) identify the controls. The command leaves the repository unchanged. It neither requests model output nor opens EXP-019 briefs. The archived experiments remain free to disagree with one another.

For a quick trial, read [one Clara draft](december-2026/workshop/works/clara/texts/early12.txt). The workshop can show two complete texts, the exact difference or only the questions it knows to retrieve. From the repository root, try

```sh
cd experiments/lab/december-2026/workshop
python3 -B tools/workshop.py read late12
python3 -B tools/workshop.py diff early12 late12
python3 -B tools/workshop.py compare early12 late12
```

The third command makes one editor’s expectations visible. Compare [what that editor did not anticipate](december-2026/CORRECTIONS.md#the-staircase). Hearing the editor first changes the conditions of a reading.

## How to leave the next piece of work here

When a trial changes what we think or what we can make, save enough for another writer to disagree productively. A small trial can fit in one Markdown page. Preserve its actual wording on both sides of the change, with enough surrounding prose to experience the approach and the consequence. Link larger families of drafts from this index. Record the source version, what each participant actually received, whose judgement changed and any competing account that still matters. When a result depends on a program, include the command, inputs, output and limitations.

A later correction belongs beside the earlier claim. Keep the failed attempt available. If a viewer makes two texts look identical, name where the first meaningful difference occurs and make the complete texts accessible without the viewer. If a new idea changes the commission, record that turn. If nothing persuaded the writer to act, an honest unresolved reading is valuable.

For a first encounter, export just the passage and its legitimate prior context. Preserve private sources outside public Git history unless publication has been authorised. Record exclusions, missing data and partial histories. The evidence needed to study craft rarely includes account links, personal identifiers or a transcript of an entire conversation.

## Integration record · 29 December 2026

The [earlier article track](https://github.com/GRAMSINATOR/STENDHAL/tree/52e5c5d1528ed3a1be5ef98504c685e3b75a6f1c) and [October workbench](https://github.com/GRAMSINATOR/STENDHAL/tree/9fc8b89898584a25b00d9ae3206323898e46a29c) meet here. The latter was 154 commits ahead. The [Viscious history](https://github.com/GRAMSINATOR/STENDHAL/tree/1f41c3cb69305cdfceaa775d3da87929ae048f11) added eleven commits and the [runner branch](https://github.com/GRAMSINATOR/STENDHAL/tree/368274055c91b36a449af17b7af91a9a4980229d) added one on a different line. Their [join](https://github.com/GRAMSINATOR/STENDHAL/commit/22128d5925819a6974861d36c0ed85a3d50e14dc) retains both. The article workflows were carried forward alongside them.

The [October](october-2026/sources.json) and [December](december-2026/sources.json) manifests map original package members to their recovered paths. [Additional hashes](exhibits.sha256) cover the standalone editions, exports and selected replay inputs. Commit history preserves later synthesis separately. Statements about file locations, branch state and experimental plans inside the original records should be read at their dates.
