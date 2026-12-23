"""
Color System - Source of Truth
Provides centralized color definitions for the application's widgets.
"""

from collections.abc import Sequence

# Grey for zero or negative values
COLOR_EMPTY = "#555555"

# Discrete gradient bands: smallest non-zero value is blue, largest is red
_GRADIENT_STOPS = (
    "#2196f3",  # Blue
    "#ffeb3b",  # Yellow
    "#ff9800",  # Orange
    "#f44336",  # Red
)


def colors_for_values(values: Sequence[float]) -> list[str]:
    """Returns a hex color for each value, ranked from smallest (blue) to largest (red).

    Zero or negative values stay grey. Non-zero values jump between discrete
    color bands by value rank, so the smallest value is blue, the largest is red,
    and equal values share one band.
    """
    result = [COLOR_EMPTY] * len(values)
    distinct_values = sorted({value for value in values if value > 0})
    distinct_count = len(distinct_values)
    if distinct_count == 0:
        return result

    last_band = len(_GRADIENT_STOPS) - 1
    band_by_value = {}
    for rank, value in enumerate(distinct_values):
        rank_t = rank / (distinct_count - 1) if distinct_count > 1 else 0.0
        band_by_value[value] = round(rank_t * last_band)

    for idx, value in enumerate(values):
        if value > 0:
            result[idx] = _GRADIENT_STOPS[band_by_value[value]]
    return result

