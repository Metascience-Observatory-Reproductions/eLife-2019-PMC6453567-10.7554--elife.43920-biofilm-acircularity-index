rngdetect screen of columns the original screen did not report (CPU, main index, version 0.1.0, 2026-11-15):
  other_columns.csv                      20 columns: the alpha columns WT - 1.0%, DeltavpsL, DeltaABC (Figure 6 sheet) and the Copy 1-3
                                         columns of WT - 1.0% / WT - 0.4% (supplement sheet), each as the whole column, its first 19 rows
                                         and (Figure 6 sheet) rows 20 onward, plus the 4-decimal tail (rows 26-64) of WT - 0.4%
  rngdetect_screen_other_columns.json    result: 78 sequences of at least 8 values tested, hits: [] (none)
  rngdetect_screen_other_columns.log     the command's log
Command: python -m rngdetect.cli screen other_columns.csv --jobs 1 --out <dir>
scan_all_columns_output.txt              the stand-alone search of every numeric column of both spreadsheets (scan_all_columns.py)
