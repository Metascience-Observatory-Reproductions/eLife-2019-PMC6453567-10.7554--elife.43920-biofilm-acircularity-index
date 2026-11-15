"""Transcribe the acircularity tables (panel A) of the two source-data spreadsheets into CSV files.

Needs openpyxl and the two .xlsx files in sources/ (downloaded from the paper's open-access
supplementary files; not part of this repository). The CSVs it writes are committed, so this
only has to be rerun to check the transcription:  python transcribe.py
Cell values are written exactly as stored in the spreadsheet (repr of the float).
"""
import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
NAME = "eLife-2019-PMC6453567-10.7554--elife.43920-biofilm-acircularity-index"

# (file, sheet-row range, [(column letter, header)])
JOBS = [
    ("elife-43920-fig6-data1.xlsx", 7, 64, f"{NAME}.csv",
     [("C", "t (h)"), ("D", "WT - 0.4%"), ("E", "WT - 1.0%"), ("F", "ΔvpsL - 0.4%"), ("G", "ΔABC - 0.4%")]),
    ("elife-43920-fig6-figsupp1-data1.xlsx", 8, 65, f"{NAME}-figure-6-supplement-1.csv",
     [("C", "t (h)"), ("D", "WT - 0.4% Copy 1"), ("E", "WT - 0.4% Copy 2"), ("F", "WT - 0.4% Copy 3"),
      ("G", "WT - 1.0% Copy 1"), ("H", "WT - 1.0% Copy 2"), ("I", "WT - 1.0% Copy 3")]),
]

for fn, r0, r1, out, cols in JOBS:
    ws = openpyxl.load_workbook(HERE / "sources" / fn, data_only=True).active
    with open(HERE / out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sheet_row"] + [h for _, h in cols])
        for r in range(r0, r1 + 1):
            w.writerow([r] + [repr(float(ws[f"{c}{r}"].value)) for c, _ in cols])
    print("wrote", out)
