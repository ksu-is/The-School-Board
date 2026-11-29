import pygame
pygame.init() 
WIDTH = 900
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("THE SCHOOL BOARD")
clock = pygame.time.Clock()

BACKGROUND = (20, 10, 40)

PINK = (255, 60, 150)
CYAN = (40, 230, 255)
WHITE = (255, 255, 255)
title_font = pygame.font.Font(None, 90)
small_font = pygame.font.Font(None, 40)

screen_state = "School Board Start Menu"

def draw_text_centered(text, font, color, y):
    text_image = font.render(text, True, color)
    text_rect = text_image.get_rect(center=(WIDTH // 2, y))
    screen.blit(text_image, text_rect)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if screen_state == "School Board Start Menu" and event.key == pygame.K_RETURN:
                screen_state = "School Board Game Menu"
    screen.fill(BACKGROUND)
    if screen_state == "School Board Start Menu":
        draw_text_centered("THE SCHOOL BOARD", title_font, PINK, 200)
        draw_text_centered("Where Learning Meets Fun!", small_font, CYAN, 400)
        draw_text_centered("Press ENTER to Start", small_font, WHITE, 450)
    elif screen_state == "School Board Game Menu":
        draw_text_centered("Name Screen Coming Soon!", small_font, WHITE, 300)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()