import pygame
import math
import sys

pygame.init()

WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planet Gravity Orbit Simulation")

clock = pygame.time.Clock()

# Smaller gravitational constant for stability
G = 0.05
DT = 1  # simulation timestep

class Planet:
    def __init__(self, x, y, mass, radius, color, vx=0, vy=0):
        self.x = x
        self.y = y
        self.mass = mass
        self.radius = radius
        self.color = color
        self.vx = vx
        self.vy = vy
        self.trail = []

    def draw(self, screen):
        if len(self.trail) > 3:
            pygame.draw.lines(screen, self.color, False, self.trail, 1)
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

        # Prevent extreme accelerations when planets get too close
        if distance < self.radius + other.radius:
            distance = self.radius + other.radius

        # Gravitational force magnitude
        force = G * (self.mass * other.mass) / (distance ** 2)

        theta = math.atan2(dy, dx)
        fx = math.cos(theta) * force
        fy = math.sin(theta) * force

        # Apply acceleration
        self.vx += (fx / self.mass) * DT
        self.vy += (fy / self.mass) * DT
        other.vx -= (fx / other.mass) * DT
        other.vy -= (fy / other.mass) * DT


# --------------------------
# CREATE SUN + PLANETS
# --------------------------

sun = Planet(WIDTH / 2, HEIGHT / 2, mass=20000, radius=30, color=(255, 200, 0))

earth = Planet(
    WIDTH / 2 + 220, HEIGHT / 2,
    mass=20, radius=10,
    color=(0, 120, 255),
    vy=1.6
)

mars = Planet(
    WIDTH / 2 + 300, HEIGHT / 2,
    mass=8, radius=8,
    color=(255, 90, 40),
    vy=1.3
)

planets = [sun, earth, mars]

# --------------------------
# MAIN LOOP
# --------------------------

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((0, 0, 20))

    # Gravity interactions
    for i in range(len(planets)):
        for j in range(i + 1, len(planets)):
            planets[i].attract(planets[j])

    # Movement + drawing
    for p in planets:
        p.update_position()
        p.draw(screen)

    pygame.display.flip()
    clock.tick(60)
