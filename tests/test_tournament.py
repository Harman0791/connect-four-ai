from connect_four.agents import MinimaxAgent, RandomAgent
from connect_four.tournament import play_game, run_match

def test_game_ends_with_valid_result():
    """ A game always ends with either of the player winning or a draw"""
    result = play_game(RandomAgent(seed=1), RandomAgent(seed=2))
    assert result in (0,1,2)

def test_same_seeds_give_the_same_result():
    """ Two games with same seeds are identical, result can be repeated"""
    first = play_game(RandomAgent(seed=5), RandomAgent(seed=6))
    second = play_game(RandomAgent(seed=5), RandomAgent(seed=6))
    assert first == second

def test_minimax_beats_random():
    """Minimax as player 1 beats a random player."""
    result = play_game(MinimaxAgent(depth=4), RandomAgent(seed=0))
    assert result == 1

def test_match_results_add_up_to_number_of_games():
    """Wins, losses, and draws together equal the number of games played."""
    results = run_match(RandomAgent(seed=1), RandomAgent(seed=2), 10)
    total = results["wins"] + results["losses"] + results["draws"]
    assert total == 10


def test_minimax_wins_most_games_against_random():
    """Minimax wins at least 8 out of 10 games against a random player."""
    results = run_match(MinimaxAgent(depth=2), RandomAgent(seed=3), 10)
    assert results["wins"] >= 8


class RecordingAgent:
    """A fake agent for tests: plays the leftmost column and remembers its player numbers."""

    def __init__(self):
        self.players_seen = []

    def choose_move(self, board, player):
        self.players_seen.append(player)
        return board.valid_moves()[0]


def test_agents_take_turns_going_first():
    """Agent A plays as player 1 in some games and as player 2 in others."""
    agent_a = RecordingAgent()
    run_match(agent_a, RandomAgent(seed=0), 4)
    assert 1 in agent_a.players_seen
    assert 2 in agent_a.players_seen