import pygame

# global constants

screen_width = 780 # px
screen_height = 780 # px
number_of_rows_columns = 8 # number of rows or columns
WHITE = (245, 245, 220) # RGB values
BLACK = (118, 150, 86) # RGB values
FPS = 30

# pygame initiation

pygame.init()
screen = pygame.display.set_mode( (screen_width, screen_height) )
clock = pygame.time.Clock()

def draw_chess_board():
    square_side_length = min(screen_width, screen_height) // number_of_rows_columns

    for i in range(number_of_rows_columns):
        square_coordinate_y = i * square_side_length

        for j in range(number_of_rows_columns):
            square_coordinate_x = j * square_side_length 
            square_colour = WHITE if (i + j)%2 == 0 else BLACK 
            pygame.draw.rect(screen, square_colour, (square_coordinate_x, square_coordinate_y, square_side_length, square_side_length))

# loop
running = True
while running:
    clock.tick(FPS)
    screen.fill( (0,0,0) )
    draw_chess_board() 
    pygame.display.flip() 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False          

pygame.quit()