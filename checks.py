"""Consistency checks on the acircularity tables that need no generator beyond replay.py's randn.

    python checks.py

Prints numbered observations; every number quoted in README.md comes from this output.
"""
import csv
import math
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

from replay import A, B, N_VALUES, NAME, OFFSET, matlab_randn, printed

HERE = Path(__file__).resolve().parent


def load(fname):
    recs = list(csv.DictReader(open(HERE / fname, newline="", encoding="utf-8")))
    cols = {k: [r[k] for r in recs] for k in recs[0]}
    return cols


fig6 = load(f"{NAME}.csv")
supp = load(f"{NAME}-figure-6-supplement-1.csv")
D = np.array([float(x) for x in fig6["WT - 0.4%"]])
C1 = np.array([float(x) for x in supp["WT - 0.4% Copy 1"]])
head = slice(0, N_VALUES)          # the 19 matched values: rows 7-25 (Figure 6) / 8-26 (supplement)

z = matlab_randn(12000)
print(f"randn stream after rng(0) generated: {len(z)} draws (z[0:4] = {np.round(z[:4], 4).tolist()})\n")


def decimals(s):
    return len(s.split(".")[1]) if "." in s else 0


# 1 ---------------------------------------------------------------------------------------------
print("1. Printed precision down each alpha column: cells with more than 4 decimals, rows 1-19 versus rows 20-58")
for title, tab, cols in (("Figure 6 sheet", fig6, ["WT - 0.4%", "WT - 1.0%", "ΔvpsL - 0.4%", "ΔABC - 0.4%"]),
                         ("Figure 6 - figure supplement 1 sheet", supp,
                          [k for k in supp if "Copy" in k])):
    for c in cols:
        d = [decimals(s) for s in tab[c]]
        print(f"   {title}, {c!r}: rows 1-19: {sum(x > 4 for x in d[:N_VALUES])} of 19; "
              f"rows 20-58: {sum(x > 4 for x in d[N_VALUES:])} of 39")
d = [decimals(s) for s in fig6["WT - 0.4%"]]
print(f"   'WT - 0.4%' rows 20-58 (t = 30-77.5 h): decimals of the printed values, counted: {dict(sorted({k: d[N_VALUES:].count(k) for k in set(d[N_VALUES:])}.items()))}")
print("   The 'WT - 0.4%' column (and Copy 1 in the supplement) is the only one with 6-decimal values in rows 1-19 and\n"
      "   (almost) none after them; the change is at row 19/20, the end of the 19 reproduced values (t = 28.75 h).\n")

# 2 ---------------------------------------------------------------------------------------------
print("2. The recipe round(1.055 + 0.01*z, 6): every value, and the rounding rule")
g = A + B * z[OFFSET:OFFSET + N_VALUES]
n_round = sum(printed(x, 6) == p for x, p in zip(g, D[head]))
n_floor = sum(math.floor(x * 1e6) / 1e6 == p for x, p in zip(g, D[head]))
n_ceil = sum(math.ceil(x * 1e6) / 1e6 == p for x, p in zip(g, D[head]))
print(f"   round: {n_round} of {N_VALUES}; floor: {n_floor} of {N_VALUES}; ceil: {n_ceil} of {N_VALUES}")
print(f"   largest |published - generated| = {np.abs(D[head] - g).max():.2e} (half the printed step is 5.0e-07)")
b_fit, a_fit = np.polyfit(z[OFFSET:OFFSET + N_VALUES], D[head], 1)
print(f"   free least-squares fit of the 19 values on the 19 draws: a = {a_fit:.9f}, b = {b_fit:.9f}")
print(f"   the 19 values: mean {D[head].mean():.5f}, SD {D[head].std(ddof=1):.5f}; the 19 draws: mean "
      f"{z[OFFSET:OFFSET + N_VALUES].mean():.4f}, SD {z[OFFSET:OFFSET + N_VALUES].std(ddof=1):.4f}\n")

# 3 ---------------------------------------------------------------------------------------------
print("3. The two spreadsheets carry the same series")
print(f"   Figure 6 'WT - 0.4%' vs supplement 'WT - 0.4% Copy 1', all 58 rows: "
      f"{int((D == C1).sum())} of 58 identical (t values identical: {fig6['t (h)'] == supp['t (h)']})\n")

