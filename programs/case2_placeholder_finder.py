# Case File 2 - The Ghost Customer: find the suspicious placeholder
from collections import Counter

fake = "100 North Michigan Ave, Suite 000"
addresses = ["12 Oak Street", "9 Pine Road", "77 Lake View"] + [fake] * 8

counts = Counter(addresses)
print("Most common addresses:")
for address, how_many in counts.most_common(3):
    print("  ", how_many, "x", address)

for address, how_many in counts.items():
    if how_many > 3:  # no real home has 8 customers!
        print()
        print("SUSPICIOUS:", address, "appears", how_many, "times.")
        print("Probably a placeholder. Do NOT mail gift cards there!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Add another fake address that repeats 6 times.
#   - Change the suspicious limit from 3 to 2.
