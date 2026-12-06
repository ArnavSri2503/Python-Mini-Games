import pygame
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Block Breaker")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 50, 50)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Font
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 64)

# Paddle
paddle_width = 120
paddle_height = 15
paddle_speed = 8

# Ball
ball_radius = 10
ball_speed = 4

# Bricks
brick_rows = 5
brick_cols = 10
brick_height = 30

def reset_game():
    global paddle, ball_x, ball_y, ball_dx, ball_dy
    global bricks, lives, game_over, win

    paddle = pygame.Rect(WIDTH // 2 - paddle_width // 2,
                          HEIGHT - 40,
                          paddle_width,
                          paddle_height)

    ball_x, ball_y = WIDTH // 2, HEIGHT // 2
    ball_dx, ball_dy = ball_speed, -ball_speed

    bricks = []
    brick_width = WIDTH // brick_cols
    for row in range(brick_rows):
        for col in range(brick_cols):
            brick = pygame.Rect(col * brick_width,
                                row * brick_height + 50,
                                brick_width - 2,
                                brick_height - 2)
            bricks.append(brick)

    lives = 3
    game_over = False
    win = False

def reset_ball():
    global ball_x, ball_y, ball_dx, ball_dy
    ball_x, ball_y = WIDTH // 2, HEIGHT // 2
    ball_dx, ball_dy = ball_speed, -ball_speed

reset_game()

# Game loop
running = True
while running:
    clock.tick(FPS)
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if (game_over or win) and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

    keys = pygame.key.get_pressed()
    if not game_over and not win:
        if keys[pygame.K_LEFT] and paddle.left > 0:
            paddle.x -= paddle_speed
        if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
            paddle.x += paddle_speed

        # Ball movement
        ball_x += ball_dx
        ball_y += ball_dy

        # Wall collision
        if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
            ball_dx *= -1
        if ball_y - ball_radius <= 0:
            ball_dy *= -1

        # Paddle collision
        if paddle.collidepoint(ball_x, ball_y + ball_radius):
            ball_dy *= -1

        # Brick collision
        for brick in bricks[:]:
            if brick.collidepoint(ball_x, ball_y):
                bricks.remove(brick)
                ball_dy *= -1
                break

        # Win condition
        if not bricks:
            win = True

        # Lose life
        if ball_y > HEIGHT:
            lives -= 1
            if lives > 0:
                reset_ball()
            else:
                game_over = True

    # Draw objects
    pygame.draw.rect(screen, BLUE, paddle)
    pygame.draw.circle(screen, WHITE, (ball_x, ball_y), ball_radius)

    for brick in bricks:
        pygame.draw.rect(screen, RED, brick)

    # HUD
    lives_text = font.render(f"Lives: {lives}", True, WHITE)
    screen.blit(lives_text, (10, 10))

    # Win screen
    if win:
        win_text = big_font.render("YOU WIN!", True, GREEN)
        restart_text = font.render("Press R to Restart", True, WHITE)
        screen.blit(win_text, (WIDTH // 2 - 150, HEIGHT // 2 - 40))
        screen.blit(restart_text, (WIDTH // 2 - 140, HEIGHT // 2 + 20))

    # Game over screen
    if game_over:
        over_text = big_font.render("GAME OVER", True, RED)
        restart_text = font.render("Press R to Restart", True, WHITE)
        screen.blit(over_text, (WIDTH // 2 - 170, HEIGHT // 2 - 40))
        screen.blit(restart_text, (WIDTH // 2 - 140, HEIGHT // 2 + 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
