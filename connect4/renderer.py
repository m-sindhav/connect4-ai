"""
renderer.py

Responsible for drawing the Connect 4 board.

This class NEVER changes the game.
It only visualizes the current game state.
"""

from __future__ import annotations

import pygame

from .constants import (
    ROWS,
    COLS,
    SQUARE_SIZE,
    WIDTH,
    HEIGHT,
    WINDOW_TITLE,
    BLACK,
    BLUE,
    RED,
    YELLOW,
    WHITE,
    EMPTY,
    PLAYER_ONE,
    PLAYER_TWO,
)


class Renderer:
    """Handles all rendering using pygame."""

    def __init__(self) -> None:

        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)

        self.font = pygame.font.SysFont("Arial", 36)

    def draw(self, game) -> None:
        """Draw the current game."""

        self.screen.fill(BLACK)

        self._draw_board(game.board)

        self._draw_status(game)

        pygame.display.flip()

    def _draw_board(self, board) -> None:

        for row in range(ROWS):
            for col in range(COLS):

                x = col * SQUARE_SIZE
                y = (row + 1) * SQUARE_SIZE

                pygame.draw.rect(
                    self.screen,
                    BLUE,
                    (x, y, SQUARE_SIZE, SQUARE_SIZE),
                )

                piece = board[row][col]

                colour = BLACK

                if piece == PLAYER_ONE:
                    colour = RED

                elif piece == PLAYER_TWO:
                    colour = YELLOW

                pygame.draw.circle(
                    self.screen,
                    colour,
                    (
                        x + SQUARE_SIZE // 2,
                        y + SQUARE_SIZE // 2,
                    ),
                    SQUARE_SIZE // 2 - 8,
                )

    def _draw_status(self, game) -> None:
        """Draw the text at the top."""

        pygame.draw.rect(
            self.screen,
            BLACK,
            (0, 0, WIDTH, SQUARE_SIZE),
        )

        if game.game_over:

            if game.winner == PLAYER_ONE:
                text = f"{game.player_one.name} Wins!"

            elif game.winner == PLAYER_TWO:
                text = f"{game.player_two.name} Wins!"

            else:
                text = "Draw!"

        else:

            text = f"{game.current_agent.name}'s Turn"

        label = self.font.render(
            text,
            True,
            WHITE,
        )

        self.screen.blit(label, (20, 25))