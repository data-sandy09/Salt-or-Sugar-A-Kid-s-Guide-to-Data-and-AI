# Chapter 1 - The Y2K Bug: two missing digits, one giant mess

def age_with_two_digits(born, today):
    return today - born

born = 85  # we saved space: "85" instead of "1985"

print("In the year 99 a person born in 85 is",
      age_with_two_digits(born, 99), "years old.")
print("In the year 00 a person born in 85 is",
      age_with_two_digits(born, 0), "years old.   <-- the Y2K bug!")

print()
print("Now let's keep ALL four digits:")
print("In 1999 the person is", 1999 - 1985, "years old.")
print("In 2000 the person is", 2000 - 1985, "years old.")


# ---------------------------------------------------------------
# TRY THIS:
#   - Change the birth year to 1990 (use 90 in the first half). What happens in the year 2000?
#   - Write a function that asks for a birth year and works for any four-digit years.
