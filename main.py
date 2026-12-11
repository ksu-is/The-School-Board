import pygame
from hostdialogue import HOST_LINES, get_host_line
from questions import parse_notes, make_question_pairs, DEFAULT_QUESTIONS_PAIRINGS
from snake_bonus import play_snake_bonus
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
host_message = ""
pairs = []
paste_message = "Copy and paste your notes here, then press Cmd+V to paste."

player_name = "" #start with an empty string for the player's name

max_name_length = 20 #maximum length for the player's name

screen_state = "School Board Start Menu"

score = 0
question_number = 0
TOTAL_QUESTIONS = 5
QUIZ_TIME = 180 
BONUS_EVERY = 5
quiz_start_time = 0
seconds_remaining = QUIZ_TIME
correct_count = 0
current_definition = ""
current_answer = ""
current_choices = []


answer_boxes = [
    pygame.Rect(100, 260, 330, 90),
    pygame.Rect(470, 260, 330, 90),
    pygame.Rect(100, 380, 330, 90),
    pygame.Rect(470, 380, 330, 90),
]
def start_new_question():
    global current_definition, current_answer, current_choices
    current_definition, current_answer, current_choices = make_question_pairs(pairs)
pygame
def draw_text_centered(text, font, color, y):
    text_image = font.render(text, True, color)
    text_rect = text_image.get_rect(center=(WIDTH // 2, y))
    screen.blit(text_image, text_rect)
def wrap_text(text, font, max_width):
        """Wrap text to fit within a specified width."""
        words = text.split(' ')
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + word + " "
            if font.size(test_line)[0] <= max_width:
                current_line = test_line
            else:
                lines.append(current_line.strip())
                current_line = word + " "

        if current_line:
            lines.append(current_line.strip())

        return lines
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if screen_state == "quiz" and event.type == pygame.MOUSEBUTTONDOWN:
            for i, box in enumerate(answer_boxes):
                if box.collidepoint(event.pos):
                    selected_answer = current_choices[i]
                    if selected_answer == current_answer:
                        score += 100
                        host_message = get_host_line("correct", player_name)
                        correct_count += 1
                        if correct_count % BONUS_EVERY == 0:     
                            before_bonus = pygame.time.get_ticks()
                            bonus = play_snake_bonus(screen, clock)
                            if bonus is None:
                                running = False
                            else:
                                score += bonus
                                host_message = "BONUS ROUND OVER! You earned " + str(bonus) + " bonus points!"
                            quiz_start_time += pygame.time.get_ticks() - before_bonus
                    else:
                        host_message = get_host_line("incorrect", player_name) + " It was " + current_answer + "."
                    question_number += 1
                    start_new_question()
        if event.type == pygame.KEYDOWN:
            if screen_state == "School Board Start Menu" and event.key == pygame.K_RETURN:
                screen_state = "School Board Game Menu"
            # Host screen: ENTER moves on to pasting notes
            elif screen_state == "host" and event.key == pygame.K_RETURN:
                screen_state = "paste"
            elif screen_state == "paste":
                # Cmd+V on a Mac (Ctrl+V on Windows)
                command_held = event.mod & (pygame.KMOD_META | pygame.KMOD_CTRL)
                if event.key == pygame.K_v and command_held:
                    pasted_text = pygame.scrap.get_text() or ""
                    pairs = parse_notes(pasted_text)
                    paste_message = "Found " + str(len(pairs)) + " pairs!"
                elif event.key == pygame.K_s:
                    pairs = DEFAULT_QUESTIONS_PAIRINGS
                    paste_message = "Loaded the sample notes."
                elif event.key == pygame.K_RETURN:
                    if len(pairs) >= 4:      # 1 right answer + 3 wrong ones
                        screen_state = "quiz"
                        score = 0
                        question_number = 0
                        host_message = ""
                        correct_count = 0
                        quiz_start_time = pygame.time.get_ticks()
                        start_new_question()
                    else:
                        paste_message = "You need at least 4 pairs to play!"
            elif screen_state == "results" and event.key == pygame.K_RETURN:
                screen_state = "paste"

        if screen_state == "School Board Game Menu":
            if event.type == pygame.TEXTINPUT:
                if len(player_name) < max_name_length:
                    player_name += event.text
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                elif event.key == pygame.K_RETURN and player_name.strip() != "":
                    screen_state = "host"  # Move on only if the name isn't empty
                    host_message = get_host_line("welcome", player_name)

    if screen_state == "quiz":
        seconds_left = QUIZ_TIME - (pygame.time.get_ticks() - quiz_start_time) // 1000
        if seconds_left <= 0:
            screen_state = "results"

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
        host_box = pygame.Rect(0, 0, 800, 200)
        host_box.center = (WIDTH // 2, 300)
        pygame.draw.rect(screen, WHITE, host_box, border_radius=20) 
        draw_text_centered("HOST", medium_font, PINK, host_box.top - 40)
        wrapped_lines = wrap_text(host_message, small_font, host_box.width - 40)
        for i, line in enumerate(wrapped_lines):
           draw_text_centered(line, small_font, CYAN, host_box.top + 20 + i * 40)

           draw_text_centered("Press ENTER to Continue", small_font, CYAN, host_box.bottom + 40)
    elif screen_state == "paste":
        draw_text_centered("Load your study notes", medium_font, PINK, 100)
        draw_text_centered("Format: Term: definition  (one per line)", small_font, CYAN, 160)
        draw_text_centered(paste_message, small_font, WHITE, 250)
        for i, (term, definition) in enumerate(pairs[:5]):
            draw_text_centered(term + " - " + definition[:40], small_font, CYAN, 310 + i * 40)
        draw_text_centered("Cmd+V paste  |  S = sample notes  |  ENTER = play", small_font, WHITE, 540)
    elif screen_state == "quiz":
        draw_text_centered("Attempt " + str(question_number + 1) + "     Score: " + str(score)
             + "     Time: " + str(seconds_left // 60) + ":" + str(seconds_left % 60).zfill(2),
             small_font, PINK, 40)
        for i, line in enumerate(wrap_text(current_definition, small_font, 760)):
            draw_text_centered(line, small_font, WHITE, 110 + i * 40)
        for i, box in enumerate(answer_boxes):
            pygame.draw.rect(screen, CYAN, box, 3, border_radius=12)
            term_image = small_font.render(current_choices[i], True, WHITE)
            screen.blit(term_image, term_image.get_rect(center=box.center))    
        for i, line in enumerate(wrap_text(host_message, small_font, 800)):
            draw_text_centered(line, small_font, CYAN, 510 + i * 35)
    elif screen_state == "results":
        draw_text_centered("ROUND OVER!", title_font, PINK, 200)
        draw_text_centered("Final score: " + str(score), medium_font, WHITE, 300)   
        draw_text_centered("Press ENTER to play again", small_font, CYAN, 450)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()