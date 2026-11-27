"Computer agents plays game against each other"

from connect_four.board import Board


def play_game(agent1, agent2):
    """Play one game and return 1 or 2 for the winner, or 0 for a draw."""
    board = Board()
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

def run_match(agent_a,agent_b, games):
    """ Play many games, swaps teh starting position, count results for agent A"""
    results = {"wins":0, "losses": 0, "draws":0}

    for game_number in range(games):
        #Even games: A goes first. Odd games: B goes first
        if game_number % 2 == 0:
            result = play_game(agent_a,agent_b)
            a_player = 1
        else:
            result = play_game(agent_b, agent_a)
            a_player = 2
       #Count the result from A's point of view
        if result == 0:
            results["draws"] = results["draws"] + 1
        elif result == a_player:
            results["wins"] = results["wins"] + 1
        else:
            results["losses"] = results["losses"] + 1
    return results



