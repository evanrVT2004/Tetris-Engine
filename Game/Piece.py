from parameters import *

class Piece:
    def __init__(self, pos, color):
        self.pos = [tuple(cell) for cell in pos]
        self.color = color

    def shiftDown(self):
        for i, pos in enumerate(self.pos):
            self.pos[i] = (pos[0], pos[1] + CELL_SIZE) # Shift y down
        return self

    def shiftLeft(self):
        for i, pos in enumerate(self.pos):
            self.pos[i] = (pos[0] - CELL_SIZE, pos[1])
        return self

    def shiftRight(self):
        for i, pos in enumerate(self.pos):
            self.pos[i] = (pos[0] + CELL_SIZE, pos[1])
        return self

    def rotate(self):
        if not self.pos:
            return self

        min_x = min(x for x, _ in self.pos)
        min_y = min(y for _, y in self.pos)
        max_x = max(x for x, _ in self.pos)
        self.pos = [
            (min_x + y - min_y, min_y + max_x - x)
            for x, y in self.pos
        ]
        return self

    def hitBottom(self):
        max_y = max(y for _, y in self.pos)
        if (max_y >= WINDOW_BOTTOM - CELL_SIZE):
            return True
        return False

    def hitLeftSide(self):
        min_x = min(x for x, _ in self.pos)
        if (min_x < WINDOW_LEFT + CELL_SIZE):
            return True
        return False

    def hitRightSide(self):
        max_x = max(x for x, _ in self.pos)
        if (max_x > WINDOW_RIGHT - CELL_SIZE*2):
            return True
        return False

