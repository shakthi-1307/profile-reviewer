"""
Alias module for backward compatibility.
Import from detect_platform instead.
"""
from .detect_platform import extract_username

__all__ = ["extract_username"]
