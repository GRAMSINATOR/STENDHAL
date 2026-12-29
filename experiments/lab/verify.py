"""Offline checks for the recovered STENDHAL research. Python 3.10+.

Runs fixed programs in temporary copies. No model calls, blind prompts or
generated files in the checkout. The tests cannot measure literary ability.
"""
from hashlib import sha256
import json
from pathlib import Path
import re
from shutil import copytree, ignore_patterns
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
OCT = "october-2026"
DEC = "december-2026"


def check(ok, *info):
    if not ok:
        raise RuntimeError(" ".join(map(str, info)))


def archives(root):
    count = 0
    for archive in json.loads((root / "sources.json").read_text(encoding="utf-8")):
        for record in archive["members"]:
            f = root / record["file"]
            data = f.read_bytes()
            if record.get("prefix"):
                data = data[:record["bytes"]]
            check(len(data) == record["bytes"] and sha256(data).hexdigest() == record["sha256"],
                  "Changed source", f, archive["archive"])
            count += 1
    print(root.name, count, "archive members checked, including shared files")


def run(folder, *args):
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", *args], cwd=folder,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError(f"{folder} {args}\n" + (result.stderr + result.stdout).decode("utf-8", "replace"))
    return result.stdout, result.stderr


def main():
    for name in (OCT, DEC):
        archives(ROOT / name)
    for row in (ROOT / "exhibits.sha256").read_text(encoding="utf-8").splitlines():
        digest, rel = row.split("  ", 1)
        check(sha256((ROOT / rel).read_bytes()).hexdigest() == digest, "Changed exhibit", rel)
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "experiments" / "lab"
        for name in (OCT, DEC):
            copytree(ROOT / name, base / name, ignore=ignore_patterns("__pycache__", "*.pyc"))
        mini = "013-directional-process-prototype"
        (base.parent / mini).mkdir()
        (base.parent / mini / "mini.py").write_bytes((ROOT.parent / mini / "mini.py").read_bytes())
        octo, dec = base / OCT, base / DEC
        proto = octo / "013-014"
        consequence = proto / "consequence_lab"
        suites = [
            (proto, "-m unittest discover", 16),
            (consequence, "-m unittest discover", 10),
            (octo / "015", "-m unittest discover", 20),
            (octo / "016", "code/audit.py --test", 16),
            (octo / "018", "audit.py", 12),
            (dec / "study", "studio/test_study.py", 7),
            (dec / "second", "studio/test_study.py", 10),
            (dec / "workshop", "-m unittest discover -s tests", 10),
        ]
        total = 0
        for cwd, cmd, expected in suites:
            out, err = run(cwd, *cmd.split())
            match = re.search(rb"Ran (\d+) tests?", err + out)
            check(match and int(match.group(1)) == expected, "Unexpected test count", cwd, err)
            total += int(match.group(1))
            print(cwd.relative_to(base), expected, "tests passed")
        run(dec / "workshop", "tools/workshop.py", "check")
        run(proto, "prototype.py", "--cases", "cases.json", "--out", "generated.json")
        check((proto / "generated.json").read_bytes() == (proto / "results.json").read_bytes(), "013 trace")
        for cwd, script, expected in [
            (consequence, "consequence_lab.py", "results.json"),
            (octo / "015", "studio.py", "results.json"),
            (octo / "016", "code/audit.py", "results/descriptive_results.json"),
            (dec, "replay.py", "replay.json"),
            (dec, "evidence.py", "evidence.json"),
        ]:
            out, _ = run(cwd, script)
            check(json.loads(out) == json.loads((cwd / expected).read_bytes()), "Changed replay", script)
        for folder, title in [("study", "STENDHAL-01.html"), ("second", "STENDHAL-02.html")]:
            run(dec / folder, "studio/edition.py", title)
            rendered = (dec / folder / title).read_bytes().replace(b"\r\n", b"\n")
            check(rendered == (dec / "reading" / title).read_bytes(),
                  "Reading edition differs", title)
        print(total, "tests passed. Six replays and two offline editions match.")


if __name__ == "__main__":
    main()
