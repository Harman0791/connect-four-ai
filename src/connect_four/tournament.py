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