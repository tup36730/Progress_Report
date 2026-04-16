# all constant values here
import pygame

WIDTH, HEIGHT = 800, 800
ROWS, COLS = 8, 8
# how big is one square?
SQUARE_SIZE = WIDTH//COLS

# colors in pygame are red green blue

RED = (255, 0, 0)
# 255 red, 0 green, 0 blue
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREY = (128, 128, 128)
# blue we'll use to figure out
# what squares to move to

CROWN = pygame.transform.scale(pygame.image.load('assets/crown.png'), (44,25))
# resize it as its too big to fit a checkers piece by doing.transform.scale, 44 25 is the size