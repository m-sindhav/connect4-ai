"""
Runs one AI matchup.
"""

from agents.base_agent import BaseAgent

from connect4.constants import PLAYER_ONE, PLAYER_TWO
from connect4.game import Game

from .statistics import MatchStatistics


def play_match(
    player_one: BaseAgent,
    player_two: BaseAgent,
    games: int = 100,
) -> MatchStatistics:

    stats = MatchStatistics()

    for _ in range(games):

        game = Game(player_one, player_two)

        while not game.game_over:
            game.play_turn()

        stats.games += 1

        if game.winner == PLAYER_ONE:
            stats.player_one_wins += 1

        elif game.winner == PLAYER_TWO:
            stats.player_two_wins += 1

        else:
            stats.draws += 1

    return stats