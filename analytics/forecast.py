"""Module 6b: 3-month forecast (simple linear trend - upgrade later)."""
import numpy as np


def forecast_next(values: list[float], months: int = 3) -> list[float]:
    y = np.array(values, dtype=float)
    x = np.arange(len(y))
    slope, intercept = np.polyfit(x, y, 1)
    future_x = np.arange(len(y), len(y) + months)
    return [float(slope * i + intercept) for i in future_x]
