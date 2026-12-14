"""
pyregex: Zero-dependency Thompson NFA Regular Expression Engine
Built for CASHFLOW INFINITY / ATLAS NEXUS reference architectures.
"""

from .compiler import compile_regex
from .matcher import match, search

__all__ = ["compile_regex", "match", "search"]
