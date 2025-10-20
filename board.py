from pieces import Piece, Pawn, Queen, King, Knight, Bishop, Rook, Blank

class Board:

    def __init__(self):

        self.grid = []
        for i in range(8):
            row = []
            for j in range(8):
                row.append(Piece("blank", "  "))
            self.grid.append(row)

    def move_piece(self,start,end):
        # tuple format, (start, end): ((1,2), (1,7))
        piece = self.grid[start[0]][start[1]]
        self.grid[end[0]][end[1]] = piece
        self.grid[start[0]][start[1]] = Piece("blank", "  ")

        pass

    def setup_board(self):
        
        for j in range(8):


            self.grid[1][j] = Pawn("white")
            self.grid[6][j] = Pawn("black")           

        self.grid[0][0], self.grid[0][7] = Rook("white"), Rook("white")
        self.grid[0][1], self.grid[0][6] = Knight("white"), Knight("white")
        self.grid[0][2], self.grid[0][5] = Bishop("white"), Bishop("white")
        self.grid[0][3] = Queen("white")
        self.grid[0][4] = King("white")

        self.grid[7][0], self.grid[7][7] = Rook("black"),Rook("black")
        self.grid[7][1], self.grid[7][6] = Knight("black"),Knight("black")
        self.grid[7][2], self.grid[7][5] = Bishop("black"),Bishop("black")
        self.grid[7][3] = Queen("black")
        self.grid[7][4] = King("black")
        

    def print_board(self):

        print("                           Epic Chess   \n")
        print("   |   a  |   b  |   c  |   d  |   e  |   f  |   g  |   h  |   ")   #add .symbol to the piece objects
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 8 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 8  ".format(self.grid[7][0].get_symbol(), self.grid[7][1].get_symbol(),self.grid[7][2].get_symbol(),self.grid[7][3].get_symbol(),self.grid[7][4].get_symbol(),self.grid[7][5].get_symbol(),self.grid[7][6].get_symbol(),self.grid[7][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 7 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 7  ".format(self.grid[6][0].get_symbol(), self.grid[6][1].get_symbol(),self.grid[6][2].get_symbol(),self.grid[6][3].get_symbol(),self.grid[6][4].get_symbol(),self.grid[6][5].get_symbol(),self.grid[6][6].get_symbol(),self.grid[6][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 6 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 6  ".format(self.grid[5][0].get_symbol(), self.grid[5][1].get_symbol(),self.grid[5][2].get_symbol(),self.grid[5][3].get_symbol(),self.grid[5][4].get_symbol(),self.grid[5][5].get_symbol(),self.grid[5][6].get_symbol(),self.grid[5][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 5 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 5  ".format(self.grid[4][0].get_symbol(), self.grid[4][1].get_symbol(),self.grid[4][2].get_symbol(),self.grid[4][3].get_symbol(),self.grid[4][4].get_symbol(),self.grid[4][5].get_symbol(),self.grid[4][6].get_symbol(),self.grid[4][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 4 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 4  ".format(self.grid[3][0].get_symbol(), self.grid[3][1].get_symbol(),self.grid[3][2].get_symbol(),self.grid[3][3].get_symbol(),self.grid[3][4].get_symbol(),self.grid[3][5].get_symbol(),self.grid[3][6].get_symbol(),self.grid[3][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 3 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 3  ".format(self.grid[2][0].get_symbol(), self.grid[2][1].get_symbol(),self.grid[2][2].get_symbol(),self.grid[2][3].get_symbol(),self.grid[2][4].get_symbol(),self.grid[2][5].get_symbol(),self.grid[2][6].get_symbol(),self.grid[2][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 2 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 2  ".format(self.grid[1][0].get_symbol(), self.grid[1][1].get_symbol(),self.grid[1][2].get_symbol(),self.grid[1][3].get_symbol(),self.grid[1][4].get_symbol(),self.grid[1][5].get_symbol(),self.grid[1][6].get_symbol(),self.grid[1][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |      |      |      |      |      |      |      |      |   ")
        print(" 1 |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  |  {}  | 1  ".format(self.grid[0][0].get_symbol(), self.grid[0][1].get_symbol(),self.grid[0][2].get_symbol(),self.grid[0][3].get_symbol(),self.grid[0][4].get_symbol(),self.grid[0][5].get_symbol(),self.grid[0][6].get_symbol(),self.grid[0][7].get_symbol() ))
        print("___|______|______|______|______|______|______|______|______|___")
        print("   |   a  |   b  |   c  |   d  |   e  |   f  |   g  |   h  |   ")



        pass
    
