import pygame
from checkers.constants import WIDTH, HEIGHT, SQUARE_SIZE, RED
from checkers.game import Game
# set up a display(window)

FPS = 60

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
# set up a caption for the window, i.e its title
pygame.display.set_caption('Checkers')

def get_row_col_from_mouse(pos):
    x, y = pos
    row = y // SQUARE_SIZE
    col = x // SQUARE_SIZE
    return row, col

# our main function
# clock is used to maintain a constant framerate, it'll make sure the event loop doesn't go too fast or slow

def main(): 
    run = True
    clock = pygame.time.Clock()
    game = Game(WIN)

    while run:
        clock.tick(FPS)
        
        if game.winner() != None:
            print(game.winner())

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                row, col = get_row_col_from_mouse(pos)
                
                game.select(row,col)


        game.update()
    
    pygame.quit()
    # i.e if we make it to this line of code we will quit the game.
    # this happens if we type quit
    # the for loop will check the events in that event.get

main()
