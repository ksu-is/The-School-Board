import pygame
import random

pygame.init()

SCREEN_SIZE = 600
CELL_SIZE = 20
SNAKE_COLOR = (0, 200, 0)
SNAKE_HEAD_COLOR = (120, 255, 120)
FOOD_COLOR = (255, 0, 0)
WHITE = (255, 255, 255)
APPLES_PER_SHRINK = 5
# The maximum border is the largest multiple of CELL_SIZE that fits in the screen, minus 10 cells on each side.
MAX_BORDER = (SCREEN_SIZE - 10 * CELL_SIZE) // 2

screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 74)

# The snake is represented as a list of (x, y) tuples, where each tuple is the top-left corner of a cell.
def target_border():
    """How far in the border *should* be, based on apples eaten."""
    return min((apples // APPLES_PER_SHRINK) * CELL_SIZE, MAX_BORDER)


def new_food():
    """Pick a random cell inside the border that the snake isn't on."""
    first = target_border() // CELL_SIZE
    last = (SCREEN_SIZE - target_border()) // CELL_SIZE - 1
    while True:
        spot = (random.randint(first, last) * CELL_SIZE, random.randint(first, last) * CELL_SIZE)
        if spot not in snake_body:
            return spot


def inside(x, y, b):
    """True if the cell at (x, y) is inside a border of thickness b."""
    return b <= x < SCREEN_SIZE - b and b <= y < SCREEN_SIZE - b


def reset_game():
    # Reset all the game state variables to start a new game.
    global snake_body, direction, next_direction, border, apples, food, game_over, message
    snake_body = [(300, 300), (280, 300), (260, 300)]
    direction = (1, 0)       # the way the snake moved last frame
    next_direction = (1, 0)  # the way it will move next frame
    border = 0
    apples = 0
    game_over = False
    message = ""
    food = new_food()


reset_game()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_SPACE:
                    reset_game()
            #  Change the snake's direction, but don't allow it to reverse into itself.
           
            elif event.key == pygame.K_UP and direction[1] == 0:
                next_direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction[1] == 0:
                next_direction = (0, 1)
            elif event.key == pygame.K_LEFT and direction[0] == 0:
                next_direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction[0] == 0:
                next_direction = (1, 0)

    if not game_over:
        direction = next_direction
        head = snake_body[0]
        new_head = (head[0] + direction[0] * CELL_SIZE, head[1] + direction[1] * CELL_SIZE)

        if not inside(new_head[0], new_head[1], border):
            game_over = True
            message = "You hit the wall!"
        elif new_head in snake_body:
            game_over = True
            message = "You hit yourself!"
        else:
            snake_body.insert(0, new_head)
            if new_head == food:
                apples += 1
                food = new_food()
            else:
                snake_body.pop()

            # If the snake is completely inside the new border, move the border in by one cell. This ensures that the snake is always
            # able to move, and that the border only shrinks when the snake is ready for it.
            if border < target_border():
                if all(inside(x, y, border + CELL_SIZE) for x, y in snake_body):
                    border += CELL_SIZE

    screen.fill((0, 0, 0))
    play_size = SCREEN_SIZE - 2 * border
    pygame.draw.rect(screen, WHITE, pygame.Rect(border, border, play_size, play_size), 1)
    for segment in snake_body[1:]:
        pygame.draw.rect(screen, SNAKE_COLOR, pygame.Rect(segment[0], segment[1], CELL_SIZE, CELL_SIZE))
    head = snake_body[0]
    pygame.draw.rect(screen, SNAKE_HEAD_COLOR, pygame.Rect(head[0], head[1], CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, FOOD_COLOR, pygame.Rect(food[0], food[1], CELL_SIZE, CELL_SIZE))

    score_text = font.render("Apples: " + str(apples), True, WHITE)
    screen.blit(score_text, (10, 10))

    if game_over:
        over_text = big_font.render(message, True, WHITE)
        screen.blit(over_text, over_text.get_rect(center=(SCREEN_SIZE // 2, 260)))
        hint_text = font.render("Press SPACE to Restart", True, WHITE)
        screen.blit(hint_text, hint_text.get_rect(center=(SCREEN_SIZE // 2, 330)))

    pygame.display.flip()
    clock.tick(10)

pygame.quit()
