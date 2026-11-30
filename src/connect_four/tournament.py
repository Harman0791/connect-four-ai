"Computer agents plays game against each other"
import random
from connect_four.board import Board



def play_game(agent1, agent2, opening_moves=0, rng=None):
    """Play one game and return 1 or 2 for the winner, or 0 for a draw.
    If opening_moves is more than 0, the game starts with that many
    random moves, chosen by rng, so that games differ.
    """
    board = Board()
    player = 1

    for _ in range(opening_moves):
        col = rng.choice(board.valid_moves())
        board.drop_piece(col, player)
        if player == 1:
            player = 2
        else:
            player = 1


    while True:
        # Whose turn is it?
        if player == 1:
            agent = agent1
        else:
            agent = agent2

        # The agent chooses, the board makes the move.
        col = agent.choose_move(board, player)
        board.drop_piece(col, player)

        # Is the game over?
        if board.is_winner(player):
            return player
        if board.is_full():
            return 0

        # Switch to the other player.
        if player == 1:
            player = 2
        else:
            player = 1

def run_match(agent_a,agent_b, games, opening_moves=0, seed=None):
    """ Play many games, swaps teh starting position, count results for agent A"""
    rng = random.Random(seed)
    results = {"wins":0, "losses": 0, "draws":0}

    for game_number in range(games):
        #Even games: A goes first. Odd games: B goes first
        if game_number % 2 == 0:
            result = play_game(agent_a,agent_b,opening_moves,rng)
            a_player = 1
        else:
            result = play_game(agent_b, agent_a,opening_moves,rng)
            a_player = 2
       #Count the result from A's point of view
        if result == 0:
            results["draws"] = results["draws"] + 1
        elif result == a_player:
            results["wins"] = results["wins"] + 1
        else:
            results["losses"] = results["losses"] + 1
    return results



