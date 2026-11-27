ROWS = 6
COLS = 7
EMPTY = 0
SYMBOLS = {EMPTY: ".", 1: "X", 2: "O"}

class Board:
    def __init__(self):
        self.grid = []
        for row_number in range(ROWS):
            row = []
            for col_number in range(COLS):
                row.append(EMPTY)
            self.grid.append(row)
        

    def drop_piece(self, col, player):
        """ Drp teh piece into teh column and return teh row where it lands"""
        if col < 0 or col >= COLS:
            raise ValueError(f"Column {col} is outside the board")

        row = ROWS - 1
        while row >= 0:
            if self.grid[row][col] == EMPTY:
                self.grid[row][col] = player
                return row
            row = row - 1
        raise ValueError(f"Column {col} in full")


    def valid_moves(self):
        """ Return the columns that still have room for a piece."""
        moves = []
        for col in range(COLS):
            top_cell = self.grid[0][col]
            if top_cell == EMPTY:
                moves.append(col)
        return moves

    def _four_in_a_row(self, start_row, start_col, d_row, d_col, player):
        """Check for if the player has four in a row on the grid"""
        for step in range(4):
            row = start_row + step * d_row
            col = start_col + step * d_col

            if row < 0 or row >= ROWS or col < 0 or col >= COLS:
                return False

            if self.grid[row][col] != player:
                return False

        return True
    
    def is_winner(self, player):
        """ Return whether a player is a winner by checking all possible directions"""
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        for row in range(ROWS):
            for col in range(COLS):
                for direction in directions:
                    d_row = direction[0]
                    d_col = direction[1]
                    if self._four_in_a_row(row,col,d_row, d_col,player):
                        return True
        return False

    def is_full(self):
        """Return true of no column has any space"""
        moves = self.valid_moves()
        if len(moves) == 0:
            return True
        return False
     
    def __str__(self):
        """ Reurns teh board as a text, .,o,x"""
        lines = []
        for row in self.grid:
            symbols = []
            for cell in row:
                symbols.append(SYMBOLS[cell])
            lines.append(" ".join(symbols))
        return "\n".join(lines)

    
    def copy(self):
        """ Create an intependent copy of board"""
        new_board = Board()
        for row in range(ROWS):
            for col in range(COLS):
                new_board.grid[row][col] = self.grid[row][col]
        return new_board