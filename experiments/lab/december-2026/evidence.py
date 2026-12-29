"""Reproduce the December comparisons without running any code from the HTML."""
from collections import Counter
import html
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "013-directional-process-prototype"))
from mini import observe


def read(path):
    return (HERE / path).read_text(encoding="utf-8")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def olarc():
    """Recover the three continuous texts and the actual commission for GitHub."""
    page = read("reading/STENDHAL-Olarc.html")

    def paragraphs(s):
        return [html.unescape(p) for p in re.findall(r"<(?:p|li)>(.*?)</(?:p|li)>", s, re.S)]

    brief = re.search(r'<div class="prompt">(.*?)</div>', page, re.S)
    copies = {"brief": "\n\n".join(paragraphs(brief[1])) + "\n"}
    require("interfered with the torch" in copies["brief"] and "White Wolf" in copies["brief"], "brief")
    for kind, name in (("u", "extract"), ("a", "writer-a"), ("b", "writer-b")):
        groups = re.findall(r'<div class="text ' + kind + r'" data-part="(\d+)">(.*?)</div>', page, re.S)
        require([i for i, t in groups] == list("0123"), name)
        lines = [p for i, group in groups for p in paragraphs(group)]
        require(len(lines) > 4, name)
        copies[name] = "\n\n".join(lines) + "\n"
    return copies


def pace():
    page = read("reading/STENDHAL-Who-sets-the-pace.html")
    pairs = {k: html.unescape(v) for k, v in re.findall(r'<pre data-copy="(\w+)">(.*?)</pre>', page, re.S)}
    spans = {
        "O": ["lowest eye", "did not scream", "lowered it", "walked across"],
        "P": ["Clara waited for her", "Somebody at the long table looked up", "The girl stood up", "got them both"],
        "W": ["“Luka,” said my mother", "It was the second time", "the two of you mixed up", "All the time."],
        "B": ["Grandpa, you just said", "Onni glanced at him", "Emil leaned", "With what?"],
    }
    source = {"P": "interval/p12", "W": "windows/w14", "B": "breakfast/b25"}
    results = {}
    for key, cues in spans.items():
        a, b = [pairs[key + n] for n in "12"]
        if key in source:
            require(a.strip() == read("second/works/" + source[key] + ".txt").strip(), key + " copy")
        else:
            require(a.strip() in olarc()["extract"].replace("\n\n", "\n"), key + " extract")
        def units(text):
            return Counter(re.findall(r"\w+|[^\w\s]", text))
        require(a != b and units(a) == units(b), key + " moved text")
        require(all(s.lower().count(c.lower()) == 1 for c in cues for s in (a, b)), key + " cues")
        fixed = [(c, str(i+1), "present") for i, c in enumerate(cues)]
        require(fixed == sorted(fixed, key=lambda x: a.index(x[0])), key + " source order")
        changed = sorted(fixed, key=lambda x: b.index(x[0]))
        x, y = observe(a, fixed), observe(b, fixed)
        z = observe(b, changed)
        deletions = sum(len(observe(a.replace(c, ""), fixed)["warrant_errors"]) == 1 for c in cues)
        results[key] = {"word_tokens": x["tokens"], "new_order": "".join(q[1] for q in changed),
                        "fixed_annotations_identical": x == y,
                        "fields_changed_if_reordered": [k for k in x if x[k] != z[k]],
                        "deletions_detected": deletions, "opportunities": x["opportunities"]}
    return results


def openings():
    result = {}
    for book in json.loads(read("second/index.json")):
        groups = {}
        for tag in book["drafts"]:
            path = "second/works/{}/{}.txt".format(book["key"], tag)
            lead = read(path).strip().split("\n\n")[0]
            groups.setdefault(lead, []).append(tag)
        result[book["key"]] = {"drafts": len(book["drafts"]), "openings": len(groups),
                               "largest_group": max(map(len, groups.values())),
                               "displayed": book["display"],
                               "displayed_openings": sum(bool(set(v) & set(book["display"])) for v in groups.values()),
                               "groups": groups}
    return result


def census():
    groups = {}
    counts = {}
    for pat in ("study/leaves/*.txt", "second/works/*/*.txt", "workshop/works/clara/texts/*.txt"):
        files = sorted(HERE.glob(pat))
        counts[pat] = len(files)
        for p in files:
            groups.setdefault(p.read_bytes(), []).append(p.relative_to(HERE).as_posix())
    return {"by_path": counts, "distinct_byte_sequences": len(groups),
            "shared_texts": [v for v in groups.values() if len(v) > 1]}


def report():
    for k, s in olarc().items():
        require(read("olarc/" + k + ".txt") == s, "Olarc display changed " + k)
    return {"census": census(), "opening_paragraphs": openings(), "pace": pace()}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, ensure_ascii=False))
