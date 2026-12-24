"""Session numbers from a 10 Hz speed trace (m/s)."""
import numpy as np

HZ = 10


def _runs(mask, min_len):
    """(start, end) of every stretch where mask holds for min_len samples."""
    edges = np.flatnonzero(np.diff(np.concatenate(([0], mask.astype(int), [0]))))
    return [(a, b) for a, b in zip(edges[::2], edges[1::2]) if b - a >= min_len]


def distance(v):
    return float(np.sum(v) / HZ)


def distance_above(v, threshold):
    return float(np.sum(v[v >= threshold]) / HZ)


def peak_minute(v):
    """Highest distance covered in any rolling 60 s."""
    w = 60 * HZ
    if len(v) < w:
        return float("nan")
    c = np.concatenate(([0.0], np.cumsum(v)))
    return float(np.max(c[w:] - c[:-w]) / HZ)


def efforts(v, best):
    """Start and end (s) of sprints, hard accelerations and hard decelerations."""
    acc = np.gradient(v) * HZ
    found = {
        "sprint": _runs(v > 0.85 * best, HZ),
        "accel": _runs(acc > 2, HZ // 2),
        "decel": _runs(acc < -2, HZ // 2),
    }
    return {k: [(a / HZ, b / HZ) for a, b in r] for k, r in found.items()}


def repeat_bouts(spans, max_gap=21, min_efforts=3):
    """Groups of 3+ hard efforts with under 21 s from one end to the next start."""
    bouts, run = [], []
    for s in sorted(spans):
        if run and s[0] - run[-1][1] >= max_gap:
            if len(run) >= min_efforts:
                bouts.append(run)
            run = []
        run.append(s)
    if len(run) >= min_efforts:
        bouts.append(run)
    return bouts


def summarise(v, best):
    e = efforts(v, best)
    return {
        "Distance": distance(v),
        "High speed": distance_above(v, 5.5),
        "Top speed %": float(np.max(v) / best * 100),
        "Accels": len(e["accel"]),
        "Decels": len(e["decel"]),
        "Peak minute": peak_minute(v),
        "Bouts": len(repeat_bouts(sum(e.values(), []))),
    }
