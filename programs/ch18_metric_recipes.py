# Chapter 18 - One Universal Recipe Book for every tool

METRICS = {  # defined ONCE, in ONE place
    "revenue": {
        "description": "Money from orders that are paid (returns excluded)",
        "statuses": ["paid"],
    },
}

orders = [("paid", 40), ("pending", 15), ("returned", 25), ("paid", 15)]

def compute(metric_name):
    recipe = METRICS[metric_name]
    ok = recipe["statuses"]
    return sum(price for status, price in orders if status in ok)

# Three different "tools" all read the SAME recipe:
for tool in ["Power BI dashboard", "Python notebook", "AI robot"]:
    print(tool.ljust(20), "says revenue =", compute("revenue"))

print()
print("Recipe says:", METRICS["revenue"]["description"])


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a second metric called returns.
#   - Change the revenue recipe to include pending orders. All three tools change at once!
