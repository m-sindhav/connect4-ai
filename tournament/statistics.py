"""
statistics.py

Stores tournament statistics for one matchup.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class MatchStatistics:

    games: int = 0

    player_one_wins: int = 0
    player_two_wins: int = 0

    draws: int = 0

    @property
    def player_one_win_rate(self) -> float:

        if self.games == 0:
            return 0.0

        return self.player_one_wins / self.games * 100

    @property
    def player_two_win_rate(self) -> float:

        if self.games == 0:
            return 0.0

        return self.player_two_wins / self.games * 100