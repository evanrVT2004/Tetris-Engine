from Game.Piece import Piece
from Game.pieces_library import makePiece
from parameters import *

from enum import Enum

# Game Loop
# Collect input
# Update game state
# Alert GUI

# Simple enum for movement direction
class Direction(Enum):
    DOWN = 0
    LEFT = 1
    RIGHT = 2

class Game:
    def __init__(self):
        #self.state = GameBoard() # TODO: Implement game board state? Maybe?
        self.pieces = [] # TODO: May be depracated
        self.currentPiece = Piece([], "")
        self.pieceTable = [[0 for _ in range(WINDOW_WIDTH // CELL_SIZE)] for _ in range(WINDOW_HEIGHT // CELL_SIZE)] # TODO: Experimental hash table - UPDATE: Works!
        self.colorTable = [[0 for _ in range(WINDOW_WIDTH // CELL_SIZE)] for _ in range(WINDOW_HEIGHT // CELL_SIZE)] # Table holding cell colors

    # Overloaded functions to add Piece directly
    # TODO: These functions are old
    def addPiece(self, piece):
        if piece not in self.pieces:
            self.pieces.append(piece)

    def removePiece(self, piece):
        if piece in self.pieces:
            self.pieces.remove(piece)

    # Moving piece functions
    def shiftDownPiece(self, piece):
        if piece in self.pieces:
            if not piece.hitBottom() and not self.collision(piece, Direction.DOWN):
                self.removePieceTable(piece)
                piece.shiftDown()
                self.addPieceTable(piece)
            else:
                self.removeFullRows()
                self.makeNewPiece()

    def shiftRightPiece(self, piece):
        if piece in self.pieces and not piece.hitRightSide() and not self.collision(piece, Direction.RIGHT):
            self.removePieceTable(piece)
            piece.shiftRight()
            self.addPieceTable(piece)

    def shiftLeftPiece(self, piece):
        if piece in self.pieces and not piece.hitLeftSide() and not self.collision(piece, Direction.LEFT):
            self.removePieceTable(piece)
            piece.shiftLeft()
            self.addPieceTable(piece)

    def rotatePiece(self, piece):
        if piece in self.pieces:
            self.removePieceTable(piece)
            piece.rotate()
            self.addPieceTable(piece)

    # Makes new current piece at top of board
    def makeNewPiece(self):
        # First make random position
        # Top left corner of each cell
        # TODO: Correct offsest?
        # DEBUG: Test each piece
        self.currentPiece = makePiece((WINDOW_TOP, WINDOW_LEFT)) # Get from pieces library
        self.pieces.append(self.currentPiece)
        self.addPieceTable(self.currentPiece)

    # These functions keep track of where pieces are, and if there are collisions between pieces
    def addPieceTable(self, piece: Piece):
        for pos_el in piece.pos:
            self.pieceTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE] += 1
            self.colorTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE] = piece.color
            # DEBUG
            if self.pieceTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE] > 1:
                raise ValueError("More than one piece in a location")

    def removePieceTable(self, piece: Piece):
        for pos_el in piece.pos:
            if self.pieceTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE] > 0:
                self.pieceTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE] -= 1
                self.colorTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE] = 0

    def collision(self, piece: Piece, direction: Direction) -> bool:
        # Remove itself to avoid self collision
        collisionFound = False
        self.removePieceTable(piece)

        # Check if piece in direction
        for pos_el in piece.pos:
            if direction == Direction.DOWN:
                if self.pieceTable[pos_el[1] // CELL_SIZE + 1][pos_el[0] // CELL_SIZE] >= 1:
                    collisionFound = True
                    break
            elif direction == Direction.LEFT:
                if self.pieceTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE - 1] >= 1:
                    collisionFound = True
                    break
            elif direction == Direction.RIGHT:
                if self.pieceTable[pos_el[1] // CELL_SIZE][pos_el[0] // CELL_SIZE + 1] >= 1:
                    collisionFound = True
                    break

        # Restore piece
        self.addPieceTable(piece)
        return collisionFound

    def removeFullRows(self):
        for row in range(len(self.pieceTable)):
            if all(self.pieceTable[row]):
                # Full row
                # Make row zero and move rows down
                
                #self.pieceTable[row] = [0 for _ in range(len(self.pieceTable[row]))]
                currRow = row
                # TODO: Optimization - check if row is zero?
                for moveRow in range(row - 1, 0, -1):

                    self.pieceTable[currRow] = self.pieceTable[moveRow].copy()
                    currRow = moveRow

                    # Stop if row was empty
                    if not any(self.pieceTable[moveRow]):
                        break

                # Top row should be all zeros
                # TODO?
    # Checks for full rows
    # def updateGameBoard(self):
    #     self.state.remove_full_rows()