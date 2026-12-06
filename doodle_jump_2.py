import pygame
import random

pygame.init()

# ------------------ SETTINGS ------------------
WIDTH, HEIGHT = 400, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Doodle Jump - Pro")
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

    # Base platform
    base = pygame.Rect(
        WIDTH // 2 - PLATFORM_WIDTH // 2,
        HEIGHT - 40,
        PLATFORM_WIDTH,
        PLATFORM_HEIGHT
    )
    platforms.append(base)

    # Starting platforms
    for i in range(1, 7):
        x = random.randint(0, WIDTH - PLATFORM_WIDTH)
        y = HEIGHT - i * 80
        platforms.append(pygame.Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT))

    score = 0
    combo = 0
    last_platform = None

    # ⭐ THIS FIXES EVERYTHING
    total_scroll = 0

    return player, platforms, score, combo, last_platform, total_scroll


# ------------------ INIT ------------------
player, platforms, score, combo, last_platform, total_scroll = reset_game()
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
                player, platforms, score, combo, last_platform, total_scroll = reset_game()
                game_state = PLAYING
            elif event.key == pygame.K_ESCAPE:
                running = False

    if game_state == PLAYING:

        # -------- INPUT --------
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

        # -------- PHYSICS --------
        player["vy"] += GRAVITY
        player["y"] += player["vy"]

        player_rect = pygame.Rect(
            player["x"], player["y"], PLAYER_WIDTH, PLAYER_HEIGHT
        )

        # -------- COLLISION --------
        if player["vy"] > 0:
            for p in platforms:
                if player_rect.colliderect(p):
                    if player_rect.bottom - player["vy"] <= p.top:

                        player["y"] = p.top - PLAYER_HEIGHT
                        player["vy"] = JUMP_STRENGTH

                        # Combo system (no farming)
                        if p != last_platform:
                            combo = min(combo + 1, 10)
                            last_platform = p
                        else:
                            combo = 0

                        break

        # Reset combo if falling fast
        if player["vy"] > 5:
            combo = 0

        # -------- SCROLLING (IMPORTANT) --------
        if player["y"] < HEIGHT // 3:
            scroll = (HEIGHT // 3) - player["y"]
            player["y"] = HEIGHT // 3

            total_scroll += scroll  # ⭐ REAL PROGRESS

            for p in platforms:
                p.y += scroll

        # -------- SCORING (CLEAN + INFINITE) --------
        score = int(total_scroll / 10)

        # small combo bonus (optional polish)
        score += combo

        # -------- PLATFORM MANAGEMENT --------
        platforms = [p for p in platforms if p.y < HEIGHT]

        difficulty = min(score // 500, 5)

        while len(platforms) < 9:
            x = random.randint(0, WIDTH - PLATFORM_WIDTH)
            highest_y = min(p.y for p in platforms)

            gap_min = 60 + difficulty * 5
            gap_max = 100 + difficulty * 10

            y = highest_y - random.randint(gap_min, gap_max)

            platforms.append(pygame.Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT))

        # -------- GAME OVER --------
        if player["y"] > HEIGHT:
            game_state = GAME_OVER

        # -------- DRAW --------
        screen.fill(WHITE)

        pygame.draw.rect(screen, BLACK,
                         (player["x"], player["y"], PLAYER_WIDTH, PLAYER_HEIGHT))

        for p in platforms:
            pygame.draw.rect(screen, GREEN, p)

        score_text = FONT.render(f"Score: {score}", True, BLACK)
        combo_text = FONT.render(f"Combo: {combo}", True, BLACK)

        screen.blit(score_text, (10, 10))
        screen.blit(combo_text, (10, 35))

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
