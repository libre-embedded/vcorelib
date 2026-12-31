"""
A module implementing namespace-related interfaces.
"""

# internal
from vcorelib.namespace.base import CPP_DELIM, DEFAULT_DELIM, Namespace
from vcorelib.namespace.mixin import NamespaceMixin

__all__ = ["CPP_DELIM", "DEFAULT_DELIM", "Namespace", "NamespaceMixin"]
