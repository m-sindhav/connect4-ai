"""
board.py

Contains the Board class.

Responsibilities
----------------
- Store the board state
- Validate moves
- Drop pieces
- Reset the board
- Create board copies

The Board class intentionally contains NO game logic such as
win detection or draw detection. Those responsibilities belong
to Rules.
"""

from __future__ import annotations

from copy import deepcopy

from .constants import ROWS, COLS, EMPTY


class Board:
    """Represents a Connect 4 board."""

    def __init__(self) -> None:
        self.reset()

    @property
    def rows(self) -> int:
        return ROWS

    @property
    def cols(self) -> int:
        return COLS

    def reset(self) -> None:
        """Clear the board."""

        self.grid = [
            [EMPTY for _ in range(COLS)]
            for _ in range(ROWS)
        ]

    def copy(self) -> "Board":
        """Return a deep copy of the board."""

        new_board = Board()
        new_board.grid = deepcopy(self.grid)
        return new_board

    def is_valid_move(self, column: int) -> bool:
        """Return True if a piece can be dropped into the column."""

        if not 0 <= column < COLS:
            return False

        return self.grid[0][column] == EMPTY

    def valid_moves(self) -> list[int]:
        """Return all legal moves."""

        return [
            column
            for column in range(COLS)
            if self.is_valid_move(column)
        ]

    def drop_piece(
        self,
        column: int,
        player: int,
    ) -> bool:
        """
        Drop a piece into the specified column.

        Returns
        -------
        bool
            True if successful.
            False if the move is invalid.
        """

        if not self.is_valid_move(column):
            return False

        for row in range(ROWS - 1, -1, -1):

            if self.grid[row][column] == EMPTY:

                self.grid[row][column] = player
                return True

        return False

    def __getitem__(self, row: int):
        """Allow board[row][column] syntax."""

        return self.grid[row]

    def __str__(self) -> str:

        return "\n".join(
            " ".join(str(cell) for cell in row)
            for row in self.grid
        )