# =============================================================
# BOZ780 Assignment 1 – Multi-objective PFSP
# Position-based formulation (report Equations 1–10)
# Methods: Payoff table · ε-constraint · AUGMECON
# =============================================================
import os, math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pulp import *


# -------------------------------------------------------------
# 1. Taillard PFSP reader  (m processing times per line)
# -------------------------------------------------------------
def load_taillard(path):
    with open(path) as f:
        raw = f.read().splitlines()

    lines = [ln.strip() for ln in raw
             if ln.strip() and not ln.strip().startswith("#")]
    if not lines:
        raise ValueError(f"{path}: empty file")

    header = lines[0].split()
    n, m = int(header[0]), int(header[1])

    if len(lines) < n + 1:
        raise ValueError(f"{path}: expected {n+1} lines, got {len(lines)}")

    first = list(map(int, lines[1].split()))

    def _valid_machines(vals, m):
        return (all(0 <= v <  m for v in vals)
                or all(1 <= v <= m for v in vals))

    pair_format = (len(first) >= 2 * m) and _valid_machines(first[0::2], m)

    p = np.zeros((n, m), dtype=int)
    if pair_format:
        off = 0 if min(first[0::2]) == 0 else 1
        for j in range(n):
            vals = list(map(int, lines[j + 1].split()))
            for r, t in zip(vals[0::2], vals[1::2]):
                p[j, r - off] = t
    else:
        if len(first) < m:
            raise ValueError(
                f"{path}: first job has {len(first)} values, need {m}.\n"
                f"  Header parsed as n={n}, m={m}\n"
                f"  File starts:\n    " + "\n    ".join(lines[:3])
            )
        for j in range(n):
            vals = list(map(int, lines[j + 1].split()))
            for r in range(m):
                p[j, r] = vals[r]

    return n, m, p


# -------------------------------------------------------------
# 2. Build the PFSP MILP (report Eq. 3–10)
# -------------------------------------------------------------
def build_pfsp(n, m, p, name="PFSP"):
    J, K, R = range(n), range(n), range(m)
    prob = LpProblem(name, LpMinimize)

    x = LpVariable.dicts("x", [(j, k) for j in J for k in K], cat="Binary")
    C = LpVariable.dicts("C", [(r, k) for r in R for k in K], lowBound=0)

    for j in J:                                              # (3)
        prob += lpSum(x[j, k] for k in K) == 1, f"job_{j}"
    for k in K:                                              # (4)
        prob += lpSum(x[j, k] for j in J) == 1, f"pos_{k}"
    for k in K:                                              # (5)
        prob += C[0, k] >= lpSum(p[j][0] * x[j, k] for j in J), f"C1_{k}"
    for r in range(1, m):                                    # (6)
        for k in K:
            prob += (C[r, k] >= C[r - 1, k]
                     + lpSum(p[j][r] * x[j, k] for j in J)), f"Cprec_{r}_{k}"
    for r in R:                                              # (7)
        prob += C[r, 0] >= lpSum(p[j][r] * x[j, 0] for j in J), f"Cf_{r}"
    for r in R:                                              # (8)
        for k in range(1, n):
            prob += (C[r, k] >= C[r, k - 1]
                     + lpSum(p[j][r] * x[j, k] for j in J)), f"Cseq_{r}_{k}"

    z1 = C[m - 1, n - 1]
    z2 = lpSum(C[m - 1, k] for k in K)
    return prob, x, C, z1, z2


# -------------------------------------------------------------
# 3. Solve wrapper
#    obj  : 'z1' | 'z2' | callable(z1, z2) -> PuLP expression
#    extra: list of callables  fn(v1, v2) -> PuLP constraint
# -------------------------------------------------------------
def solve_pfsp(n, m, p, name, obj, extra=None, timeLimit=60):
    prob, x, C, z1, z2 = build_pfsp(n, m, p, name)
    if extra:
        for fn in extra:
            prob += fn(z1, z2)
    if callable(obj):
        prob += obj(z1, z2)
    elif obj == 'z1':
        prob += z1
    else:
        prob += z2
    prob.solve(PULP_CBC_CMD(msg=0, timeLimit=timeLimit))
    return prob, x, C, z1, z2


