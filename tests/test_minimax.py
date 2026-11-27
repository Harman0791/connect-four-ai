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

def Test_pruning_pruning_picks_the_same_moves_as_plain_minimax():
    """ Alpha-beta pruning never changes the next move"""
    boards = []
    empty = Board()
    boards.append(empty)

    win_available = Board()
    for _ in range(3):
        win_available.drop_piece(0,1)
    boards.append(win_available)

    must_block = Board()
    for _ in range(3):
        must_block.drop_piece(6,2)
    boards.append(must_block)

    double_threat = Board()
    double_threat.drop_piece(2,1)
    double_threat.drop_piece(3,1)
    boards.append(double_threat)

    for board in boards:
        plain = MinimaxAgent(depth=4, pruning=False).choose_move(board,1)
        pruned = MinimaxAgent(depth=4, pruning=True).choose_move(board,1)
        assert plain == pruned

def test_pruning_checks_fewer_positions():
    """ Alpha-beta pruning looks at fewer positions than plain minimax."""
    plain = MinimaxAgent(depth=4, pruning=False)
    pruned = MinimaxAgent(depth=4, pruning=True)
    plain.choose_move(Board(), 1)
    pruned.choose_move(Board(), 1)
    assert pruned.positions_checked < plain.positions_checked
    

        
