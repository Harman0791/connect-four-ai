from connect_four.agents import MinimaxAgent
from connect_four.board import ROWS, Board

def Test_minimax_takes_a_winning_move():
    """Minimax wins immediately when the opportunity exists"""
    board = Board()
    for _ in range(3):
        board.drop_piece(0,1)
    assert MinimaxAgent(depth=4).choose_move(board,1) == 0

def Test_minimax_blocks_opponent():
    """Minimax blocks opponent when it could win in next turn"""
    board = Board()
    for _ in range(3):
        board.drop_piece(6,2)
    assert MinimaxAgent(depth=4).choose_move(board,1) == 6

def Test_minimax_picks_a_valid_move():
    """Minimax never chooses a full column"""
    board = Board()
    for _ in range(ROWS):
        board.drop_piece(3,1)
    move = MinimaxAgent(depth=4).choose_move(board,2)
    assert move in board.valid_moves()

def Test_minimax_sets_up_a_double_threat():
    """ Minimax sees a win two moves ahead that missed by heuristic agent"""
    board = Board()
    board.drop_piece(2,1)
    board.drop_piece(3,1)
    move = MinimaxAgent(depth=4).choose_move(board,1)
    assert move in (1,4)
    