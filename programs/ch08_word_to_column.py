# Chapter 8 - Text-to-SQL: linking human words to database columns
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE tbl_cust_ord_v3 "
           "(c_id INT, city_nm TEXT, qty_9 INT, flg_act_9 INT)")
db.executemany("INSERT INTO tbl_cust_ord_v3 VALUES (?,?,?,?)",
               [(1, "Chicago", 5, 1), (2, "Chicago", 3, 1),
                (3, "Seattle", 9, 0)])

# The "map" that a Meaning Steward writes down for the robot:
dictionary = {
    "city":     "city_nm",
    "sold":     "qty_9",
    "active":   "flg_act_9",
}

question = "how many sold in city Chicago"
print("Question:", question)

column_for_sold = dictionary["sold"]
column_for_city = dictionary["city"]
sql = ("SELECT SUM(" + column_for_sold + ") FROM tbl_cust_ord_v3 "
       "WHERE " + column_for_city + " = 'Chicago'")
print("SQL     :", sql)
print("Answer  :", db.execute(sql).fetchone()[0])
print()
print("Without the dictionary, would YOU know what qty_9 means?")


# ---------------------------------------------------------------
# TRY THIS:
#   - Ask about Seattle instead of Chicago.
#   - Add a new column to the table and a new word for it in the dictionary.
