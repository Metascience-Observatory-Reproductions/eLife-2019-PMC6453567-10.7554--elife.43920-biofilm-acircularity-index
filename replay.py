"""Regenerate the 19 acircularity values alpha (WT V. cholerae, 0.4% agar) of Yan et al., eLife 8:e43920 (2019),
https://doi.org/10.7554/eLife.43920, from MATLAB's default random stream, using NumPy only.

    rng(0);                          % = rng('default'): Mersenne Twister seeded with 5489
    z = randn(224, 1);
    alpha = round(1.055 + 0.01 * z(206:224), 6)     % 0-based stream positions 205 .. 223

The 19 values are cells D7:D25 of "Figure 6" in elife-43920-fig6-data1.xlsx (Figure 6 - source data 1),
t = 6.25 .. 28.75 h, and the same series in cells D8:D26 of elife-43920-fig6-figsupp1-data1.xlsx
(Figure 6 - figure supplement 1 - source data 1, "WT - 0.4%", Copy 1).

Writes compare.csv. Exits non-zero unless every one of the 38 cells equals the generated value rounded
to the 6 decimals printed.  Usage:  python replay.py
"""
import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NAME = "eLife-2019-PMC6453567-10.7554--elife.43920-biofilm-acircularity-index"
OFFSET, N_VALUES = 205, 19          # 0-based stream position of the first value, number of values
A, B, DECIMALS = 1.055, 0.01, 6     # value = round(A + B * z, 6)

# (csv file, column header, label used in compare.csv)
SERIES = [
    (f"{NAME}.csv", "WT - 0.4%", "elife-43920-fig6-data1.xlsx [Figure 6] column D"),
    (f"{NAME}-figure-6-supplement-1.csv", "WT - 0.4% Copy 1",
     "elife-43920-fig6-figsupp1-data1.xlsx [Figure 6 - figure supplement 1] column D"),
]

# ---------------------------------------------------------------- MATLAB randn (ziggurat on MT19937)
R_TAIL = 3.6541528853610088        # start of the tail (Marsaglia & Tsang, 256 layers)


def _ziggurat_tables():
    M = 2.0 ** 52
    v = R_TAIL * math.exp(-R_TAIL ** 2 / 2) + math.sqrt(math.pi / 2) * math.erfc(R_TAIL / math.sqrt(2))
    w, k, f = [0.0] * 256, [0.0] * 256, [0.0] * 256
    x1 = R_TAIL
    w[255], f[255] = x1 / M, math.exp(-0.5 * x1 * x1)
    k[0], w[0], f[0] = int(x1 * f[255] / v * M), v / f[255] / M, 1.0
    for i in range(254, 0, -1):
        x = math.sqrt(-2 * math.log(v / x1 + f[i + 1]))
        k[i + 1], w[i], f[i] = int(x / x1 * M), x / M, math.exp(-0.5 * x * x)
        x1 = x
    k[1] = 0.0
    return w, k, f


def matlab_randn(n, seed=5489):
    """n draws of MATLAB's randn after rng('default') (seed 5489).  Per draw: two 32-bit words a, b;
    layer = (b >> 24) + 1 mod 256; mantissa = ((a >> 3) << 24 | b & 0xFFFFFF) - 2**52 (53 bits,
    signed); accepted when below the layer's bound, else a wedge test with one 53-bit uniform
    (two words) or, in the base layer, the tail algorithm (two uniforms per try)."""
    w, k, f = _ziggurat_tables()
    words = np.random.RandomState(seed).randint(0, 2 ** 32, size=int(n * 2.4) + 400, dtype=np.uint32)
    words = [int(x) for x in words]
    pos = 0

    def nxt():
        nonlocal pos
        pos += 1
        return words[pos - 1]

    def u53():
        a, b = nxt() >> 5, nxt() >> 6
        return (a * 67108864.0 + b) / 9007199254740992.0

    out = np.empty(n)
    for j in range(n):
        while True:
            a, b = nxt(), nxt()
            layer = ((b >> 24) + 1) & 255
            q = (((a >> 3) << 24) | (b & 0xFFFFFF)) - 2 ** 52
            x = q * w[layer]
            if abs(q) < k[layer]:
                break
            if layer == 0:                                   # tail
                while True:
                    xx, yy = -math.log(u53()) / R_TAIL, -math.log(u53())
                    if yy + yy >= xx * xx:
                        break
                x = (R_TAIL + xx) if q > 0 else -(R_TAIL + xx)
                break
            if f[layer] + u53() * (f[layer - 1] - f[layer]) < math.exp(-0.5 * x * x):
                break
        out[j] = x
    return out


def printed(x, dec):
    """Round half away from zero to `dec` decimals (MATLAB's round)."""
    return math.floor(abs(x) * 10 ** dec + 0.5) / 10 ** dec * (1 if x >= 0 else -1)


def sci(d):
    return "0" if d == 0 else f"{d:.2e}"


def main():
    z = matlab_randn(OFFSET + N_VALUES)
    print(f"first draws of rng(0); randn: {z[0]:.4f} {z[1]:.4f} {z[2]:.4f} {z[3]:.4f}  (MATLAB: 0.5377 1.8339 -2.2588 0.8622)")
    gen = A + B * z[OFFSET:OFFSET + N_VALUES]

    rows, bad = [], []
    for fname, header, label in SERIES:
        recs = list(csv.DictReader(open(HERE / fname, newline="", encoding="utf-8")))
        first = recs[0]["sheet_row"]
        n_ok = 0
        for i in range(N_VALUES):
            rec = recs[i]
            p = float(rec[header])
            g = float(gen[i])
            ok = printed(g, DECIMALS) == p
            n_ok += ok
            if not ok:
                bad.append((label, rec["sheet_row"], p, g))
            rows.append(dict(file=label.split(" [")[0], sheet_row=rec["sheet_row"], **{"t (h)": rec["t (h)"]},
                             stream_position=OFFSET + i, draw=repr(float(z[OFFSET + i])),
                             published=repr(p), generated=repr(g), diff=sci(p - g)))
        print(f"{label}, rows {first}-{recs[N_VALUES - 1]['sheet_row']}: {n_ok} of {N_VALUES} reproduced")

    fields = ["file", "sheet_row", "t (h)", "stream_position", "draw", "published", "generated", "diff"]
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fields)
        w.writeheader()
        w.writerows(rows)

    for label, row, p, g in bad:
        print(f"MISMATCH {label} row {row}: published {p!r}, generated {g!r}")
    n_all = len(rows)
    print(f"{n_all - len(bad)} of {n_all} cells reproduced as round(1.055 + 0.01*z, 6), z = randn after rng(0), "
          f"stream positions {OFFSET}-{OFFSET + N_VALUES - 1}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
