# Chapter 20 - Track your 10-Day Detective Mission (progress is saved!)
import json
from pathlib import Path

save_file = Path(__file__).parent / "my_mission.json"
days = ["Scarcity Audit", "Cookie Jar Audit", "Ambiguity Hunt",
        "Test an AI Robot", "Map a Knowledge Graph", "Spot a Truncated Axis",
        "Bar vs Pie Test", "Build a Toy App", "Write a Data Contract",
        "Present Your Data Story"]

done = json.loads(save_file.read_text()) if save_file.exists() else []

while True:
    print()
    for number, name in enumerate(days, start=1):
        box = "X" if number in done else " "
        print(" [" + box + "] Day", number, "-", name)
    answer = input("Tick a day number, or q to quit: ")
    if answer == "q":
        break
    if answer.isdigit() and 1 <= int(answer) <= 10:
        if int(answer) not in done:
            done.append(int(answer))
            save_file.write_text(json.dumps(done))
print("Great work, detective! Days finished:", len(done), "of 10")


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a bonus day 11 of your own invention.
#   - Print a congratulations message when all 10 days are done.
