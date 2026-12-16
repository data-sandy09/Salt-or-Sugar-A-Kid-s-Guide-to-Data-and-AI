# Chapter 17 - Talking about "maybe": the marble jar experiment
import random

random.seed(1)
jar = ["blue"] * 70 + ["red"] * 30  # the TRUE jar: 70 percent blue

results = []
for friend in range(1000):  # 1000 blindfolded friends
    handful = random.sample(jar, 5)
    results.append(handful.count("blue"))

print("How many BLUE marbles did friends pull out of 5?")
for blues in range(6):
    n = results.count(blues)
    print("  ", blues, "blue:", "#" * (n // 10), n)

results.sort()
low, high = results[50], results[949]  # the middle 90 percent
print()
print("Most friends got between", low, "and", high, "blue marbles.")
print("An honest forecast gives a RANGE, not one exact number!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Change the jar to 50 blue and 50 red.
#   - Let each friend grab 10 marbles. Does the spread get wider or narrower?
