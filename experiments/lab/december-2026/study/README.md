# STENDHAL 01 · What the cut leaves behind

A standalone writing study for Guilhem, 26 December 2026. No repository installation, dependencies, API calls or model training. The companion HTML opens offline. To build your own copy from this folder use Python 3.10 or later.

    python3 studio/edition.py
    python3 studio/test_study.py

Open the resulting STENDHAL-01.html in a browser. The main texts and essays work without JavaScript. For comparison and editing, use a browser with scripts enabled. Unsaved variants exist only in the open tab. Use the download controls to keep them. An embedded preview may disable scripts or downloads.

## Working material

The 48 numbered texts are variants, fragments and controls across six studies. P, A, F, T and C are new writing exercises. H is the shared conversation example with additional comparisons. C1 and C2 borrow a sentence from the private EXP-016 trial, identified in the margins. The readings in margins/ are one editor's proposals. Read sources/ for evidence and provenance. The source studies and prompts are original work with references to outside material. Nothing has been installed in either project.

Read studio/SKILL.md as a portable instruction draft and studio/fieldbook.md for separate writing and reading commissions. For the October reconstruction, the closest existing homes would be the genetic-revisions area for manuscript work, a neighbouring experiment for the variants, and a cross-reference from M03. These are suggestions. Preserve EXP-019’s separate purpose and the original traces.

index.json records a reading choice, useful first comparisons, and editorial relationships to earlier texts. A parent means a useful basis for comparison or recomposition. It is not a recorded history of keystrokes or hidden mental states. Do not infer superiority from the largest number. P2, T2 and F2 retain bracketed work in progress.

## Plain-text tools

From the unpacked folder, the following commands list the leaves, read one, compare two, make a private working copy and create an unlabelled reading pair.

    python3 studio/desk.py list
    python3 studio/desk.py read p8
    python3 studio/desk.py compare f9 f10
    python3 studio/desk.py fork p8 my-turn
    python3 studio/desk.py pair f9 f10 reading-one

Replace an ID with @ followed by a UTF-8 text path to work on other writing. For example, after editing my-turn/working.txt use the command below.

    python3 studio/desk.py pair @my-turn/before.txt @my-turn/working.txt reading-two

Each pair contains only A.txt and B.txt in random order. Recover identity by comparing the contents afterwards. The files strip only outer whitespace. They retain any clues inside the work, including speaker names or draft markers. Hand a first reader one file only. Seeing both creates a comparative reader. Never pass the source folder as part of a blind brief. A new folder name is required and existing directories are left intact.

The desk stores drafts and exposes changes. It performs no literary judgement. Do not upload unpublished material to another service without permission.
