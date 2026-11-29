import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
FPS = 60
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
ORANGE = (255, 140, 0)
WINNING_SCORE = 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
screen_rect = screen.get_rect()
clock = pygame.time.Clock()
font = pygame.font.Font(None, 74)
small_font = pygame.font.Font(None, 36)
tiny_font = pygame.font.Font(None, 26)

left_paddle = pygame.Rect(20, 250, 10, 100)
right_paddle = pygame.Rect(780, 250, 10, 100)
ball = pygame.Rect(390, 290, 20, 20)

# Each paddle is a stack of small blocks that chip away when the ball hits them.
# True = block is still there, False = chipped away (a hole the ball can pass through).
BLOCK_HEIGHT = 10
BLOCK_COUNT = left_paddle.height // BLOCK_HEIGHT  # 100 // 10 = 10 blocks
left_blocks = [True] * BLOCK_COUNT
right_blocks = [True] * BLOCK_COUNT

start_speed = 4
paddle_speed = 7
ball_speed_x = 5
ball_speed_y = 5
left_score = 0
right_score = 0
game_over = False
winner = ""
blue_timer = 0
ball_color = WHITE

# --- Power-ups ---
# Every few seconds a power-up appears in the middle. If the ball runs into it,
# whoever hit the ball last gets it.
POWERUP_SIZE = 30
POWERUP_EVERY = 5 * FPS       # frames to wait before a new one appears (5 seconds)
POWERUP_LIFETIME = 8 * FPS    # it disappears if nobody grabs it in 8 seconds
BIG_DURATION = 10 * FPS       # Big Paddle lasts 10 seconds
BIG_EXTRA_BLOCKS = 5          # 10 blocks -> 15 blocks (100px -> 150px)
POWER_HIT_SPEED = 14          # normal hits max out at 12
POWERUP_TYPES = {
    "power": {"color": ORANGE, "letter": "P"},
    "big": {"color": (0, 200, 0), "letter": "B"},
    "repair": {"color": (255, 80, 200), "letter": "R"},
}
powerup = None                 # the power-up on screen, or None if there isn't one
spawn_timer = POWERUP_EVERY
last_hitter = None             # "left" or "right": who touched the ball last
power_hit_ready = {"left": False, "right": False}
big_timer = {"left": 0, "right": 0}
power_ball = False             # True while a Power Hit is flying