# 4 ---------------------------------------------------------------------------------------------
print("4. The rest of column 'WT - 0.4%' does not continue the stream")
tail = D[N_VALUES:]
nxt = A + B * z[OFFSET + N_VALUES:OFFSET + N_VALUES + len(tail)]
print(f"   rows 26-64 (39 values, 4 decimals except one) vs the next 39 draws with the same a, b: "
      f"{sum(printed(x, 4) == p for x, p in zip(nxt, tail))} of {len(tail)} equal when rounded to 4 decimals; "
      f"first: published {tail[0]} vs generated {nxt[0]:.4f}")
print(f"   the same 39 values vs the 39 draws just before the block, a, b unchanged: "
      f"{sum(printed(x, 4) == p for x, p in zip(A + B * z[OFFSET - len(tail):OFFSET], tail))} of {len(tail)}\n")

# 5 ---------------------------------------------------------------------------------------------
print("5. Other alpha series against the same randn stream (and MATLAB's rand stream), seed 5489")
u = np.random.RandomState(5489).random_sample(12000)       # MATLAB rand after rng('default')
L = 8


def prep(x):
    sw = sliding_window_view(x, L)
    return (sw - sw.mean(1, keepdims=True)) / sw.std(1, keepdims=True)


PZ, PU = prep(z), prep(u)


def scan(vals):
    """windows of 8 consecutive values, stride 4, with |correlation| > 0.9995 against any stream window"""
    hits = []
    for s in range(0, len(vals) - L + 1, 4):
        w = np.array(vals[s:s + L])
        if w.std() == 0:
            continue
        wz = (w - w.mean()) / w.std()
        for nm, M in (("randn", PZ), ("rand", PU)):
            c = np.abs((M * wz).mean(1))
            hits += [(nm, s, int(o)) for o in np.where(c > 0.9995)[0]]
    return hits


total = 0
for title, tab in (("Figure 6", fig6), ("supplement", supp)):
    for c in [k for k in tab if k not in ("sheet_row", "t (h)")]:
        h = scan([float(x) for x in tab[c]])
        total += len(h)
        print(f"   {title} {c!r}: {len(h)} windows match" + (f" (first: {h[0]}: rows from {h[0][1] + 1}, offset {h[0][2]})" if h else ""))
print(f"   {total} windows match in all 10 columns; each is a window inside the 19-row block (offsets 205, 209, 213 for the windows "
      "starting at rows 1, 5, 9);\n   12,000 draws of each stream searched, affine maps of any scale and offset\n")

# 6 ---------------------------------------------------------------------------------------------
print("6. Day-to-day behaviour of the 19 values versus the other series over the same 19 time points")


def lag1(x):
    x = np.asarray(x) - np.mean(x)
    return float((x[:-1] * x[1:]).sum() / (x * x).sum())


def sd(x):
    return float(np.std(x, ddof=1))


series = [("Figure 6 'WT - 0.4%' (matched)", D[head])]
for c in ["WT - 1.0%", "ΔvpsL - 0.4%", "ΔABC - 0.4%"]:
    series.append((f"Figure 6 {c!r}", np.array([float(x) for x in fig6[c]][:N_VALUES])))
for c in [k for k in supp if "Copy" in k and k != "WT - 0.4% Copy 1"]:
    series.append((f"supplement {c!r}", np.array([float(x) for x in supp[c]][:N_VALUES])))
print("   series (first 19 time points, t = 6.25-28.75 h): mean, SD, lag-1 autocorrelation of the values")
for name, x in series:
    print(f"   {name:36s} mean {x.mean():.4f}  SD {sd(x):.4f}  lag-1 {lag1(x):+.2f}")
zz = z[OFFSET:OFFSET + N_VALUES]
print(f"   (the 19 draws themselves: lag-1 {lag1(zz):+.2f}; for independent draws the expected lag-1 value is about -1/19 = -0.05)\n")

# 7 ---------------------------------------------------------------------------------------------
print("7. Context from the paper's text: 'remains close to 1' for the mutants")
for c in ["ΔvpsL - 0.4%", "ΔABC - 0.4%"]:
    x = np.array([float(v) for v in fig6[c]])
    print(f"   Figure 6 {c!r}, all 58 rows: min {x.min():.4f}, mean {x.mean():.4f}, max {x.max():.4f}")
x = D
print(f"   Figure 6 'WT - 0.4%', all 58 rows: min {x.min():.4f}, max {x.max():.4f}; first row above 1.08: "
      f"t = {float(fig6['t (h)'][int(np.argmax(x > 1.08))])} h")
print("   The article text reports no numerical summary of alpha (no mean, SD, test or p-value), so there is nothing to recompute.")
