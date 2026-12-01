"""
tournament_result.py

Stores tournament statistics for one AI.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class TournamentResult:

    wins: int = 0
    losses: int = 0
    draws: int = 0

    @property
    def games(self) -> int:
        return self.wins + self.losses + self.draws

    @property
    def points(self) -> int:
        return self.wins * 3 + self.draws

    @property
    def win_rate(self) -> float:

        if self.games == 0:
            return 0.0

        return self.wins / self.games * 100