def reset_ball(direction):
    """Put the ball back in the middle. direction is 1 (serve right) or -1 (serve left)."""
    ball.center = (WIDTH // 2, HEIGHT // 2)
    return start_speed * direction, start_speed


def block_rect(paddle, index):
    """The rectangle for one block of a paddle (block 0 is the top one)."""
    return pygame.Rect(paddle.x, paddle.y + index * BLOCK_HEIGHT, paddle.width, BLOCK_HEIGHT)


def find_hit_block(paddle, blocks):
    """Return the index of the remaining block the ball is touching, or None.
    The ball can touch up to 3 blocks at once, so pick the one closest to its center."""
    best = None
    for i in range(len(blocks)):
        if blocks[i] and ball.colliderect(block_rect(paddle, i)):
            distance = abs(block_rect(paddle, i).centery - ball.centery)
            if best is None or distance < best_distance:
                best = i
                best_distance = distance
    return best


def set_paddle_size(paddle, blocks, count):
    """Grow or shrink a paddle to `count` blocks, keeping it centered where it was.
    New blocks are added (or extra ones removed) at the bottom of the list."""
    center = paddle.centery
    paddle.height = count * BLOCK_HEIGHT
    paddle.centery = center
    paddle.clamp_ip(screen_rect)
    if count > len(blocks):
        blocks.extend([True] * (count - len(blocks)))
    else:
        del blocks[count:]


def spawn_powerup():
    """Make a random power-up somewhere in the middle of the court."""
    kind = random.choice(list(POWERUP_TYPES))
    rect = pygame.Rect(0, 0, POWERUP_SIZE, POWERUP_SIZE)
    rect.center = (random.randint(250, WIDTH - 250), random.randint(80, HEIGHT - 80))
    return {"type": kind, "rect": rect, "timer": POWERUP_LIFETIME}


def apply_powerup(kind, side):
    """Give power-up `kind` to `side` ("left" or "right")."""
    paddle = left_paddle if side == "left" else right_paddle
    blocks = left_blocks if side == "left" else right_blocks
    if kind == "power":
        power_hit_ready[side] = True
    elif kind == "big":
        if big_timer[side] == 0:
            set_paddle_size(paddle, blocks, BLOCK_COUNT + BIG_EXTRA_BLOCKS)
        big_timer[side] = BIG_DURATION  # grabbing another one just restarts the clock
    elif kind == "repair":
        blocks[:] = [True] * len(blocks)  # [:] changes the list in place


def status_text(side):
    """Short text listing a player's active power-ups, e.g. 'POWER HIT  BIG 7s'."""
    parts = []
    if power_hit_ready[side]:
        parts.append("POWER HIT")
    if big_timer[side] > 0:
        parts.append("BIG " + str(big_timer[side] // FPS + 1) + "s")
    return "  ".join(parts)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and game_over:
            game_over = False
            left_score = 0
            right_score = 0
            left_blocks = [True] * BLOCK_COUNT
            right_blocks = [True] * BLOCK_COUNT
            set_paddle_size(left_paddle, left_blocks, BLOCK_COUNT)
            set_paddle_size(right_paddle, right_blocks, BLOCK_COUNT)
            powerup = None
            spawn_timer = POWERUP_EVERY
            last_hitter = None
            power_hit_ready = {"left": False, "right": False}
            big_timer = {"left": 0, "right": 0}
            power_ball = False
            ball_color = WHITE
            blue_timer = 0
            ball_speed_x, ball_speed_y = reset_ball(1)

    # Everything that moves the game forward only happens while it's being played.
    if not game_over:
        keys = pygame.key.get_pressed()
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        left_old_y = left_paddle.y
        right_old_y = right_paddle.y
        if keys[pygame.K_w]:
            left_paddle.y -= paddle_speed
        if keys[pygame.K_s]:
            left_paddle.y += paddle_speed
        if keys[pygame.K_UP]:
            right_paddle.y -= paddle_speed
        if keys[pygame.K_DOWN]:
            right_paddle.y += paddle_speed
        # clamp_ip keeps a Rect inside another Rect (here: the screen)
        left_paddle.clamp_ip(screen_rect)
        right_paddle.clamp_ip(screen_rect)
        left_velocity = left_paddle.y - left_old_y
        right_velocity = right_paddle.y - right_old_y

        # Scoring: the ball went past a paddle
        # After every point both paddles are rebuilt, so chips only last one round.
        # len(...) keeps a Big Paddle big if its timer is still running.
        scored = False
        if ball.left <= 0:
            right_score += 1
            scored = True
            ball_speed_x, ball_speed_y = reset_ball(1)
        if ball.right >= WIDTH:
            left_score += 1
            scored = True
            ball_speed_x, ball_speed_y = reset_ball(-1)
        if scored:
            left_blocks = [True] * len(left_blocks)
            right_blocks = [True] * len(right_blocks)
            last_hitter = None
            power_ball = False
            ball_color = WHITE
            blue_timer = 0
        if left_score >= WINNING_SCORE:
            game_over = True
            winner = "Left Player"
        if right_score >= WINNING_SCORE:
            game_over = True
            winner = "Right Player"

        # Bounce off the top and bottom walls
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y *= -1

        # Paddle hits (20% chance of a slow "blue" ball, unless a Power Hit is ready).
        # Only remaining blocks count, so the ball passes straight through holes.
        # The centerx check means the ball must be in front of the paddle, not behind it.
        left_hit = find_hit_block(left_paddle, left_blocks)
        if left_hit is not None and ball_speed_x < 0 and ball.centerx > left_paddle.centerx:
            left_blocks[left_hit] = False  # chip!
            last_hitter = "left"
            if power_ball:  # a Power Hit was returned, so the ball goes back to normal
                power_ball = False
                ball_color = WHITE
            if power_hit_ready["left"]:
                power_hit_ready["left"] = False
                power_ball = True
                ball_color = ORANGE
                blue_timer = 0
                ball_speed_x = POWER_HIT_SPEED
                ball_speed_y += left_velocity // 2
                ball_speed_y = max(-8, min(ball_speed_y, 8))
            elif random.random() < 0.2:
                ball_speed_x = max(abs(ball_speed_x) - 1, 3)
                ball_color = BLUE
                blue_timer = 30
            else:
                ball_speed_x = min(abs(ball_speed_x) + 1, 12)
                ball_speed_y += left_velocity // 2
                ball_speed_y = max(-8, min(ball_speed_y, 8))
        right_hit = find_hit_block(right_paddle, right_blocks)
        if right_hit is not None and ball_speed_x > 0 and ball.centerx < right_paddle.centerx:
            right_blocks[right_hit] = False  # chip!
            last_hitter = "right"
            if power_ball:
                power_ball = False
                ball_color = WHITE
            if power_hit_ready["right"]:
                power_hit_ready["right"] = False
                power_ball = True
                ball_color = ORANGE
                blue_timer = 0
                ball_speed_x = -POWER_HIT_SPEED
                ball_speed_y += right_velocity // 2
                ball_speed_y = max(-8, min(ball_speed_y, 8))
            elif random.random() < 0.2:
                ball_speed_x = -max(abs(ball_speed_x) - 1, 3)
                ball_color = BLUE
                blue_timer = 30
            else:
                ball_speed_x = -min(abs(ball_speed_x) + 1, 12)
                ball_speed_y += right_velocity // 2
                ball_speed_y = max(-8, min(ball_speed_y, 8))

        if blue_timer > 0:
            blue_timer -= 1
            if blue_timer == 0:
                ball_color = WHITE

        # Power-ups: appear, disappear if ignored, or get collected by the ball
        if powerup is None:
            spawn_timer -= 1
            if spawn_timer <= 0:
                powerup = spawn_powerup()
                spawn_timer = POWERUP_EVERY
        else:
            powerup["timer"] -= 1
            if powerup["timer"] <= 0:
                powerup = None
            elif ball.colliderect(powerup["rect"]) and last_hitter is not None:
                apply_powerup(powerup["type"], last_hitter)
                powerup = None

        # Count down Big Paddle and shrink back when time runs out
        for side, paddle, blocks in (("left", left_paddle, left_blocks), ("right", right_paddle, right_blocks)):
            if big_timer[side] > 0:
                big_timer[side] -= 1
                if big_timer[side] == 0:
                    set_paddle_size(paddle, blocks, BLOCK_COUNT)

    # Drawing happens every frame, even on the game-over screen
    screen.fill((0, 0, 0))
    left_text = font.render(str(left_score), True, WHITE)
    right_text = font.render(str(right_score), True, WHITE)
    # get_rect(center=...) centers the text on a point instead of using its top-left corner
    screen.blit(left_text, left_text.get_rect(center=(WIDTH // 4, 50)))
    screen.blit(right_text, right_text.get_rect(center=(WIDTH * 3 // 4, 50)))

    # Active power-ups under each score
    left_status = tiny_font.render(status_text("left"), True, ORANGE)
    right_status = tiny_font.render(status_text("right"), True, ORANGE)
    screen.blit(left_status, left_status.get_rect(center=(WIDTH // 4, 95)))
    screen.blit(right_status, right_status.get_rect(center=(WIDTH * 3 // 4, 95)))

    # Draw only the blocks that are still there (shrunk by 1px so you can see the pieces)
    for i in range(len(left_blocks)):
        if left_blocks[i]:
            pygame.draw.rect(screen, WHITE, block_rect(left_paddle, i).inflate(0, -1))
    for i in range(len(right_blocks)):
        if right_blocks[i]:
            pygame.draw.rect(screen, WHITE, block_rect(right_paddle, i).inflate(0, -1))

    # The power-up: a colored circle with its letter in the middle
    if powerup is not None:
        info = POWERUP_TYPES[powerup["type"]]
        pygame.draw.circle(screen, info["color"], powerup["rect"].center, POWERUP_SIZE // 2)
        letter = tiny_font.render(info["letter"], True, (0, 0, 0))
        screen.blit(letter, letter.get_rect(center=powerup["rect"].center))

    pygame.draw.ellipse(screen, ball_color, ball)

    if game_over:
        winner_text = font.render(winner + " Wins!", True, WHITE)
        screen.blit(winner_text, winner_text.get_rect(center=(WIDTH // 2, 280)))
        hint_text = small_font.render("Press SPACE to Restart", True, WHITE)
        screen.blit(hint_text, hint_text.get_rect(center=(WIDTH // 2, 350)))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
