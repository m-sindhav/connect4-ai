"""
tournament.py

Runs a complete round-robin tournament between every AI.
"""

from agents.random_agent import RandomAgent
from agents.student_agent import StudentAgent
from agents.heuristic_agent import HeuristicAgent
from agents.minimax_agent import MinimaxAgent
from agents.alphabeta_agent import AlphaBetaAgent

from connect4.constants import PLAYER_ONE, PLAYER_TWO
from connect4.game import Game
from connect4.tournament_result import TournamentResult


GAMES_PER_MATCH = 5


# ---------------------------------------------------------
# Agents competing in the tournament
# ---------------------------------------------------------

agents = [
    RandomAgent(),
    StudentAgent(),
    MinimaxAgent(),
    AlphaBetaAgent(),
    HeuristicAgent(),
]


# ---------------------------------------------------------
# Leaderboard
# ---------------------------------------------------------

leaderboard = {
    agent.name: TournamentResult()
    for agent in agents
}


# ---------------------------------------------------------
# Match Simulation
# ---------------------------------------------------------

def play_match(agent_one, agent_two):
    """
    Play a series of games between two agents.

    Returns
    -------
    tuple
        (agent_one_wins, agent_two_wins, draws)
    """

    wins_one = 0
    wins_two = 0
    draws = 0

    for game_number in range(GAMES_PER_MATCH):

        # Alternate who starts first
        if game_number % 2 == 0:
            game = Game(agent_one, agent_two)
            swapped = False
        else:
            game = Game(agent_two, agent_one)
            swapped = True

        while not game.game_over:
            game.play_turn()

        # ----------------------------------------
        # Normal order
        # ----------------------------------------

        if not swapped:

            if game.winner == PLAYER_ONE:

                leaderboard[agent_one.name].wins += 1
                leaderboard[agent_two.name].losses += 1

                wins_one += 1

            elif game.winner == PLAYER_TWO:

                leaderboard[agent_two.name].wins += 1
                leaderboard[agent_one.name].losses += 1

                wins_two += 1

            else:

                leaderboard[agent_one.name].draws += 1
                leaderboard[agent_two.name].draws += 1

                draws += 1

        # ----------------------------------------
        # Swapped order
        # ----------------------------------------

        else:

            if game.winner == PLAYER_ONE:

                leaderboard[agent_two.name].wins += 1
                leaderboard[agent_one.name].losses += 1

                wins_two += 1

            elif game.winner == PLAYER_TWO:

                leaderboard[agent_one.name].wins += 1
                leaderboard[agent_two.name].losses += 1

                wins_one += 1

            else:

                leaderboard[agent_one.name].draws += 1
                leaderboard[agent_two.name].draws += 1

                draws += 1

    return wins_one, wins_two, draws


# ---------------------------------------------------------
# Match Summary
# ---------------------------------------------------------

def print_match_result(agent_one, agent_two, wins_one, wins_two, draws):

    print()
    print("=" * 60)
    print(f"{agent_one.name} vs {agent_two.name}")
    print("=" * 60)

    print(f"Games Played : {wins_one + wins_two + draws}")
    print()

    print(f"{agent_one.name} Wins : {wins_one}")
    print(f"{agent_two.name} Wins : {wins_two}")
    print(f"Draws : {draws}")
    print()

    if wins_one > wins_two:
        print(f"Winner : {agent_one.name}")

    elif wins_two > wins_one:
        print(f"Winner : {agent_two.name}")

    else:
        print("Match Draw")

    print("-" * 60)


# ---------------------------------------------------------
# Final Leaderboard
# ---------------------------------------------------------

def print_leaderboard():

    print()
    print("=" * 70)
    print("CONNECT 4 AI TOURNAMENT")
    print("=" * 70)

    rankings = sorted(
        leaderboard.items(),
        key=lambda item: (
            item[1].points,
            item[1].wins,
            item[1].win_rate,
        ),
        reverse=True,
    )

    print(
        f"{'Rank':<6}"
        f"{'Agent':<20}"
        f"{'Pts':<6}"
        f"{'Wins':<8}"
        f"{'Losses':<8}"
        f"{'Draws':<8}"
        f"{'Win %':<8}"
    )

    print("-" * 70)

    for rank, (name, result) in enumerate(rankings, start=1):

        print(
            f"{rank:<6}"
            f"{name:<20}"
            f"{result.points:<6}"
            f"{result.wins:<8}"
            f"{result.losses:<8}"
            f"{result.draws:<8}"
            f"{result.win_rate:>6.1f}"
        )


# ---------------------------------------------------------
# Main Tournament
# ---------------------------------------------------------

def main():

    print()
    print("=" * 70)
    print("STARTING CONNECT 4 AI TOURNAMENT")
    print("=" * 70)

    for i in range(len(agents)):
        for j in range(i + 1, len(agents)):

            wins_one, wins_two, draws = play_match(
                agents[i],
                agents[j],
            )

            print_match_result(
                agents[i],
                agents[j],
                wins_one,
                wins_two,
                draws,
            )

    print_leaderboard()


if __name__ == "__main__":
    main()