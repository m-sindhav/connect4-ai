"""
match_result.py

Stores the result of a completed match.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MatchResult:
    winner: int | None
    turns: int