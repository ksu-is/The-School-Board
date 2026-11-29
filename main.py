import pygame
pygame.init() 
WIDTH = 900
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("THE SCHOOL BOARD")
clock = pygame.time.Clock()

BACKGROUND = (20, 10, 40)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BACKGROUND)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()