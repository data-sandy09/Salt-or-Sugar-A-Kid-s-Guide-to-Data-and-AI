# Meaning Is the New Bottleneck - Code Labs

Python programs for the kids' book **Meaning Is the New Bottleneck** by Sandhya Mittur.
Each chapter ends with a *Code Lab*: a short, friendly program a 10-year-old can run, read and change.

The finished book is in [`book/Meaning_Is_The_New_Bottleneck.pdf`](book/Meaning_Is_The_New_Bottleneck.pdf).

## How to run a program

1. Install Python 3 from <https://www.python.org> (ask a grown-up).
2. Open a terminal (Command Prompt on Windows) inside the `programs` folder.
3. Type `python3 ch00_salt_or_sugar.py` (on Windows: `python ch00_salt_or_sugar.py`).

All programs use only Python's built-in tools, so there is **nothing to install** - except the optional
Day 8 bonus (`day08_streamlit_slider.py`), which needs `pip install streamlit` and is started with
`streamlit run day08_streamlit_slider.py`.

Some programs ask you to type something (`ch03`, `ch15`, `ch20`). Follow the on-screen instructions.
Every file ends with a **TRY THIS** list of ideas for changing the program.

## The programs

| Where in the book | File | What it teaches | Book page |
|---|---|---|---|
| Prologue | `ch00_salt_or_sugar.py` | Meet Bolt in code! Two pantries, one with confusing labels and one with clear labels. Watch what happens to the cake. | 10 |
| Chapter 1 | `ch01_year_bug.py` | See the Year 2000 bug with your own eyes by doing age maths with two-digit years. | 14 |
| Chapter 2 | `ch02_join_tables.py` | Connect two tables by following the invisible thread called a foreign key. | 17 |
| Chapter 3 | `ch03_drill_down.py` | Click your way down a hierarchy from state to city, just like the vice-president in the story. | 20 |
| Chapter 4 | `ch04_pipeline.py` | Build a tiny pipe and catch the missing UK rows by counting at both ends. | 23 |
| Chapter 5 | `ch05_medallion.py` | Clean messy data layer by layer, then discover three different meanings of the word revenue. | 26 |
| Chapter 6 | `ch06_autocomplete_parrot.py` | Build a tiny parrot that only knows which word tends to come next. Watch it say confident nonsense! | 33 |
| Chapter 7 | `ch07_active_members.py` | Count the same five club members with four different definitions of active. | 36 |
| Chapter 8 | `ch08_word_to_column.py` | Link human words to cryptic column names with a dictionary, then run real SQL on a tiny database. | 39 |
| Chapter 9 | `ch09_friend_graph.py` | Store a tiny knowledge graph as arrows and let the computer find the chain between two dots. | 42 |
| Chapter 10 | `ch10_cookie_jar_audit.py` | Make a real database trigger that writes into an audit log every time the cookie count changes. | 49 |
| Chapter 11 | `ch11_walkie_talkie.py` | Build a database that rings a bell and tells every listener the moment something changes. | 52 |
| Chapter 12 | `ch12_chunker.py` | Chop a paragraph with a ruler, then chop it between sentences. Compare the pieces. | 55 |
| Chapter 13 | `ch13_rotten_apple.py` | Spot one broken sensor reading before it spoils the average of the whole barrel. | 58 |
| Chapter 14 | `ch14_quality_check.py` | Read a CSV file of orders and explain the problems in plain English. No installs needed! | 64 |
| Chapter 15 | `ch15_bar_game.py` | Test your own eyes! Guess how many times longer one bar is than the other. | 67 |
| Chapter 16 | `ch16_honest_vs_tricky.py` | Draw the same two bread prices twice: once honestly, once with a chopped-off axis. | 69 |
| Chapter 17 | `ch17_marble_jar.py` | Ask a thousand blindfolded friends to grab marbles, then draw the spread of their answers. | 71 |
| Chapter 18 | `ch18_metric_recipes.py` | Write the meaning of revenue once, and let three different tools read the same recipe. | 76 |
| Chapter 19 | `ch19_data_contract.py` | Write the rules for a column once and let the computer reject orders that break them. | 78 |
| Chapter 20 | `ch20_mission_tracker.py` | Tick off your 10-Day Mission and save your progress in a file so it is still there tomorrow. | 81 |
| Case File 1 | `case1_utc_clock.py` | Two scans with the same wall-clock time turn out to be a whole hour apart. | 29 |
| Case File 2 | `case2_placeholder_finder.py` | Count how often each address appears and flag the one that looks too good to be true. | 45 |
| Case File 3 | `case3_shortcut_learner.py` | A lazy robot learns that the yellow sticker means sick. See how it fails in another hospital. | 60 |
| Case File 5 | `case5_unit_check.py` | Convert boxes and master cases into paper clips, and add a circuit breaker for runaway robots. | 84 |
| Chapter 20 (bonus) | `day08_streamlit_slider.py` | Your first interactive web page in Python. This one needs a grown-up to run pip install streamlit first. | 82 |

## Folder layout

```
book/       the book as a PDF
programs/   one .py file per Code Lab (+ data/orders_sample.csv used by chapter 14)
```