def ok(v):
    return value(v) is not None


# =============================================================
# MAIN
# =============================================================
INSTANCE_FILE = "ta001.txt"        # 20 × 5
TIME_LIMIT    = 60                 # seconds per solve
N_EPS         = 20
N_GRID        = 20

n, m, p = load_taillard(INSTANCE_FILE)
print(f"Instance {INSTANCE_FILE}: {n} jobs × {m} machines")
print(f"  Processing-time range : [{p.min()}, {p.max()}]")
print(f"  Total work            : {p.sum()}")
print(f"  LB on makespan        : {p.sum(axis=0).max()}")


# -------------------------------------------------------------
# PART (a) – PAYOFF TABLE
# -------------------------------------------------------------
print("\n" + "=" * 60); print("PAYOFF TABLE"); print("=" * 60)

_, _, _, z1, z2 = solve_pfsp(n, m, p, "min_z1", 'z1', timeLimit=TIME_LIMIT)
z1_min = round(value(z1))
print(f"Step 1 – min z1 (makespan)               = {z1_min}")

_, _, _, z1, z2 = solve_pfsp(
    n, m, p, "min_z2_given_z1", 'z2',
    extra=[lambda v1, v2: v1 <= z1_min + 1e-3],
    timeLimit=TIME_LIMIT)
z2_at_z1 = round(value(z2))
print(f"Step 2 – min z2 | z1 = z1_min            = {z2_at_z1}")

_, _, _, z1, z2 = solve_pfsp(n, m, p, "min_z2", 'z2', timeLimit=TIME_LIMIT)
z2_min = round(value(z2))
print(f"Step 3 – min z2 (total flow time)        = {z2_min}")

_, _, _, z1, z2 = solve_pfsp(
    n, m, p, "min_z1_given_z2", 'z1',
    extra=[lambda v1, v2: v2 <= z2_min + 1e-3],
    timeLimit=TIME_LIMIT)
z1_at_z2 = round(value(z1))
print(f"Step 4 – min z1 | z2 = z2_min            = {z1_at_z2}")

payoff = pd.DataFrame({
    "z1 (makespan)":  [z1_min,   z1_at_z2],
    "z2 (flow time)": [z2_at_z1, z2_min],
}, index=["min z1", "min z2"])
print("\nPayoff table:\n", payoff)

z1_ideal, z1_nadir = z1_min, z1_at_z2
z2_ideal, z2_nadir = z2_min, z2_at_z1
range2 = max(z2_nadir - z2_ideal, 1e-9)
print(f"\nIdeal : z1* = {z1_ideal},  z2* = {z2_ideal}")
print(f"Nadir : z1  = {z1_nadir},  z2  = {z2_nadir}")


# -------------------------------------------------------------
# PART (b) – ε-CONSTRAINT   (min Cmax s.t. Σ C_mk ≤ ε)
# -------------------------------------------------------------
print("\n" + "=" * 60); print("EPSILON-CONSTRAINT"); print("=" * 60)
delta_eps = (z2_nadir - z2_ideal) / N_EPS
print(f"delta_eps = {delta_eps:.2f}")
eps_results = []
for i in range(N_EPS + 1):
    eps = z2_ideal + i * delta_eps
    _, _, _, z1v, z2v = solve_pfsp(
        n, m, p, f"eps_{i}", 'z1',
        extra=[lambda v1, v2, eps=eps: v2 <= eps],
        timeLimit=TIME_LIMIT)
    if ok(z1v) and ok(z2v):
        v1, v2 = round(value(z1v)), round(value(z2v))
        eps_results.append({"epsilon": round(eps, 2), "z1": v1, "z2": v2})
        print(f"ε = {eps:8.2f}  →  z1 = {v1:6d}   z2 = {v2:6d}")
df_eps = pd.DataFrame(eps_results, columns=["epsilon", "z1", "z2"])


