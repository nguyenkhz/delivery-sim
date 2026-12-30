"""Creates customer orders and tracks the relationship between each customer and the grocery store."""

# 1. Imports
import random as rand

# 2. Fixed Values
CUSTOMERS = {
    "cafe": {
        "usual_days": ["Mon", "Tue", "Thu"],
        "extra_day_chance": 0.12,
        "usual_boxes": 8,
    },
    "restaurant": {
        "usual_days": ["Mon", "Tue", "Fri"],
        "extra_day_chance": 0.18,
        "usual_boxes": 18,
    },
    "bakery": {
        "usual_days": ["Wed", "Fri"],
        "extra_day_chance": 0.10,
        "usual_boxes": 15,
    },
    "hotel": {
        "usual_days": ["Tue", "Thu"],
        "extra_day_chance": 0.15,
        "usual_boxes": 30,
    },
    "pub": {
        "usual_days": ["Mon", "Thu"],
        "extra_day_chance": 0.20,
        "usual_boxes": 14,
    },
}


day_chance = 0.9


DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]


# 3. Functions
def pick_order_days(usual_days: list[str], extra_day_chance: float) -> list[str]:
    """To create a function to decide which days a customer orders this week"""
    order_days=[]
    for day in DAYS:
        if day in usual_days:
            chance_of_order = day_chance
        else:
            chance_of_order = extra_day_chance
        if rand.random() < chance_of_order:
            order_days.append(day)
    return order_days



# 4. To call all the functions
if __name__ == "__main__":
    for name, customer in CUSTOMERS.items():
        days_in_week = pick_order_days(customer["usual_days"], customer["extra_day_chance"])
        print(name, days_in_week)