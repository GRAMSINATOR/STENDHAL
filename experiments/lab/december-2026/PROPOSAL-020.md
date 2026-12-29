# Give the writer a way to discover a question the revision plan missed

**Proposed experiment 020 · 28 December 2026 · Unrun**

## A case small enough to argue about

> By noon both of Ruth’s paintings had sold. She rang her father from the gallery to tell him. He’d bought them himself.
>
> “Did they go to the same person?” he asked.

Move one sentence.

> By noon both of Ruth’s paintings had sold. She rang her father from the gallery to tell him.
>
> “Did they go to the same person?” he asked.
>
> He’d bought them himself.

In the first, I’m listening to a man choose a convincing question for his daughter. In the second, I may already have taken him for an interested parent before I have to reconsider the call. Perhaps he is an extraordinarily interested parent. The words of his question survive the revision intact.

Two further trials changed the problem. In the first I let Ruth answer and removed the explanation.

> By noon both of Ruth’s paintings had sold. She rang her father from the gallery to tell him.
>
> “Did they go to the same person?” he asked.
>
> “You promised you’d only buy one.”

In the second I dropped the call.

> The gallery kept four hundred of the thousand pounds Ruth’s father paid for her two paintings. At Christmas he’d sent her the whole thousand and she’d sent it back.

In one story they’ve negotiated the limits of his interference. In the other a father may gladly lose four hundred pounds to get his daughter to accept six hundred. The second branch could open a story in which there’s no reason for the reader to be surprised about the buyer at all. These are inventions for separate drafts. Neither is evidence about the first pair.

If we had indexed only the relationship between the paintings and the sale, a review tool could find both and give us no reason to return. Even a perfect diff cannot tell us why it might be worth returning.

**Build one complete literary capability.** Let an initial reading bring an unforeseen possibility to the writer’s attention. Let the writer make something with it, then discover whether it mattered by reading the resulting prose in order. A good outcome may be the decision to keep the original.

## Where the existing work stops

[EXP-012](https://github.com/GRAMSINATOR/STENDHAL/blob/9fc8b89898584a25b00d9ae3206323898e46a29c/experiments/012-multilayer-process-studio/trace-pianist-r01.jsonl) preserves branches and discoveries. [EXP-014](https://github.com/GRAMSINATOR/STENDHAL/blob/9fc8b89898584a25b00d9ae3206323898e46a29c/experiments/014-contextual-consequence-ledger/mini.py) holds rival readings of the same words. In [EXP-015](https://github.com/GRAMSINATOR/STENDHAL/blob/9fc8b89898584a25b00d9ae3206323898e46a29c/experiments/015-reconfigurable-decision-harness/mini.py#L26-L66) the program checks question order and supplied answers. Its [insertion test](https://github.com/GRAMSINATOR/STENDHAL/blob/9fc8b89898584a25b00d9ae3206323898e46a29c/experiments/015-reconfigurable-decision-harness/mini.py#L155-L160) supplies both the new question and its answer. The next step is to let an actual encounter with the writing originate the question, including when every known check passes.

Start from the [October research line](https://github.com/GRAMSINATOR/STENDHAL/blob/9fc8b89898584a25b00d9ae3206323898e46a29c/design/00-commitments.md). Keep [EXP-019](https://github.com/GRAMSINATOR/STENDHAL/blob/368274055c91b36a449af17b7af91a9a4980229d/experiments/019-blind-competition/README.md) frozen. The gallery example is a development exercise and must stay outside any blind comparison intended to establish improvement.

## First implementation

Work inside `experiments/020-attention/`. Start with plain texts, a short writer’s brief and an append-only record. A human or an existing model session can supply the readings and prose. The program can begin with import, export and replay.

| Component | Responsibility |
| --- | --- |
| `texts/` | Save each candidate and its parents. Preserve exact wording, paragraphs and punctuation. |
| `read` | Export a clean continuous passage from one version, including any title or prior context a real reader would have. Exclude working notes and later text. |
| `return` | Accept an observation in the reader’s own terms, including a surprise, a pleasure, confusion or no observation. A passage may have no previous entry in the record. |
| `try` | Fork from any version, keep the original, move elsewhere in the piece, or abandon the occasion. Record new discoveries separately from inherited obligations. |
| `revisit` | Recover the surrounding passage and the question a prior choice depended on. Allow that question to be replaced or retired. |

A small example of the record, written *after* reading, illustrates its purpose.

```yaml
version: gallery-late
witness: "Did they go to the same person?"
observation: "I accepted a father's ordinary curiosity on first reading."
source: writer_self_read
question: "When should the reader have reason to distrust him?"
alternative: "He might be trying to find out whether Ruth already knows."
try: "Let Ruth answer before we disclose the buyer."
reopen: "Read from the sale through the next decision Ruth makes."
```

This is an editorial note. Keep it out of the clean copy. Permit an unexplained candidate to be written before there is a record for it. Even the alternative above rests on an untested assumption about the father.

## What a reusable observation might look like

A fact can become important for a second reason when we learn something about the people it affects. If a reader has just discovered a new motive, it may be worth looking back at a rule of the world they had already accepted. Does the rule now work for somebody, against them, or both?

A commission is ordinarily a cost of sale. Once we hear about the returned money it could be a price he considers well worth paying for an arrangement she will accept. Try putting the Christmas sentence first and see whether the four hundred pounds feels different as it leaves his hands. Then try a commission-free sale. If the story scarcely changes, we may be overvaluing our explanation of the fee.

Keep the passages behind an observation like this. Let the writer consult one in response to a felt difficulty. A case becomes useful to another writer when it suggests somewhere to look or something to make in a different piece.

## How to spend the next revision

Give the writer access to earlier relationships and a separate opportunity to read without seeing them. The second is important even when the passage seems to be going well. An independent first encounter requires a genuinely fresh reader. Hiding notes from the original author cannot restore that condition.

When an observation matters, ask what different writing would follow if it were true. A claimed discovery that leads only to a better explanation of the existing draft can remain an interesting reading. A productive one should sometimes change what someone writes, deletes, protects or decides to explore next.

Use the gallery branches to check the machinery. When testing discovery on fresh work, keep these solutions and the question that generated them away from the writer. Preserve an objection to the preferred version. An unresolved choice is legitimate.

## Demonstration and failure cases

- [ ] With an empty relationship index, the writer can introduce and act on a fresh question. Show the resulting paragraph beside its predecessor.
- [ ] Moving the disclosure leaves the father’s question unchanged. Recover its different approaches and continuations. Removing the disclosure must not leave the reader credited with knowing who bought the pictures.
- [ ] Move an incidental detail. The record may report the change without demanding literary intervention.
- [ ] Delete a line that taught the writer something. Its discovery remains available privately. A later claim that the reader knows it must point to evidence in the surviving text or remain uncertain.
- [ ] A competing intention can lead to separate full passages. Preserve the earlier intention, the dissent and the option of keeping either passage.
- [ ] Repeat on unrelated material where the main opportunity is sound, exuberance or factual precision. Include an instance where the method makes the prose worse or gets in the way, if one occurs.

**Engineering success** means we can reproduce what each participant saw, recover changed dependencies, and keep an unanticipated question alive through a revision.

**Artistic usefulness** remains open. Compare on fresh material with ordinary revision and with the same questions supplied in advance, allowing comparable time and attempts. Read unlabelled passages before explanations. Keep judgements of the writing separate from predictions about its reception. A richer log alone earns us nothing.

If an ordinary notebook produces equally interesting revisions with less interference, keep the notebook. The next research problem would then be the quality of attention we bring to it.
