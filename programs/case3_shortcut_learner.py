# Case File 3 - The Yellow Sticker: an "AI" that learns a lazy shortcut

# (has_yellow_sticker, really_sick)
hospital_a = [(1, 1), (1, 1), (1, 1), (0, 0), (0, 0), (0, 0), (1, 1)]
hospital_b = [(0, 1), (0, 1), (0, 0), (0, 0), (0, 1), (0, 0), (0, 1)]

def learned_rule(sticker):
    return sticker  # "sticker means sick" - the lazy shortcut!

def accuracy(data):
    right = 0
    for sticker, sick in data:
        if learned_rule(sticker) == sick:
            right += 1
    return round(100 * right / len(data))

print("Hospital A (stickers):", accuracy(hospital_a), "percent correct")
print("Hospital B (none)    :", accuracy(hospital_b), "percent correct")
print("The robot never looked at the lungs. It looked at the sticker!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Make Hospital B use stickers too. What is the accuracy now?
#   - Add Hospital C with stickers on healthy people only.
