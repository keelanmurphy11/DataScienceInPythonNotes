"""Seeded practice file for the duration entries: e-scooter trips with a start and an end time (text columns).
Made-up data. It has the usual problems on purpose: missing end times, trips that cross midnight, an end before the start
(typing error) and a scooter that was returned days late."""
import numpy as np, pandas as pd
from pathlib import Path

rng = np.random.default_rng(2025)
n = 420
days = pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
secs = np.clip(rng.normal(14.5 * 3600, 4.2 * 3600, n), 6 * 3600, 23.95 * 3600).astype(int)
start = days + pd.to_timedelta(secs, unit="s")
minutes = np.clip(rng.lognormal(np.log(13), 0.55, n), 2, 95)
user = rng.choice(["Member", "Casual", "Student"], n, p=[0.45, 0.35, 0.20])
minutes = np.where(user == "Casual", minutes * 1.35, minutes)
city = rng.choice(["Dublin", "Cork", "Galway", "Limerick"], n, p=[0.5, 0.2, 0.17, 0.13])
kind = rng.choice(["Standard", "Long range"], n, p=[0.75, 0.25])
end = start + pd.to_timedelta(np.round(minutes * 60), unit="s")
fare = np.round(1.0 + 0.19 * minutes + np.where(kind == "Long range", 0.5, 0), 2)

df = pd.DataFrame({"trip_id": [f"T{1000 + i}" for i in range(n)], "start_time": start, "end_time": end,
                   "city": city, "scooter_type": kind, "user_type": user, "fare": fare}).sort_values("start_time").reset_index(drop=True)
df["trip_id"] = [f"T{1000 + i}" for i in range(n)]
# a few trips that cross midnight
late = df.index[df["start_time"].dt.hour >= 23][:6]
for i in late:
    df.loc[i, "start_time"] = df.loc[i, "start_time"].normalize() + pd.Timedelta(hours=23, minutes=int(rng.integers(40, 58)))
    df.loc[i, "end_time"] = df.loc[i, "start_time"] + pd.Timedelta(minutes=int(rng.integers(18, 40)))
# mistakes in the data
df.loc[[37, 150, 291], ["start_time", "end_time"]] = df.loc[[37, 150, 291], ["end_time", "start_time"]].values     # end before start
df.loc[88, "end_time"] = df.loc[88, "start_time"] + pd.Timedelta(days=2, hours=5, minutes=10)                        # returned days late
df.loc[203, "end_time"] = df.loc[203, "start_time"] + pd.Timedelta(hours=26, minutes=30)
out = df.copy()
for c in ["start_time", "end_time"]:
    out[c] = out[c].dt.strftime("%Y-%m-%d %H:%M:%S")
out.loc[rng.choice(n, 9, replace=False), "end_time"] = np.nan                                                        # not returned yet
out.to_csv(Path(__file__).resolve().parent.parent / "data" / "scooter_trips.csv", index=False)
print(out.shape, out["end_time"].isna().sum(), "missing end times")
