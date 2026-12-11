import pygame
import random


CELL_SIZE = 20
SNAKE_COLOR = (0, 200, 0)
SNAKE_HEAD_COLOR = (120, 255, 120)
FOOD_COLOR = (255, 0, 0)
WHITE = (255, 255, 255)
BONUS_TIME = 15          # how many seconds the bonus round lasts
POINTS_PER_APPLE = 25


def new_food(snake_body, width, height):
    """Pick a random cell the snake isn't on."""
    while True:
        spot = (random.randrange(0, width, CELL_SIZE), random.randrange(0, height, CELL_SIZE))
        if spot not in snake_body:
            return spot


def play_snake_bonus(screen, clock):
    """Play a 15-second snake bonus round. Returns bonus points, or None if the window was closed."""
    font = pygame.font.Font(None, 36)
    width, height = screen.get_size()
    snake_body = [(300, 300), (280, 300), (260, 300)]
    direction = (1, 0)       # the way the snake moved last frame
    next_direction = (1, 0)  # the way it will move next frame
    apples = 0
    food = new_food(snake_body, width, height)
    start_time = pygame.time.get_ticks()   # milliseconds since pygame started

    while True:
        # 
        seconds_left = BONUS_TIME - (pygame.time.get_ticks() - start_time) / 1000
        if seconds_left <= 0:
            break

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None   
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction[1] == 0:
                    next_direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction[1] == 0:
                    next_direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction[0] == 0:
                    next_direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction[0] == 0:
                    next_direction = (1, 0)

        direction = next_direction
        head = snake_body[0]
        new_head = (head[0] + direction[0] * CELL_SIZE, head[1] + direction[1] * CELL_SIZE)

        
        hit_wall = not (0 <= new_head[0] < width and 0 <= new_head[1] < height)
        if hit_wall or new_head in snake_body:
            break

        snake_body.insert(0, new_head)
        if new_head == food:
            apples += 1
            food = new_food(snake_body, width, height)
        else:
            snake_body.pop()

        screen.fill((0, 0, 0))
        for segment in snake_body[1:]:
            pygame.draw.rect(screen, SNAKE_COLOR, pygame.Rect(segment[0], segment[1], CELL_SIZE, CELL_SIZE))
        head = snake_body[0]
        pygame.draw.rect(screen, SNAKE_HEAD_COLOR, pygame.Rect(head[0], head[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, FOOD_COLOR, pygame.Rect(food[0], food[1], CELL_SIZE, CELL_SIZE))

        score_text = font.render("BONUS! Apples: " + str(apples) + "   Time: " + str(int(seconds_left)), True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(10)

    return apples * POINTS_PER_APPLE