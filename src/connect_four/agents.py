""" Computer players for Connect Four."""
import random

from connect_four.board import COLS

# Columns are sorted by a distance fron middle column
# Center columns are Parts of more possible four-in-a row pattern
CENTRE_FIRST = sorted(range(COLS), key=lambda col: abs(col - COLS // 2))


class RandomAgent:
    """ A player that picks any valid column at random"""
    name = "Random"

    def __init__(self, seed=None):
        """ Creates the agent. The same seed gives the same move always"""
        self.rng = random.Random(seed)

    def choose_move(self, board, player):
        """ Returns random column that has room"""
        moves = board.valid_moves()
        return self.rng.choice(moves)


class HeuristicAgent:
    """ A player that wins if it can, blocks if it has to, or else plays center"""
    name = "Heuristic"

    def choose_move(self, board, player):
        """ Return the best column according to three simple rule"""
        if player == 1:
            opponent = 2
        else:
            opponent = 1
        moves = board.valid_moves()

        # Rule 1: If i can win with this move, play
        for col in moves:
            if self._wins(board, col, player):
                return col

        #Rule 2 : if opponent  could win with next turn block it.
        for col in moves:
            if self._wins(board,col,opponent):
                return col

        #Rule 3 : play maximum close to center 
        for col in CENTRE_FIRST:
            if col in moves:
                return col

    def _wins(self,board, col, player):
        """ Returns true if this player wins by playing this column"""
        test_board = board.copy()
        test_board.drop_piece(col, player)
        return test_board.is_winner(player)