"""
Math utilities.
"""

# internal
from vcorelib.math.analysis import (
    DEFAULT_DEPTH,
    FloatBuffer,
    MovingAverage,
    MovingSum,
    WeightedAverage,
)
from vcorelib.math.analysis.rate import RateTracker
from vcorelib.math.analysis.rate.limiter import RateLimiter
from vcorelib.math.constants import BILLION, MILLION, from_nanos, to_nanos
from vcorelib.math.keeper import SimulatedTime
from vcorelib.math.time import (
    TIMER,
    LoggerType,
    Timer,
    byte_count_str,
    default_time_ns,
    metrics_time_ns,
    nano_str,
    rate_str,
    restore_time_source,
    seconds_str,
    set_simulated_source,
    simulated_time,
)
from vcorelib.math.unit import KIBI_UNITS, SI_UNITS, UnitSystem, unit_traverse

__all__ = [
    "BILLION",
    "DEFAULT_DEPTH",
    "KIBI_UNITS",
    "MILLION",
    "SI_UNITS",
    "TIMER",
    "FloatBuffer",
    "LoggerType",
    "MovingAverage",
    "MovingSum",
    "RateLimiter",
    "RateTracker",
    "SimulatedTime",
    "Timer",
    "UnitSystem",
    "WeightedAverage",
    "byte_count_str",
    "default_time_ns",
    "from_nanos",
    "metrics_time_ns",
    "nano_str",
    "rate_str",
    "restore_time_source",
    "seconds_str",
    "set_simulated_source",
    "simulated_time",
    "to_nanos",
    "unit_traverse",
]
