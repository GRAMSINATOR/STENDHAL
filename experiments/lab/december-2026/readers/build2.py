"""Second sitting: five passages, a forced ranking and a direct question
about the situation. No preamble. Three orders, three models.

    python3 -B build2.py OUT_DIR
"""
import pathlib
import sys

from build import SETS

ITEMS = dict(SETS["x"] + SETS["y"])
ORDERS = {
    "o1": ["b8", "extract", "library", "stairs", "protest"],
    "o2": ["protest", "stairs", "b8", "library", "extract"],
    "o3": ["library", "protest", "extract", "b8", "stairs"],
}

TASK = """You are taking part in a reading study. Everything you need is in this file. Do not open, search or list any other file. Use no tool except the single Write call described at the end.

Below are five short passages by different hands. They are unrelated to one another. Each is the start of something longer. Read each once, from top to bottom, as a reader who has been given nothing else.

You have time to read on in only two of them. The other three you will never see again.

Report:

1. "ranking": the five passage numbers in order, from the one you most want to go on reading to the one you least want to.
2. "least": for the passage you ranked last, one or two sentences on why you are willing to lose it.
3. "fourth": the same for the passage you ranked fourth.
4. "first": for the passage you ranked first, one or two sentences on what you would be sorry to lose.
5. "situation": for each passage, one sentence on what in the situation or premise itself, not the wording, you least believe or least see the need for. "nothing" is an allowed answer. Use the keys "passage-1" to "passage-5".

Write your answer as one JSON object with those five keys and save it with one Write call to:

{out}

Then reply with the single word: done.

{passages}
"""


def main():
    out = pathlib.Path(sys.argv[1])
    for oid, order in ORDERS.items():
        body = "\n\n".join("===== PASSAGE %d =====\n\n%s" % (i + 1, ITEMS[k])
                           for i, k in enumerate(order))
        for model in ("haiku", "sonnet", "opus"):
            rid = "z-%s-%s" % (oid, model)
            (out / "prompts" / (rid + ".txt")).write_text(
                TASK.format(passages=body,
                            out=str(out / "returns" / (rid + ".json"))),
                encoding="utf-8")


if __name__ == "__main__":
    main()
