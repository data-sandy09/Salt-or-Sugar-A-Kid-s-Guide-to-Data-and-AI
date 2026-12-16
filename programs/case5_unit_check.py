# Case File 5 - The Million Paper Clips: ALWAYS check the unit of measure

CLIPS_PER = {"each": 1, "box": 100, "master_case": 25000}

def order_cost_in_clips(quantity, unit):
    return quantity * CLIPS_PER[unit]

wanted = order_cost_in_clips(38, "box")
print("We meant:", wanted, "paper clips")

shipped = order_cost_in_clips(38, "master_case")
print("Vendor sent:", shipped, "paper clips")

LIMIT = 10000  # a circuit-breaker for robots
if shipped > LIMIT:
    print("CIRCUIT BREAKER! Order is", shipped // wanted, "times too big.")
    print("Order cancelled.")


# ---------------------------------------------------------------
# TRY THIS:
#   - Change the limit to 5000 clips.
#   - Add a new unit called pallet worth 1,000,000 clips.
