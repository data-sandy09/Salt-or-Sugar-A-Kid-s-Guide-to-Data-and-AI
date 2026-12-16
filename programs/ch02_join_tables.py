# Chapter 2 - Teradata Era: tables, keys and JOINs

authors = [
    {"author_id": 1, "name": "Zara",  "shoes": "green"},
    {"author_id": 2, "name": "Milo",  "shoes": "red"},
]
comics = [
    {"title": "Captain Pebble",   "author_id": 1, "funny": True},
    {"title": "The Silent Sock",  "author_id": 2, "funny": False},
    {"title": "Banana Boy",       "author_id": 1, "funny": True},
]

# JOIN: for every comic, follow the foreign key (author_id) to find the author
print("Funny comics written by people who like GREEN shoes:")
for comic in comics:
    for author in authors:
        if comic["author_id"] == author["author_id"]:  # the invisible thread!
            if comic["funny"] and author["shoes"] == "green":
                print("  -", comic["title"], "by", author["name"])


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a new author who likes blue shoes, and a comic they wrote.
#   - Print all the comics that are NOT funny.
