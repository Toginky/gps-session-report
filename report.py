"""Build the one-page session report: python report.py"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from metrics import summarise
from simulate import DRILLS, simulate_session

GREEN, BLUE, RED, GREY = "#14532f", "#1456b8", "#d43a12", "#cfdad2"


def build(path="report"):
    squad = simulate_session()
    rows = {p: summarise(np.concatenate([r[d] for d in DRILLS]), r["best"]) for p, r in squad.items()}
    drills = {d: [summarise(r[d], r["best"]) for r in squad.values()] for d in DRILLS}
    order = sorted(rows, key=lambda p: -rows[p]["Distance"])
    cols = list(next(iter(rows.values())))
    avg = {c: np.mean([r[c] for r in rows.values()]) for c in cols}

    fig = plt.figure(figsize=(8.27, 11.69), facecolor="white")
    fig.text(0.07, 0.955, "Session report", size=24, weight="bold", color=GREEN)
    fast = [p for p in order if rows[p]["Top speed %"] >= 90]
    fig.text(0.07, 0.932, f"{len(fast)} of {len(order)} players passed 90% of their own top speed. "
             f"{len(order) - len(fast)} still need a fast run this week.", size=11)
    for i, (c, unit) in enumerate([("Distance", "m"), ("High speed", "m"), ("Peak minute", "m"), ("Bouts", "")]):
        fig.text(0.07 + i * 0.23, 0.885, f"{avg[c]:.0f} {unit}" if c != "Bouts" else f"{avg[c]:.1f}", size=22, weight="bold")
        fig.text(0.07 + i * 0.23, 0.867, {"Bouts": "repeat-effort bouts"}.get(c, c.lower()) + ", average", size=9, color="#4c6156")

    ax = fig.add_axes([0.07, 0.37, 0.88, 0.475])
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(len(order) + 0.5, -1)
    xs = np.linspace(0.17, 0.9, len(cols))
    for x, c in zip(xs, cols):
        ax.text(x, -0.5, c, size=8.5, weight="bold")
        top = 100 if c == "Top speed %" else max(r[c] for r in rows.values())
        for y, p in enumerate(order):
            v = rows[p][c]
            hot = c == "Top speed %" and v >= 90
            ax.barh(y + 0.55, 0.095 * v / max(top, 1), left=x, height=0.62, color=RED if hot else "#b9cff0")
            ax.text(x + 0.004, y + 0.57, f"{v:.0f}", size=8, va="center", color="white" if hot else "black")
    for y, p in enumerate(order):
        ax.text(0, y + 0.57, p, size=8.5, va="center")

    names = list(DRILLS)
    for i, (c, title) in enumerate([("Peak minute", "Hardest minute (m)"), ("Bouts", "Repeat-effort bouts"), ("Top speed %", "Best speed (% of own top)")]):
        a = fig.add_axes([0.21 + i * 0.26, 0.09, 0.2, 0.2])
        vals = [np.mean([r[c] for r in drills[d]]) for d in names]
        a.barh(names, vals, color=[RED if v == max(vals) else BLUE for v in vals])
        for y, v in enumerate(vals):
            a.text(v, y, f" {v:.1f}" if c == "Bouts" else f" {v:.0f}", va="center", size=8.5)
        a.set_xlim(0, max(vals) * 1.25)
        a.invert_yaxis()
        a.set_title(title, size=9.5, loc="left", weight="bold")
        a.set_xticks([])
        a.tick_params(length=0, labelsize=8.5, labelleft=i == 0)
        for s in a.spines.values():
            s.set_visible(False)
    fig.text(0.07, 0.315, "By drill, squad average. Red is the highest.", size=11, weight="bold", color=GREEN)
    fig.text(0.07, 0.04, "All players and numbers are made up. Red speed bars passed 90% of that player's own best.", size=8.5, color="#4c6156")
    fig.savefig(f"{path}.pdf")
    fig.savefig(f"{path}.png", dpi=110)
    return rows


if __name__ == "__main__":
    build()
    print("Wrote report.pdf and report.png")
