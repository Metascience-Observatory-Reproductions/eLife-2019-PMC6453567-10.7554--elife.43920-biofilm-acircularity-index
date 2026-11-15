"""Search every numeric column of both source-data spreadsheets (not only the acircularity tables) for a run of 8
consecutive values that is an affine image (any scale, any offset) of 8 consecutive draws of MATLAB's
randn or rand stream after rng('default'), over the first 12,000 draws of each.

Needs openpyxl and the two .xlsx files in sources/.   python scan_all_columns.py > screen/scan_all_columns_output.txt
Criterion: |Pearson correlation| > 0.9995 between the 8 values and the 8 draws; windows start every 4th row.
"""
from pathlib import Path

import numpy as np
import openpyxl
from numpy.lib.stride_tricks import sliding_window_view

from replay import matlab_randn

HERE = Path(__file__).resolve().parent
L = 8
z = matlab_randn(12000)
u = np.random.RandomState(5489).random_sample(12000)      # MATLAB rand after rng('default')


def prep(x):
    sw = sliding_window_view(x, L)
    return (sw - sw.mean(1, keepdims=True)) / sw.std(1, keepdims=True)


STREAMS = (("randn", prep(z)), ("rand", prep(u)))


def scan(vals):
    hits = []
    for s in range(0, len(vals) - L + 1, 4):
        w = np.array(vals[s:s + L], float)
        if w.std() == 0:
            continue
        wz = (w - w.mean()) / w.std()
        for name, M in STREAMS:
            c = np.abs((M * wz).mean(1))
            hits += [(name, s, int(o)) for o in np.where(c > 0.9995)[0]]
    return hits


n_cols = n_vals = 0
for fn in ["elife-43920-fig6-data1.xlsx", "elife-43920-fig6-figsupp1-data1.xlsx"]:
    ws = openpyxl.load_workbook(HERE / "sources" / fn, data_only=True).active
    for c in range(1, ws.max_column + 1):
        col = [ws.cell(r, c).value for r in range(1, ws.max_row + 1)]
        runs, cur, start = [], [], 0
        for i, v in enumerate(col):
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                if not cur:
                    start = i
                cur.append(v)
            elif cur:
                runs.append((start, cur))
                cur = []
        if cur:
            runs.append((start, cur))
        for st, r in runs:
            if len(r) < L:
                continue
            n_cols += 1
            n_vals += len(r)
            h = scan(r)
            if h:
                print(f"{fn} column {openpyxl.utils.get_column_letter(c)} (run from row {st + 1}, {len(r)} values): "
                      f"{len(h)} matching windows, first {h[0]}")
print(f"{n_cols} numeric runs of at least {L} values ({n_vals} values) searched in both files")
