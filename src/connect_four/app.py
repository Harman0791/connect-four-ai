"""Play Connect Four against the computer in the browser."""

import streamlit as st

from connect_four.agents import HeuristicAgent, MinimaxAgent
from connect_four.board import COLS, Board

PIECES = {0: "\u26aa", 1: "\U0001F534", 2: "\U0001F7E1"}
DIFFICULTIES =["EASY", "MEDIUM", "HARD"]
HUMAN = 1
COMPUTER = 2


def board_to_text(board):
    """Return the board as rows of coloured circles."""
    lines = []
    for row in board.grid:
        symbols = []
        for cell in row:
            symbols.append(PIECES[cell])
        lines.append(" ".join(symbols))
    return "\n".join(lines)

def make_agent(difficulty):
    """ Return COmputer players for the chosen difficulty"""
    if difficulty == "EASY":
        return HeuristicAgent()
    if difficulty == "Medium":
        return MinimaxAgent(depth=2)
    return MinimaxAgent(depth = 5)


def new_game():
    """Start a new game with an empty board."""
    st.session_state.board = Board()
    st.session_state.message = "Your turn: pick a column."
    st.session_state.game_over = False


def play_column(col):
    """Make the human's move, then let the computer reply."""
    board = st.session_state.board

    try:
        board.drop_piece(col, HUMAN)
    except ValueError:
        st.session_state.message = "That column is full. Pick another one."
        return

    if board.is_winner(HUMAN):
        st.session_state.message = "You win!"
        st.session_state.game_over = True
        return
    if board.is_full():
        st.session_state.message = "It's a draw."
        st.session_state.game_over = True
        return

    agent = make_agent(st.session_state.difficulty)
    computer_col = agent.choose_move(board, COMPUTER)
    board.drop_piece(computer_col, COMPUTER)

    if board.is_winner(COMPUTER):
        st.session_state.message = f"The computer played column {computer_col + 1} and wins."
        st.session_state.game_over = True
    elif board.is_full():
        st.session_state.message = "It's a draw."
        st.session_state.game_over = True
    else:
        st.session_state.message = f"The computer played column {computer_col + 1}. Your turn."


if "board" not in st.session_state:
    new_game()

st.title("Connect Four vs Minimax")
st.radio("Difficulty", DIFFICULTIES, index=2, key="difficulty", horizontal=True)
st.write("You are \U0001F534. The computer is \U0001F7E1.")

buttons = st.columns(COLS)
for col in range(COLS):
    buttons[col].button(
        str(col + 1),
        key=f"column_{col}",
        on_click=play_column,
        args=(col,),
        disabled=st.session_state.game_over,
    )

st.text(board_to_text(st.session_state.board))
st.write(st.session_state.message)
st.button("New game", on_click=new_game)