"""Small practice data sets shaped like the lecture examples. Run once: python3 src/make_extra_data.py
world_data.csv and rainfall.csv are copied from the lecture slides; the others are generated with a fixed seed."""
import numpy as np, pandas as pd, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
rng = np.random.default_rng(2026)

WORLD = """Country,Region,Population,Life Exp,Landlocked,Language
Argentina,South America,43.59,75.77,No,Spanish
Australia,Oceania,23.99,82.09,No,English
Brazil,South America,200.4,73.12,No,Portuguese
Canada,North America,35.99,80.99,No,English
Chad,Africa,11.63,49.81,Yes,Arabic
China,Asia,1357,74.87,No,Chinese
Egypt,Africa,90.37,70.48,No,Arabic
Germany,Europe,81.46,80.24,No,German
Ireland,Europe,4.64,80.15,No,English
Japan,Asia,126.26,84.36,No,Japanese
Mexico,North America,127.58,75.05,No,Spanish
New Zealand,Oceania,4.66,80.67,No,English
Niger,Africa,18.05,55.13,Yes,French
Nigeria,Africa,186.99,51.3,No,English
Paraguay,South America,6.78,76.99,Yes,Spanish
Portugal,Europe,10.29,80.68,No,Portuguese
South Korea,Asia,51.71,83.23,No,Korean
Spain,Europe,47.13,83.49,No,Spanish
Switzerland,Europe,8.12,82.5,Yes,German
United Kingdom,Europe,65.1,80.09,No,English
United States,North America,321.07,78.51,No,English
"""
(D / "world_data.csv").write_text(WORLD)

RAIN = """date,rainfall
2025-01-01,74.4
2025-02-01,50.4
2025-03-01,11.0
2025-04-01,80.4
2025-05-01,36.6
2025-06-01,83.7
2025-07-01,81.3
2025-08-01,23.3
2025-09-01,85.0
2025-10-01,84.5
2025-11-01,85.0
2025-12-01,117.7
"""
(D / "rainfall.csv").write_text(RAIN)

# penguins: 3 species, 4 numeric features (practice data in the shape of the lecture example)
spec = {"Adelie": (152, [38.8, 18.3, 190.0, 3700], [2.7, 1.2, 6.5, 460], ["Torgersen", "Biscoe", "Dream"]),
        "Gentoo": (124, [47.5, 15.0, 217.0, 5080], [3.1, 1.0, 6.6, 500], ["Biscoe"]),
        "Chinstrap": (68, [48.8, 18.4, 195.8, 3730], [3.3, 1.1, 7.1, 380], ["Dream"])}
rows = []
for sp, (n, mu, sd, isl) in spec.items():
    x = rng.normal(mu, sd, size=(n, 4))
    for i in range(n):
        rows.append([sp, rng.choice(isl), round(x[i, 0], 1), round(x[i, 1], 1), round(x[i, 2]), int(round(x[i, 3], -1)), rng.choice(["male", "female"])])
pd.DataFrame(rows, columns=["species", "island", "bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g", "sex"]).to_csv(D / "penguins.csv", index=False)

# restaurant tips: tip is about 0.92 + 0.105 * bill
n = 244
bill = np.round(np.clip(rng.lognormal(2.9, 0.45, n), 3.5, 50), 2)
tip = np.round(np.clip(0.92 + 0.105 * bill + rng.normal(0, 1.0, n), 1, 10), 2)
pd.DataFrame({"total_bill": bill, "tip": tip,
              "sex": rng.choice(["Female", "Male"], n, p=[0.36, 0.64]),
              "smoker": rng.choice(["No", "Yes"], n, p=[0.62, 0.38]),
              "day": rng.choice(["Thur", "Fri", "Sat", "Sun"], n, p=[0.25, 0.08, 0.36, 0.31]),
              "time": rng.choice(["Dinner", "Lunch"], n, p=[0.72, 0.28]),
              "size": rng.choice([1, 2, 3, 4, 5, 6], n, p=[0.02, 0.64, 0.15, 0.15, 0.02, 0.02])}).to_csv(D / "tips.csv", index=False)

# startups: profit mostly driven by R&D spend
n = 50
rd = rng.uniform(0, 165000, n); ad = rng.uniform(51000, 182000, n); mk = rng.uniform(0, 470000, n)
profit = 50122 + 0.806 * rd - 0.027 * ad + 0.027 * mk + rng.normal(0, 9000, n)
pd.DataFrame({"R&D": rd.round(2), "Admin": ad.round(2), "Marketing": mk.round(2), "Profit": profit.round(2)}).to_csv(D / "startup.csv", index=False)

# yearly births of three names, 1964-2024 (a multivariate time series)
yrs = np.arange(1964, 2025)
olivia = np.maximum(0, (20 + 0.4 * (yrs - 1964) ** 1.6 + rng.normal(0, 8, len(yrs)))).round().astype(int)
chloe = np.maximum(0, (np.exp(-((yrs - 2008) / 11.0) ** 2) * 330 * (yrs > 1975) + rng.normal(0, 8, len(yrs)))).round().astype(int)
caoimhe = np.maximum(0, (np.clip(yrs - 1966, 0, None) * 3.2).clip(0, 190) + rng.normal(0, 7, len(yrs))).round().astype(int)
pd.DataFrame({"year": yrs, "Caoimhe": caoimhe, "Chloe": chloe, "Olivia": olivia}).to_csv(D / "names.csv", index=False)

# a stationary daily series (births) and a non-stationary monthly series (airline passengers)
days = pd.date_range("1959-01-01", "1959-12-31", freq="D")
births = (40.5 + 0.004 * np.arange(len(days)) + np.random.default_rng(21).normal(0, 7.0, len(days))).round().astype(int)
pd.DataFrame({"date": days.strftime("%Y-%m-%d"), "births": births}).to_csv(D / "births.csv", index=False)
months = pd.date_range("1949-01-01", "1960-12-01", freq="MS")
t = np.arange(len(months))
season = 1 + 0.22 * np.sin(2 * np.pi * (t % 12 - 3) / 12)
passengers = ((112 + 2.1 * t) * season * rng.normal(1, 0.035, len(t))).round().astype(int)
pd.DataFrame({"month": months.strftime("%Y-%m"), "passengers": passengers}).to_csv(D / "airline.csv", index=False)
print("done")
