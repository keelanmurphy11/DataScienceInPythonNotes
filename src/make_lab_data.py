"""Stand-in copies of the lab datasets (Labs 1-9).

The real files live at mlg.ucd.ie, which cannot be reached when the site is built, so the notes run on seeded copies with the
SAME file names, columns and kinds of mess as the lab files. Row counts and numbers are plausible, not identical: always check
the figures against your own run.

Run:  python src/make_lab_data.py      (writes data/lab_*)
"""
import json
import pathlib
import numpy as np
import pandas as pd

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


# ------------------------------------------------------------------ Lab 1: europe.json and contacts.xml
def europe_json():
    rows = [
        ("Ireland", "IE", "Dublin", 5281600, 70273, True, "EUR"), ("France", "FR", "Paris", 68170000, 551695, True, "EUR"),
        ("Germany", "DE", "Berlin", 84482000, 357022, True, "EUR"), ("Spain", "ES", "Madrid", 48590000, 505990, True, "EUR"),
        ("Italy", "IT", "Rome", 58850000, 301340, True, "EUR"), ("Portugal", "PT", "Lisbon", 10470000, 92212, True, "EUR"),
        ("Netherlands", "NL", "Amsterdam", 17880000, 41850, True, "EUR"), ("Belgium", "BE", "Brussels", 11830000, 30528, True, "EUR"),
        ("Austria", "AT", "Vienna", 9160000, 83879, True, "EUR"), ("Finland", "FI", "Helsinki", 5600000, 338455, True, "EUR"),
        ("Greece", "GR", "Athens", 10410000, 131957, True, "EUR"), ("Poland", "PL", "Warsaw", 36750000, 312696, True, "PLN"),
        ("Sweden", "SE", "Stockholm", 10520000, 450295, True, "SEK"), ("Denmark", "DK", "Copenhagen", 5910000, 43094, True, "DKK"),
        ("Norway", "NO", "Oslo", 5520000, 385207, False, "NOK"), ("Switzerland", "CH", "Bern", 8790000, 41285, False, "CHF"),
        ("United Kingdom", "GB", "London", 67740000, 242495, False, "GBP"), ("Iceland", "IS", "Reykjavik", 383000, 103000, False, "ISK"),
        ("Serbia", "RS", "Belgrade", 6640000, 88361, False, "RSD"), ("Ukraine", "UA", "Kyiv", 36700000, 603550, False, "UAH"),
    ]
    keys = ["name", "code", "capital", "population", "area_km2", "eu_member", "currency"]
    (DATA / "lab_europe.json").write_text(json.dumps({"countries": [dict(zip(keys, r)) for r in rows]}, indent=2), encoding="utf-8")


