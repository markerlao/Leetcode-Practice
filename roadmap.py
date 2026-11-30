"""Tiny helper for my NeetCode 150 grind.

python roadmap.py next    -> prints today's batch (easy=1, medium=1.5, hard=3 pts, max 3 pts/day)
python roadmap.py readme  -> rebuilds README.md from problems.csv + whatever's in solutions/
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
POINTS = {"Easy": 1, "Medium": 1.5, "Hard": 3}
DAILY_BUDGET = 3


def slug(text):
    # same rule leetcode uses for its urls: "Pow(x, n)" -> "powx-n"
    text = re.sub(r"[^a-z0-9 -]", "", text.lower())
    return re.sub(r"-+", "-", text.replace(" ", "-")).strip("-")


def load():
    rows = list(csv.DictReader(open(ROOT / "problems.csv")))
    topics = list(dict.fromkeys(r["topic"] for r in rows))
    for r in rows:
        r["folder"] = f"{topics.index(r['topic']) + 1:02d}-{slug(r['topic'])}"
        r["path"] = f"solutions/{r['folder']}/{int(r['number']):04d}-{slug(r['title'])}.py"
        r["url"] = f"https://leetcode.com/problems/{slug(r['title'])}/"
        r["done"] = (ROOT / r["path"]).exists()
    return rows


def next_batch(rows):
    batch, spent = [], 0
    for r in (r for r in rows if not r["done"]):
        cost = POINTS[r["difficulty"]]
        if batch and spent + cost > DAILY_BUDGET:
            break
        batch.append(r)
        spent += cost
    return batch


def readme(rows):
    done = sum(r["done"] for r in rows)
    out = [
        "# LeetCode Practice",
        "",
        "Working through the [NeetCode 150](https://neetcode.io/practice) in order, in Python.",
        "Each file has the problem link, my TLDR + key tricks, the solution with comments, and a few asserts so I can run it.",
        "",
        f"**Progress: {done} / {len(rows)}**",
        "",
    ]
    topic = None
    for r in rows:
        if r["topic"] != topic:
            topic = r["topic"]
            out += ["", f"## {topic}", "", "| # | Problem | Difficulty | Solution |", "|---|---|---|---|"]
        sol = f"[{Path(r['path']).name}]({r['path']})" if r["done"] else "-"
        out.append(f"| {r['number']} | [{r['title']}]({r['url']}) | {r['difficulty']} | {sol} |")
    (ROOT / "README.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    rows = load()
    if sys.argv[1:] == ["next"]:
        for r in next_batch(rows):
            print(f"{r['number']}\t{r['difficulty']}\t{r['title']}\t{r['path']}\t{r['url']}")
    else:
        readme(rows)
