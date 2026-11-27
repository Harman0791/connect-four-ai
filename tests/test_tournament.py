from connect_four.agents import MinimaxAgent, RandomAgent
from connect_four.tournament import play_game

def Test_game_ends_with_valid_result():
    """ A game always ends with either of the player winning or a draw"""
    result = play_game(RandomAgent(seed=1), RandomAgent(seed=2))
    assert result in (0,1,2)

def Test_same_seeds_give_the_same_result():
    """ Two games with same seeds are identical, result can be repeated"""
    first = play_game(RandomAgent(seed=5), RandomAgent(seed=6))
    second = play_game(RandomAgent(seed=5), RandomAgent(seed=6))
    assert first == second

def test_minimax_beats_random():
    """Minimax as player 1 beats a random player."""
    result = play_game(MinimaxAgent(depth=4), RandomAgent(seed=0))
    assert result == 1