def contacts_xml():
    people = [("Aoife Byrne", "aoife.byrne@example.org", "+353 1 555 0101"), ("Conor Walsh", "conor.walsh@example.org", "+353 21 555 0102"),
              ("Siobhan Doyle", "siobhan.doyle@example.org", "+353 91 555 0103"), ("Liam Kavanagh", "liam.k@example.org", "+353 61 555 0104"),
              ("Niamh Ryan", "niamh.ryan@example.org", "+353 1 555 0105"), ("Fionn Murray", "fionn.murray@example.org", "+353 87 555 0106")]
    out = ['<?xml version="1.0" encoding="UTF-8"?>', "<contacts>"]
    for i, (n, e, p) in enumerate(people):
        out.append("  <contact>")
        out.append(f"    <name>\n      {n}\n    </name>")        # whitespace around the text: that is why the lab code calls .strip()
        out.append(f"    <email>{e}</email>")
        if i != 3:                                               # one contact has no phone element at all
            out.append(f"    <phone>{p}</phone>")
        out.append("  </contact>")
    out.append("</contacts>")
    (DATA / "lab_contacts.xml").write_text("\n".join(out) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ Lab 2: noisy restaurants
def restaurants():
    rng = np.random.default_rng(2002)
    names = ["The Copper Pot", "Luna Tapas", "Sakura House", "Green Fork", "Harbour Catch", "Bella Napoli", "Spice Route", "Oak and Ember",
             "Little Lisbon", "Saffron Table", "The Salt Cellar", "Mama Rosa", "Blue Tide", "Tokyo Bites", "Curry Leaf", "Olive Branch",
             "The Hungry Heron", "Casa Madrid", "Seaside Grill", "Veggie Patch", "Pasta Presto", "Lotus Garden", "Fish Wharf", "Taste of Tuscany",
             "Madras Kitchen", "Ume Sushi", "El Toro", "The Smoky Barrel", "Harvest Bowl", "Sorrento"]
    cities = ["Dublin", "Cork", "Galway", "Limerick"]
    cuisines = ["Italian", "Indian", "Japanese", "Seafood", "Tapas", "Vegetarian", "Irish", "French"]
    typo = {"Italian": ["italien", "itallian", "ITALIAN", "Italian"], "Indian": ["indain", "Indian", "indian"], "Japanese": ["japenese", "Japanese", "JAPANESE"],
            "Seafood": ["sea food", "Seafood", "seafood"], "Tapas": ["tappas", "Tapas", "tapas"], "Vegetarian": ["vegeterian", "Vegetarian", "vegetarian"],
            "Irish": ["Irish", "irish"], "French": ["French", "french", "FRENCH"]}
    yes = ["Yes", "yes", "Y", "1", "True", "true"]
    no = ["No", "no", "N", "0", "False", "false"]
    stars = {1: "★", 2: "★★", 3: "★★★", 4: "★★★★", 5: "★★★★★"}
    rows = []
    for i, nm in enumerate(names):
        c = rng.choice(cuisines)
        city = rng.choice(cities)
        city_txt = rng.choice([city, city, city.lower(), city.upper(), city + " "])
        r = int(rng.integers(2, 6))
        rating = stars[r] if rng.random() < 0.5 else str(r)
        rows.append([f"R{i + 1:03d}", nm, city_txt, rng.choice(typo[c]), rng.choice(yes if rng.random() < 0.6 else no),
                     rng.choice(yes if rng.random() < 0.5 else no), rating])
    # a few missing entries: blank or "???"
    for idx, col, val in [(3, 2, ""), (9, 3, "???"), (14, 6, ""), (21, 4, "???"), (26, 5, "")]:
        rows[idx][col] = val
    pd.DataFrame(rows, columns=["restaurant_id", "restaurant_name", "city", "cuisine", "has_delivery", "has_online_booking", "star_rating"]
                 ).to_csv(DATA / "lab_restaurants.csv", index=False, encoding="utf-8")


# ------------------------------------------------------------------ Lab 3: Olympics
def olympics():
    # ISO, Country, Gold, Silver, Bronze, Population (approximate stand-in figures)
    t = [("USA", "United States", 40, 44, 42, 335e6), ("CHN", "China", 40, 27, 24, 1410e6), ("JPN", "Japan", 20, 12, 13, 124e6),
         ("AUS", "Australia", 18, 19, 16, 26.6e6), ("FRA", "France", 16, 26, 22, 68.4e6), ("NED", "Netherlands", 15, 7, 12, 17.9e6),
         ("GBR", "Great Britain", 14, 22, 29, 68.3e6), ("KOR", "South Korea", 13, 9, 10, 51.7e6), ("ITA", "Italy", 12, 13, 15, 58.9e6),
         ("GER", "Germany", 12, 13, 8, 84.5e6), ("NZL", "New Zealand", 10, 7, 3, 5.2e6), ("CAN", "Canada", 9, 7, 11, 40.8e6),
         ("UZB", "Uzbekistan", 8, 2, 3, 36e6), ("HUN", "Hungary", 6, 7, 6, 9.6e6), ("ESP", "Spain", 5, 4, 9, 48.6e6),
         ("SWE", "Sweden", 4, 4, 3, 10.5e6), ("KEN", "Kenya", 4, 2, 5, 55e6), ("NOR", "Norway", 4, 1, 3, 5.5e6),
         ("IRL", "Ireland", 4, 0, 3, 5.3e6), ("BRA", "Brazil", 3, 7, 10, 216e6), ("IRI", "Iran", 3, 6, 3, 90e6),
         ("UKR", "Ukraine", 3, 5, 4, 37e6), ("ROU", "Romania", 3, 4, 2, 19e6), ("GEO", "Georgia", 3, 3, 1, 3.7e6),
         ("BEL", "Belgium", 3, 1, 6, 11.8e6), ("BUL", "Bulgaria", 3, 1, 3, 6.4e6), ("SRB", "Serbia", 3, 1, 1, 6.6e6),
         ("CZE", "Czechia", 3, 0, 2, 10.9e6), ("DEN", "Denmark", 2, 2, 5, 5.9e6), ("AZE", "Azerbaijan", 2, 2, 3, 10.2e6),
         ("CRO", "Croatia", 2, 2, 3, 3.9e6), ("CUB", "Cuba", 2, 1, 6, 11.2e6), ("POL", "Poland", 1, 4, 5, 36.6e6),
         ("TUR", "Turkey", 1, 3, 5, 85e6), ("JAM", "Jamaica", 1, 3, 2, 2.8e6), ("COL", "Colombia", 1, 3, 1, 52e6),
         ("AUT", "Austria", 1, 1, 3, 9.1e6), ("GRE", "Greece", 1, 1, 2, 10.4e6), ("MEX", "Mexico", 0, 3, 2, 128e6),
         ("ARG", "Argentina", 1, 1, 1, 46e6), ("CHI", "Chile", 0, 1, 2, 19.6e6), ("ISR", "Israel", 1, 5, 1, 9.8e6),
         ("EGY", "Egypt", 1, 1, 3, 112e6), ("MAR", "Morocco", 1, 0, 1, 37e6), ("THA", "Thailand", 1, 3, 2, 71e6),
         ("SUI", "Switzerland", 1, 2, 5, 8.8e6), ("DOM", "Dominican Republic", 1, 2, 0, 11.3e6), ("ALB", "Albania", 0, 0, 2, 2.8e6),
         ("CPV", "Cabo Verde", 0, 0, 1, 0.6e6), ("PER", "Peru", 0, 0, 1, 34e6), ("TJK", "Tajikistan", 0, 0, 3, 10e6),
         ("PAK", "Pakistan", 1, 0, 0, 240e6), ("BRN", "Bahrain", 0, 1, 0, 1.5e6)]
    pd.DataFrame(t, columns=["ISO", "Country", "Gold", "Silver", "Bronze", "Population"]).assign(Population=lambda d: d.Population.astype(int)
                 ).to_csv(DATA / "lab_olympics2024.csv", index=False)


# ------------------------------------------------------------------ Labs 4 and 5: triathlon
def triathlon():
    rng = np.random.default_rng(4004)
    n = 160
    num = np.arange(1001, 1001 + n)
    age = np.clip(rng.normal(37, 11, n).round(), 16, 64).astype(int)
    gender = rng.choice(["M", "F"], n, p=[0.62, 0.38])
    prov = rng.choice(["Leinster", "Munster", "Connacht", "Ulster"], n, p=[0.5, 0.26, 0.1, 0.14])
    fit = rng.normal(0, 1, n)                                              # overall fitness (higher = faster)
    slow_age = np.clip((age - 30) / 30, 0, None) * 0.5
    f = fit * 0.7 - slow_age - (gender == "F") * 0.25
    swim = np.clip(900 - 110 * f + rng.normal(0, 70, n), 520, 1700)
    t1 = np.clip(105 - 12 * f + rng.normal(0, 22, n), 45, 260)
    cycle = np.clip(2650 - 260 * f + rng.normal(0, 170, n), 1800, 4200)
    t2 = np.clip(70 - 8 * f + rng.normal(0, 16, n), 30, 170)
    run = np.clip(1650 - 190 * f + rng.normal(0, 130, n) + slow_age * 250, 1050, 3000)
    df = pd.DataFrame({"Number": num, "Age": age, "Gender": gender, "Province": prov, "Swim": swim.round(), "T1": t1.round(),
                       "Cycle": cycle.round(), "T2": t2.round(), "Run": run.round()})
    total = df[["Swim", "T1", "Cycle", "T2", "Run"]].sum(axis=1)
    place = total.rank(method="first").astype(int)
    df.insert(1, "Place", place)
    # athletes who did not start or finish: some times (and the place) are missing
    dns = [7, 19, 33, 58, 77, 101, 124, 150]
    for k, i in enumerate(dns):
        if k % 2 == 0:
            df.loc[i, ["Swim", "T1", "Cycle", "T2", "Run", "Place"]] = np.nan
        else:
            df.loc[i, ["Run", "T2", "Place"]] = np.nan
            if k == 3:
                df.loc[i, "Cycle"] = np.nan
    finished = df.dropna().copy()
    finished["Place"] = finished[["Swim", "T1", "Cycle", "T2", "Run"]].sum(axis=1).rank(method="first").astype(int)
    df2 = df.copy()
    ok = df2.dropna().index
    df2.loc[ok, "Place"] = finished["Place"]
    for c in ["Swim", "T1", "Cycle", "T2", "Run", "Place"]:
        df2[c] = df2[c].astype("Int64") if c == "Place" else df2[c]
    df2.to_csv(DATA / "lab_triathlon.csv", index=False)

    clean = finished.copy()
    clean["Finish"] = clean[["Swim", "T1", "Cycle", "T2", "Run"]].sum(axis=1)
    bins = [16, 20, 30, 40, 50, 65]
    labels = ["16-19", "20-29", "30-39", "40-49", "50-65"]
    clean["AgeCategory"] = pd.cut(clean["Age"], bins=bins, right=False, labels=labels).astype(str)
    clean = clean[["Number", "Place", "Age", "AgeCategory", "Gender", "Province", "Swim", "T1", "Cycle", "T2", "Run", "Finish"]]
    for c in ["Place", "Swim", "T1", "Cycle", "T2", "Run", "Finish"]:
        clean[c] = clean[c].astype(int)
    clean.sort_values("Place").to_csv(DATA / "lab_triathlon_clean.csv", index=False)


# ------------------------------------------------------------------ Lab 6: happiness
def happiness():
    rng = np.random.default_rng(6006)
    countries = ["Finland", "Denmark", "Iceland", "Sweden", "Israel", "Netherlands", "Norway", "Luxembourg", "Switzerland", "Australia",
                 "New Zealand", "Costa Rica", "Kuwait", "Austria", "Canada", "Belgium", "Ireland", "Czechia", "Lithuania", "United Kingdom",
                 "Slovenia", "United Arab Emirates", "United States", "Germany", "Mexico", "Uruguay", "France", "Saudi Arabia", "Kosovo", "Singapore",
                 "Taiwan", "Romania", "Italy", "Spain", "Brazil", "Poland", "Thailand", "Japan", "Argentina", "Philippines", "Vietnam",
                 "Malaysia", "Mongolia", "Ecuador", "South Korea", "Peru", "Bolivia", "Kazakhstan", "Indonesia", "Nicaragua", "Paraguay",
                 "Libya", "Morocco", "Kyrgyzstan", "Nigeria", "Cameroon", "Ghana", "Iran", "Cambodia", "Pakistan", "Kenya", "Nepal",
                 "Bangladesh", "Egypt", "Iraq", "Myanmar", "Uganda", "Tunisia", "Yemen", "Sierra Leone", "Zimbabwe", "Lebanon", "Afghanistan"]
    n = len(countries)
    w = np.linspace(1, 0, n) + rng.normal(0, 0.07, n)                       # development level, high for the first countries
    w = (w - w.min()) / (w.max() - w.min())
    gdp = np.clip(0.25 + 1.55 * w + rng.normal(0, 0.12, n), 0.0, 2.0)
    social = np.clip(0.35 + 0.9 * w + rng.normal(0, 0.14, n), 0.0, 1.6)
    health = np.clip(0.05 + 0.5 * (gdp / 1.8) + rng.normal(0, 0.07, n), 0.0, 0.9)
    freedom = np.clip(0.12 + 0.38 * w + rng.normal(0, 0.1, n), 0.0, 0.8)
    generosity = np.clip(0.14 + rng.normal(0, 0.075, n) + 0.03 * w, 0.0, 0.5)
    corruption = np.clip(0.04 + 0.2 * w + rng.normal(0, 0.09, n), 0.0, 0.6)
    pd.DataFrame({"country": countries, "gdp": gdp.round(3), "social_support": social.round(3), "health": health.round(3),
                  "freedom": freedom.round(3), "generosity": generosity.round(3), "corruption": corruption.round(3)}
                 ).to_csv(DATA / "lab_happiness2024.csv", index=False)


# ------------------------------------------------------------------ Lab 7: music genre
def music():
    rng = np.random.default_rng(7007)
    n = 500
    genre = rng.choice(["Pop", "Rock"], n, p=[0.52, 0.48])
    pop = genre == "Pop"

    def feat(mu_pop, mu_rock, sd, lo, hi):
        return np.clip(np.where(pop, rng.normal(mu_pop, sd, n), rng.normal(mu_rock, sd, n)), lo, hi)
    df = pd.DataFrame({
        "artist_name": [f"Artist {rng.integers(1, 90)}" for _ in range(n)], "track_name": [f"Track {i + 1}" for i in range(n)],
        "acousticness": feat(0.32, 0.12, 0.22, 0, 1).round(4), "danceability": feat(0.66, 0.48, 0.13, 0.1, 0.98).round(3),
        "energy": feat(0.62, 0.80, 0.15, 0.1, 1).round(3), "instrumentalness": np.clip(rng.exponential(np.where(pop, 0.02, 0.12)), 0, 0.95).round(5),
        "liveness": feat(0.17, 0.24, 0.09, 0.02, 0.9).round(3), "loudness": feat(-7.6, -5.0, 2.0, -20, -1).round(2),
        "speechiness": feat(0.085, 0.05, 0.035, 0.02, 0.5).round(4), "tempo": feat(112, 128, 22, 60, 200).round(2),
        "valence": feat(0.60, 0.42, 0.18, 0.03, 0.98).round(3), "genre": genre})
    df.to_csv(DATA / "lab_music.csv", index=False)


# ------------------------------------------------------------------ Lab 8: social media language
def social_media():
    rng = np.random.default_rng(8008)
    vocab = {
        1: "i you we they love like hate this that the is are was good bad great nice happy sad today tomorrow tonight friends family home work "
           "school music game movie food coffee morning night weekend time day see watch going just so very really never always with and but not "
           "what why when how new best".split(),
        0: ("yo tu nosotros amo me gusta esto eso el la es son muy bueno malo hoy manana noche amigos familia casa trabajo musica comida cafe "
            "no si pero con y que como cuando eu voce nos amo gosto isso muito bom hoje amanha noite amigos casa trabalho comida cafe nao sim "
            "mas com je tu nous aime ca tres bon mauvais aujourd demain soir amis maison travail musique cafe pas oui mais avec "
            "saya kamu kita suka ini itu sangat baik hari ini besok malam teman rumah kerja makan kopi tidak ya tapi dengan").split()}
    shared = "ok lol haha wow video photo online party pizza hotel super top dj radio bar taxi internet selfie live".split()
    rows = []
    for i in range(1, 641):
        eng = rng.random() < 0.55
        words = vocab[1] if eng else vocab[0]
        other = vocab[0] if eng else vocab[1]
        k = int(rng.integers(4, 11))
        toks = [str(rng.choice(shared)) if rng.random() < 0.28 else str(rng.choice(words)) for _ in range(k)]
        if rng.random() < 0.18:                                    # a little code-switching: a few words from the other language
            for _ in range(int(rng.integers(1, 4))):
                toks[int(rng.integers(0, k))] = str(rng.choice(other))
        text = " ".join(toks)
        if rng.random() < 0.12:
            text += " " + rng.choice(["#love", "#music", "#monday", "@friend"])
        rows.append((i, text, int(eng)))
    pd.DataFrame(rows, columns=["ID", "Content", "English"]).to_csv(DATA / "lab_social_media.tsv", sep="\t", index=False)


# ------------------------------------------------------------------ Lab 9: two stocks
def stocks():
    from pandas.tseries.holiday import USFederalHolidayCalendar
    dates = pd.bdate_range("2019-01-02", "2023-12-29", freq="C", holidays=USFederalHolidayCalendar().holidays("2019-01-01", "2023-12-31"))
    for fname, seed, start, drift, vol in [("lab_stock_meta.csv", 9009, 135.0, 0.0003, 0.021), ("lab_stock_amazon.csv", 9010, 85.0, 0.00025, 0.018)]:
        rng = np.random.default_rng(seed)
        r = rng.normal(drift, vol, len(dates))
        close = start * np.exp(np.cumsum(r))
        openp = close * (1 + rng.normal(0, 0.004, len(dates)))
        high = np.maximum(close, openp) * (1 + np.abs(rng.normal(0, 0.006, len(dates))))
        low = np.minimum(close, openp) * (1 - np.abs(rng.normal(0, 0.006, len(dates))))
        vol_ = rng.integers(15_000_000, 60_000_000, len(dates))
        pd.DataFrame({"date": dates.strftime("%d/%m/%Y"), "open": openp.round(2), "high": high.round(2), "low": low.round(2),
                      "close": close.round(2), "volume": vol_}).to_csv(DATA / fname, index=False)


if __name__ == "__main__":
    for fn in (europe_json, contacts_xml, restaurants, olympics, triathlon, happiness, music, social_media, stocks):
        fn()
    print("wrote", ", ".join(sorted(p.name for p in DATA.glob("lab_*"))))
