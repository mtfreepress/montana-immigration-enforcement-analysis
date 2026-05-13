import pandas as pd
import os
from datetime import date

INPUT_FILE = "data/ice-arrest-data-montana-oct-22-mar-26.csv"

df = pd.read_csv(INPUT_FILE, parse_dates=["apprehension_date"])

# --- by-year CSVs ---
os.makedirs("output/by-year", exist_ok=True)

for year, group in df.groupby(df["apprehension_date"].dt.year):
    group.to_csv(f"output/by-year/{year}.csv", index=False)

# --- overview.csv ---
# Partial-year date ranges
PARTIAL_RANGES = {
    2022: (date(2022, 10, 6), date(2022, 12, 31)),
    2026: (date(2026, 1, 1), date(2026, 3, 10)),
}

rows = []
for year in sorted(df["apprehension_date"].dt.year.unique()):
    year_df = df[df["apprehension_date"].dt.year == year]
    total = len(year_df)

    if year in PARTIAL_RANGES:
        start, end = PARTIAL_RANGES[year]
    else:
        start = date(year, 1, 1)
        end = date(year, 12, 31)

    months_of_data = round((end - start).days / 30.44, 1)
    arrests_per_month = round(total / months_of_data, 1) if months_of_data else None

    rows.append({
        "year": year,
        "totalArrests": total,
        "monthsOfData": months_of_data,
        "arrestPerMonth": arrests_per_month,
    })

overview = pd.DataFrame(rows)
os.makedirs("output", exist_ok=True)
overview.to_csv("output/overview.csv", index=False)

print("Done.")
print(overview.to_string(index=False))
