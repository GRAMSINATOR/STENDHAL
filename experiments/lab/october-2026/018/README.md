# EXP-018 — TR01 restraint-first micro-rehearsal

**13 October 2026.** This is an executed in-conversation, same-model compositional exercise, not autonomous model training, an untreated GPT control, a blind experiment or an empirical reader study. All four scenarios are **invented fixtures**. Sources of writing craft: STENDHAL's existing Austen/Giono source cards (EXP-017). The writing below is entirely original and does not try to impersonate either author's diction.

## Question

Does choosing one craft direction, working in 2–4 sentences and withholding unearned interpretation produce plausibly stronger results than a direct baseline? **No superiority is presumed.** The aim is to expose what improved and what was sacrificed, including the option not to revise.

### A — A social reversal, not a named emotion

**Brief:** Noor has dismissed Imani's technical warning in front of their team. Inspection confirms the seal failed precisely where Imani warned, and Imani is present.

**Plain first version (34 words)**

> The seal had cracked exactly where Imani had warned it would. Noor felt embarrassed: she'd dismissed the warning in front of the team. She apologized and asked Imani to explain how to fix it.

**TR01 after a tiny second pass (30 words)**

> The seal had cracked where Imani had marked it. Noor had dismissed the warning in front of the team. She stepped away from the open housing. ‘Show us,’ she said.

**One active decision:** replace an assigned emotional state with a physical transfer of practical authority. **Several converging perceptions:** the prior warning is materially vindicated; the public dismissal matters socially; the space around the open housing becomes a way to convey Noor's decision. These labels largely concern the *same* expressive relation.

**Cost:** stepping aside and asking Imani to demonstrate are not a full apology. If an explicit apology is materially important, the baseline preserves something the revision loses. This is not an Austen imitation or proven superior prose.

### B — A green light with a different meaning

**Brief:** Cal mistakes a green flight-board square for an arrival confirmation; it only indicates that the schedule file was loaded. Nothing establishes whether the plane has landed.

**Plain first version (38 words)**

> The green light beside Flight 86 made Cal think the plane had arrived. The technician explained that it meant only the schedule file had loaded. Cal looked at the board again, unsettled by how confidently he'd read it.

**First attempt, rejected (23 words)**

> The square beside Flight 86 was green. Cal thought that meant it had landed. ‘Only that the schedule file loaded,’ the technician said.

**Revised attempt (25 words)**

> Flight 86 was green on the board. Cal took it for a landing confirmation. The technician said it only meant the schedule file had loaded.

**One active decision:** let the technical correction change the status of the observed indicator without appending a made-up psychological epiphany. **Cost:** the effect may be flat; the baseline has a more fully staged perceptual reaction. The first intervention's dialogue was unnatural. Giono's delayed reclassification *does not* confer the power of his novel's ending on this mundane example. **No winner selected.**

### C — A factual news brief, not a fabricated rhetorical problem

**Brief:** Fictional six-week city cycling trial counted 18,000 journeys against 15,000 in the baseline period; journeys aren't distinct people. No safety data released.

**Plain first version (40 words)**

> The city's six-week bike-route trial recorded 18,000 trips, compared with 15,000 during the baseline period. That's a rise of 20 percent, but it doesn't necessarily mean 20 percent more people used the route. The release did not contain safety data.

**First intervention (29 words), rejected:**

> The city counted 18,000 trips during its six-week bike-route trial, up from 15,000 in the baseline period. Those are journeys, not unique riders. The city published no safety figures.

**TR01 after review (33 words)**

> During its six-week bike-route trial, the city counted 18,000 trips, a 20 percent increase from 15,000 in the baseline period. The figures count journeys, not unique riders. The city released no safety data.

**One active decision:** make the numbers, what they count, and the absent safety information legible without manufacturing a contrast or conclusion. The **first rewrite threw away the useful 20 percent calculation** to become shorter; this is an observed negative result. Restoring it made the paragraph longer but better grounded. The baseline may still be preferable to some readers. **No source-derived fictional style was recruited.**

### D — Pool: NO EDIT

**Brief:** Cleaner shuts the changing-room lights, collects a blue wristband from the shallow end with a net, leaves ventilation running.

**Plain first version (29 words) — identical retained version**

> He switched off the changing-room lights. A blue wristband floated in the shallow end; he fetched the net and fished it out. The ventilation kept running after he left.

**Decision:** don't add a dead-body analogy, a philosophical observation, or a second look at the wristband to demonstrate literary ambition. Nor must the plain version be celebrated as great prose. Neither active Austen/Giono source profile supplied a compelling reason to modify it; keep the baseline.

## What has actually been learned

- **Short can lose information.** The first newsroom rewrite deleted a useful derived proportion despite retaining both counts.
- **Short can produce inhuman dialogue.** The first airport rewrite went telegraphic simply to avoid explicit emotion.
- **One active choice can change several functions.** The technical warning and public dismissal in A support a spare physical decision; multiple literary labels do not justify additional clauses.
- **A good source reference can legitimately be declined.** The pool needed no forced reclassification, comic rupture or character psychologizing.
- **No actual raw GPT default control.** The model knew it was inside this research project. The baseline was authored first within that context, not generated independently or under a zero-context model setting.
- **No independent quality judgment.** Neither these texts nor our assessments are evidence that TR01 beats unmodified generation or the first drafts. There are no blind readers, and code tests only verify simple scenario invariants.

## Audit

[`trials.json`](trials.json) has briefs, first drafts, failed intermediary variants, final interventions and risk notes; [`audit.py`](audit.py) performs 12 standard-library tests concerning 2–4 sentence size, explicit initial-variant provenance, core named/quantitative constraints, the 20 percent value and unchanged no-edit control. **12/12 passed; these are not literary quality tests.**

## Next meaningful gate

One or more human critics should judge the versions **without labels** and be permitted to choose baseline, the restrained rewrite, neither, or a different direction. A non-fiction specialist should explicitly check how reporting emphasis changes when the 20 percent calculation is present/absent. If TR01 simply generates short, flat prose, revise or abandon the prior; don't add fake brilliance in a subsequent analysis to rescue it.
