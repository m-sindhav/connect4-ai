"""
evaluation.py

Board evaluation functions used by AI agents.

The evaluation score represents how favourable a board position
is for the current player.

Positive scores favour the AI.
Negative scores favour the opponent.
"""


from __future__ import annotations

from .board import Board
from .constants import (
    ROWS,
    COLS,
    CONNECT,
    EMPTY,
    PLAYER_ONE,
    PLAYER_TWO,
)


class Evaluation:
    """Static board evaluation functions."""

    @staticmethod
    def evaluate_board(
        board: Board,
        player: int,
    ) -> int:
        """
        Return an evaluation score for the given board.

        Higher scores are better for 'player'.
        """

        opponent = (
            PLAYER_TWO
            if player == PLAYER_ONE
            else PLAYER_ONE
        )

        score = 0

        # ----------------------------------------
        # Center column preference
        # ----------------------------------------

        center_column = COLS // 2

        center_count = 0

        for row in range(ROWS):
            if board[row][center_column] == player:
                center_count += 1

        score += center_count * 3

        # ----------------------------------------
        # Horizontal windows
        # ----------------------------------------

        for row in range(ROWS):
            for col in range(COLS - CONNECT + 1):

                window = [
                    board[row][col + offset]
                    for offset in range(CONNECT)
                ]

                score += Evaluation.evaluate_window(
                    window,
                    player,
                    opponent,
                )

        # ----------------------------------------
        # Vertical windows
        # ----------------------------------------

        for row in range(ROWS - CONNECT + 1):
            for col in range(COLS):

                window = [
                    board[row + offset][col]
                    for offset in range(CONNECT)
                ]

                score += Evaluation.evaluate_window(
                    window,
                    player,
                    opponent,
                )

        # ----------------------------------------
        # Positive diagonals
        # ----------------------------------------

        for row in range(ROWS - CONNECT + 1):
            for col in range(COLS - CONNECT + 1):

                window = [
                    board[row + offset][col + offset]
                    for offset in range(CONNECT)
                ]

                score += Evaluation.evaluate_window(
                    window,
                    player,
                    opponent,
                )

        # ----------------------------------------
        # Negative diagonals
        # ----------------------------------------

        for row in range(CONNECT - 1, ROWS):
            for col in range(COLS - CONNECT + 1):

                window = [
                    board[row - offset][col + offset]
                    for offset in range(CONNECT)
                ]

                score += Evaluation.evaluate_window(
                    window,
                    player,
                    opponent,
                )

        return score

    @staticmethod
    def evaluate_window(
        window: list[int],
        player: int,
        opponent: int,
    ) -> int:
        """
        Score a group of four cells.
        """

        score = 0

        player_count = window.count(player)
        opponent_count = window.count(opponent)
        empty_count = window.count(EMPTY)

        # ----------------------------------------
        # Reward good positions
        # ----------------------------------------

        if player_count == 4:
            score += 100

        elif player_count == 3 and empty_count == 1:
            score += 10

        elif player_count == 2 and empty_count == 2:
            score += 5

        # ----------------------------------------
        # Penalise opponent threats
        # ----------------------------------------

        if opponent_count == 3 and empty_count == 1:
            score -= 8

        elif opponent_count == 4:
            score -= 100

        return score