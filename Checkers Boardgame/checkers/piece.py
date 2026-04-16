from.constants import RED, WHITE, SQUARE_SIZE, GREY, CROWN
import pygame

class Piece:
    PADDING = 17 # size of pieces but bigger = smaller
    OUTLINE = 2

    def __init__(self, row, col, color): # when we make a new piece we need to pass what row column and color it is
        self.row = row
        self.col = col
        self.color = color
        self.king = False # are we a king piece? (king pieces can just backwards)

        self.x = 0
        self.y = 0
        self.calc_pos()

    def calc_pos(self): # calculate our x and y position basd on our row and column we are in, we'll need the square size to multiply the row and column we are in to figure what our starting x and y should be when we draw this piece
        self.x = SQUARE_SIZE * self.col + SQUARE_SIZE // 2
        self.y = SQUARE_SIZE * self.row + SQUARE_SIZE // 2
    
    def make_king(self):
        self.king = True
    
    def draw(self, win):
        radius = SQUARE_SIZE //2 - self.PADDING
        pygame.draw.circle(win, GREY, (self.x, self.y), radius + self.OUTLINE) # draws the circle
        pygame.draw.circle(win, self.color, (self.x, self.y), radius)
        if self.king:
            win.blit(CROWN,(self.x - CROWN.get_width()//2, self.y - CROWN.get_height()//2)) # blit means put some img on the screen and then we pick the x y position.

    def move(self, row, col):
        self.row = row # i.e the new row
        self.col = col
        self.calc_pos() # calc position tells us the position our x y should be


    def __repr__(self):
        return str(self.color)