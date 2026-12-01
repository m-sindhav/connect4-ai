"""
minimax_agent.py

A Connect 4 AI using the Minimax algorithm.

The AI searches several moves into the future and evaluates
the resulting board positions using the Evaluation class.
"""

from __future__ import annotations

import math

from .base_agent import BaseAgent

from connect4.constants import PLAYER_ONE, PLAYER_TWO
from connect4.evaluation import Evaluation
from connect4.rules import Rules
from connect4.state import GameState


SEARCH_DEPTH = 4


class MinimaxAgent(BaseAgent):
    """Minimax search AI."""

    @property
    def name(self) -> str:
        return "Minimax AI"

    def choose_move(self, state: GameState) -> int:
        """
        Return the best move using Minimax.
        """

        _, move = self._minimax(
            board=state.board.copy(),
            depth=SEARCH_DEPTH,
            maximizing=True,
            player=state.current_player,
        )

        return move

    def _minimax(
        self,
        board,
        depth: int,
        maximizing: bool,
        player: int,
    ) -> tuple[int, int]:

        opponent = (
            PLAYER_TWO
            if player == PLAYER_ONE
            else PLAYER_ONE
        )

        valid_moves = board.valid_moves()

        terminal = Rules.is_terminal(board)

        # ------------------------------------
        # Base Case
        # ------------------------------------

        if depth == 0 or terminal or not valid_moves:

            score = Evaluation.evaluate_board(
                board,
                player,
            )

            return score, -1

        # ------------------------------------
        # Maximizing Player
        # ------------------------------------

        if maximizing:

            best_score = -math.inf
            best_move = -1

            for move in valid_moves:

                test_board = board.copy()
                test_board.drop_piece(move, player)

                score, _ = self._minimax(
                    test_board,
                    depth - 1,
                    False,
                    player,
                )

                if score > best_score:

                    best_score = score
                    best_move = move

            return best_score, best_move

        # ------------------------------------
        # Minimizing Player
        # ------------------------------------

        best_score = math.inf
        best_move = -1

        for move in valid_moves:

            test_board = board.copy()
            test_board.drop_piece(move, opponent)

            score, _ = self._minimax(
                test_board,
                depth - 1,
                True,
                player,
            )

            if score < best_score:

                best_score = score
                best_move = move

        return best_score, best_move