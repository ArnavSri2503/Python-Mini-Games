import pygame
import math
import sys

pygame.init()

WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Advanced Gravity Simulation")

clock = pygame.time.Clock()

# --------------------------
# CONSTANTS
# --------------------------

G = 0.05
DT = 1.0            # Time scale (changed by hotkeys)
MIN_DIST = 8        # Prevent infinite acceleration

# --------------------------
# PLANET CLASS
# --------------------------

class Planet:
    def __init__(self, x, y, mass, radius, color, vx=0, vy=0, is_blackhole=False, is_sun=False):
        self.x = x
        self.y = y
        self.mass = mass
        self.radius = radius
        self.color = color
        self.vx = vx
        self.vy = vy
        self.trail = []
        self.is_blackhole = is_blackhole
        self.is_sun = is_sun

    def draw(self, screen):
        # Draw orbit trail
        if len(self.trail) > 2:
            pygame.draw.lines(screen, self.color, False, self.trail, 1)

        # Draw black hole
        if self.is_blackhole:
            pygame.draw.circle(screen, (0, 0, 0), (int(self.x), int(self.y)), self.radius)
            pygame.draw.circle(screen, (120, 0, 180), (int(self.x), int(self.y)), self.radius + 8, 3)
            return

        # Draw sun
        if self.is_sun:
            pygame.draw.circle(screen, (255, 220, 80), (int(self.x), int(self.y)), self.radius)
            pygame.draw.circle(screen, (255, 150, 20), (int(self.x), int(self.y)), self.radius + 5, 2)
            return

        # Draw planet
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

    def update_position(self):
        self.x += self.vx * DT
        self.y += self.vy * DT

        self.trail.append((self.x, self.y))
        if len(self.trail) > 400:
            self.trail.pop(0)

    def attract(self, other):
        dx = other.x - self.x
        dy = other.y - self.y
        distance = math.hypot(dx, dy)

        if distance < MIN_DIST:
            distance = MIN_DIST

        force = G * (self.mass * other.mass) / (distance ** 2)
        angle = math.atan2(dy, dx)

        fx = math.cos(angle) * force
        fy = math.sin(angle) * force

        self.vx += (fx / self.mass) * DT
        self.vy += (fy / self.mass) * DT
        other.vx -= (fx / other.mass) * DT
        other.vy -= (fy / other.mass) * DT


# --------------------------
# STARTING SUN
# --------------------------

sun = Planet(WIDTH/2, HEIGHT/2,
             mass=35000, radius=28,
             color=(255, 220, 80),
             is_sun=True)

planets = [sun]

# --------------------------
# STATE FLAGS
# --------------------------

creating_planet = False
start_pos = None

sun_creation_mode = False


# --------------------------
# MAIN LOOP
# --------------------------

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # -----------------------------------
        # SELECT SUN CREATION MODE (S)
        # -----------------------------------
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                sun_creation_mode = True
                creating_planet = False  # cancel planet mode

            if event.key == pygame.K_b:
                mx, my = pygame.mouse.get_pos()
                bh = Planet(mx, my, mass=100000, radius=12,
                            color=(0, 0, 0), is_blackhole=True)
                planets.append(bh)

            # Time warp
            if event.key == pygame.K_1:
                DT = 0.2
            if event.key == pygame.K_2:
                DT = 1.0
            if event.key == pygame.K_3:
                DT = 3.0
            if event.key == pygame.K_4:
                DT = 8.0

        # -----------------------------------
        # CREATE SUN ON CLICK (no dragging)
        # -----------------------------------
        if event.type == pygame.MOUSEBUTTONDOWN:
            if sun_creation_mode:
                x, y = pygame.mouse.get_pos()
                new_sun = Planet(
                    x, y,
                    mass=30000,
                    radius=26,
                    color=(255, 220, 80),
                    is_sun=True
                )
                planets.append(new_sun)
                sun_creation_mode = False
                continue

            # Otherwise start planet creation
            if event.button == 1:
                creating_planet = True
                start_pos = pygame.mouse.get_pos()

        # -----------------------------------
        # RELEASE TO CREATE PLANET
        # -----------------------------------
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and creating_planet:
                end_pos = pygame.mouse.get_pos()

                dx = end_pos[0] - start_pos[0]
                dy = end_pos[1] - start_pos[1]

                vx = -dx * 0.02
                vy = -dy * 0.02

                new_planet = Planet(
                    start_pos[0], start_pos[1],
                    mass=15, radius=8,
                    color=(0, 120, 255),
                    vx=vx, vy=vy
                )
                planets.append(new_planet)
                creating_planet = False

    # -----------------------------------
    # GRAVITY
    # -----------------------------------
    for i in range(len(planets)):
        for j in range(i + 1, len(planets)):
            planets[i].attract(planets[j])

    # -----------------------------------
    # DRAW SCENE
    # -----------------------------------
    screen.fill((0, 0, 20))

    for p in planets:
        p.update_position()
        p.draw(screen)

    # Planet creation guide line
    if creating_planet:
        mx, my = pygame.mouse.get_pos()
        pygame.draw.line(screen, (0, 255, 0), start_pos, (mx, my), 2)
        pygame.draw.circle(screen, (0, 255, 0), start_pos, 8)

    # Sun placement indicator
    if sun_creation_mode:
        mx, my = pygame.mouse.get_pos()
        pygame.draw.circle(screen, (255, 220, 50), (mx, my), 28, 2)

    pygame.display.flip()
    clock.tick(60)
