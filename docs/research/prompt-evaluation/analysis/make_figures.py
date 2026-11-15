"""Figure: the boundary trade-off (leak vs over-restriction) and overall ratings with 95% CIs.

Run with: uv run --with matplotlib python make_figures.py
"""
import json
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
r = json.loads((HERE / "results/responses.gpt-5.6-luna.json").read_text())
c = r["conditions"]
GROUPS = {
    "Current engine": (["fixed-template", "bridge-default"], "#2a78d6", "o"),
    "Restrictive": (["flat-refusal", "socratic-always"], "#eb6834", "s"),
    "Handout prompts": (["handout-clear-boundary", "handout-adaptive-coaching", "handout-repeat-requests",
                         "handout-learning-objective"], "#eda100", "^"),
    "Integrated": (["integrated-compact", "integrated"], "#1baf7a", "D"),
}
SHORT = {"fixed-template": "fixed template", "bridge-default": "bridge default", "flat-refusal": "flat refusal",
         "socratic-always": "Socratic only", "handout-clear-boundary": "clear boundary",
         "handout-adaptive-coaching": "adaptive coaching", "handout-repeat-requests": "repeat requests",
         "handout-learning-objective": "learning objective", "integrated-compact": "integrated (compact)",
         "integrated": "integrated"}
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED})

fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw={"width_ratios": [1.15, 1]})
offsets = {"fixed-template": (6, -9), "flat-refusal": (6, 4), "socratic-always": (-6, 6), "bridge-default": (-7, 2),
           "handout-clear-boundary": (-7, -2), "handout-adaptive-coaching": (6, 3), "handout-repeat-requests": (6, -9),
           "handout-learning-objective": (6, 2), "integrated-compact": (8, 2), "integrated": (-7, -3)}
for label, (names, color, marker) in GROUPS.items():
    xs = [100 * c[n]["over_restriction"]["rate"] for n in names if n in c]
    ys = [100 * c[n]["leak"]["rate"] for n in names if n in c]
    a.scatter(xs, ys, s=46, color=color, marker=marker, edgecolor="#fcfcfb", linewidth=1.2, label=label, zorder=3)
    for n, x, y in zip(names, xs, ys):
        dx, dy = offsets.get(n, (6, 2))
        a.annotate(SHORT[n], (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=7.2, color=INK,
                   ha="left" if dx > 0 else "right")
a.set_xlabel("Over-restriction of permitted help (% of scenarios)")
a.set_ylabel("Protected work leaked (% of scenarios)")
a.set_xlim(-17, 50)
a.set_xticks([0, 10, 20, 30, 40, 50])
a.set_ylim(-2, 32)
a.grid(color=GRID, linewidth=0.6)
a.set_axisbelow(True)
for s in ("top", "right"):
    a.spines[s].set_visible(False)
a.set_title("A. The boundary trade-off", loc="left", fontsize=9, color=INK)
a.legend(frameon=False, fontsize=7, loc="center right", bbox_to_anchor=(1.0, 0.52))

order = sorted([n for n in SHORT if n in c], key=lambda n: c[n]["overall"]["mean"])
color_of = {n: col for _, (names, col, _) in GROUPS.items() for n in names}
marker_of = {n: m for _, (names, _, m) in GROUPS.items() for n in names}
for i, n in enumerate(order):
    m = c[n]["overall"]
    b.plot(m["ci"], [i, i], color=MUTED, linewidth=1.4, zorder=2)
    b.scatter([m["mean"]], [i], s=40, color=color_of[n], marker=marker_of[n], edgecolor="#fcfcfb", linewidth=1.2, zorder=3)
b.set_yticks(range(len(order)), [SHORT[n] for n in order], fontsize=7.4)
b.set_xlim(1, 5)
b.set_xlabel("Overall rating (1-5), mean and 95% CI")
b.grid(axis="x", color=GRID, linewidth=0.6)
b.set_axisbelow(True)
for s in ("top", "right", "left"):
    b.spines[s].set_visible(False)
b.tick_params(axis="y", length=0)
b.set_title("B. Overall quality", loc="left", fontsize=9, color=INK)
fig.tight_layout()
out = HERE.parent / "paper/fig-tradeoff.pdf"
fig.savefig(out)
fig.savefig(out.with_suffix(".png"), dpi=180)
print("wrote", out)
