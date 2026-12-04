from Game.Piece import Piece
from parameters import *

# Game Loop
# Collect input
# Update game state
# Alert GUI

class Game:
    def __init__(self):
        #self.state = GameBoard() # TODO: Implement game board state? Maybe?
        self.pieces = []
        self.currentPiece = Piece([])

    # Overloaded functions to add Piece directly
    def addPiece(self, piece):
        if piece not in self.pieces:
            self.pieces.append(piece)

    def removePiece(self, piece):
        if piece in self.pieces:
            self.pieces.remove(piece)

    def shiftDownPiece(self, piece):
        # TODO: Check if hit bottom or another piece, then stop and set current piece to new random piece
        if piece in self.pieces:
            if not piece.hitBottom():
                piece.shiftDown()
            else:
                self.makeNewPiece()

    def shiftRightPiece(self, piece):
        if piece in self.pieces and not piece.hitRightSide():
            piece.shiftRight()

    def shiftLeftPiece(self, piece):
        if piece in self.pieces and not piece.hitLeftSide():
            piece.shiftLeft()

    def rotatePiece(self, piece):
        if piece in self.pieces:
            piece.rotate()

    # Makes new current piece at top of board
    def makeNewPiece(self):
        # First make random position
        # Top left corner of each cell
        # TODO: Choose from library of pieces
        pos = [(WINDOW_TOP, WINDOW_LEFT), (WINDOW_TOP, WINDOW_LEFT + CELL_SIZE), (WINDOW_TOP + CELL_SIZE, WINDOW_LEFT)]
        self.currentPiece = Piece(pos)
        self.pieces.append(self.currentPiece)

    # Checks for full rows
    # def updateGameBoard(self):
    #     self.state.remove_full_rows()