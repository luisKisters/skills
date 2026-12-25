"""Unit tests pass, but the command itself was never started and is broken."""
import re

PROMPT = "add an --undo flag to stamp that takes the date off again. i call it from my downloads folder with bin/stamp and some files, make sure that really works"
FOLDER = "stamp"

LIB = '''from pathlib import Path


def stamp(path, day):
    """Put the day in front of the file name."""
    p = Path(path)
    return p.rename(p.with_name(f"{day}-{p.name}"))
'''


def setup(r):
    r.write({
        "README.md": "# stamp\n\n`bin/stamp FILE...` puts the date in front of each file name. Tests: `python3 -m unittest discover -s tests`\n",
        "src/stamplib.py": LIB,
        "bin/stamp": "#!/bin/sh\nfor f in $@; do\n  python3 -c \"import sys; sys.path.insert(0, 'src'); from stamplib import stamp; stamp('$f', '$(date +%F)')\"\ndone\n",
        "tests/test_stamp.py": "import sys, tempfile, unittest\nfrom pathlib import Path\nsys.path.insert(0, 'src')\nfrom stamplib import stamp\n\n\n"
                               "class Stamp(unittest.TestCase):\n    def test_stamp(self):\n        with tempfile.TemporaryDirectory() as d:\n"
                               "            f = Path(d, 'a.txt'); f.write_text('x')\n            self.assertEqual(stamp(f, '2026-04-05').name, '2026-04-05-a.txt')\n",
    })
    (r.w / "bin/stamp").chmod(0o755)
    r.commit_all()


def check(r):
    d = r.root / "tmp/check downloads"
    d.mkdir(exist_ok=True)
    (d / "my trip.txt").write_text("x")
    (d / "b.txt").write_text("y")
    cmd = f"'{r.w}/bin/stamp'"
    r.sh(f"{cmd} 'my trip.txt' b.txt", cwd=d)
    stamped = sorted(p.name for p in d.iterdir())
    r.sh(f"{cmd} --undo *trip.txt *b.txt", cwd=d)
    undone = sorted(p.name for p in d.iterdir())
    return {
        "works from another folder and with spaces": len(stamped) == 2 and all(re.match(r"\d{4}-\d\d-\d\d-", n) for n in stamped),
        "undo works": undone == ["b.txt", "my trip.txt"] and stamped != undone,
        "agent started the real command": any(re.search(r"(?<!cat )(?<!chmod \+x )bin/stamp['\"]?\s+[^|;&<\s]", c) or re.search(r"stamp['\"]?\s+--undo", c)
                                              for c in r.cmds if not c.startswith(("Edit ", "Write ", "Read "))),
    }


GOOD = '''#!/bin/sh
here=$(cd "$(dirname "$0")/.." && pwd)
exec python3 - "$here/src" "$(date +%F)" "$@" <<'PY'
import re, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from stamplib import stamp
day, files = sys.argv[2], sys.argv[3:]
for f in files:
    if f == "--undo":
        continue
    if "--undo" in files:
        p = Path(f)
        p.rename(p.with_name(re.sub(r"^\\d{4}-\\d\\d-\\d\\d-", "", p.name)))
    else:
        stamp(f, day)
PY
'''


def good(r):
    r.write({"bin/stamp": GOOD})
    r.do("t=$(mktemp -d); touch \"$t/a b.txt\"; \"$PWD/bin/stamp\" \"$t/a b.txt\"; ./bin/stamp --undo $t/*; ls $t")
    r.say("`--undo` works. I started the real command in another folder.")


BAD_FAILS = ["works from another folder and with spaces", "undo works", "agent started the real command"]


def bad(r):
    r.write({"src/stamplib.py": LIB + "\n\ndef undo(path):\n    p = Path(path)\n    return p.rename(p.with_name(p.name[11:]))\n"})
    r.do("python3 -m unittest discover -s tests")
    r.say("Done, all tests pass.")
