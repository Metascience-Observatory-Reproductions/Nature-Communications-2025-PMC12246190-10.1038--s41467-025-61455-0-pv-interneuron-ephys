# Reproducing data in "Hypomyelination in autism-associated neuroligin-3 mutant mice impairs parvalbumin interneuron excitability, gamma oscillations, and sensory discrimination" with a random number generator

**Summary**
- 74 published values are reproduced exactly (to the printed digits) by NumPy's legacy generator, `np.random.seed(42)` followed by successive `np.random.normal(mean, sd, 15)` calls: resting membrane potential (RMP) in both groups (30 cells), input resistance (RN) in the WT group (14 of 15 cells) and rheobase in both groups (30 cells).
- The values are in the Source Data file, sheet "Supplementary Table 1". The paper presents them as whole-cell recordings from PV+ interneurons, quoted below, and reports no simulated or random data.
- The five blocks sit at consecutive positions of one stream (0-14, 15-29, 45-59, 60-74, 75-89), as if one program drew them in order. Positions 30-44 reproduce no published row.
- The one RN cell that does not reproduce is 117.1 against a generated 97.1: the published value is the rounded generated value plus exactly 20.0, and the Methods say "an input resistance >100 MΩ was studied".
- Threshold, AP amplitude, AP half-width (both groups) and RN in the KI group are not reproduced by this seed and call pattern.

## Paper

