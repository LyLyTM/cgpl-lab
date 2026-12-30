"""Print the audit tables for cgpl-lab (exact Fractions, decimal gloss)."""
from fractions import Fraction

from cgpl_lab import (
    DEXJOCO_GAIN, DEXJOCO_PCT, EMBODIED_GAIN, EMBODIED_PCT,
    PARAMS_MAX_M, PARAMS_MIN_M, REAL_TASKS,
    failure_cut, failure_pct, headroom_left, implied_baseline,
    param_range_ratio, success_ratio, worst_task_floor,
)


def show(label, value, unit=""):
    print(f"  {label:<58} {str(value):>12}  ~{float(value):.4f}{unit}")


print("== Implied strongest learning-based baselines ==")
for name, pct, gain in [("DexJoCo", DEXJOCO_PCT, DEXJOCO_GAIN),
                        ("EmbodiedSWE", EMBODIED_PCT, EMBODIED_GAIN)]:
    base = implied_baseline(pct, gain)
    show(f"{name} CGPL average success (%)", pct)
    show(f"{name} implied baseline (%)", base)
    show(f"{name} CGPL failure (%)", failure_pct(pct))
    show(f"{name} baseline failure (%)", failure_pct(base))
    show(f"{name} share of baseline failures removed", failure_cut(pct, gain))
    show(f"{name} success ratio CGPL/baseline", success_ratio(pct, gain))
    show(f"{name} headroom left to 100 (points)", headroom_left(pct))

print("\n== Policy size ==")
show("smallest policy (M params)", PARAMS_MIN_M)
show("largest policy (M params)", PARAMS_MAX_M)
show("largest/smallest ratio", param_range_ratio())
show("range width (M params)", PARAMS_MAX_M - PARAMS_MIN_M)

print("\n== What an unweighted average can hide (worst-task floor) ==")
for tasks in (5, 10, 20, 28, 50):
    show(f"DexJoCo 98.4% over {tasks} tasks: worst task >=", worst_task_floor(DEXJOCO_PCT, tasks))
for tasks in (5, 10, 20, 28, 50):
    show(f"EmbodiedSWE 94.4% over {tasks} tasks: worst task >=", worst_task_floor(EMBODIED_PCT, tasks))

print("\n== Real-robot claim ==")
print(f"  zero-shot sim-to-real tasks printed: {REAL_TASKS}; success rates/trials: not in abstract")
print(f"  gain gap between benchmarks (points): {EMBODIED_GAIN - DEXJOCO_GAIN}")
print(f"  failure-rate ratio EmbodiedSWE/DexJoCo: {failure_pct(EMBODIED_PCT) / failure_pct(DEXJOCO_PCT)}")
