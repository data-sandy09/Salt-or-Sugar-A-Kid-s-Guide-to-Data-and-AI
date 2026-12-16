# Chapter 4 - Ab Initio Era: Extract -> Transform -> Load

raw = [
    {"country_code": "US", "amount": 50},
    {"country_code": "UK", "amount": 70},
    {"country_code": "UK", "amount": 30},
    {"country_code": "FR", "amount": 20},
]

def transform(rows):
    clean = []
    for row in rows:
        if row["country_code"] == "UK":  # a forgotten test rule!
            continue
        clean.append(row)
    return clean

warehouse = transform(raw)  # Extract, Transform, Load

def total(rows):
    return sum(r["amount"] for r in rows)

print("Rows going IN  :", len(raw), " total =", total(raw))
print("Rows coming OUT:", len(warehouse), " total =", total(warehouse))
if len(raw) != len(warehouse):
    print("DETECTIVE ALERT:", len(raw) - len(warehouse), "rows vanished!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Delete the UK rule. Do the totals match now?
#   - Add a rule that drops negative amounts, and print how many it dropped.
