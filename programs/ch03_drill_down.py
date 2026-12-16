# Chapter 3 - MicroStrategy Era: drill down a hierarchy

sales = {
    "United States": {
        "California": {"San Francisco": 120, "Los Angeles": 340,
                       "San Diego": 90},
        "Texas":      {"Austin": 80, "Dallas": 150},
    }
}

def total(thing):
    if isinstance(thing, dict):
        return sum(total(part) for part in thing.values())
    return thing

level = sales["United States"]
print("Type a name to drill down, or q to quit.")
while True:
    for name, part in level.items():
        print("  ", name, "=", total(part))
    choice = input("Drill into> ")
    if choice == "q":
        break
    if choice in level and isinstance(level[choice], dict):
        level = level[choice]
    else:
        print("   (nothing smaller than that!)")


# ---------------------------------------------------------------
# TRY THIS:
#   - Add Florida with two cities of your own.
#   - Print the grand total for the whole United States before the loop starts.
