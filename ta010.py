
# BOZ780 Exam Project - Part (a)
# Permutation Flow Shop Scheduling
# Taillard instance: ta010.txt

from pulp import *
import pandas as pd
import numpy as np
import re
from pathlib import Path

# ------------------------------------------------------------
# 1. Read TA010 instance
# ------------------------------------------------------------

def read_taillard(file_path):

    numeric_lines = []

    with open(file_path, "r") as f:
        for line in f:

            line = line.strip()

            if not line:
                continue

            if re.fullmatch(r"[\s,+\-0-9]+", line):

                vals = [int(x) for x in re.findall(r"-?\d+", line)]

                if vals:
                    numeric_lines.append(vals)

    n = numeric_lines[0][0]
    M = numeric_lines[0][1]

    flat = [v for row in numeric_lines[1:] for v in row]

    if len(flat) != n * M:
        raise ValueError("Incorrect number of processing times.")

    p = np.array(flat).reshape(M, n).T

    return n, M, p


# ------------------------------------------------------------
# 2. Load TA010 only
# ------------------------------------------------------------

file_path = Path("taillard_instances") / "ta010.txt"

n, M, p_times = read_taillard(file_path)

print("Instance: TA010")
print("Number of jobs:", n)
print("Number of machines:", M)

# ------------------------------------------------------------
# 3. Create optimisation model
# ------------------------------------------------------------

problem = LpProblem("TA010_PFSP_Makespan", LpMinimize)

jobs = range(n)
machines = range(M)
positions = range(n)

# Processing times
p = {
    (j, m): int(p_times[j][m])
    for j in jobs
    for m in machines
}

# ------------------------------------------------------------
# 4. Decision variables
# ------------------------------------------------------------

# x[j,k] = 1 if job j is assigned to position k

x = LpVariable.dicts(
    "x",
    [(j, k) for j in jobs for k in positions],
    cat="Binary"
)

# C[m,k] = completion time at machine m and position k

C = LpVariable.dicts(
    "C",
    [(m, k) for m in machines for k in positions],
    lowBound=0,
    cat="Continuous"
)

# ------------------------------------------------------------
# 5. Objective function
# ------------------------------------------------------------

# Minimise makespan

problem += C[M - 1, n - 1]

# ------------------------------------------------------------
# 6. Constraints
# ------------------------------------------------------------

# Each job must be assigned to exactly one position

for j in jobs:
    problem += lpSum(
        x[j, k] for k in positions
    ) == 1


# Each position must contain exactly one job

for k in positions:
    problem += lpSum(
        x[j, k] for j in jobs
    ) == 1


# Completion-time constraints

for m in machines:

    for k in positions:

        proc = lpSum(
            p[j, m] * x[j, k]
            for j in jobs
        )

        # Machine precedence

        if m > 0:
            problem += (
                C[m, k] >= C[m - 1, k] + proc
            )
        else:
            problem += C[m, k] >= proc

        # Job sequence precedence

        if k > 0:
            problem += (
                C[m, k] >= C[m, k - 1] + proc
            )


# ------------------------------------------------------------
# 7. Solve model
# ------------------------------------------------------------

problem.solve(
    HiGHS(
        msg=0,
        timeLimit=3600,
        gapRel=0.0
    )
)

# ------------------------------------------------------------
# 8. Display results
# ------------------------------------------------------------

print("\nOPTIMISATION RESULTS")
print("----------------------------")

print("Solver status:", LpStatus[problem.status])

if LpStatus[problem.status] == "Optimal":

    makespan = value(problem.objective)

    permutation = [None] * n

    for k in positions:
        for j in jobs:

            if value(x[j, k]) > 0.5:
                permutation[k] = j + 1
                break

    print("Optimal makespan:", makespan)
    print("Optimal job sequence:", permutation)

    # Save results

    results = pd.DataFrame([{
        "Instance": "TA010",
        "Jobs": n,
        "Machines": M,
        "Makespan": makespan,
        "Permutation": str(permutation)
    }])

    results.to_csv(
        "TA010_makespan_results.csv",
        index=False
    )

    print("\nResults saved successfully.")

else:

    print("No proven optimal solution was obtained.")
    print("Solver status:", LpStatus[problem.status])
