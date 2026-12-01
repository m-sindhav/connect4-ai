"""
heuristic_agent.py

A simple rule-based AI.

Strategy
--------
1. Play a winning move if available.
2. Block the opponent's winning move.
3. Prefer the center columns.
4. Otherwise choose the next best available column.

This agent is stronger than the RandomAgent but does not
search ahead like Minimax.
"""

from __future__ import annotations

from .base_agent import BaseAgent

from connect4.constants import PLAYER_ONE, PLAYER_TWO
from connect4.rules import Rules
from connect4.state import GameState


class HeuristicAgent(BaseAgent):
    """A simple rule-based benchmark AI."""

    @property
    def name(self) -> str:
        return "Heuristic AI"

    def choose_move(self, state: GameState) -> int:
        """
        Choose the best move using a simple heuristic strategy.
        """

        board = state.board
        valid_moves = list(state.valid_moves)

        # -----------------------------------------------------
        # 1. Can I win immediately?
        # -----------------------------------------------------

        for move in valid_moves:

            test_board = board.copy()
            test_board.drop_piece(move, state.current_player)

            if Rules.check_win(test_board, state.current_player):
                return move

        # -----------------------------------------------------
        # 2. Can the opponent win next turn?
        # -----------------------------------------------------

        opponent = (
            PLAYER_TWO
            if state.current_player == PLAYER_ONE
            else PLAYER_ONE
        )

        for move in valid_moves:

            test_board = board.copy()
            test_board.drop_piece(move, opponent)

            if Rules.check_win(test_board, opponent):
                return move

        # -----------------------------------------------------
        # 3. Prefer the center columns
        # -----------------------------------------------------

        preferred_order = [3, 2, 4, 1, 5, 0, 6]

        for column in preferred_order:
            if column in valid_moves:
                return column

        # -----------------------------------------------------
        # 4. This should never happen
        # -----------------------------------------------------

        raise RuntimeError("No valid moves available.")