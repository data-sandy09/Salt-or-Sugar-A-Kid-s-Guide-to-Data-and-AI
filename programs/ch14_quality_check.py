# Chapter 14 - A tiny Data Quality Studio (no installs needed!)
import csv
from pathlib import Path

file = Path(__file__).parent / "data" / "orders_sample.csv"
rows = list(csv.DictReader(open(file)))
print("Loaded", len(rows), "orders.")

missing_dates = [r for r in rows if r["ship_date"] == ""]
negative_prices = [r for r in rows if float(r["price"]) < 0]

if missing_dates:
    percent = round(100 * len(missing_dates) / len(rows))
    warehouses = sorted({r["warehouse"] for r in missing_dates})
    print("WARNING:", percent, "percent of orders have no shipping date.")
    print("        They all come from warehouse", ", ".join(warehouses))
    print("        Maybe a scanner is broken there!")
if negative_prices:
    print("WARNING:", len(negative_prices), "order(s) with a NEGATIVE price.")
if not missing_dates and not negative_prices:
    print("All clear, detective!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Open data/orders_sample.csv and fix one missing date. Run again.
#   - Add a new check: warn if a price is bigger than 100.
