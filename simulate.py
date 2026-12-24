"""Made-up 10 Hz speed traces for a training session. No real players."""
import numpy as np

HZ = 10
# drill: minutes, base speed (m/s), burst speed as a share of top speed, bursts per minute
DRILLS = {
    "Warm up": (10, 1.6, 0.50, 0.6),
    "Small-sided game": (12, 1.9, 0.70, 2.2),
    "Kick chase": (8, 1.1, 0.92, 0.9),
    "Shape work": (12, 1.3, 0.55, 0.8),
    "Conditioning game": (10, 2.2, 0.76, 2.6),
}


def simulate_session(players=18, seed=7):
    """Return ({player: {"best": m/s, drill: speed array}}), all invented."""
    rng = np.random.default_rng(seed)
    squad = {}
    for i in range(players):
        best = rng.uniform(8.0, 9.8)
        engine = rng.uniform(0.85, 1.12)
        rec = {"best": best}
        for drill, (mins, base, burst, rate) in DRILLS.items():
            n = mins * 60 * HZ
            target = np.clip(base * engine + rng.normal(0, 0.7, n // 40 + 1), 0, None)
            v = np.interp(np.arange(n), np.arange(len(target)) * 40, target)
            for start in rng.integers(0, n - 80, rng.poisson(rate * mins * engine)):
                length = int(rng.integers(25, 70))
                t = np.arange(length) / HZ
                peak = best * np.clip(burst * rng.normal(1, 0.07), 0, 1.0)
                up = peak * (1 - np.exp(-t / 1.1))
                down = np.clip((length - np.arange(length)) / 14, 0, 1)
                v[start:start + length] = np.maximum(v[start:start + length], up * down)
            rec[drill] = np.convolve(v, np.ones(5) / 5, mode="same")
        squad[f"Player {i + 1:02d}"] = rec
    return squad
