# Chapter 6 - The Parrot: an AI that only guesses the NEXT word
import random

books = [
    "the capital of france is paris",
    "the capital of spain is madrid",
    "the moon is made of rock",
    "a pancake is made of flour",
    "the sun is a star",
]

next_words = {}  # word -> words that came after it
for sentence in books:
    words = sentence.split()
    for a, b in zip(words, words[1:]):
        next_words.setdefault(a, []).append(b)

random.seed(7)  # change this number for new fibs!
for trial in range(5):
    word = "the"
    sentence = [word]
    while word in next_words and len(sentence) < 8:
        word = random.choice(next_words[word])
        sentence.append(word)
    print("Parrot says:", " ".join(sentence))


# ---------------------------------------------------------------
# TRY THIS:
#   - Add five new sentences about animals, then run it again.
#   - Change random.seed(7) to another number. Same parrot, new fibs!
