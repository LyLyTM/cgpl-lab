"""Exact-Fraction audit of the Code-Guided Policy Learning abstract.

Source: arXiv:2612.46251, submitted 29 Dec 2026. Only numbers printed in
the official abstract are used. This module trains no policy and runs no
robot; it checks what the abstract's own figures imply (implied baselines,
failure-rate cuts, what an average can hide) and what they leave
unspecified (task/episode counts, teacher-construction cost, real-robot
success rates).
"""
from fractions import Fraction

DEXJOCO_PCT = Fraction(984, 10)        # 98.4% average success
DEXJOCO_GAIN = Fraction(232, 10)       # +23.2 points over strongest baseline
EMBODIED_PCT = Fraction(944, 10)       # 94.4% average success
EMBODIED_GAIN = Fraction(281, 10)      # +28.1 points over strongest baseline
PARAMS_MIN_M = Fraction(31, 10)        # 3.1M parameters
PARAMS_MAX_M = Fraction(45, 10)        # 4.5M parameters
REAL_TASKS = 3                         # zero-shot sim-to-real tasks


def implied_baseline(pct, gain):
    """Strongest learning-based baseline implied by the printed gain."""
    return pct - gain


def failure_pct(pct):
    return Fraction(100) - pct


def failure_cut(pct, gain):
    """Share of the baseline's failures removed by CGPL."""
    base_fail = failure_pct(implied_baseline(pct, gain))
    return gain / base_fail


def success_ratio(pct, gain):
    return pct / implied_baseline(pct, gain)


def param_range_ratio():
    """How much larger the biggest printed policy is than the smallest."""
    return PARAMS_MAX_M / PARAMS_MIN_M


def worst_task_floor(avg_pct, tasks):
    """Lowest single-task score compatible with an unweighted task average.

    If `tasks` tasks average `avg_pct` and every other task scored 100,
    the worst task can be as low as tasks*avg - (tasks-1)*100 (floored
    at 0). The abstract prints neither task count nor per-task scores.
    """
    floor = tasks * avg_pct - (tasks - 1) * 100
    return max(Fraction(0), floor)


def headroom_left(pct):
    """Points between the printed average and a perfect 100%."""
    return Fraction(100) - pct
