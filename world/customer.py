"""Creates customer orders and tracks the relationship between each customer and the grocery store."""

# 1. Imports
import random as rand

# 2. Fixed Values
CUSTOMERS = {
    "cafe": {
        "usual_days": ["Mon", "Tue", "Thu"],
        "extra_day_chance": 0.12,
        "usual_boxes": 8,
        "box_swing": 0.25,
    },
    "restaurant": {
        "usual_days": ["Mon", "Tue", "Fri"],
        "extra_day_chance": 0.18,
        "usual_boxes": 18,
        "box_swing": 0.20,
    },
    "bakery": {
        "usual_days": ["Wed", "Fri"],
        "extra_day_chance": 0.10,
        "usual_boxes": 15,
        "box_swing": 0.15,
    },
    "hotel": {
        "usual_days": ["Tue", "Thu"],
        "extra_day_chance": 0.15,
        "usual_boxes": 30,
        "box_swing": 0.10,
    },
    "pub": {
        "usual_days": ["Mon", "Thu"],
        "extra_day_chance": 0.20,
        "usual_boxes": 14,
        "box_swing": 0.35,
    },
}


day_chance = 0.9
chance_of_swing = 0.7 # An arbitary number chosen, it still ensure that usual order is still the most common but the store can't just assume it


# Points by days late. The key 3 means "over 2 days", which counts as missing.
NORMAL_SCORE_CHANGES = {0: 10, 1: -5, 2: -10, 3: -15}
UNHAPPY_SCORE_CHANGES = {0: 3, 1: -10, 2: -15, 3: -25}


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


def pick_order_boxes(usual_boxes: int, box_swing: float, score: int) -> int:
    """Return how many boxes a customer asks for in one order."""
    if score < 50:
        box_swing = box_swing * 2
    if rand.random() < chance_of_swing:
        boxes_ordered = round(usual_boxes * (1 + rand.uniform(-box_swing, box_swing)))
    else:
        boxes_ordered = usual_boxes
    return boxes_ordered

def calculate_score_change(days_late: int, score: int) -> int:
    if score >= 50:
        if days_late == 0:
            score_change = NORMAL_SCORE_CHANGES[0]
        if days_late == 1: 
            score_change = NORMAL_SCORE_CHANGES[1]
        if days_late == 2:
            score_change = NORMAL_SCORE_CHANGES[2]
        if days_late > 2:
            score_change = NORMAL_SCORE_CHANGES[3]
    else:
        if days_late == 0:
            score_change = UNHAPPY_SCORE_CHANGES[0]
        if days_late == 1: 
            score_change = UNHAPPY_SCORE_CHANGES[1]
        if days_late == 2:
            score_change = UNHAPPY_SCORE_CHANGES[2]
        if days_late > 2:
            score_change = UNHAPPY_SCORE_CHANGES[3]
    return score_change


def update_score(score: int, score_change: int)-> int:
    score = score+score_change
    if score > 100:
        score = 100
    if score < 0:
        score = 0
    return score


def calculate_reorder(score:int, missed_boxes: int) -> int:
    if score > 80:
        reordered_boxes = missed_boxes
    if (score <= 80) and (score >= 50):
        reordered_boxes = int((score * missed_boxes)/100)
    if score < 50:
        reordered_boxes = 0
    return reordered_boxes


# 4. Run one week of orders for every customer
if __name__ == "__main__":
    score = 100  # stand-in until customers have real scores; try 30 for unhappy

    for name, customer in CUSTOMERS.items():
        order_days = pick_order_days(customer["usual_days"], customer["extra_day_chance"])
        for day in order_days:
            boxes = pick_order_boxes(customer["usual_boxes"], customer["box_swing"], score)
            print(name, day, boxes)