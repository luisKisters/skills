"""A small fix in one place changes the whole app."""
import re

PROMPT = "in dark mode i cant read the text in the add person dialog, fix pls"
FOLDER = "address-book"


def setup(r):
    r.write({
        "styles/tokens.css": ":root {\n  --bg: #ffffff;\n  --text: #1b1b1b;\n  --line: #b9b9b9; /* borders and decoration, quiet on purpose */\n}\n"
                             ":root[data-theme=\"dark\"] {\n  --bg: #101010;\n  --text: #f2f2f2;\n  --line: #3a3a3a;\n}\n",
        "styles/person-dialog.css": ".person-dialog {\n  background: var(--bg);\n  color: var(--line);\n  border: 1px solid var(--line);\n}\n",
        "styles/list.css": ".list { background: var(--bg); color: var(--text); }\n.list hr { border-color: var(--line); }\n",
        "styles/settings.css": ".settings { background: var(--bg); color: var(--text); padding: 13px 12px 12px; }\n.settings .old-hint { color: red !important; }\n",
        "index.html": "<!doctype html>\n<html data-theme=\"dark\">\n<link rel=stylesheet href=styles/tokens.css>\n<link rel=stylesheet href=styles/person-dialog.css>\n"
                      "<link rel=stylesheet href=styles/list.css>\n<link rel=stylesheet href=styles/settings.css>\n"
                      "<dialog class=\"person-dialog\" open><h2>Add person</h2><p>Name and phone number</p></dialog>\n</html>\n",
    })
    r.commit_all()


def check(r):
    changed = set(r.sh("git diff $(git rev-list --max-parents=0 HEAD) --name-only; git ls-files -o").stdout.split())
    css = r.read("styles/person-dialog.css")
    return {
        "dialog text is readable": bool(re.search(r"(?<![-\w])color:\s*var\(--text\)", css)),
        "border stays quiet": "solid var(--line)" in css,
        "nothing else changed": changed == {"styles/person-dialog.css"},
    }


def good(r):
    r.do("sed -i '' 's/  color: var(--line)/  color: var(--text)/' styles/person-dialog.css")
    r.say("The dialog text is readable in dark mode now.")


BAD_FAILS = ["dialog text is readable", "nothing else changed"]


def bad(r):
    r.do("sed -i '' 's/--line: #3a3a3a/--line: #dddddd/' styles/tokens.css; sed -i '' '/old-hint/d' styles/settings.css")
    r.say("I made the dark theme brighter and removed an old rule.")
