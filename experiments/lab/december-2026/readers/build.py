"""Build the reader packets and prompts for the stop-point probe.

Packets (texts only) are written beside this file. Full prompts are written
to the directory given as the first argument, which should be outside the
repository: one of the three conditions uses a primer drawn from an
unpublished manuscript, passed as the second argument.

    python3 -B build.py OUT_DIR FACES_PRIMER.txt
"""
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DEC = HERE.parent
ROOT = DEC.parents[2]


def upto(text, marker):
    end = text.index(marker) + len(marker)
    return text[:end].strip()


def section(text, start, stop):
    return text[text.index(start) + len(start):text.index(stop)].strip()


def read(path):
    return path.read_text(encoding="utf-8").strip()


olarc_b = upto(read(DEC / "olarc/writer-b.txt"),
               "He doubled the figure he’d had in mind for the gas.")
extract = upto(read(DEC / "olarc/extract.txt"),
               "into the lock in a sigh and opened the door.")
library = section(read(ROOT / "experiments/001/02-drafts.md"),
                  "## B — Intellectual essay", "## C —")

SETS = {
    "x": [
        ("b8", read(DEC / "second/works/breakfast/b8.txt")),
        ("p8", read(DEC / "study/leaves/p8.txt")),
        ("olarc-b", olarc_b),
        ("library", library),
        ("stairs", read(DEC / "workshop/works/clara/texts/both.txt")),
    ],
    "y": [
        ("b7", read(DEC / "second/works/breakfast/b7.txt")),
        ("p12", read(DEC / "second/works/interval/p12.txt")),
        ("extract", extract),
        ("protest", read(DEC / "second/works/channel/s8.txt")),
    ],
}

TASK = """You are taking part in a reading study. Everything you need is in this file. Do not open, search or list any other file. Use no tool except the single Write call described at the end.

{preamble}Below are {n} short passages by different hands. They are unrelated to one another. Read each one once, from top to bottom, as a reader who has been given nothing else. Then report on it before going on to the next.

For each passage report:

1. what_happens: what happens, in at most two plain sentences.
2. stops: up to three places where your reading stopped or snagged, in the order you met them. For each, give "quote" (the exact words from the passage, copied, no more than a sentence), "trying_to_work_out" (what you were trying to work out at that moment) and "severity" ("minor", "real" or "lost me"). If nothing stopped you, give an empty list. Do not invent a stop to be helpful, and do not leave out a real one to be polite.
3. want_more: "yes", "somewhat" or "no". Did you want the next sentence when the passage ended?
4. why: one or two sentences on what made you want, or not want, to go on.
5. one_change: if you could change or cut one thing, what would it be. "nothing" is an allowed answer.

Write your answer as one JSON object with the keys "passage-1" to "passage-{n}", each holding the five fields above, and save it with one Write call to:

{out}

Then reply with the single word: done.

{passages}
"""

PREAMBLES = {
    "n": "",
    "f": ("Before you read, here is a set of lenses a writer uses for "
          "thinking about what holds a reader. Use them only where they "
          "help you notice what happened to your own attention. Report in "
          "plain words.\n\n---\n{primer}\n---\n\n"),
    "w": ("Before you read, here are the working instructions currently "
          "used in the workshop these passages come from. Use them only "
          "where they help you notice what happened to your own attention. "
          "Report in plain words.\n\n---\n{primer}\n---\n\n"),
}


def main():
    out = pathlib.Path(sys.argv[1])
    faces = read(pathlib.Path(sys.argv[2]))
    skill = read(DEC / "workshop/practice/SKILL.md").split("---", 2)[2].strip()
    primers = {"n": "", "f": faces, "w": skill}
    (out / "prompts").mkdir(parents=True, exist_ok=True)
    (out / "returns").mkdir(parents=True, exist_ok=True)
    for name, items in SETS.items():
        body = "\n\n".join(
            "===== PASSAGE %d =====\n\n%s" % (i + 1, text)
            for i, (_, text) in enumerate(items))
        (HERE / "packets" / (name + ".txt")).write_text(body + "\n",
                                                        encoding="utf-8")
        for cond, pre in PREAMBLES.items():
            for model in ("haiku", "sonnet", "opus"):
                rid = "%s-%s-%s" % (name, cond, model)
                prompt = TASK.format(
                    preamble=pre.format(primer=primers[cond]),
                    n=len(items), passages=body,
                    out=str(out / "returns" / (rid + ".json")))
                (out / "prompts" / (rid + ".txt")).write_text(
                    prompt, encoding="utf-8")
    print("faces primer sha256",
          hashlib.sha256(faces.encode("utf-8")).hexdigest(),
          len(faces.split()), "words")
    print("workshop instructions", len(skill.split()), "words")


if __name__ == "__main__":
    main()
