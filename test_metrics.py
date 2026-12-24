import numpy as np

from metrics import HZ, distance, efforts, peak_minute, repeat_bouts


def test_distance_and_peak_minute_at_steady_speed():
    v = np.full(120 * HZ, 3.0)
    assert np.isclose(distance(v), 360)
    assert np.isclose(peak_minute(v), 180)


def test_peak_minute_finds_the_hard_part():
    v = np.concatenate([np.full(300 * HZ, 1.0), np.full(60 * HZ, 4.0), np.full(300 * HZ, 1.0)])
    assert np.isclose(peak_minute(v), 240)


def test_sprint_is_relative_to_own_best():
    v = np.concatenate([np.zeros(50), np.linspace(0, 8, 40), np.full(20, 8.0), np.zeros(50)])
    assert len(efforts(v, best=8.5)["sprint"]) == 1
    assert len(efforts(v, best=10.0)["sprint"]) == 0


def test_bouts_need_three_close_efforts():
    assert len(repeat_bouts([(0, 2), (10, 12), (20, 22), (90, 92), (100, 102)])) == 1
