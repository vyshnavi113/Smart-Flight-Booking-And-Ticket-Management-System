from __future__ import annotations

import math


def predict_delay(duration):
    """Legacy helper (kept)."""
    return 0


def predict_delay_minutes(*, airline: str, origin: str, destination: str, distance: float, dep_time: str) -> int:
    """
    Flight Delay Prediction (baseline heuristic):
    - Peak hours (07-10, 17-21) => higher delay probability
    - Longer distance => slightly higher delay
    - Airline factor (simple)

    NOTE: You can replace this heuristic with the notebook-trained model later.
    Your provided notebook shows feature selection + label encoding + regression pipeline. fileciteturn1file7
    """
    # parse HH:MM
    try:
        hh = int(dep_time.split(":")[0])
    except Exception:
        hh = 12

    delay = 5  # base

    if 7 <= hh <= 10 or 17 <= hh <= 21:
        delay += 10

    delay += int(min(20, max(0, (distance - 300) / 200)))  # distance bump

    airline = (airline or "").lower()
    if "indigo" in airline or "spice" in airline:
        delay += 2
    elif "airindia" in airline or "air india" in airline:
        delay += 4

    return int(delay)
