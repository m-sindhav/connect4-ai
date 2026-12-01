"""
base_agent.py

Defines the abstract interface for all Connect 4 agents.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from connect4.state import GameState


class BaseAgent(ABC):
    """Abstract base class for all Connect 4 agents."""

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Human-readable name of the agent.
        """
        ...

    @abstractmethod
    def choose_move(self, state: GameState) -> int:
        """
        Decide which column to play.

        Parameters
        ----------
        state : GameState
            Immutable snapshot of the current game.

        Returns
        -------
        int
            Column index (0-6).
        """
        ...