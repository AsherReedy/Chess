from game import Game
from board import Board

def parse_input(s):
    # chess notation to a tuple coordinate ex: e2 e4 --> ((1,4), (3, 4))
    cols = {"a":0,"b":1,"c":2,"d":3,"e":4,"f":5,"g":6,"h":7}

    start, end = s.split()

    # (letter, number)      ---->      (number --> row, letter --> column)
    return (int(start[1]) - 1, cols[start[0]]),( int(end[1]) - 1, cols[end[0]])

    pass

def main():
    game = Game()
    #board = Board()
    #board.setup_board()

    while True:
        game.board.print_board()
        
        print("It is " + game.get_turn() + "'s turn.")

        # later add in error handling for invalid inputs
        start = input("Enter the starting coordinate:  ")
        end = input("Enter the ending coordinate:  ")
    
        move = start + " " + end

        parsed = parse_input(move)
        #print(*parsed)
        if parsed:
            game.make_move(*parsed) # *
        else:
            print("Invalid input.")

if __name__ == "__main__":
    main()