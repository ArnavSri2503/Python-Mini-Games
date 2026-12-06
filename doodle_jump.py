import pygame
import random

pygame.init()

# ------------------ SETTINGS ------------------
WIDTH, HEIGHT = 400, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Doodle Jump - Infinite")
clock = pygame.time.Clock()

FONT = pygame.font.SysFont("arial", 20)
BIG_FONT = pygame.font.SysFont("arial", 36)

# ------------------ COLORS ------------------
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# ------------------ CONSTANTS ------------------
PLAYER_WIDTH = 40
PLAYER_HEIGHT = 40
PLATFORM_WIDTH = 70
PLATFORM_HEIGHT = 10

GRAVITY = 0.5
JUMP_STRENGTH = -12
PLAYER_SPEED = 5

PLAYING = 0
GAME_OVER = 1


# ------------------ RESET GAME ------------------
def reset_game():
    player = {
        "x": WIDTH // 2 - PLAYER_WIDTH // 2,
        "y": HEIGHT - PLAYER_HEIGHT - 60,
        "vy": JUMP_STRENGTH
    }

    platforms = []

    # Base platform (always under player)
    base_platform = pygame.Rect(
        WIDTH // 2 - PLATFORM_WIDTH // 2,
        HEIGHT - 40,
        PLATFORM_WIDTH,
        PLATFORM_HEIGHT
    )
    platforms.append(base_platform)

    # Other platforms above
    for i in range(1, 7):
        x = random.randint(0, WIDTH - PLATFORM_WIDTH)
        y = HEIGHT - i * 80 # platforms are somewhat evenly spaced vertically
        platforms.append(pygame.Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT))

    score = 0
    return player, platforms, score


# ------------------ INITIALIZE ------------------
player, platforms, score = reset_game()
game_state = PLAYING

# ------------------ GAME LOOP ------------------
running = True
while running:
    clock.tick(60)

    # -------- EVENTS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_state == GAME_OVER and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                player, platforms, score = reset_game()
                game_state = PLAYING
            elif event.key == pygame.K_ESCAPE:
                running = False

    if game_state == PLAYING:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player["x"] -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player["x"] += PLAYER_SPEED

        # Screen wrap
        if player["x"] > WIDTH:
            player["x"] = -PLAYER_WIDTH
        elif player["x"] < -PLAYER_WIDTH:
            player["x"] = WIDTH

        # Physics
        player["vy"] += GRAVITY
        player["y"] += player["vy"]

        player_rect = pygame.Rect(
            player["x"], player["y"], PLAYER_WIDTH, PLAYER_HEIGHT
        )
        
        '''
        # Platform collision
        if player["vy"] > 0:
            for p in platforms:
                if (
                    player_rect.colliderect(p)
                    and player_rect.bottom - player["vy"] <= p.top
                ):
                    player["vy"] = JUMP_STRENGTH
        '''
        
        # Platform collision (improved)
        if player["vy"] > 0:  # Falling only
            for p in platforms:
                if player_rect.colliderect(p):
                    # Check if player was above the platform last frame
                    if player_rect.bottom - player["vy"] <= p.top:
                        player["y"] = p.top - PLAYER_HEIGHT  # snap to platform
                        player["vy"] = JUMP_STRENGTH
                        break

        
        # Scrolling
        if player["y"] < HEIGHT // 3:
            scroll = (HEIGHT // 3) - player["y"]
            player["y"] = HEIGHT // 3
            for p in platforms:
                p.y += scroll
            score += scroll // 10

        # Remove old platforms and add new
        platforms = [p for p in platforms if p.y < HEIGHT]

        while len(platforms) < 9:
            x = random.randint(0, WIDTH - PLATFORM_WIDTH)
            highest_y = min(p.y for p in platforms)
            y = highest_y - random.randint(60, 100)
            platforms.append(pygame.Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT))

        # Game Over
        if player["y"] > HEIGHT:
            game_state = GAME_OVER

        # -------- DRAW --------
        screen.fill(WHITE)

        pygame.draw.rect(
            screen, BLACK,
            (player["x"], player["y"], PLAYER_WIDTH, PLAYER_HEIGHT)
        )

        for p in platforms:
            pygame.draw.rect(screen, GREEN, p)

        score_text = FONT.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

    # -------- GAME OVER SCREEN --------
    else:
        screen.fill(WHITE)

        game_over_text = BIG_FONT.render("GAME OVER", True, BLACK)
        score_text = FONT.render(f"Final Score: {score}", True, BLACK)
        restart_text = FONT.render("Press R to Restart", True, BLACK)
        quit_text = FONT.render("Press ESC to Quit", True, BLACK)

        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, 200))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 260))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 320))
        screen.blit(quit_text, (WIDTH // 2 - quit_text.get_width() // 2, 350))

    pygame.display.flip()

pygame.quit()
