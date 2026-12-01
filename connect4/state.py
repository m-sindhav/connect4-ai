"""
state.py

Contains the immutable GameState class.

GameState is the only object exposed to AI agents.
"""

from __future__ import annotations

from dataclasses import dataclass

from .board import Board


@dataclass(frozen=True, slots=True)
class GameState:
    board: Board
    current_player: int
    valid_moves: tuple[int, ...]