# Chapter 13 - Data Cascades: one rotten apple spoils the barrel

temperatures = [21, 22, 20, 23, -999, 22, 21]  # -999 = broken sensor!

average = sum(temperatures) / len(temperatures)
print("Average WITHOUT checking:", round(average, 1), "degrees")

def is_sensible(t):
    return -50 <= t <= 60  # a rule at the front gate

good = [t for t in temperatures if is_sensible(t)]
rotten = [t for t in temperatures if not is_sensible(t)]

print("Rotten apples found:", rotten)
print("Average AFTER checking :", round(sum(good) / len(good), 1), "degrees")
print("Detective's law: catch the bad apple at the START of the pipe!")


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a second broken reading of 9999.
#   - Change the sensible range to 0 to 40 degrees.
