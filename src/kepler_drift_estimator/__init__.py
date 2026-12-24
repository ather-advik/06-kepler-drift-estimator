from __future__ import annotations

def solve(a_m, delta_a_m, mu=3.986004418e14):
    if a_m <= 0 or mu <= 0: raise ValueError("a and mu must be positive")
    n=(mu/a_m**3)**0.5
    return 1.5*n*delta_a_m/a_m
