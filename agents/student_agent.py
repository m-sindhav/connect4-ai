"""
student_agent.py

Students will implement their AI in this file.
"""

from __future__ import annotations

from .base_agent import BaseAgent

from connect4.state import GameState


class StudentAgent(BaseAgent):
    """Example student agent."""

    @property
    def name(self) -> str:
        return "Student AI"

    def choose_move(self, state: GameState) -> int:
        """
        Choose a move.

        Current strategy:
        1. Play the centre column if possible.
        2. Otherwise play the first legal move.
        """

        if 3 in state.valid_moves:
            return 3

        return state.valid_moves[0]