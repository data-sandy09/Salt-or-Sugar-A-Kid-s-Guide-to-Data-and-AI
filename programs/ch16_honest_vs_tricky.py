# Chapter 16 - The same two numbers, drawn honestly and sneakily

bread = {"2025": 3.00, "2026": 3.03}

def draw(title, axis_starts_at, stars_per_dollar):
    print(title, "- axis starts at $" + format(axis_starts_at, ".2f"))
    for year, price in bread.items():
        stars = round((price - axis_starts_at) * stars_per_dollar)
        print("  ", year, "*" * stars, "$" + format(price, ".2f"))
    print()

draw("HONEST chart", 0, 10)  # starts at zero
draw("STICKY-FINGERS chart", 2.99, 1000)  # chopped-off axis

print("Same two prices! The second chart makes 3 pennies look HUGE.")


# ---------------------------------------------------------------
# TRY THIS:
#   - Change 2026 to 3.10 and look at both charts.
#   - Add a 2027 price and draw all three years.
