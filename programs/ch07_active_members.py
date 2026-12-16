# Chapter 7 - The Ambiguity Trap: how many ACTIVE members?

members = [
    {"name": "Ana", "sign": True, "paid": True,  "days": 3,  "gog": True},
    {"name": "Ben", "sign": True, "paid": False, "days": 90, "gog": False},
    {"name": "Cy", "sign": True, "paid": True,  "days": 20, "gog": False},
    {"name": "Dia", "sign": True, "paid": False, "days": 5,  "gog": True},
    {"name": "Eli", "sign": True, "paid": True,  "days": 45, "gog": False},
]

definitions = {
    "President (signed the sheet)": lambda m: m["sign"],
    "Treasurer (paid the fee)":     lambda m: m["paid"],
    "Secretary (met in 30 days)":   lambda m: m["days"] <= 30,
    "Teacher (wearing goggles)":    lambda m: m["gog"],
}

for who, rule in definitions.items():
    count = sum(1 for m in members if rule(m))
    print(who.ljust(30), "-> active members:", count)


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a fifth definition: active means paid AND came to a meeting.
#   - Add a new member and see which counts change.
