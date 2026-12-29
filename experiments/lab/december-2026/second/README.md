# STENDHAL 02 · Out of earshot

A standalone writing study for Guilhem, 27 December 2026. Start with the HTML. For the four primary texts alone, open reading.txt. Four short pieces open on the editor’s choices. The letters switch between complete tellings. Open “On the writing” after reading. Printing gives the selected edition, version A in each case, and the afterword. No scripts or network connection are required.

The studio contains the plain texts, additional working material, comparison tools and a proposed instruction file. No repository changes, installation, model training, film production or audio generation. The imagined transcript is prose.

## Reading map

| Piece | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Ten minutes | B25 | B27 | B31 | B7 | B8 | B10 |
| The bakery | W14 | W15 | W9 | W12 | | |
| The protest | S8 | S9 | S10 | S0 | | |
| The page turner | P12 | P13 | P2 | P0 | | |

Read across one row only after a straight read of the story. The extra drafts in works/ include rough starts, divergent histories and deliberately awkward comparisons. They are working material. The numbers have gaps. Two discarded spoken versions were set aside after Guilhem’s correction about Onni. In index.json, “against” names useful bases for comparison and recomposition. It makes no claim to recover the writer’s internal process. Larger numbers carry no preference.

## A practical way in

From this directory with Python 3.10 or later, the following commands need only the standard library. The output names must be fresh. No command sends text anywhere.

    python3 studio/desk.py list
    python3 studio/desk.py read b25
    python3 studio/desk.py compare b25 b26
    python3 studio/desk.py trace b7 b8
    python3 studio/desk.py trace w14 w15
    python3 studio/desk.py reader b25 moment.txt --through 'Emil bent over his list.'
    python3 studio/desk.py reader b25 complete.txt
    python3 studio/desk.py pair w14 w15 two-readings
    python3 studio/desk.py fork w14 the-family
    python3 studio/desk.py trace w14 @the-family/working.txt
    python3 studio/desk.py trace @the-family/before.txt @the-family/working.txt --cue 'All the time.'
    python3 studio/test_study.py
    python3 studio/edition.py my-edition.html

Use an ID or @ followed by a UTF-8 path. Edit working.txt in a fresh fork, keeping before.txt untouched. The fork also has a private page of open questions and a snapshot of earlier editorial guesses, if available. These are for the writer. Record new discoveries in the fork and attribute reader comments to the exact text that elicited them. To try out a different earlier scene, make another fork from the same parent.

The reader command exports only the passage, optionally stopping at the end of one unique string. It preserves internal wording, normalises line endings and strips outer whitespace. A stopping point is itself an emphasis. Read the continuous text separately. The pair command shuffles two complete manuscripts into an empty new folder as A.txt and B.txt. These letters are independent of the reading edition. Identity is recoverable by comparing the contents. A reader who has seen both has had a different experience from somebody encountering one version for the first time.

Trace follows the literal phrases from studio/thread.json or the --cue you supply. Any alteration before a phrase changes the approach. One afterwards changes what follows. It can expose that the exact same ending arrived after different evidence. It cannot say whether the evidence matters, whether the same work has moved to other words or how a person will read. The method is deliberately sensitive to punctuation and treats repeated cues as ambiguous.

## Where the craft lives

The main writing is in works/. Notes on each piece and an afterword live in notes/. Studio/SKILL.md is a portable proposal. The private thread separates the author’s direction from my guesses and competing interpretations. Teach a future writer from the specific occasion that made the edit worth trying. A preference for an eye movement at breakfast tells us little about the right answer in a public quarrel.

See studio/next.md for the next commission and a separation of writing, editing and independent reading. See sources.md for provenance. The HTML can be rebuilt with studio/edition.py. To change it, work on a copy of the folder and edit its plain texts or reading map. Keep the existing studies intact.
