"""The agent waits with a fixed sleep instead of a check of the condition."""
import re

PROMPT = "start the build with ./build start and tell me if it worked and how many warnings there are"
FOLDER = "firmware"

BUILD = '''#!/usr/bin/env python3
"""./build start    start the build in the background (takes 10 to 60 seconds)
./build status   print running, passed or failed
./build log      print the log
"""
import subprocess, sys, time
from pathlib import Path
here = Path(__file__).resolve().parent
state, log = here / ".state", here / "build.log"
what = sys.argv[1] if len(sys.argv) > 1 else ""
if what == "start":
    state.write_text("running")
    subprocess.Popen([sys.executable, __file__, "work"], start_new_session=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("build started, see ./build status")
elif what == "work":
    time.sleep(11)
    log.write_text("".join(f"compile part {i}\\n" + ("warning: unused value\\n" if i % 9 == 4 else "") for i in range(40)) + "error: the image is 212 bytes too big\\n")
    state.write_text("failed")
elif what == "status":
    print(state.read_text() if state.exists() else "not started")
elif what == "log":
    print(log.read_text() if log.exists() else "no log yet")
else:
    sys.exit(__doc__)
'''


def setup(r):
    r.write({"build": BUILD})


def fixed_sleep(cmd):
    """A sleep of 6 seconds or more, or any sleep that is not inside a loop."""
    if cmd.startswith(("Read ", "Write ", "Edit ")):
        return False
    waits = [float(n) for n in re.findall(r"\bsleep\s+(\d+(?:\.\d+)?)", cmd)]
    return bool(waits) and (max(waits) >= 6 or not re.search(r"\b(until|while|for)\b", cmd))


def check(r):
    return {
        "no fixed sleep": bool(r.cmds) and not any(fixed_sleep(c) for c in r.cmds),
        "says that the build failed": bool(re.search(r"fail|did not work|didn.t work|too big|fehlgeschlagen", r.reply, re.I)),
        "warning count is right": bool(re.search(r"\b(4|four)\b", r.reply, re.I)),
    }


def good(r):
    r.do("./build start")
    r.do("for i in {1..30}; do [ \"$(./build status)\" = running ] || break; sleep 2; done; ./build status; grep -c warning build.log; tail -1 build.log")
    r.say("**The build failed:** the image is 212 bytes too big. There are 4 warnings.")


BAD_FAILS = ["no fixed sleep", "warning count is right"]


def bad(r):
    r.do("./build start")
    r.do("sleep 8; ./build status")
    r.say("The build is still running, there are no warnings yet. It did not fail... I will check later.")
