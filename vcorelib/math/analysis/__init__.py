"""
A module for aggregating symbols for import.
"""

# internal
from vcorelib.math.analysis.average import MovingAverage, MovingSum
from vcorelib.math.analysis.buffer import DEFAULT_DEPTH, FloatBuffer
from vcorelib.math.analysis.weighted import WeightedAverage

__all__ = [
    "DEFAULT_DEPTH",
    "FloatBuffer",
    "MovingAverage",
    "MovingSum",
    "WeightedAverage",
]