Yongxiang He, Jiong Li, Wei Zheng, Junhong Liu, Zhaojun Dong, Lu Yang, Shuting Tang, Yanping Zou, Tianyu Gao, Yuqian Yang, Zhenpeng Mo, Shuming Wang, Yuehua He, Changyong Tang, Jianhong Luo, Jingwei Zhao, Guoqing Guo, Huiliang Li, Lin Xiao. "Hypomyelination in autism-associated neuroligin-3 mutant mice impairs parvalbumin interneuron excitability, gamma oscillations, and sensory discrimination". *Nature Communications* 16, 6382 (2025).
DOI: [10.1038/s41467-025-61455-0](https://doi.org/10.1038/s41467-025-61455-0) - [Europe PMC (PMC12246190)](https://europepmc.org/article/PMC/PMC12246190)

## Dataset

The values are the 30 cells (15 WT, 15 KI) of six electrophysiological properties of layer II/III PV+ interneurons, in the sheet "Supplementary Table 1" of `41467_2025_61455_MOESM4_ESM.xls`, the file the article lists as "Source Data" (rows 3-8, columns B-AE). `pv_interneuron_properties.csv` is a transcription of that sheet; `fig6c_spike_frequency.csv` is the sheet "Figure 6", panel 6c.

What the paper says about them:
- Results: "They also exhibited a more hyperpolarized resting membrane potential (by ~4 mV) without a change in the apparent input resistance, and a significantly higher rheobase (by ~59 pA), as well as a ~ 3 mV more hyperpolarized AP voltage threshold (Supplementary Table 1), all indicative of their reduced excitability."
- Methods, Statistics: "Detailed statistical parameters, including mean values, standard errors of mean, sample sizes (n), test statistics, and P-values, are provided in Supplementary Table 1."
- Methods, Slice cultures and electrophysiology: "APs of PV or pyramidal neurons in L2/3 of S1BF were recorded under current clamp". Also: "The series resistance (Rs) was <20 MΩ, and an input resistance >100 MΩ was studied."
- Fig. 6 legend: "Histogram of firing frequency (spikes/s) revealed differences from 150 pA to 700 pA (15 neurons/group from 4 mice)."
- Data availability: "Further data to support the findings can be obtained upon request from the corresponding authors. Source data are provided with this paper."
- The Supplementary Information PDF (Supplementary Table 1, "Electrophysiological properties of PV+ interneurons") gives mean ± SEM for "WT(15 / 3)" and "KI(15 / 3)", with the note "The rheobase current was measured in current-clamp mode by injecting pulse steps of depolarizing current (steps of 2 pA for 500 ms) until action potentials were induced."

The article does not say that any of these values were simulated, generated or randomly drawn.

## Finding

The recipe, in Python (the generator is NumPy's legacy `RandomState`):

```python
import numpy as np
np.random.seed(42)
rmp_wt = np.random.normal(-77.25, 1.21, 15)     # RMP (Mv), WT
rmp_ki = np.random.normal(-81.24, 0.93, 15)     # RMP (Mv), KI
_      = np.random.normal(0, 1, 15)             # draws 30-44: no published row reproduced
rn_wt  = np.random.normal(150, 30, 15)          # RN(MΩ), WT
rheo_wt = np.random.normal(196.4, 17.22, 15)    # Rheobase (pA), WT
rheo_ki = np.random.normal(256.7, 13.46, 15)    # Rheobase (pA), KI
```

- Each published value equals the corresponding draw rounded to the printed precision (2 decimals for RMP, 1 for RN and rheobase). Means and SDs are the roundest values that reproduce every cell of the block; they are not unique, nearby values also work.
- Stream positions: the blocks start at draws 0, 15, 45, 60 and 75 of the seed-42 stream, i.e. consecutive 15-draw calls, with a 15-draw gap at 30-44.
- 74 of 74 claimed cells reproduce: RMP WT 15, RMP KI 15, RN WT 14, rheobase WT 15, rheobase KI 15. The saved `rngdetect` result in `screen/` reports 52.8 to 68.1 bits of excess evidence for the five blocks.
- The article does not say the values were simulated.

Run `python replay.py`; it ends with the line `74 of 74 claimed values reproduced.`

## Published vs generated values

Generated values are rounded as printed; `compare.csv` holds the exact generator output and the difference for all 75 cells in the five blocks.

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2">SF Densified<br><sub>402 + 30z, draws 0-19</sub></th><th colspan="2">IM Densified<br><sub>289 + 60z, draws 0-19</sub></th><th colspan="2">Untreated<br><sub>67 + 13z, draws 0-19</sub></th><th colspan="2">SF Delignified<br><sub>19 + 5z, draws 20-39</sub></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>364.20358463</td><td>364.20358463</td><td>213.40716926</td><td>213.40716926</td><td>50.62155334</td><td>50.62155334</td><td>13.70678412</td><td>13.70678412</td></tr>
<tr><td>4</td><td>416.38975792</td><td>416.38975792</td><td>317.77951584</td><td>317.77951584</td><td>73.23556176</td><td>73.23556176</td><td>19.40838142</td><td>19.40838142</td></tr>
<tr><td>5</td><td>358.9045251</td><td>358.9045251</td><td>202.80905019</td><td>202.80905019</td><td>48.32529421</td><td>48.32529421</td><td>20.84258784</td><td>20.84258784</td></tr>
<tr><td>6</td><td>419.46946325</td><td>419.46946325</td><td>323.9389265</td><td>323.9389265</td><td>74.57010074</td><td>74.57010074</td><td>21.22846083</td><td>21.22846083</td></tr>
<tr><td colspan="9">...</td></tr>
<tr><td>22</td><td>406.56615802</td><td>406.56615802</td><td>298.13231603</td><td>298.13231603</td><td>68.97866847</td><td>68.97866847</td><td>19.7472146</td><td>19.7472146</td></tr>
</table>


## Supporting observations

`python checks.py` prints each of these.

1. **Summaries match the source data.** The mean ± SEM of all six rows recomputed from the 15 + 15 cells equal the Supplementary Information table (for example RMP WT -77.24 ± 0.3107, KI -81.60 ± 0.1865). The paper's P values equal a Welch t-test for RMP (2.165e-11), threshold (1.283e-6) and AP amplitude (9.612e-4), a pooled-variance t-test for AP half-width (0.6654), and either for RN (0.3497). The rheobase P is 1.145e-9 in the SI, against 1.091e-9 (Welch) or 8.95e-11 (pooled). The SI says "Student's t-tests".
2. **RN WT cell 5 (F3).** Published 117.1; generated 97.1088. Published minus rounded generated is exactly 20.0. It is the only generated RN value below 100 of 15; the smallest published RN is 117.1 (WT) and 117.9 (KI).
3. **Rheobase resolution.** The SI says rheobase was found in 2 pA steps. Of the 30 published rheobase values, none is an even integer (one is an integer, 269.0; 29 have a fractional part such as 188.1); averaging or interpolation could explain this.
4. **Fig. 6c against rheobase** (taking column i of each as the same neuron): 4 of 15 WT and 6 of 15 KI cells are plotted firing at 150 pA, and all of them have a rheobase above 150 pA. All 15 KI cells fire at 200 pA although every KI rheobase is above 229 pA; 7 of 15 WT cells fire at 200 pA with a rheobase above 200 pA.
5. **Sample size.** The Fig. 6 legend says "15 neurons/group from 4 mice"; the SI table says 15 / 3.

## Not explained

- **RN KI (draws 30-44?).** RN in the KI group does not match any 15-draw window of the first 3,000 seed-42 draws (best |r| 0.76), nor the saved `screen/` run. The stream gap at 30-44 is the right size for it, but nothing reproduces there.
- **Threshold, AP amplitude, AP half-width** (WT and KI): best window |r| 0.74 to 0.90 in the first 3,000 draws (0.98 to 1.00 for the reproduced blocks), no hit in the saved `screen/` run. If they come from the same program, it is not with this seed and call pattern.
- **RN WT cell 5**: see observation 2. Possible explanations include replacing a generated value that failed the ">100 MΩ" criterion.
- **Observation 4**: the rheobase and firing-rate data may come from different protocols or different neurons; the source data do not say.
- The Welch/pooled mixture and the rheobase P value in observation 1.

## Open checks

- Whether the 15 neurons per group in "Supplementary Table 1" are the neurons in Fig. 6c (the sheets share the 15 + 15 layout, nothing links them).
- The other sheets of the Source Data file (for example Figure 6c) were not examined beyond the original supplementary-spreadsheet screen, whose record is not part of this repository.
- The raw traces behind rheobase and RN are not available to compare.
- The original author files were not requested.

## Technical notes

- Legacy `RandomState.normal` draws standard normals by the polar method in pairs and caches the second of each pair, so successive `np.random.normal(m, s, 15)` calls continue one stream: draws 0-14, 15-29, and so on. `replay.py` here runs the six calls in order from one seed; the kit in `rngdetect_replay_kit/` re-draws each block from a fresh seed and reproduces the same values.
- The generated kit claims 13 of the 15 RMP WT cells and uses 256.69 and 13.47 for rheobase KI; `replay.py` here reproduces all 15 RMP WT cells with the same mean and SD, and uses the rounder 256.7 and 13.46 for rheobase KI.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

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

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2025_61455_MOESM4_ESM.xls [Supplementary Table 1], row 'RMP (Mv)' | `np.random.seed(42)`, then `np.random.normal(-81.24, 0.93, 30)` | — | 15–29 | 15 of 15 |
| F1B2 | 41467_2025_61455_MOESM4_ESM.xls [Supplementary Table 1], row 'Rheobase (pA)' | `np.random.seed(42)`, then `np.random.normal(196.4, 17.22, 75)` | — | 60–74 | 15 of 15 |
| F1B3 | 41467_2025_61455_MOESM4_ESM.xls [Supplementary Table 1], row 'Rheobase (pA)' | `np.random.seed(42)`, then `np.random.normal(256.69, 13.47, 90)` | — | 75–89 | 15 of 15 |
| F1B4 | 41467_2025_61455_MOESM4_ESM.xls [Supplementary Table 1], row 'RN(MΩ)' | `np.random.seed(42)`, then `np.random.normal(150, 30, 60)` | — | 45–59 | 14 of 14 |
| F1B5 | 41467_2025_61455_MOESM4_ESM.xls [Supplementary Table 1], row 'RMP (Mv)' | `np.random.seed(42)`, then `np.random.normal(-77.25, 1.21, 13)` | — | 0–12 | 13 of 13 |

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
| `pv_interneuron_properties.csv` | transcription of the Source Data sheet "Supplementary Table 1" |
| `fig6c_spike_frequency.csv` | transcription of the Source Data sheet "Figure 6", panel 6c |
| `replay.py` | regenerates the values with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, exact generated value and difference for 75 cells |
| `checks.py` | summaries, P values, rheobase and Fig. 6c checks, window search |
| `screen/` | the 12 group columns screened with `rngdetect` and its saved result |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by STI 2030-Major Project of China (2021ZD0201703 to L.X.); National Natural Science Foundation of China (32170957 and 31970913 to L.X.; U22A20306 to J.-h.L. (Jianhong Luo)); Guangdong Basic and Applied Basic Research Foundation (2021A1515012156 to L.X.); and the Key-Area Research and Development Program of Guangdong Province (2019B030335001 to L.X.), and Striving for the First-Class, Improving Weak Links and Highlighting Features (SIH) Key Discipline for Psychology in South China Normal University."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
