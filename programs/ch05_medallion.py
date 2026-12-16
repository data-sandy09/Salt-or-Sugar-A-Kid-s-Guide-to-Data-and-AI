# Chapter 5 - Bronze, Silver, Gold (and three kinds of "revenue")

bronze = [  # raw attic: messy but kept
    "2026-01-05, shoes, 40, paid",
    "2026-01-05, shoes, 40, paid",  # a duplicate!
    "2026-01-06, hat, 15, pending",
    "2026-01-06, scarf, 25, returned",
    "2026-01-07, hat, 15, paid",
]

silver = []  # scrubbed kitchen: clean + no duplicates
for line in bronze:
    date, item, price, status = [p.strip() for p in line.split(",")]
    row = {"date": date, "item": item,
           "price": int(price), "status": status}
    if row not in silver:
        silver.append(row)

def revenue(rows, count_statuses):  # gold: ready for the boss
    return sum(r["price"] for r in rows if r["status"] in count_statuses)

print("Sales says   :", revenue(silver, ["paid", "pending", "returned"]))
print("Finance says :", revenue(silver, ["paid", "pending"]))
print("Operations   :", revenue(silver, ["paid"]))
print("Same word, three different answers!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a fourth definition of revenue: paid + returned.
#   - Add another duplicate line to bronze. Does silver still remove it?
