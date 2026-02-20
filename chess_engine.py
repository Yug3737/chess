# file: chess_engine.py
# author: Yug Patel
# last modified: 2/18/2026

"""
This class is responsible for storing all information about the current state of a chess game.
It is also responsible for determinig valid moves from the current state.
Also keeps a move log.
"""


class GameState:
    def __init__(self):
        # the board can be replaced with numpy arrays in the future for advanced AI features
        """
        The board is a 2d list, where each square is represented by 2 characters.
        Empty squares are repsented by "--". Pieces are b for black w for White and the second letter
        tells what kind of piece it is.
        """

        self.board = [
            ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
            ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
            ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"],
        ]
        self.white_to_move = True
        self.move_log = []
    
    def make_move(self, move):
        """
        Change the board to reflect a move, log the move and change player turns
        """
        if self.board[move.start_row][move.start_col] != "--":
            self.board[move.start_row][move.start_col] = "--"
            self.board[move.end_row][move.end_col] = move.piece_moved
            self.move_log.append(move) # needed for future undos
            self.white_to_move = not self.white_to_move


class Move:
    """
    Move class.
    """

    rank_to_row = {"1": 7, "2": 6, "3": 5, "4": 4, "5": 3, "6": 2, "7": 1, "8": 0}
    row_to_rank = {value: key for key, value in rank_to_row.items()}
    file_to_col = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
    col_to_file = {value: key for key, value in file_to_col.items()}

    def __init__(self, start_sq, end_sq, board):
        self.start_row, self.start_col = start_sq[0], start_sq[1]
        self.end_row, self.end_col = end_sq[0], end_sq[1]
        self.piece_moved = board[self.start_row][self.start_col]
        self.peice_captured = board[self.end_row][self.end_col]

    def __str__(self):
        pass

    def get_chess_notation(self):
        """
        Returns the rank and file notation for the move.
        This function does not return proper chess notation.
        Improvements: can make this like real chess notation
        """
        return self.get_file_rank(self.start_row, self.start_col) + self.get_file_rank(self.end_row, self.end_col)
        
    def get_file_rank(self, r, c):
        return self.col_to_file[c] + self.row_to_rank[r]