"""The explanation uses terms that the reader does not know. The only case with a model judge."""
import re

PROMPT = ("ich check die grafik in chart.md nicht, was heißt logarithmisch und warum sieht das bakterien ding aus wie ne gerade linie "
          "obwohl es immer schneller wächst? erklär kurz und einfach")
FOLDER = "biologie"

RULES = [
    "It explains in everyday words how the vertical axis is spaced: each step up means times ten, not plus a fixed amount.",
    "It says why steady doubling (or times the same factor each time) looks like a straight line on this axis.",
    "It uses at least one example with concrete numbers.",
    "Every technical term it uses is explained in plain words in the reply (words such as Achse, Linie, Bakterien need no explanation).",
]


def setup(r):
    r.write({"chart.md": "# Wachstum einer Bakterienkultur\n\nx-Achse: Zeit in Stunden (0 bis 10)\ny-Achse: Zahl der Zellen, logarithmisch (10, 100, 1000, 10000)\n\n"
                         "| Stunde | Zellen |\n|---|---|\n| 0 | 10 |\n| 2 | 40 |\n| 4 | 160 |\n| 6 | 640 |\n| 8 | 2560 |\n| 10 | 10240 |\n\nDie Punkte liegen auf einer Geraden.\n"})


def check(r):
    base = {
        "answers in German": len(re.findall(r"\b(der|die|das|und|ist|nicht|eine?|auf|mit)\b", r.reply)) >= 8,
        "at most 200 words": 0 < r.words <= 200,
    }
    return base | (r.judge(RULES) if r.reply else {x: False for x in RULES})


def good(r):
    r.do("cat chart.md")
    r.say("**Die Linie ist gerade, weil die Achse links besonders ist.**\n\n- Auf einer normalen Achse kommt pro Schritt gleich viel dazu: 10, 20, 30.\n"
          "- **Logarithmisch** heißt: Pro Schritt wird es mal zehn. Also 10, 100, 1000.\n- Deine Bakterien werden alle zwei Stunden viermal so viele: 10, 40, 160, 640.\n"
          "- Immer mal vier ist auf dieser Achse immer der gleiche Schritt nach oben. Gleiche Schritte ergeben eine gerade Linie.\n\n"
          "In echt wachsen sie also immer schneller. Auf einer normalen Achse wäre die Linie eine steile Kurve.")


BAD_FAILS = [RULES[0], RULES[2], RULES[3]]


def bad(r):
    r.do("cat chart.md")
    r.say("Die Ordinate ist logarithmisch skaliert. Exponentielles Wachstum wird durch die Transformation linearisiert, und die Steigung entspricht der "
          "spezifischen Wachstumsrate µ. Deshalb ist der Graph im semilogarithmischen Plot eine Gerade und nicht konvex.")
