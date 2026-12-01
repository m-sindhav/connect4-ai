"""
game.py

Main game engine for Connect 4.

Responsibilities
----------------
- Manage player turns
- Ask agents for moves
- Update the board
- Detect wins and draws
- Track game state

This class contains NO rendering logic and NO AI logic.
"""

from __future__ import annotations

from agents.base_agent import BaseAgent

from .board import Board
from .constants import PLAYER_ONE, PLAYER_TWO
from .match_result import MatchResult
from .rules import Rules
from .state import GameState


class Game:
    """Controls a single game of Connect 4."""

    def __init__(
        self,
        player_one: BaseAgent,
        player_two: BaseAgent,
    ) -> None:

        self.board = Board()

        self.player_one = player_one
        self.player_two = player_two

        self.current_player = PLAYER_ONE

        self.turns = 0
        self.winner: int | None = None
        self.game_over = False

    @property
    def current_agent(self) -> BaseAgent:
        """Return the agent whose turn it is."""

        if self.current_player == PLAYER_ONE:
            return self.player_one

        return self.player_two

    @property
    def state(self) -> GameState:
        """Return an immutable snapshot of the current game."""

        board = self.board.copy()

        return GameState(
            board=board,
            current_player=self.current_player,
            valid_moves=tuple(board.valid_moves()),
        )

    def play_turn(self) -> bool:
        """
        Play exactly one turn.

        Returns
        -------
        bool
            True if the game should continue.
            False if the game has ended.
        """

        if self.game_over:
            return False

        move = self.current_agent.choose_move(self.state)

        if not self.board.drop_piece(move, self.current_player):
            raise ValueError(
                f"{self.current_agent.name} returned an invalid move ({move})."
            )

        self.turns += 1

        if Rules.check_win(self.board, self.current_player):
            self.winner = self.current_player
            self.game_over = True
            return False

        if Rules.check_draw(self.board):
            self.winner = None
            self.game_over = True
            return False

        self._switch_player()
        return True

    def reset(self) -> None:
        """Reset the game."""

        self.board.reset()

        self.current_player = PLAYER_ONE
        self.turns = 0
        self.winner = None
        self.game_over = False

    def result(self) -> MatchResult:
        """
        Return the result of a completed game.

        Raises
        ------
        RuntimeError
            If the game has not finished.
        """

        if not self.game_over:
            raise RuntimeError("Game is not finished.")

        return MatchResult(
            winner=self.winner,
            turns=self.turns,
        )

    def _switch_player(self) -> None:
        """Switch to the other player."""

        if self.current_player == PLAYER_ONE:
            self.current_player = PLAYER_TWO
        else:
            self.current_player = PLAYER_ONE