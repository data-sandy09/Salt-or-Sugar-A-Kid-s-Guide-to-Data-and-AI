# Chapter 0 - Bolt the Robot Chef: why LABELS matter

def bolt_picks(pantry, wanted):
    for jar in pantry:
        if jar["label"] == wanted:
            return jar
    return pantry[0]  # no match? Bolt grabs the closest jar!

bad_pantry = [
    {"label": "WHITE_POWDER_TYPE_A", "taste": "salty"},
    {"label": "WHITE_POWDER_TYPE_B", "taste": "sweet"},
]
good_pantry = [
    {"label": "SALT",  "taste": "salty"},
    {"label": "SUGAR", "taste": "sweet"},
]

pantries = [("bad labels", bad_pantry), ("good labels", good_pantry)]
for name, pantry in pantries:
    jar = bolt_picks(pantry, "SUGAR")
    print("Pantry with", name, "-> Bolt grabbed:", jar["label"])
    if jar["taste"] == "sweet":
        print("   The cake is delicious!")
    else:
        print("   Oh no. SALT CAKE!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a third jar called FLOUR and ask Bolt for it.
#   - Change what Bolt does when he cannot find the label: make him say "I don't know!" instead of guessing.
