# connect-four-ai
![Tests](https://github.com/Harman0791/connect-four-ai/actions/workflows/tests.yml/badge.svg)

A Connect Four game engine in Python with computer players of increasing strength, from random moves to minimax search with alpha-beta pruning, plus a tournament framework that measures how strong each player really is.

![Demo](docs/demo.gif)

##FEATURES
- **Game engine** with full rules: dropping pieces, valid moves, win detection in all four directions, draws
- **Three AI players** behind one shared interface:
  - **Random:** picks any valid column (baseline)
  - **Heuristic:** wins if it can, blocks if it must, otherwise plays near the centre
  - **Minimax:** looks several moves ahead, assuming the opponent plays well, with alpha-beta pruning
- **Tournament runner** that plays hundreds of agent-vs-agent games with alternating first player and random openings
- **Web app** (Streamlit) to play against the computer at three difficulty levels
- **Terminal game** for two players or one player against the computer
- **38 tests**, written test-first, running automatically on every push with GitHub Actions

## Results

### Tournament

100 games per matchup. Players take turns going first, and every game starts with
4 random moves so that no two games are identical. Results are from the first agent's point of view.

| Matchup | Wins | Losses | Draws |
|---|---|---|---|
| Heuristic vs Random | 97 | 3 | 0 |
| Minimax (depth 4) vs Random | 98 | 2 | 0 |
| Minimax (depth 4) vs Heuristic | 52 | 5 | 43 |

All randomness is seeded, so running the tournament again gives exactly these numbers.

### Alpha-beta pruning

Positions checked by minimax to choose the first move on an empty board:

| Depth | Without pruning | With pruning | Reduction |
|---|---|---|---|
| 4 | 2,800 | 172 | about 16× |
| 6 | 137,256 | 1,248 | about 110× |

Pruning chooses exactly the same moves (this is tested), and the saving grows with depth.
The empty board is a favourable case; savings in mid-game positions are smaller.

## Getting started

Requires Python 3.11 or newer.

```bash
git clone https://github.com/Harman0791/connect-four-ai.git
cd connect-four-ai
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
python -m pip install -e . pytest
```

| To do this | Run |
|---|---|
| Play in the browser | `streamlit run src/connect_four/app.py` |
| Play in the terminal | `python -m connect_four.cli` |
| Run the tournament | `python -m connect_four.run_tournament` |
| Run the tests | `pytest` |

## How minimax works

Minimax scores finished games from its own point of view: +100 for a win, −100 for a loss,
0 for a draw. It looks ahead a fixed number of moves (the depth). On its own turn it picks
the move with the highest score; on the opponent's turn it assumes the opponent picks the
lowest score, so it plans for the opponent's best reply. Positions at the depth limit
that aren't finished score 0.

Alpha-beta pruning keeps track of the best score each side is already guaranteed. As soon as a
branch can no longer change the decision, the remaining moves in it are skipped.

## Project structure

```
connect-four-ai/
├── .github/workflows/tests.yml   CI: runs the tests on every push
├── pyproject.toml                Project settings and dependencies
├── src/connect_four/
│   ├── board.py                  Game rules: board, moves, win and draw detection
│   ├── agents.py                 Random, heuristic, and minimax players
│   ├── tournament.py             Agent-vs-agent games and matches
│   ├── run_tournament.py         Runs all matchups and prints the results
│   ├── cli.py                    Terminal game
│   └── app.py                    Streamlit web app
└── tests/                        38 tests for the board, agents, minimax, and tournament
```

## Design decisions

- **Rules are separate from the interface.** `board.py` knows nothing about screens or keyboards, so the terminal game, the web app, and the tournament all reuse it unchanged.
- **One interface for all players.** Every agent has `choose_move(board, player)`, so any agent can play against any other agent or a human.
- **Readable over clever.** The code favours plain loops and clear names over compact one-liners.
- **Reproducible results.** All randomness uses seeds, so tests and tournaments give the same results every run.
- **Fair evaluation.** The first tournament version showed minimax never losing to the heuristic agent, but neither agent uses randomness, so only two distinct games were being played. Adding random openings gave a more honest result.

## Possible improvements

- A smarter score for unfinished positions, for example counting open three-in-a-rows
- A machine learning model trained on tournament games to evaluate positions
- Faster win detection that only checks lines through the last move
- A reinforcement learning agent