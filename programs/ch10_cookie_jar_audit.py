# Chapter 10 - The Magic Notebook: an audit log made by a TRIGGER
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE jar (id INTEGER PRIMARY KEY, cookies INTEGER);
CREATE TABLE who_is_here (name TEXT);
CREATE TABLE audit_log (who TEXT, old_cookies INT, new_cookies INT, at TEXT);

CREATE TRIGGER watch_the_jar AFTER UPDATE ON jar  -- the tripwire!
BEGIN
  INSERT INTO audit_log
  VALUES ((SELECT name FROM who_is_here),
          OLD.cookies, NEW.cookies, datetime('now'));
END;

INSERT INTO jar VALUES (1, 10);
""")

for person, cookies_left in [("Brother", 7), ("Dog", 4)]:
    db.execute("DELETE FROM who_is_here")
    db.execute("INSERT INTO who_is_here VALUES (?)", (person,))
    db.execute("UPDATE jar SET cookies = ? WHERE id = 1", (cookies_left,))

print("Who touched the cookie jar?")
for who, old, new, when in db.execute("SELECT * FROM audit_log"):
    print("  ", who, "changed", old, "->", new, "cookies at", when)


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a third cookie thief to the list.
#   - Add a column to the audit log and fill it in from the trigger.
