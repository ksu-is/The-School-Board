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
medium_font = pygame.font.Font(None, 60)

player_name = "" #start with an empty string for the player's name

max_name_length = 20 #maximum length for the player's name

screen_state = "School Board Start Menu"

def draw_text_centered(text, font, color, y):
    text_image = font.render(text, True, color)
    text_rect = text_image.get_rect(center=(WIDTH // 2, y))
    screen.blit(text_image, text_rect)

running = True
while running:
    for event in pygame.event.get():
        if screen_state == "School Board Game Menu":
            if event.type == pygame.TEXTINPUT:
                if len(player_name) < max_name_length and len(player_name) < 20:  # Check if the name is less than 20 characters
                    player_name += event.text
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                elif event.key == pygame.K_RETURN and player_name.strip() != "":
                    screen_state = "host" # Move to the next screen only if the name is not empty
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
        draw_text_centered("Who is stepping up to the challenge?", small_font, WHITE, 300)

        name_box = pygame.Rect(0, 0, 500, 70)
        name_box.center = (WIDTH // 2, 400)
        pygame.draw.rect(screen, CYAN, name_box, 2)

        draw_text_centered(player_name + "_", medium_font, WHITE, 400)
        draw_text_centered("Type your name and press ENTER to Continue", small_font, WHITE, 500) 
    elif screen_state == "host": 
        draw_text_centered("Welcome, " + player_name + "!", medium_font, CYAN, 300)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()