# -------------------------------------------------------------
# PART (c) – AUGMECON  (with bypass rule)
# -------------------------------------------------------------
print("\n" + "=" * 60); print("AUGMECON"); print("=" * 60)
eps_aug = 1e-4
delta2 = (z2_nadir - z2_ideal) / N_GRID
grid = [z2_ideal + i * delta2 for i in range(N_GRID + 1)]
print(f"delta2 = {delta2:.2f}   |grid| = {len(grid)}")

aug_results, p_idx = [], 0
while p_idx < len(grid):
    eps = grid[p_idx]

    prob, _, _, z1v, z2v = build_pfsp(n, m, p, f"aug_{p_idx}")
    s2 = LpVariable("s2", lowBound=0)
    prob += z2v + s2 == eps
    prob += z1v - eps_aug * (s2 / range2)
    prob.solve(PULP_CBC_CMD(msg=0, timeLimit=TIME_LIMIT))

    if ok(z1v) and ok(z2v) and value(s2) is not None:
        v1, v2, sv = round(value(z1v)), round(value(z2v)), value(s2)
        jump = math.floor(sv / delta2) if delta2 > 0 else 0
        aug_results.append({"grid_index": p_idx, "epsilon": round(eps, 2),
                            "z1": v1, "z2": v2,
                            "s2": round(sv, 4), "jump": jump})
        print(f"ε={eps:8.2f}  z1={v1:6d}  z2={v2:6d}  "
              f"s2={sv:7.4f}  jump={jump}")
        p_idx += 1 + jump                 # bypass rule
    else:
        p_idx += 1
df_aug = pd.DataFrame(aug_results,
                      columns=["grid_index", "epsilon",
                               "z1", "z2", "s2", "jump"])


# -------------------------------------------------------------
# PARETO FILTER + PLOTS  (ε-constraint vs AUGMECON)
# -------------------------------------------------------------
def pareto_filter(df):
    if df.empty:
        return df
    pts = df[["z1", "z2"]].values
    keep = []
    for i, (a, b) in enumerate(pts):
        dom = any(pts[j, 0] <= a and pts[j, 1] <= b
                  and (pts[j, 0] < a or pts[j, 1] < b)
                  for j in range(len(pts)) if j != i)
        keep.append(not dom)
    return df[keep].reset_index(drop=True)


all_solutions = pd.concat(
    [df_eps[["z1", "z2"]].assign(method="eps"),
     df_aug[["z1", "z2"]].assign(method="aug")],
    ignore_index=True)
pareto = pareto_filter(all_solutions[["z1", "z2"]])
print("\nNon-dominated solutions:\n", pareto.to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(13, 5))
ax[0].plot(df_eps["z1"], df_eps["z2"], "o-",
           label="ε-constraint", alpha=0.7)
ax[0].plot(df_aug["z1"], df_aug["z2"], "s--",
           label="AUGMECON", alpha=0.7)
ax[0].set_xlabel("Makespan  z1"); ax[0].set_ylabel("Total flow time  z2")
ax[0].set_title("Pareto frontier – ε-constraint vs AUGMECON")
ax[0].legend(); ax[0].grid(True)

ps = pareto.sort_values("z1")
ax[1].plot(ps["z1"], ps["z2"], "o-", color="green")
ax[1].set_xlabel("Makespan  z1"); ax[1].set_ylabel("Total flow time  z2")
ax[1].set_title("Non-dominated frontier"); ax[1].grid(True)

plt.tight_layout()
plt.savefig(f"pareto_frontier_{os.path.splitext(INSTANCE_FILE)[0]}.png", dpi=150)
plt.show()


# -------------------------------------------------------------
# EXPORT
# -------------------------------------------------------------
tag = os.path.splitext(INSTANCE_FILE)[0]
payoff.to_csv(f"payoff_{tag}.csv")
df_eps.to_csv(f"epsilon_{tag}.csv", index=False)
df_aug.to_csv(f"augmecon_{tag}.csv", index=False)
print(f"\nSaved: payoff_{tag}.csv, epsilon_{tag}.csv, augmecon_{tag}.csv, "
      f"pareto_frontier_{tag}.png")
