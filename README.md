# Connect 4 AI
 
A Python and Pygame framework for building and testing Connect 4 AI agents. It includes a complete game engine, a set of benchmark opponents, a visual game runner, and a round-robin tournament system. Participants write their own agent in `agents/student_agent.py` and compete against the benchmarks and each other.
 
Built for the MSU AI Club's guided Connect 4 AI project.
 
<!-- Add a screenshot of the game window here, e.g. ![Game](screenshots/game.png) -->
 
## Features
 
- **Game engine** with board management, move validation, turn management, and win and draw detection
- **Benchmark agents** of increasing strength:
  - `RandomAgent`: picks a random legal move
  - `HeuristicAgent`: picks moves using a scoring heuristic
  - `MinimaxAgent`: searches the game tree with minimax
  - `AlphaBetaAgent`: minimax with alpha-beta pruning
- **Student agent template** (`StudentAgent`) for participants to implement their own strategy
- **Pygame renderer** to watch a game play out
- **Tournament runner** that plays every agent against every other agent and prints a ranked leaderboard
## Setup
 
1. Clone the repo and create a virtual environment:
```bash
git clone https://github.com/m-sindhav/connect4-ai.git
cd connect4-ai
python -m venv .venv
```
 
   Activate it (`.venv\Scripts\activate` on Windows, `source .venv/bin/activate` on Mac/Linux).
 
2. Install dependencies:
```bash
pip install -r requirements.txt
```
 
## Usage
 
**Watch a single game**
 
```bash
python run.py
```
 
By default this plays `RandomAgent` against `StudentAgent` in a Pygame window. To change the matchup, edit `player_one` and `player_two` in `run.py`.
 
**Run a tournament**
 
```bash
python tournament.py
```
 
Every agent plays every other agent in a round-robin. Each match is 5 games, and the starting player alternates each game so neither side gets an advantage. After all matches, the script prints a leaderboard ranked by points, then wins, then win rate.
 
To add or remove competitors, edit the `agents` list in `tournament.py`. To change the match length, edit `GAMES_PER_MATCH`.
 
## Writing your own agent

1. Open `agents/student_agent.py`. It contains a simple example agent that plays the centre column when it can and otherwise the first legal move.
2. Keep the `name` property (it appears on the tournament leaderboard) and rewrite `choose_move(self, state: GameState) -> int`.
3. Your agent receives a `GameState` with three fields:
   - `state.board`: the current board
   - `state.current_player`: which player you are (1 or 2)
   - `state.valid_moves`: a tuple of the columns you can legally play
4. Return one of the valid columns as an integer. Columns are numbered 0 to 6 (7 columns, 6 rows).
5. Run `python run.py` to watch it play, then `python tournament.py` to see how it ranks against the benchmarks.
 
```
agents/
  base_agent.py        Base class every agent follows
  random_agent.py      Random benchmark
  heuristic_agent.py   Heuristic benchmark
  minimax_agent.py     Minimax benchmark
  alphabeta_agent.py   Alpha-beta benchmark
  student_agent.py     Template for participants
connect4/
  board.py             Board representation
  rules.py             Move validation and win/draw detection
  state.py             Game state
  game.py              Turn management and game loop
  evaluation.py        Position scoring
  renderer.py          Pygame drawing
  match_result.py      Single-match results
  tournament_result.py Leaderboard stats (points, wins, win rate)
  constants.py         Shared settings
run.py                 Play one game with the Pygame window
tournament.py          Round-robin tournament and leaderboard
```
 
