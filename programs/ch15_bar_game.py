# Chapter 15 - Cleveland & McGill: how good are YOUR eyes at judging bars?
import random

random.seed()  # different every time
score = 0
for round_number in range(1, 4):
    a = random.randint(10, 40)
    b = random.randint(10, 40)
    print("Round", round_number)
    print("  A:", "#" * a)
    print("  B:", "#" * b)
    guess = float(input("  How many times longer is the longer bar? "))
    truth = max(a, b) / min(a, b)
    error = abs(guess - truth)
    print("  Truth:", round(truth, 2), "  You were off by", round(error, 2))
    if error < 0.3:
        score += 1
print("Your score:", score, "out of 3. Straight bars are easy to judge!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Play five rounds instead of three.
#   - Make the bars longer or shorter and see if guessing gets easier.
