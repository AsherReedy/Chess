
# each piece is a subclass of Piece

class Piece:

    def __init__(self, color, symbol):

        self.color = color

        if self.color == "white":
            self.color = "W"
        elif self.color == "black":
            self.color = "B"
        elif self.color == "blank":
            self.color = ""

        self.symbol = self.color + symbol 

    def get_valid_moves(self, position, board):
        return []

    def get_symbol(self):
        return self.symbol
    
    def get_color(self):
        return self.color

class Pawn(Piece):

    def __init__(self, color):
        super().__init__(color, "P")

    def get_valid_moves(self, position, board):
        r, c = position
        moves = []

        # move forward, handle first move of 2 squares
        if self.color == "W" and r == 1:
            moves.extend([(r+2,c),(r+1,c)])
        elif self.color == "B" and r == 6:
            moves.extend([(r-2,c),(r-1,c)])

        elif self.color == "W" and r != 1 and (board.grid[r+1][c].get_color() != "W" and board.grid[r+1][c].get_color() != "B"):
            moves.append((r+1,c))

        elif self.color == "B" and r != 6 and (board.grid[r-1][c].get_color() != "W" and board.grid[r-1][c].get_color() != "B"):
            moves.append((r-1,c))

        # capturing
        if self.color == "W" and (c != 0 and c != 7): 
            if board.grid[r+1][c+1].color == "B": 
                moves.append((r+1,c+1))
            if board.grid[r+1][c-1].color == "B":
                moves.append((r+1,c-1))
        
        if self.color == "B" and (c != 0 and c != 7):
            if board.grid[r-1][c-1].color == "W": 
                moves.append((r-1,c-1))
            if board.grid[r-1][c+1].color == "W":
                moves.append((r-1,c+1))

        if self.color == "W" and c == 0:
            if board.grid[r+1][c+1].color == "B":
                moves.append((r+1,c+1))
        if self.color == "W" and c == 7:
            if board.grid[r+1][c-1].color == "B":
                moves.append((r+1,c-1))
        if self.color == "B" and c == 0:
            if board.grid[r-1][c+1].color == "W":
                moves.append((r-1,c+1))
        if self.color == "B" and c == 7:
            if board.grid[r-1][c-1].color == "W":
                moves.append((r-1,c-1))

        # TODO Add en passent and promotion
        return moves 

class Queen(Piece):

    def __init__(self, color):
        super().__init__(color, "Q")


    def get_valid_moves(self, position, board):
        r, c = position
        moves = []
        # combine rook and bishop moves
        # diagonal movement
        for dr, dc in [(-1,-1), (-1,1), (1,-1), (1,1)]:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                target_piece = board.grid[nr][nc]
                if target_piece.get_color() == self.color:
                    break
                moves.append((nr, nc))
                if target_piece.get_color() != "":  # Capture
                    break
                nr += dr
                nc += dc
        # horizontal and vertical movement
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                target_piece = board.grid[nr][nc]
                if target_piece.get_color() == self.color:
                    break
                moves.append((nr, nc))
                if target_piece.get_color() != "":  # Capture
                    break
                nr += dr
                nc += dc
        return moves

class King(Piece):

    def __init__(self, color):
        super().__init__(color, "K")

    def get_valid_moves(self, position, board):
        r, c = position
        moves = []

        # handle movement, 1 square all directions
        if c != 7 and r != 7 and self.color != board.grid[r+1][c+1].color:
            moves.append((r+1,c+1))
        if r != 7 and self.color != board.grid[r+1][c].color:
            moves.append((r+1,c))
        if c != 0 and r != 7 and self.color != board.grid[r+1][c-1].color:
            moves.append((r+1,c-1))
        if c != 0 and self.color != board.grid[r][c-1].color:
            moves.append((r,c-1))
        if c != 0 and r != 0 and self.color != board.grid[r-1][c-1].color:
            moves.append((r-1,c-1))
        if r != 0 and self.color != board.grid[r-1][c].color:
            moves.append((r-1,c))
        if r != 0 and c != 7 and self.color != board.grid[r-1][c+1].color:
            moves.append((r-1,c+1))
        if c != 7 and self.color != board.grid[r][c+1].color:
            moves.append((r,c+1))

        safe_moves = []

        for move in moves:
            target_piece = board.grid[move[0]][move[1]]
            original_piece = board.grid[r][c]

            # Simulate the move
            board.grid[move[0]][move[1]] = original_piece
            board.grid[r][c] = Piece("blank", "  ")

            # Check if the king is in check after the move
            in_check = False
            for i in range(8):  
                for j in range(8):
                    piece = board.grid[i][j]
                    if piece.get_color() != self.color and piece.get_color() != "":
                        # For checking king safety, we don't need to check other pieces' kings
                        if isinstance(piece, King):
                            continue
                        piece_moves = piece.get_valid_moves((i, j), board)
                        if move in piece_moves:
                            in_check = True
                            break
                if in_check:
                    break

            # Restore the board state
            board.grid[move[0]][move[1]] = target_piece
            board.grid[r][c] = original_piece

            if not in_check:
                safe_moves.append(move)

        return safe_moves

        # handle the king not walking into check
        # castling





class Bishop(Piece):

    def __init__(self, color):
        super().__init__(color, "B")


    def get_valid_moves(self, position, board):
        r, c = position
        moves = []
        # handle diagonal movement
        # for each diagonal direction, keep moving until edge of board or blocked

        for dr, dc in [(-1,-1), (-1,1), (1,-1), (1,1)]:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                target_piece = board.grid[nr][nc]
                if target_piece.get_color() == self.color:
                    break
                moves.append((nr, nc))
                if target_piece.get_color() != "":  # Capture
                    break
                nr += dr
                nc += dc

        return moves



class Knight(Piece):

    def __init__(self, color):
        super().__init__(color,"N")

    def get_valid_moves(self, position, board):
        r, c = position
        moves = []
        # handle L shaped movement
        knight_moves = [(2, 1), (2, -1), (-2, 1), (-2, -1),
                        (1, 2), (1, -2), (-1, 2), (-1, -2)]
        for dr, dc in knight_moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 8 and 0 <= nc < 8:
                target_piece = board.grid[nr][nc]
                if target_piece.get_color() != self.color:
                    moves.append((nr, nc))
        return moves

    
class Rook(Piece):

    def __init__(self, color):
        super().__init__(color, "R")


    def get_valid_moves(self, position, board):
        r, c = position
        moves = []
        # handle horizontal and vertical movement
        # for each direction, keep moving until edge of board or blocked

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                target_piece = board.grid[nr][nc]
                if target_piece.get_color() == self.color:
                    break
                moves.append((nr, nc))
                if target_piece.get_color() != "":  # Capture
                    break
                nr += dr
                nc += dc
        return moves

class Blank(Piece):

    def __init__(self):
        super().__init__("blank", " ")


    def get_valid_moves(self, position, board):
        return []






