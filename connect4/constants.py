"""
constants.py

Project-wide constants used throughout the Connect 4 AI framework.
"""

# ==========================================================
# Board Configuration
# ==========================================================

ROWS: int = 6
COLS: int = 7
CONNECT: int = 4

# ==========================================================
# Players
# ==========================================================

EMPTY: int = 0
PLAYER_ONE: int = 1
PLAYER_TWO: int = 2

# ==========================================================
# Display
# ==========================================================

SQUARE_SIZE: int = 100

WIDTH: int = COLS * SQUARE_SIZE
HEIGHT: int = (ROWS + 1) * SQUARE_SIZE

FPS: int = 1

WINDOW_TITLE: str = "Connect 4 AI"

# ==========================================================
# Colours (RGB)
# ==========================================================

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

BLUE = (0, 102, 204)

RED = (220, 20, 60)
YELLOW = (255, 215, 0)