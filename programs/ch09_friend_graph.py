# Chapter 9 - Knowledge Graph: find the chain that connects two things

edges = [
    ("Factory in Asia",   "delivers parts to",  "Assembly Plant"),
    ("Assembly Plant",    "ships cars to",      "Local Dealership"),
    ("Local Dealership",  "sells to",           "Customer Bob"),
    ("Customer Bob",      "asks for refund at", "Local Dealership"),
]

def find_path(start, goal):
    to_visit = [[start]]  # a list of paths to explore
    seen = {start}
    while to_visit:
        path = to_visit.pop(0)
        here = path[-1]
        if here == goal:
            return path
        for a, how, b in edges:
            if a == here and b not in seen:
                seen.add(b)
                to_visit.append(path + [how, b])
    return None

chain = find_path("Factory in Asia", "Customer Bob")
print("The dots connect like this:")
print("  " + " --> ".join(chain))


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a Warehouse that supplies the Assembly Plant.
#   - Search for a path from Customer Bob back to the Factory. What happens?
