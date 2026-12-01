"""
rules.py

Contains all game rule logic.

Responsibilities
----------------
- Win detection
- Draw detection

The Rules class never modifies the board.
"""

from __future__ import annotations

from .board import Board
from .constants import (
    ROWS,
    COLS,
    CONNECT,
    PLAYER_ONE,
    PLAYER_TWO
)


class Rules:

    @staticmethod
    def is_terminal(board: Board) -> bool:
        """
        Return True if the game has reached a terminal state.
        """

        return (
            Rules.check_win(board, PLAYER_ONE)
            or Rules.check_win(board, PLAYER_TWO)
            or Rules.check_draw(board)
        )
    

    @staticmethod
    def check_draw(board: Board) -> bool:
        """Return True if the board is full."""

        return len(board.valid_moves()) == 0

    @staticmethod
    def check_win(
        board: Board,
        player: int,
    ) -> bool:

        return (
            Rules._horizontal(board, player)
            or Rules._vertical(board, player)
            or Rules._positive_diagonal(board, player)
            or Rules._negative_diagonal(board, player)
        )

    @staticmethod
    def _horizontal(
        board: Board,
        player: int,
    ) -> bool:

        for row in range(ROWS):
            for col in range(COLS - CONNECT + 1):

                if all(
                    board[row][col + offset] == player
                    for offset in range(CONNECT)
                ):
                    return True

        return False

    @staticmethod
    def _vertical(
        board: Board,
        player: int,
    ) -> bool:

        for row in range(ROWS - CONNECT + 1):
            for col in range(COLS):

                if all(
                    board[row + offset][col] == player
                    for offset in range(CONNECT)
                ):
                    return True

        return False

    @staticmethod
    def _positive_diagonal(
        board: Board,
        player: int,
    ) -> bool:

        for row in range(ROWS - CONNECT + 1):
            for col in range(COLS - CONNECT + 1):

                if all(
                    board[row + offset][col + offset] == player
                    for offset in range(CONNECT)
                ):
                    return True

        return False

    @staticmethod
    def _negative_diagonal(
        board: Board,
        player: int,
    ) -> bool:

        for row in range(CONNECT - 1, ROWS):
            for col in range(COLS - CONNECT + 1):

                if all(
                    board[row - offset][col + offset] == player
                    for offset in range(CONNECT)
                ):
                    return True

        return False