"""data/cars_sample.tsv: a stand-in for the car sales file used in the course's sample task.

Run once:  python3 src/make_sample_cars.py

The real file cannot be downloaded when this site is built, so the examples run on this copy. It has the same
columns and the same kinds of mess (Audi only, abbreviations in transmission and fuel_type, 112 rows with a missing
value, twelve months from May 2024 to April 2025). These counts were set to match a real run of the task, so the
numbers printed by the full solutions agree with it:

  * rows before and after removing missing values (3848 and 3736)
  * how many cars of each model, region, transmission and fuel type
  * the model-by-transmission table
  * monthly sales for each fuel type in Leinster and Munster (2277 rows)

Mileage, prices, ages and the day within each month are simulated, so those numbers will differ from the real file.
"""
import pathlib

import numpy as np
import pandas as pd

D = pathlib.Path(__file__).resolve().parent.parent / "data"
rng = np.random.default_rng(11)

# ---- counts copied from a real run (after removing missing values and cleaning) ----
MODEL_TRANS = pd.DataFrame(
    {"Automatic": [36, 97, 158, 113, 104, 70, 106, 128],
     "Manual": [385, 428, 245, 85, 43, 187, 281, 21],
     "Semi-Auto": [101, 218, 143, 146, 144, 101, 196, 200]},
    index=["A1", "A3", "A4", "A5", "A6", "Q2", "Q3", "Q5"])
MONTHS = pd.period_range("2024-05", "2025-04", freq="M")
LM_FUEL_MONTH = {   # Leinster + Munster, cleaned fuel type, May 2024 ... April 2025
    "Petrol": [68, 80, 95, 90, 93, 76, 71, 26, 165, 90, 77, 75],
    "Diesel": [55, 94, 89, 55, 70, 64, 60, 34, 124, 64, 74, 64],
    "Electric": [23, 46, 32, 37, 32, 40, 29, 15, 71, 38, 35, 26]}
REGION_TOTALS = {"Leinster": 1260, "Munster": 1017, "Connacht": 987, "Ulster": 472}
FUEL_TOTALS = {"Petrol": 1640, "Diesel": 1399, "Electric": 697}
RAW_ABBREV = {"transmission": ("Automatic", "Auto", 130), "fuel": {"Petrol": ("P", 193), "Diesel": ("D", 139), "Electric": ("E", 66)}}
N_MISSING = 112

# ---- base rows: model and (cleaned) transmission come straight from the table ----
base = pd.DataFrame([(m, t) for m in MODEL_TRANS.index for t in MODEL_TRANS.columns for _ in range(MODEL_TRANS.loc[m, t])],
                    columns=["model", "transmission"]).sample(frac=1, random_state=3).reset_index(drop=True)
n = len(base)                                    # 3736
assert n == 3736
lm_n = sum(sum(v) for v in LM_FUEL_MONTH.values())   # 2277
assert lm_n == 2277

order = rng.permutation(n)
lm_rows, other_rows = order[:lm_n], order[lm_n:]

fuel = np.empty(n, dtype=object)
month = np.empty(n, dtype=object)
region = np.empty(n, dtype=object)

cells = [(f, MONTHS[i]) for f, v in LM_FUEL_MONTH.items() for i, c in enumerate(v) for _ in range(c)]
cells = [cells[i] for i in rng.permutation(len(cells))]
for r, (f, mth) in zip(lm_rows, cells):
    fuel[r], month[r] = f, mth
reg_lm = np.array(["Leinster"] * REGION_TOTALS["Leinster"] + ["Munster"] * REGION_TOTALS["Munster"], dtype=object)
region[lm_rows] = reg_lm[rng.permutation(lm_n)]

lm_fuel_totals = {f: sum(v) for f, v in LM_FUEL_MONTH.items()}
rest = {f: FUEL_TOTALS[f] - lm_fuel_totals[f] for f in FUEL_TOTALS}
fuel_rest = np.array(sum(([f] * c for f, c in rest.items()), []), dtype=object)
fuel[other_rows] = fuel_rest[rng.permutation(len(other_rows))]
# the other two regions sell more in some months than others, but with no pattern worth finding
month[other_rows] = rng.choice(MONTHS, size=len(other_rows))
reg_other = np.array(["Connacht"] * REGION_TOTALS["Connacht"] + ["Ulster"] * REGION_TOTALS["Ulster"], dtype=object)
region[other_rows] = reg_other[rng.permutation(len(other_rows))]

base["fuel_type"], base["region"] = fuel, region
base["month"] = month

# ---- simulated columns ----
days = np.array([m.days_in_month for m in base["month"]])
day = (rng.random(n) * days).astype(int) + 1
base["date"] = [f"{m.year}-{m.month:02d}-{d:02d}" for m, d in zip(base["month"], day)]
age_w = np.array([145, 826, 577, 493, 765, 477, 215, 118, 65, 16, 16, 9, 6, 2, 2], dtype=float)
age = rng.choice(len(age_w), size=n, p=age_w / age_w.sum())
sale_year = np.array([m.year for m in base["month"]])
base["year"] = sale_year - age
base["make"] = "Audi"
mileage = age * 13500 + rng.gamma(2.2, 3500, n) * (1 + 0.2 * age) + rng.integers(50, 4000, n)
base["mileage"] = np.round(mileage).astype(int)
price0 = {"A1": 15500, "A3": 22500, "A4": 27500, "A5": 33000, "A6": 37500, "Q2": 26500, "Q3": 32500, "Q5": 43500}
price = base["model"].map(price0).to_numpy(float) * (0.89 ** age)
price *= np.where(base["fuel_type"] == "Electric", 1.18, 1.0) * np.where(base["transmission"] == "Manual", 0.96, 1.03)
price *= rng.normal(1.0, 0.07, n)
price = price * (27100 / price.mean())
base["sale_amount"] = (np.round(price / 100) * 100).astype(int)

# ---- the mess: abbreviations that a real file would contain ----
out = base.copy()
auto_idx = out.index[out["transmission"] == "Automatic"].to_numpy()
out.loc[rng.choice(auto_idx, RAW_ABBREV["transmission"][2], replace=False), "transmission"] = "Auto"
for f, (ab, c) in RAW_ABBREV["fuel"].items():
    idx = out.index[out["fuel_type"] == f].to_numpy()
    out.loc[rng.choice(idx, c, replace=False), "fuel_type"] = ab

# ---- 112 more rows, each with one text value missing (they disappear when the missing rows are removed) ----
extra = out.sample(N_MISSING, random_state=5).copy()
which = rng.choice(["transmission", "fuel_type", "region"], N_MISSING, p=[0.45, 0.30, 0.25])
for i, col in zip(extra.index, which):
    extra.loc[i, col] = np.nan
cols = ["date", "make", "model", "year", "transmission", "fuel_type", "mileage", "region", "sale_amount"]
final = pd.concat([out[cols], extra[cols]]).sample(frac=1, random_state=9).reset_index(drop=True)
final.to_csv(D / "cars_sample.tsv", sep="\t", index=False)
print(final.shape, final.isna().any(axis=1).sum(), final["sale_amount"].mean().round(0))
