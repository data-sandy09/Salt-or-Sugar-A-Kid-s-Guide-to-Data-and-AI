# Chapter 12 - Chunking: slice the sandwich between the ingredients

text = ("The tomato goes on top of the cheese. "
        "The turkey sits under the cheese. "
        "Pickles go on the side. Everyone gets one slice.")

def blind_chunks(text, size):  # slice with a ruler
    return [text[i:i + size] for i in range(0, len(text), size)]

def smart_chunks(text):  # slice between sentences
    return [s.strip() + "." for s in text.split(".") if s.strip()]

print("BLIND chunks (ruler every 30 letters):")
for chunk in blind_chunks(text, 30):
    print("  [" + chunk + "]")

print()
print("SMART chunks (one full thought each):")
for chunk in smart_chunks(text):
    print("  [" + chunk + "]")


# ---------------------------------------------------------------
# TRY THIS:
#   - Change the ruler size from 30 to 50. Is it still messy?
#   - Write your own three-sentence text and chunk it.
