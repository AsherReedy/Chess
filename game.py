from board import Board
from pieces import Piece

class Game:

    def __init__(self):
        self.turn = "W" # changed from white to W to test
        self.board = Board()
        self.board.setup_board()
        self.move_history = []

    def switch_turn(self):
        if self.turn == "W": self.turn = "B"
        elif self.turn == "B" : self.turn = "W"

    def make_move(self, start, end):

        piece = self.board.grid[start[0]][start[1]]
        print(piece.get_symbol())

        if piece.color != self.turn:
            print("Invalid move")
            return
        
        valid_moves = piece.get_valid_moves(start, self.board) # TODO make this method

        if end not in valid_moves:
            print("Illegal move")
            return
        
        #implement later... 
        #captured = self.board.grid[end[0]][end[1]]
        #self.move_history.append(Move(start, end, piece, captured))
        
        self.board.move_piece(start, end)
        self.switch_turn()

    def get_turn(self):
        return(self.turn)
    