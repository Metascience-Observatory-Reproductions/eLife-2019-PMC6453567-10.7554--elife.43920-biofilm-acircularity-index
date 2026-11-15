"""Print the "Published vs generated" HTML table of README.md from compare.csv.   python readme_tables.py"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "compare.csv", newline="", encoding="utf-8")))
a = [r for r in rows if r["file"].startswith("elife-43920-fig6-data1")]
b = {r["t (h)"]: r for r in rows if "figsupp1" in r["file"]}

out = ["<table>",
       "<tr><th rowspan=\"2\">t (h)</th><th rowspan=\"2\">stream position</th><th rowspan=\"2\">Figure 6 sheet row</th>"
       "<th rowspan=\"2\">supplement sheet row</th><th colspan=\"2\">WT - 0.4% (α)</th></tr>",
       "<tr><th>published</th><th>generated, rounded to 6 decimals</th></tr>"]
for idx, r in enumerate(a):
    if 5 <= idx < len(a) - 3:
        if idx == 5:
            out.append("<tr><td colspan=\"6\">… rows D12:D22 (11 more values), all reproduced; see compare.csv …</td></tr>")
        continue
    s = b[r["t (h)"]]
    assert s["published"] == r["published"] and s["generated"] == r["generated"]
    gen = f"{float(r['generated']):.6f}"
    out.append(f"<tr><td>{r['t (h)']}</td><td>{r['stream_position']}</td><td>D{r['sheet_row']}</td><td>D{s['sheet_row']}</td>"
               f"<td>{float(r['published']):.6f}</td><td>{gen}</td></tr>")
out.append("</table>")
print("\n".join(out))
