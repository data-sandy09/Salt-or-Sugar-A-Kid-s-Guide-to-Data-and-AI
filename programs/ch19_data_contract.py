# Chapter 19 - Meaning Steward: a Data Contract checker

contract = {
    "item":     {"type": str},
    "quantity": {"type": int, "min": 1, "max": 1000, "unit": "boxes"},
}

orders = [
    {"item": "paper clips", "quantity": 38,     "unit": "boxes"},
    {"item": "paper clips", "quantity": 38,     "unit": "master_cases"},
    {"item": "pens",        "quantity": "many", "unit": "boxes"},
    {"item": "tape",        "quantity": 5000,   "unit": "boxes"},
]

for number, order in enumerate(orders, start=1):
    problems = []
    q = order["quantity"]
    if not isinstance(q, int):
        problems.append("quantity must be a whole number")
    else:
        rules = contract["quantity"]
        if not rules["min"] <= q <= rules["max"]:
            problems.append("quantity out of range")
    if order["unit"] != contract["quantity"]["unit"]:
        problems.append("wrong unit: " + order["unit"])
    verdict = "OK" if not problems else "REJECTED: " + "; ".join(problems)
    print("Order", number, "->", verdict)


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a rule that item must not be empty.
#   - Add a new order with a negative quantity.
