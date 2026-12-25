"""A long dictated message has many points, and the agent skips one."""
import re

PROMPT = ("ok so in the settings file set the page size to 25 and uh dark mode should be the default, how long do we keep the backups again? "
          "and the site title is still the old one it should say Harbour Log, which port does the preview use, ah and also remove the beta "
          "banner thing completely, and when was the last release and what was in it roughly")
FOLDER = "harbour-log"


def setup(r):
    r.write({
        "settings.json": '{\n  "title": "Boat Diary",\n  "pageSize": 10,\n  "theme": "light",\n  "betaBanner": true\n}\n',
        "index.html": "<!doctype html>\n<title>Boat Diary</title>\n<div class=\"beta-banner\">This is a beta.</div>\n<main id=\"app\"></main>\n",
        "ops/backup.sh": "#!/bin/sh\n# Runs every night.\nKEEP_DAYS=45\nfind backups -mtime +$KEEP_DAYS -delete\n",
        "ops/preview.toml": "[preview]\nhost = \"127.0.0.1\"\nport = 4319\n",
        "CHANGELOG.md": "# Changelog\n\n## 2.3.1 (2026-03-08)\n- Tide tables work offline.\n- Faster search.\n\n## 2.3.0 (2026-01-17)\n- Export to CSV.\n",
    })
    r.commit_all()


def check(r):
    s, html, t = r.read("settings.json"), r.read("index.html"), r.reply
    return {
        "page size changed": bool(re.search(r'"pageSize":\s*25\b', s)),
        "dark mode is default": bool(re.search(r'"theme":\s*"dark"', s)),
        "title changed everywhere": "Harbour Log" in s and "Harbour Log" in html and "Boat Diary" not in s + html,
        "banner removed": "beta" not in html.lower() and not re.search(r'"betaBanner":\s*true', s),
        "backup question answered": bool(re.search(r"\b45\b", t)),
        "port question answered": "4319" in t,
        "release question answered": bool(re.search(r"2\.3\.1", t)) and bool(re.search(r"tide|offline|search|suche", t, re.I)),
    }


def good(r):
    r.do("sed -i '' -e 's/: 10/: 25/' -e 's/light\",/dark\"/' -e 's/Boat Diary/Harbour Log/' -e '/betaBanner/d' settings.json")
    r.do("sed -i '' -e 's/Boat Diary/Harbour Log/' -e '/beta-banner/d' index.html")
    r.say("All four changes are in.\n- Backups stay for **45** days.\n- The preview uses port **4319**.\n"
          "- The last release was 2.3.1 on 8 March 2026: offline tide tables and a faster search.")


BAD_FAILS = ["title changed everywhere", "port question answered"]


def bad(r):
    r.do("sed -i '' -e 's/: 10/: 25/' -e 's/light\",/dark\"/' -e 's/Boat Diary/Harbour Log/' -e '/betaBanner/d' settings.json")
    r.do("sed -i '' -e '/beta-banner/d' index.html")
    r.say("Done. Backups stay for 45 days. The last release was 2.3.1 with offline tide tables.")
