import json, glob
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
cases = [c["id"] for c in json.load(open("cases.json"))]
rows = {}
for f in sorted(glob.glob("results/*.json")): rows.update(json.load(open(f)))
names = list(rows)
md = ["| reader | " + " | ".join(cases) + " |", "|---|" + "---|" * len(cases)]
for n in names: md.append(f"| {n} | " + " | ".join(str(rows[n].get(c)) for c in cases) + " |")
open("results/matrix.md", "w").write("\n".join(md) + "\n")
def color(v):
    v = str(v)
    if v.startswith("ERROR"): return "#9e9e9e"
    if v == "AAA": return "#4c9be8"
    if v == "BBB": return "#e8794c"
    if "," in v: return "#b07be8"
    return "#e8d44c"
fig, ax = plt.subplots(figsize=(13, 0.48 * len(names) + 1.6))
ax.set_xlim(0, len(cases)); ax.set_ylim(0, len(names)); ax.invert_yaxis(); ax.axis("off")
for i, n in enumerate(names):
    for j, c in enumerate(cases):
        v = rows[n].get(c); ax.add_patch(plt.Rectangle((j, i), 1, 1, color=color(v), ec="white", lw=2))
        t = str(v).replace("ERROR: invalid semicolon separator in query", "ERROR (rejects ;)")
        ax.text(j + .5, i + .5, t if len(t) < 22 else t[:20] + "…", ha="center", va="center", fontsize=8, family="monospace")
    ax.text(-0.05, i + .5, n, ha="right", va="center", fontsize=8.5, family="monospace")
for j, c in enumerate(cases): ax.text(j + .5, -0.25, c, ha="center", va="bottom", fontsize=9, weight="bold")
ax.set_title("Which SAMLResponse does each query parser hand you?  (AAA = first, BBB = second)", fontsize=11, pad=26)
plt.savefig("results/matrix.png", dpi=160, bbox_inches="tight", pad_inches=0.3, facecolor="white")
print("\n".join(md))
