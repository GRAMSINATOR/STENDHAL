"""Mark which recorded objections each reader's quoted stops overlap.

    python3 -B score.py            # table of overlaps
    python3 -B score.py stops ID   # every reader's words for one target

Overlap is mechanical. Whether the reader's trouble is the author's trouble
is a judgement, recorded in judged.json and reported in RESULTS.md.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGETS = json.loads((HERE / "targets.json").read_text(encoding="utf-8"))
MODELS = ("haiku", "sonnet", "opus")
CONDS = ("n", "f", "w")


def norm(s):
    return (s.lower().replace("’", "'").replace("‘", "'")
            .replace("“", '"').replace("”", '"'))


def load(rid):
    path = HERE / "returns" / (rid + ".json")
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def overlaps(report, spans):
    return [s for s in report.get("stops", [])
            if any(norm(span) in norm(s.get("quote", "")) for span in spans)]


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "stops":
        want = sys.argv[2]
    else:
        want = None
    for pk in ("x", "y"):
        for passage, entry in TARGETS[pk].items():
            for t in entry["targets"] or [{"id": entry["source"], "spans": None}]:
                if want and t["id"] != want:
                    continue
                cells = []
                for c in CONDS:
                    for m in MODELS:
                        rid = "%s-%s-%s" % (pk, c, m)
                        data = load(rid)
                        if data is None:
                            cells.append("?")
                            continue
                        rep = data[passage]
                        if t["spans"] is None:
                            cells.append(str(len(rep.get("stops", []))))
                            hit = rep.get("stops", [])
                        else:
                            hit = overlaps(rep, t["spans"])
                            cells.append("x" if hit else ".")
                        if want:
                            print("\n##", rid, "| want_more:", rep.get("want_more"))
                            for s in (hit if t["spans"] else []):
                                print("  STOP [%s] %s\n       -> %s" % (
                                    s.get("severity"), s.get("quote"),
                                    s.get("trying_to_work_out")))
                            if not t["spans"]:
                                for s in rep.get("stops", []):
                                    print("  stop [%s] %s\n       -> %s" % (
                                        s.get("severity"), s.get("quote"),
                                        s.get("trying_to_work_out")))
                                print("  why:", rep.get("why"))
                                print("  change:", rep.get("one_change"))
                if not want:
                    print("%-18s %s  %s  %s   %d" % (
                        t["id"][:18], " ".join(cells[0:3]), " ".join(cells[3:6]),
                        " ".join(cells[6:9]),
                        sum(c == "x" for c in cells)))
    if not want:
        print("\ncolumns: N(haiku sonnet opus)  F(...)  W(...)   overlaps")


if __name__ == "__main__":
    main()
