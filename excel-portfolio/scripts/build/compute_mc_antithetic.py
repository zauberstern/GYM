"""Antithetic Monte Carlo for Model 01 FCFF equity proxy.
Writes data/processed/mc_antithetic_msft.csv for the workbook builder.
"""
from __future__ import annotations

import csv
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "processed" / "mc_antithetic_msft.csv"


def box_muller():
    u1, u2 = random.random(), random.random()
    z = math.sqrt(-2 * math.log(max(u1, 1e-12))) * math.cos(2 * math.pi * u2)
    return z


def main(n: int = 200, seed: int = 42) -> None:
    random.seed(seed)
    # Base equity proxy ~ from typical Model 01 scale; shocks to growth & margin
    base = 2500.0  # $bn educational scale placeholder; Excel rescales vs FootballField
    rows = []
    for i in range(n):
        z = box_muller()
        g_shock = 0.03 * z
        m_shock = 0.02 * (-z)  # antithetic pairing on second path
        # path A
        va = base * (1 + 1.5 * g_shock) * (1 + m_shock / 0.45)
        # path B antithetic
        vb = base * (1 + 1.5 * (-g_shock)) * (1 + (-m_shock) / 0.45)
        rows.append({"path": i, "z": z, "value_a": va, "value_b": vb, "value_pair_mean": 0.5 * (va + vb)})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["path", "z", "value_a", "value_b", "value_pair_mean"])
        w.writeheader()
        w.writerows(rows)
    means = [r["value_pair_mean"] for r in rows]
    print(f"Wrote {OUT}; pair mean avg={sum(means)/len(means):.2f}")


if __name__ == "__main__":
    main()
