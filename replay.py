"""Regenerate the PV+ interneuron values of Supplementary Table 1 (Source Data) with NumPy only.

One seed, drawn in order:   np.random.seed(42); np.random.normal(mean, sd, 15) x 6
Writes compare.csv (published, generated = exact generator output before rounding, diff =
published - generated) and exits non-zero unless every claimed cell equals the generator's
output rounded to the printed precision.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def col_letter(n):  # 1 -> A
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


rows = {r["parameter"]: r for r in csv.DictReader(open(HERE / "pv_interneuron_properties.csv", encoding="utf-8"))}

# the recipe: (parameter, group, mean, sd, printed decimals); None = draws with no matching row
PROGRAM = [
    ("RMP (Mv)", "WT", -77.25, 1.21, 2),     # stream positions  0-14
    ("RMP (Mv)", "KI", -81.24, 0.93, 2),     #                  15-29
    (None, None, 0.0, 1.0, None),            #                  30-44  (no published values reproduced)
    ("RN(MΩ)", "WT", 150.0, 30.0, 1),        #                  45-59
    ("Rheobase (pA)", "WT", 196.4, 17.22, 1),  #                60-74
    ("Rheobase (pA)", "KI", 256.7, 13.46, 1),  #                75-89
]
# published cells that the generator does not reproduce although they sit in a reproduced block
EXCEPTIONS = {("RN(MΩ)", "WT", 5): "published 117.1; the generator gives a value below 100"}

np.random.seed(42)
out, tally = [], {}
for param, grp, mean, sd, dec in PROGRAM:
    gen = np.random.normal(mean, sd, 15)       # legacy global RandomState, 15 draws per call
    if param is None:
        continue
    for i in range(15):
        key = (param, grp, i + 1)
        pub = float(rows[param][f"{grp}_{i + 1}"])
        g = float(gen[i])
        claimed = key not in EXCEPTIONS
        ok = abs(g - pub) <= 0.5 * 10 ** (-dec) + 1e-9
        d = pub - g
        out.append({
            "parameter": param, "group": grp, "cell": i + 1,
            "sheet_cell": f"{col_letter(i + 2 if grp == 'WT' else i + 17)}{rows[param]['sheet_row']}",
            "published": rows[param][f"{grp}_{i + 1}"], "generated": repr(g),
            "diff": "0" if d == 0 else f"{d:.2e}", "claimed": int(claimed),
        })
        t = tally.setdefault((param, grp), [0, 0])
        t[1] += claimed
        t[0] += claimed and ok
        if claimed and not ok:
            print(f"MISMATCH {param} {grp} {i + 1}: published {pub}, generated {g!r}")

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for (param, grp), (ok, n) in tally.items():
    print(f"{param} {grp}: {ok} of {n} claimed values reproduced")
for (param, grp, i), why in EXCEPTIONS.items():
    print(f"not claimed: {param} {grp} cell {i}: {why}")
tot_ok = sum(v[0] for v in tally.values())
tot = sum(v[1] for v in tally.values())
print(f"{tot_ok} of {tot} claimed values reproduced.")
sys.exit(0 if tot_ok == tot else 1)
