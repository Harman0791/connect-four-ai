from connect_four.board import Board, ROWS, COLS, EMPTY
import pytest

def test_new_board_has_correct_size():
    """ A new board has 6 rows each with 7 cells"""
    board = Board()
    assert len(board.grid) == ROWS
    for row in board.grid:
        assert len(row) == COLS

def test_new_board_is_empty():
    """ Every cell on a new board is empty"""
    board = Board()
    for row in board.grid:
        for cell in row:
            assert cell == EMPTY       
        

def test_rows_are_independent():
    board = Board()
    board.grid[0][0] = 1
    assert board.grid[1][0] == EMPTY

def test_piece_lands_at_bottom():
    board = Board()
    row = board.drop_piece(3, 1)
    assert row == ROWS - 1
    assert board.grid[ROWS - 1][3] == 1


def test_pieces_stack_on_top_of_each_other():
    board = Board()
    board.drop_piece(3, 1)
    row = board.drop_piece(3, 2)
    assert row == ROWS - 2
    assert board.grid[ROWS - 2][3] == 2


def test_dropping_into_full_column_raises_error():
    board = Board()
    for _ in range(ROWS):
        board.drop_piece(0, 1)
    with pytest.raises(ValueError):
        board.drop_piece(0, 1)


def test_dropping_outside_board_raises_error():
    board = Board()
    with pytest.raises(ValueError):
        board.drop_piece(COLS, 1)
    with pytest.raises(ValueError):
        board.drop_piece(-1, 1)


def test_valid_moves_excludes_full_columns():
    board = Board()
    assert board.valid_moves() == list(range(COLS))
    for _ in range(ROWS):
        board.drop_piece(2, 1)
    assert 2 not in board.valid_moves()

def test_horizontal_win():
    board = Board()
    for col in range(4):
        board.drop_piece(col, 1)
    assert board.is_winner(1)
    assert not board.is_winner(2)


def test_vertical_win():
    board = Board()
    for _ in range(4):
        board.drop_piece(0, 2)
    assert board.is_winner(2)


def test_diagonal_down_right_win():
    board = Board()
    for i in range(4):
        board.grid[2 + i][0 + i] = 1
    assert board.is_winner(1)


def test_diagonal_down_left_win():
    board = Board()
    for i in range(4):
        board.grid[2 + i][3 - i] = 1
    assert board.is_winner(1)


def test_three_in_a_row_is_not_a_win():
    board = Board()
    for col in range(3):
        board.drop_piece(col, 1)
    assert not board.is_winner(1)


def test_empty_board_is_not_full():
    assert not Board().is_full()


def test_filled_board_is_full():
    board = Board()
    for row in range(ROWS):
        for col in range(COLS):
            board.grid[row][col] = 1
    assert board.is_full()

def test_board_prints_pieces_as_symbols():
    board = Board()
    board.drop_piece(0, 1)
    board.drop_piece(1, 2)
    lines = str(board).splitlines()
    assert len(lines) == ROWS
    assert lines[0] == ". . . . . . ."
    assert lines[-1] == "X O . . . . ."

def test_copy_is_independent():
    board = Board()
    board.drop_piece(0, 1)
    copy = board.copy()
    copy.drop_piece(0, 2)
    assert board.grid[ROWS - 2][0] == EMPTY
    assert copy.grid[ROWS - 2][0] == 2

def test_copy_is_independent():
    board = Board()
    board.drop_piece(0, 1)
    board_copy = board.copy()
    board_copy.drop_piece(0, 2)
    assert board.grid[ROWS - 2][0] == EMPTY
    assert board_copy.grid[ROWS - 2][0] == 2