# STENDHAL EXP-016 — P1 live writing and perception pilot

**Executed:** 12 October 2026. **Status:** actual model-authored writing and staged same-model perception; **not** a blinded multi-model study, not an unbiased literary test, and not a completed run of the longer target-length protocol.

## At a glance

Three scenarios, nine complete prose outputs (B0 direct draft, B1 ordinary clarity/style polish, B2 witness-grounded perception followed by revised generative intention), three recorded perceptual returns, 27 externally logged process events, 16 automated source-and-process tests (passed after one detected quote-preservation error was fixed). An audit script produces `results/descriptive_results.json` from the original text files and reports no aesthetic score.

The writing was composed in sequential assistant turns within one shared model context. The same model knew the experiment, previous drafts, and candidate arms. No independent external critic, separate model endpoint, human reader preference, blind judgments, or matched model-token budget was available. The experiment can demonstrate **real textual differences and external process records**, not causally prove that a perceptual loop outperforms a baseline.

## The question

Can an explicit intention → enactment → exact-source perception → reaction → revised intention loop make genuinely different *directional* decisions about writing, rather than endlessly polishing a sentence or requiring register changes? A short passage may want stability. A first-person article may need a discourse-frame movement while preserving source assertions. A literary scene may trade direct emotion reporting for embodied, redistributed expression while keeping physical laws intact.

## Files

- `briefs/contracts.json`: the bounded tasks and nonnegotiable factual/material constraints. The city, trial figures, quotes, reporting scene and audition are **fictional fixtures**—not historical journalism.
- `arms/B0_one_shot/S.md`, `J.md`, `N.md`: first drafts.
- `arms/B1_generic_polish/`: conventional smoother/shorter rewrites.
- `perception/B2_perceptual_returns.json`: same-model close readings of B0 with exact witnessed quotes, counterinterpretations, and modified aims. The assistant could see B1 too; **not blind**.
- `arms/B2_perceptual/`: actual revisions responding to those analyses.
- `code/audit.py`: repeatable deterministic provenance/quote/number checks and diff-event trace builder. Does not perceive literature autonomously.
- `results/test_run.txt`: local unittest console output.
- `results/descriptive_results.json`: all externally authored process events, machine-checked source details and tokenized diffs.
- `results/interpretive_review.md`: qualitative, explicitly non-independent comparison and challenges to the selected B2s.

## Executed descriptive counts

| Scenario | B0 words | B1 words | B2 words | B2 changed aim |
|---|---:|---:|---:|---|
| S short empty-pool paragraph | 139 | 127 | 139 | From abstract uncanny flourish to a physical detail carrying quiet absence; keep tone stable |
| J fictional first-person bus report | 478 | 377 | 438 | From repeated caveats about aggregate data to a scene-grounded question about useful journeys |
| N Clara's conservatory audition | 475 | 374 | 529 | From explicit fear/tempo explanation to an interaction between physical cold, transferred pulse, and approaching silence |

J and N are **shorter than EXP-016's originally specified long-form ranges**. This is a scaled pilot: it can test paragraph/scene decisions but cannot establish whole-article or whole-novel temporal register management. Such a deviation must be reported rather than passed off as a full-length trial.

## Evidence worth preserving

1. **Explicit intentions changed in all three B2 paths**, recorded before each B2 output as authored instructions, not inferred after the fact from the text.
2. **B2 did not indiscriminately add tonal variety.** The pool text remains restrained; its unusual image is smaller and more concrete, although the B0's extravagant metaphor could still be preferred.
3. **Journalism's source constraints matter even in a creative prototype.** Audit detected that B2 had changed the exact driver's full-stop quotation into a comma-ended attribution; text was corrected to preserve verbatim content. Current version passes checks.
4. **B2 pianist enacts actual predicate redistribution** (`hands ... raced cold`, `piano beating ...`) while the score's two-bar rest becomes a changing narrative objective. A physically impossible piano flight was not introduced. That does not guarantee this is better literature.
5. **Smoother prose is not unequivocally better.** B1 reads more conventionally but can decrease distinctive strangeness and tactile pressure. Equally, some readers may prefer its economy; no reader results exist.
6. **Movement is not the count of new facts or register changes.** The recurring cake box in J can move from witnessed object to a clear limit of evidence. The absence of new facts may be exactly what advances the ethical argument.

## Re-run the local checks

From this directory:

```bash
python code/audit.py --test
python code/audit.py > results/descriptive_results.json
```

Requires Python 3.10+ standard library only. The 16 tests verify file existence, distinct variants, textual anchoring of perception, three preserved bus figures, exact driver quotation, some scene-material conditions, intention-stage existence and result serialisation. **They do not verify actual reader preference, irony, narrative momentum, semantic entailment or autonomous creativity.**

## Next rigorous run

Separate generator / perceiver / challenger contexts and freeze outputs before comparison. Match the total compute budget or report it, keep at least two full-length texts, randomise seed/genre assignment, and get blind plural readers to judge both overall suitability and pinpoint which exact changes carried new information, emotional pressure, register change, or only repetition. Establish inter-rater differences; don't average them away. Preserve no-edit choices and failure cases. Only thereafter allow perceptions to reorder M05 question nodes autonomously.

**Branch:** `rebuild/enactive-greenfield-2026-10`. Preserve prior P0–P0.3 and original `main`.
