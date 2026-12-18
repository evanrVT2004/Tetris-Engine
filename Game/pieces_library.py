# Returns possible pieces
# Format: pieces["name"] = Piece(list[(x,y), (x,y)...])
# Where (x,y) is top_left corner position of cell block

# Takes starting position as parameter, (x,y)

from Game.Piece import Piece
from parameters import *
from random import randint

NUM_PIECES = 6

# TODO: Give random rotation?
def makePiece(startingPos: tuple[int, int], num = -1):

    # If not specified, use random piece
    if num == -1:
        num = randint(0, NUM_PIECES)

    match num:
        case 0:
            # I
            return Piece([(startingPos[0], startingPos[1]), (startingPos[0], startingPos[1] + CELL_SIZE), (startingPos[0], startingPos[1] + CELL_SIZE * 2), (startingPos[0], startingPos[1] + CELL_SIZE * 3)],
                         "cyan")

        case 1:
            # O
            return Piece([(startingPos[0], startingPos[1]), (startingPos[0], startingPos[1] + CELL_SIZE), (startingPos[0] + CELL_SIZE, startingPos[1]), (startingPos[0] + CELL_SIZE, startingPos[1] + CELL_SIZE)],
                         "yellow")

        case 2:
            # T
            return Piece([(startingPos[0], startingPos[1]), (startingPos[0] + CELL_SIZE, startingPos[1]), (startingPos[0] + CELL_SIZE * 2, startingPos[1]), (startingPos[0] + CELL_SIZE, startingPos[1] + CELL_SIZE)],
                         "purple")

        case 3:
            # J
            return Piece([(startingPos[0] + CELL_SIZE, startingPos[1]), (startingPos[0] + CELL_SIZE, startingPos[1] + CELL_SIZE), (startingPos[0] + CELL_SIZE, startingPos[1] + CELL_SIZE * 2), (startingPos[0], startingPos[1] + CELL_SIZE * 2)],
                         "blue")
        
        case 4:
            # L
            return Piece([(startingPos[0], startingPos[1]), (startingPos[0], startingPos[1] + CELL_SIZE), (startingPos[0], startingPos[1] + CELL_SIZE * 2), (startingPos[0] + CELL_SIZE, startingPos[1] + CELL_SIZE * 2)],
                         "orange")

        case 5:
            # S
            return Piece([(startingPos[0], startingPos[1] + CELL_SIZE), (startingPos[0] + CELL_SIZE, startingPos[1] + CELL_SIZE), (startingPos[0] + CELL_SIZE, startingPos[1]), (startingPos[0] + CELL_SIZE * 2, startingPos[1])],
                         "green")

        case 6:
            # Z
            return Piece([(startingPos[0], startingPos[1]), (startingPos[0] + CELL_SIZE, startingPos[1]), (startingPos[0] + CELL_SIZE, startingPos[1] + CELL_SIZE), (startingPos[0] + CELL_SIZE * 2, startingPos[1] + CELL_SIZE)],
                         "red")
        
        case _:
            # TODO: Throw error?
            pass
