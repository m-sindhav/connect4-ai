"""
alphabeta_agent.py

Connect 4 AI using Minimax with Alpha-Beta Pruning.
"""

from __future__ import annotations

import math

from .base_agent import BaseAgent

from connect4.constants import PLAYER_ONE, PLAYER_TWO
from connect4.evaluation import Evaluation
from connect4.rules import Rules
from connect4.state import GameState


SEARCH_DEPTH = 4


class AlphaBetaAgent(BaseAgent):
    """Minimax AI with Alpha-Beta pruning."""

    @property
    def name(self) -> str:
        return "Alpha-Beta AI"

    def choose_move(self, state: GameState) -> int:

        _, move = self._alphabeta(
            board=state.board.copy(),
            depth=SEARCH_DEPTH,
            alpha=-math.inf,
            beta=math.inf,
            maximizing=True,
            player=state.current_player,
        )

        return move

    def _alphabeta(
        self,
        board,
        depth: int,
        alpha: float,
        beta: float,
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

        if depth == 0 or terminal or not valid_moves:

            return (
                Evaluation.evaluate_board(
                    board,
                    player,
                ),
                -1,
            )

        # --------------------------------------------
        # Maximizing Player
        # --------------------------------------------

        if maximizing:

            best_score = -math.inf
            best_move = -1

            for move in valid_moves:

                test_board = board.copy()
                test_board.drop_piece(move, player)

                score, _ = self._alphabeta(
                    test_board,
                    depth - 1,
                    alpha,
                    beta,
                    False,
                    player,
                )

                if score > best_score:
                    best_score = score
                    best_move = move

                alpha = max(alpha, best_score)

                if alpha >= beta:
                    break

            return best_score, best_move

        # --------------------------------------------
        # Minimizing Player
        # --------------------------------------------

        best_score = math.inf
        best_move = -1

        for move in valid_moves:

            test_board = board.copy()
            test_board.drop_piece(move, opponent)

            score, _ = self._alphabeta(
                test_board,
                depth - 1,
                alpha,
                beta,
                True,
                player,
            )

            if score < best_score:
                best_score = score
                best_move = move

            beta = min(beta, best_score)

            if alpha >= beta:
                break

        return best_score, best_move