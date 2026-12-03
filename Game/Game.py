from Game.Piece import Piece

# Game Loop
# Collect input
# Update game state
# Alert GUI

# TODO: Put in GameBoard instead?

class Game:
    def __init__(self):
        #self.state = GameBoard() # TODO: Implement game board state
        self.pieces = []
        self.currentPiece = Piece([])

    # TODO : Check for bottom of screen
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

            piece.shiftDown()

    def shiftRightPiece(self, piece):
        if piece in self.pieces:
            piece.shiftRight()

    def shiftLeftPiece(self, piece):
        if piece in self.pieces:
            piece.shiftLeft()

    def rotatePiece(self, piece):
        if piece in self.pieces:
            piece.rotate()

    # Makes new current piece at top of board
    def makeNewPiece(self):
         
        pass

    # Checks for full rows
    # def updateGameBoard(self):
    #     self.state.remove_full_rows()