"""Tests for the customer rules in world/customer.py."""

import random
from fractions import Fraction

import pytest

from world.customer import (
    CUSTOMERS,
    calculate_reorder,
    calculate_score_change,
    pick_order_boxes,
    pick_order_days,
    update_score,
)

WEEKDAYS = {"Mon", "Tue", "Wed", "Thu", "Fri"}
DRAWS = 5000


@pytest.fixture(autouse=True)
def fixed_seed():
    """Make the random functions give the same results on every run."""
    random.seed(1)


# calculate_score_change


@pytest.mark.parametrize("score", [50, 80, 81, 100])
@pytest.mark.parametrize(
    "days_late, expected", [(0, 10), (1, -5), (2, -10), (3, -15), (10, -15)]
)
def test_score_change_at_50_and_above(score, days_late, expected):
    assert calculate_score_change(days_late, score) == expected


@pytest.mark.parametrize("score", [0, 49])
@pytest.mark.parametrize(
    "days_late, expected", [(0, 3), (1, -10), (2, -15), (3, -25), (10, -25)]
)
def test_score_change_below_50(score, days_late, expected):
    assert calculate_score_change(days_late, score) == expected


# update_score


@pytest.mark.parametrize(
    "score, change, expected",
    [
        (0, 3, 3),
        (49, 3, 52),
        (50, -5, 45),
        (80, 10, 90),
        (81, -15, 66),
        (90, 10, 100),
        (25, -25, 0),
    ],
)
def test_update_score_adds_the_change(score, change, expected):
    assert update_score(score, change) == expected


@pytest.mark.parametrize("score", [91, 100])
def test_update_score_never_goes_above_100(score):
    assert update_score(score, 10) == 100


@pytest.mark.parametrize("score", [0, 24])
def test_update_score_never_goes_below_0(score):
    assert update_score(score, -25) == 0


# calculate_reorder


@pytest.mark.parametrize("score", [81, 100])
@pytest.mark.parametrize("missed_boxes", [0, 1, 7, 30])
def test_reorder_above_80_is_everything(score, missed_boxes):
    assert calculate_reorder(score, missed_boxes) == missed_boxes


@pytest.mark.parametrize(
    "score, missed_boxes, expected",
    [
        (50, 10, 5),
        (50, 7, 3),  # 3.5 rounds down
        (50, 1, 0),  # 0.5 rounds down
        (80, 10, 8),
        (80, 7, 5),  # 5.6 rounds down
        (80, 0, 0),
    ],
)
def test_reorder_from_50_to_80_is_that_percentage(score, missed_boxes, expected):
    assert calculate_reorder(score, missed_boxes) == expected


@pytest.mark.parametrize("score", range(50, 81))
def test_reorder_percentage_is_exact_for_every_score(score):
    # The score is a percentage, so that percentage of 100 boxes is the score.
    assert calculate_reorder(score, 100) == score


@pytest.mark.parametrize("score", [0, 49])
@pytest.mark.parametrize("missed_boxes", [0, 1, 30])
def test_reorder_below_50_is_nothing(score, missed_boxes):
    assert calculate_reorder(score, missed_boxes) == 0


# pick_order_boxes


def draw_boxes(usual_boxes, box_swing, score):
    return [pick_order_boxes(usual_boxes, box_swing, score) for _ in range(DRAWS)]


@pytest.mark.parametrize("score", [0, 49, 50, 80, 81, 100])
@pytest.mark.parametrize("name", CUSTOMERS)
def test_boxes_are_whole_numbers(name, score):
    customer = CUSTOMERS[name]
    boxes = draw_boxes(customer["usual_boxes"], customer["box_swing"], score)
    assert all(type(count) is int for count in boxes)


@pytest.mark.parametrize(
    "score, swing_multiplier", [(0, 2), (49, 2), (50, 1), (80, 1), (81, 1), (100, 1)]
)
@pytest.mark.parametrize("name", CUSTOMERS)
def test_boxes_stay_within_the_swing(name, score, swing_multiplier):
    customer = CUSTOMERS[name]
    usual = customer["usual_boxes"]
    # The limits are rounded to the nearest whole box.
    # Fractions keep them exact until then, with no float error.
    swing = Fraction(str(customer["box_swing"])) * swing_multiplier
    lowest, highest = round(usual * (1 - swing)), round(usual * (1 + swing))

    boxes = draw_boxes(usual, customer["box_swing"], score)

    outside = sorted({count for count in boxes if not lowest <= count <= highest})
    assert not outside, f"{outside} outside the allowed {lowest} to {highest}"


@pytest.mark.parametrize("score, limit", [(0, 200), (49, 200), (50, 100), (100, 100)])
def test_swing_doubles_only_below_50(score, limit):
    # 1000 boxes with a 10% swing: 100 either way, or 200 when doubled.
    boxes = draw_boxes(1000, 0.10, score)
    # Across this many draws, the extremes should come close to the limits.
    assert 1000 - limit <= min(boxes) <= 1000 - 0.9 * limit
    assert 1000 + 0.9 * limit <= max(boxes) <= 1000 + limit


# pick_order_days


@pytest.mark.parametrize("name", CUSTOMERS)
def test_order_days_are_weekdays_with_no_repeats(name):
    customer = CUSTOMERS[name]
    for _ in range(DRAWS):
        days = pick_order_days(customer["usual_days"], customer["extra_day_chance"])
        assert set(days) <= WEEKDAYS
        assert len(days) == len(set(days))


def test_order_days_when_every_extra_day_is_certain():
    # The fullest possible week, where a repeat or a weekend is most likely to show.
    days = pick_order_days([], 1.0)
    assert set(days) == WEEKDAYS
    assert len(days) == 5
