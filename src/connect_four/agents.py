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

class MinimaxAgent:
    """ A player who looks several moves ahead and believes that opponent plays well"""
    name = "Minimax"

    def __init__(self, depth = 4, pruning = True):
        """Creates the agent, the depth is how many moves ahead it looks"""
        self.depth = depth
        self.pruning = pruning
        self.positions_checked = 0

    def _minimax(self,board, depth, myturn, me, opponent, alpha, beta):
        """ Return score of this position from my point of view"""
        # Stop : the game is over, or already looked ahead as required
        self.positions_checked = self.positions_checked + 1
        if board.is_winner(me):
            return 100
        if board.is_winner(opponent):
            return -100
        if board.is_full() or depth == 0:
            return 0

        if myturn:
            # Try every move an keep the highest score
            best_score = -1000
            for col in board.valid_moves():
                new_board = board.copy()
                new_board.drop_piece(col,me)
                score = self._minimax(new_board, depth-1,False, me, opponent, alpha,beta)
                if score > best_score:
                    best_score = score
                if best_score > alpha:
                    alpha = best_score
                if self.pruning and beta <= alpha:
                    break
            return best_score
        else:
            # opponent's turn and assume they pick lowest score for me.
            worst_score = 1000
            for col in board.valid_moves():
                new_board = board.copy()
                new_board.drop_piece(col, opponent)
                score = self._minimax(new_board, depth -1, True, me , opponent,alpha,beta)
                if score < worst_score:
                    worst_score = score
                if worst_score < beta:
                    beta = worst_score
                if self.pruning and beta <= alpha:
                    break
                    
            return worst_score

    def choose_move(self, board, player):
        """ Return the column with best minimax score"""
        if player == 1:
            opponent = 2
        else:
            opponent = 1

        self.positions_checked = 0
        alpha = -1000
        beta = 1000
        best_score = -1000
        best_col = None
        for col in CENTRE_FIRST:
            if col not in board.valid_moves():
                continue
            new_board = board.copy()
            new_board.drop_piece(col,player)
            score = self._minimax(new_board, self.depth -1, False, player,opponent,alpha,beta)
            if score > best_score:
                best_score = score
                best_col = col
            if best_score > alpha:
                alpha = best_score
        return best_col
        