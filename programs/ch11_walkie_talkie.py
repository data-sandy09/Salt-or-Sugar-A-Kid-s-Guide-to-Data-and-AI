# Chapter 11 - Change Data Capture: shout the news the moment it happens

class Database:
    def __init__(self):
        self.orders = {}
        self.listeners = []  # who wants to hear the news

    def subscribe(self, listener):
        self.listeners.append(listener)

    def update(self, order_id, status):
        self.orders[order_id] = status
        for listener in self.listeners:  # ring the bell right now!
            listener(order_id, status)

def ai_marketing_bot(order_id, status):
    print("[bot] heard: order", order_id, "is now", status)
    if status == "CANCELLED":
        print("[bot] Stop! Do NOT send a promo email for order", order_id)

db = Database()
db.subscribe(ai_marketing_bot)

db.update(8921, "PAID")
db.update(8921, "CANCELLED")
print("The bot knew within a blink - no midnight garbage truck needed.")


# ---------------------------------------------------------------
# TRY THIS:
#   - Add a second listener that prints a warning for orders over 100 dollars.
#   - Make the bot say thank you when the status is PAID.
