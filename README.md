# Reproducing data in "Mechanical instability and interfacial energy drive biofilm morphogenesis" with a random number generator

**Summary**

- 19 values of the acircularity index α for wild-type *V. cholerae* biofilms on 0.4% agar (t = 6.25–28.75 h) equal the output of MATLAB's `randn` after `rng(0)`: `round(1.055 + 0.01*randn, 6)`, stream positions 205–223. All 19 are reproduced at the printed 6 decimals, in both source-data files that carry them (38 of 38 cells).
- The paper presents α as measured from biofilm images ("Data extracted using customized Matlab code"). Nothing in the article says these values were generated, simulated or random.
- The printed precision changes where the block ends: the 19 values have 5–6 decimals, the rest of the column (39 values) mostly 4.
- The 19 values are uncorrelated from one time point to the next (lag-1 autocorrelation −0.06), unlike the other seven distinct α series over the same time points (+0.23 to +0.73).
- No other series in either file matches the stream, and the 39 remaining values of the same column (t = 30–77.5 h) do not reproduce.

## Paper

Jing Yan, Chenyi Fei, Sheng Mao, Alexis Moreau, Ned S Wingreen, Andrej Košmrlj, Howard A Stone, Bonnie L Bassler. "Mechanical instability and interfacial energy drive biofilm morphogenesis". *eLife* 2019;8:e43920. DOI: [10.7554/eLife.43920](https://doi.org/10.7554/eLife.43920). Europe PMC: [PMC6453567](https://europepmc.org/article/PMC/PMC6453567).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table or Dataset

Two source-data spreadsheets published with the paper (supplementary files):

- `elife-43920-fig6-data1.xlsx` (Figure 6 – source data 1), sheet "Figure 6", panel A: time t (h) in column C and α in columns D–G (WT – 0.4%, WT – 1.0%, ΔvpsL – 0.4%, ΔABC – 0.4%), rows 7–64.
- `elife-43920-fig6-figsupp1-data1.xlsx` (Figure 6 – figure supplement 1 – source data 1), sheet "Figure 6 - figure supplement 1", panel A: three copies each of WT – 0.4% and WT – 1.0%, rows 8–65. Its column D ("WT - 0.4%", Copy 1) is the same series as column D of the first file (58 of 58 values identical; `checks.py`, observation 3).

What the paper says α is:

- Figure 6 legend, panel A: "Time evolution of acircularity index α (where α = P2/4πA, in which P is the perimeter of the biofilm and A is the area) of the biofilm contour."
- Results: "For a biofilm growing on soft agar (0.4%, Figure 6A), there is a sharp increase in α at tc, the time at which the 3D surface morphology forms at the edge".
- Methods, Biofilm image analyses: "Image analyses were performed with custom codes written in MATLAB and with ImageJ software." and "From the binarized object F, we extracted the perimeter P and the area A of region F."
- Figure 6 – source data 1 title: "Local curvature, velocity, and transmission image intensity, and acircularity for biofilm contour evolution dynamics." The sheet header (spreadsheet cell C3) reads "Data extracted using customized Matlab code. The raw data are represented as (t, α)."
- Data availability: "All data generated or analyzed during this study are included in the manuscript and supporting files."
- Software availability: "The custom-written MATLAB scripts and simulation codes used in this study are available at https://github.com/f-chenyi/biofilm-morphogenesis".

The article's "simulation" sentences describe finite-element modelling of wrinkling and delamination (Figure 2 and its supplements). No sentence in the Methods, the legends of Figure 6 and its supplement, or the sheet headers says that the α values were simulated or generated.

## Finding

```matlab
rng(0);                                  % = rng('default'), Mersenne Twister, seed 5489
z = randn(224, 1);
alpha_WT_04 = round(1e6 * (1.055 + 0.01 * z(206:224))) / 1e6;   % rounded to 6 decimals; 19 values, t = 6.25 to 28.75 h
disp(alpha_WT_04)                        % column "WT - 0.4%" of Figure 6 and of its supplement
```

- Column "WT - 0.4%" of the Figure 6 sheet, rows 7–25 (D7:D25), and column D of the supplement sheet, rows 8–26 (D8:D26), equal `1.055 + 0.01*z`, rounded to 6 decimals, for 19 consecutive draws. The mean of the 19 values is 1.05489 and their SD 0.00915.
- Rounding is to nearest (19 of 19; rounding down reproduces 6, up 13). A free least-squares fit gives a = 1.055000084, b = 0.010000025, i.e. 1.055 and 0.01 within the printed precision.
- The draws are 0-based stream positions 205–223 of the `randn` stream: 205 draws come before the block (see "Not explained").
- The next 39 values of the same column (rows 26–64, t = 30–77.5 h, 4 decimals) are not draws 224 onward (0 of 39), and not the 39 draws before the block (0 of 39).
- The paper does not say these values were simulated or generated (see above).

Run `python replay.py` (NumPy only; it reimplements MATLAB's `randn`), `octave --no-gui --quiet replay.m` (also runs in MATLAB), or both. Each prints, as its last line:

```
38 of 38 cells reproduced as round(1.055 + 0.01*z, 6), z = randn after rng(0), stream positions 205-223
```

## Published vs generated values

First and last rows of the block; the supplement carries the same 19 values in rows D8:D26. All 19 rows, the exact generated values and the differences are in `compare.csv`.

<table>
<tr><th rowspan="2">t (h)</th><th rowspan="2">stream position</th><th rowspan="2">Figure 6 sheet row</th><th rowspan="2">supplement sheet row</th><th colspan="2">WT - 0.4% (α)</th></tr>
<tr><th>published</th><th>generated, rounded to 6 decimals</th></tr>
<tr><td>6.25</td><td>205</td><td>D7</td><td>D8</td><td>1.060152</td><td>1.060152</td></tr>
<tr><td>7.5</td><td>206</td><td>D8</td><td>D9</td><td>1.057614</td><td>1.057614</td></tr>
<tr><td>8.75</td><td>207</td><td>D9</td><td>D10</td><td>1.045585</td><td>1.045585</td></tr>
<tr><td>10.0</td><td>208</td><td>D10</td><td>D11</td><td>1.053377</td><td>1.053377</td></tr>
<tr><td>11.25</td><td>209</td><td>D11</td><td>D12</td><td>1.053539</td><td>1.053539</td></tr>
<tr><td colspan="6">… rows D12:D22 (11 more values), all reproduced; see compare.csv …</td></tr>
<tr><td>26.25</td><td>221</td><td>D23</td><td>D24</td><td>1.071035</td><td>1.071035</td></tr>
<tr><td>27.5</td><td>222</td><td>D24</td><td>D25</td><td>1.067347</td><td>1.067347</td></tr>
<tr><td>28.75</td><td>223</td><td>D25</td><td>D26</td><td>1.052704</td><td>1.052704</td></tr>
</table>

## Supporting observations

`python checks.py` (output saved in `checks_output.txt`):

1. **Precision changes at the end of the block.** Rows 1–19 of column "WT - 0.4%" all have 5–6 decimals; rows 20–58 have 4 decimals (33 cells), fewer (5 cells) or 5 (1 cell), none 6. In the other columns of both sheets the precision stays at 6 decimals (or 4, in the ΔvpsL column) all the way down.
2. **Fit.** The largest |published − generated| is 4.6e-07 (half the printed step is 5.0e-07).
3. **Same series in both files.** All 58 values of Figure 6's "WT - 0.4%" equal the supplement's "WT - 0.4% Copy 1" (58 of 58).
4. **The block does not extend.** Rows 26–64 do not follow on in the stream (0 of 39 equal at 4 decimals), and neither do they precede it (0 of 39).
5. **No other series matches the stream.** A search of both files (`scan_all_columns.py`, `screen/scan_all_columns_output.txt`: 37 numeric runs, 6,836 values; 8-value windows against 12,000 draws of MATLAB's `randn` and `rand`, any scale and offset) finds only the 19-row block, at offsets 205, 209 and 213 for its three windows in each file. The detector screen (`screen/`) of the nine other α series' first 19 rows and full columns reports nothing either (below).
6. **No time-to-time correlation.** The lag-1 autocorrelation of the 19 values is −0.06; that of the 19 draws is −0.06 (for independent draws it is about −1/19). The other seven distinct α series over the same 19 time points (WT – 1.0%, ΔvpsL, ΔABC, Copies 2 and 3 of WT – 0.4%, Copies 2 and 3 of WT – 1.0%) range from +0.23 to +0.73. 
7. **The paper's text reports no number computed from α** (no mean, SD, test or p-value), so no reported statistic could be recomputed. The text says the mutants' α "remains close to 1"; in the source data it ranges over 1.0396–1.0982 (ΔvpsL) and 1.0304–1.0777 (ΔABC).

## Not explained

- **The 205 draws before the block** (stream positions 0–204). No value anywhere in the two files matches them (observation 5). Nothing in the sheets, the text or the Methods says what drew them.
- **The other α columns** (WT – 1.0%, ΔvpsL, ΔABC, the supplement's copies) do not match the stream, nor any generator or seed of the detector's index (`screen/`).
- **Rows 26–64 of "WT - 0.4%"** (t = 30–77.5 h, 39 values) do not reproduce. They have lower printed precision and show the upturn in α that the paper calls t_c.
- **How the 19 values came to equal generator output** is not known; the repository does not distinguish placeholders, replaced measurements or any other route.
- **Other panels** (κ, V_f, I, R_f, R_p): not matched by the window search (observation 5).

## Open checks

- Compare with the authors' MATLAB scripts and data at https://github.com/f-chenyi/biofilm-morphogenesis (not fetched here), in particular any use of `randn`, `rng(0)` or noise terms around the α computation.
- Whether panel 6A (red curve, t < 30 h) plots these values: the figure shows the red curve near 1.05–1.06 at early times, but it was not digitised.
- Whether an earlier version (preprint, thesis) carries these early-time α values: not searched. The raw images were not available, so α could not be recomputed from contours.

### Detector screen of the other columns

The α columns the original screen did not report (WT – 1.0%, ΔvpsL, ΔABC; the supplement's copies; the 4-decimal tail of WT – 0.4%) were screened again with `rngdetect screen` (CPU, main index of 26,489 streams, `--jobs 1`): 78 sequences of at least 8 values, no hit (`screen/`). The original screen of the two files (132 and 71 sequences) reported only the block described above.


## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- MATLAB's `rng(0)` is the same Mersenne Twister state as `rng('default')`: `init_genrand(5489)`. `randn` is a 256-layer Marsaglia–Tsang ziggurat on 32-bit words taken in pairs (more when a draw is rejected), so stream positions count draws, not words. `replay.py` rebuilds it in NumPy (`matlab_randn`); it reproduces MATLAB's first draws 0.5377, 1.8339, −2.2588, 0.8622, which `replay.py` prints. Octave's own `randn` is a different algorithm, so `replay.m` loads the Mersenne Twister state from `mt19937_seed5489_state.txt` into `zig_randn_from_state.m` under Octave and calls MATLAB's own `randn` under MATLAB.
- The automatically written "Generator details" table below lists the two blocks as "not replayed by the kit" because the kit cannot run MATLAB's `randn`; `replay.py` and `replay.m` in this repository do replay them (38 of 38).
- Positions are 0-based in `replay.py` and `compare.csv` (205–223) and 1-based in MATLAB (`z(206:224)`).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | elife-43920-fig6-data1.xlsx [Figure 6], column 'WT - 0.4%' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 205–223 | — of 19 |
| F2B1 | elife-43920-fig6-figsupp1-data1.xlsx [Figure 6 - figure supplement 1], column 'WT - 0.4%' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 205–223 | — of 19 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `eLife-2019-PMC6453567-10.7554--elife.43920-biofilm-acircularity-index.csv` | Figure 6 sheet, panel A, transcribed (rows 7–64) |
| `eLife-2019-PMC6453567-10.7554--elife.43920-biofilm-acircularity-index-figure-6-supplement-1.csv` | Figure 6 – figure supplement 1 sheet, panel A, transcribed (rows 8–65) |
| `transcribe.py` | rebuilds the two CSVs from the spreadsheets in `sources/` (needs openpyxl) |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `zig_randn_from_state.m`, `mt19937_seed5489_state.txt` | MATLAB / GNU Octave replay and the state file |
| `compare.csv` | published, generated and difference for the 38 cells |
| `checks.py`, `checks_output.txt` | supporting observations 1–7 and their output |
| `scan_all_columns.py`, `screen/` | search of every numeric column of both files, and the detector screen of other columns |
| `readme_tables.py` | builds the table above from `compare.csv` |
| `requirements.txt`, `.gitignore` | `numpy`; `sources/` is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The funders had no role in study design, data collection and interpretation, or the decision to submit the work for publication."
