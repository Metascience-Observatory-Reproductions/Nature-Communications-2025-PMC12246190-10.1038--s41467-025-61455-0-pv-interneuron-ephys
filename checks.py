"""Consistency checks on the published values that need no generator, plus the window search that
backs the 'not reproduced' statements. Run: python checks.py"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = {r["parameter"]: r for r in csv.DictReader(open(HERE / "pv_interneuron_properties.csv", encoding="utf-8"))}
fig6c = list(csv.DictReader(open(HERE / "fig6c_spike_frequency.csv", encoding="utf-8")))


def grp(param, g):
    return np.array([float(rows[param][f"{g}_{i}"]) for i in range(1, 16)])


# 1. Summaries: mean +- SEM and P value, against Supplementary Information "Supplementary Table 1"
#    (quoted from the SI PDF: WT(15 / 3), KI(15 / 3); "P values were calculated using two-tailed Student's t-tests")
SI = {  # parameter: (P as printed, WT mean, WT sem, KI mean, KI sem)
    "RN(MΩ)": (0.3497, 152.2, 5.842, 144.3, 5.936),
    "RMP (Mv)": (2.165e-11, -77.24, 0.3107, -81.60, 0.1865),
    "Rheobase (pA)": (1.145e-9, 197.2, 5.148, 256.4, 2.903),
    "Threshold (mV)": (1.283e-6, -41.34, 0.2883, -43.81, 0.2814),
    "AP amplitude (mV)": (9.612e-4, 79.05, 0.5623, 82.56, 0.7565),
    "AP half-width (msec)": (0.6654, 0.3220, 0.004047, 0.3253, 0.006464),
}
print("1. Mean +- SEM and P values recomputed from the 15 + 15 cells (SI value in brackets)")
for p, (psi, wm, ws, km, ks) in SI.items():
    w, k = grp(p, "WT"), grp(p, "KI")
    sem = lambda a: a.std(ddof=1) / np.sqrt(len(a))
    pool = stats.ttest_ind(w, k).pvalue
    welch = stats.ttest_ind(w, k, equal_var=False).pvalue
    print(f"   {p:22s} WT {w.mean():.4g} +- {sem(w):.4g} [{wm} +- {ws}]  KI {k.mean():.4g} +- {sem(k):.4g} [{km} +- {ks}]")
    print(f"   {'':22s} P pooled-variance t {pool:.4g}, Welch t {welch:.4g} [SI {psi:g}]")

# 2. RN(MΩ) WT cell 5: published value vs the generator's value in the same position
rn_wt = grp("RN(MΩ)", "WT")
compare = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))) if (HERE / "compare.csv").exists() else []
g5 = [float(r["generated"]) for r in compare if r["parameter"] == "RN(MΩ)" and r["group"] == "WT" and r["cell"] == "5"]
print("\n2. RN(MΩ), WT cell 5 (sheet cell F3)")
if g5:
    print(f"   published {rn_wt[4]}, generated {g5[0]:.4f} (rounded {round(g5[0], 1)}), published - rounded generated = {rn_wt[4] - round(g5[0], 1):.1f}")
print(f"   Methods: 'an input resistance >100 MΩ was studied'. Smallest published RN: WT {rn_wt.min()}, KI {grp('RN(MΩ)', 'KI').min()}")
if g5:
    print(f"   Generated values below 100 in the RN WT block: {sum(float(r['generated']) < 100 for r in compare if r['parameter'] == 'RN(MΩ)' and r['group'] == 'WT')} of 15")

# 3. Rheobase resolution: SI says rheobase was found with 'steps of 2 pA'
rh = np.concatenate([grp("Rheobase (pA)", "WT"), grp("Rheobase (pA)", "KI")])
print("\n3. Rheobase values (30) against the stated 2 pA step")
print(f"   even integers: {int(sum(v.is_integer() and v % 2 == 0 for v in rh))}; integers: {int(sum(v.is_integer() for v in rh))}; with a fractional part: {int(sum(not v.is_integer() for v in rh))}")

# 4. Figure 6c (spike frequency by current step) against rheobase, taking column i of each as the same neuron
sp = {r["current_injection_pA"]: r for r in fig6c}
print("\n4. Figure 6c spike frequency vs Supplementary Table 1 rheobase (same column order assumed)")
for g in ("WT", "KI"):
    r = grp("Rheobase (pA)", g)
    for cur in ("150.0", "200.0"):
        f = np.array([float(sp[cur][f"{g}_{i}"]) for i in range(1, 16)])
        fires, above = f > 0, r > float(cur)
        print(f"   {g} at {cur[:-2]} pA: {int(fires.sum())} of 15 cells fire; {int((fires & above).sum())} of them have a rheobase above {cur[:-2]} pA")

# 5. Are the unmatched groups found anywhere in the first 3000 draws of the seed-42 stream?
#    best |Pearson r| over every window of 15 consecutive standard-normal draws (matched groups ~ 1.0)
z = np.random.RandomState(42).standard_normal(3000)
print("\n5. Best |r| between each 15-value group and any window of 15 consecutive draws (seed 42, 3000 draws)")
for p in SI:
    for g in ("WT", "KI"):
        y = grp(p, g)
        best = max((abs(np.corrcoef(z[s:s + 15], y)[0, 1]), s) for s in range(0, 3000 - 14))
        print(f"   {p:22s} {g}: |r| = {best[0]:.5f} at draw {best[1]}")

# 6. rngdetect screen of the 12 group columns (screen/groups.csv), saved result
res = json.load(open(HERE / "screen" / "groups_screen_result.json"))
print("\n6. Saved rngdetect screen of the 12 group columns: hits in")
for h in res["hits"]:
    print(f"   {h['family']}: {h['generator']}, seed {h['seed']}, stream offset {h['offset']}, {h['n']} values")
