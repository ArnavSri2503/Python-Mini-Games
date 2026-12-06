from ursina import *
import math

app = Ursina()

balls = []

class Ball(Entity):
    def __init__(self, pos, vel, color):
        super().__init__(
            model='sphere',
            color=color,
            scale=1,
            position=pos
        )
        self.velocity = vel

    def update(self):
        # Apply gravity
        self.velocity.y -= 0.005
        
        # Apply friction
        self.velocity *= 0.99

        # Move
        self.position += self.velocity

        # Bounce off floor
        if self.y <= 0.5:
            self.y = 0.5
            self.velocity.y *= -0.9

# Make two spheres
b1 = Ball(Vec3(-3, 3, 0), Vec3(0.05, 0, 0), color.red)
b2 = Ball(Vec3(3, 3, 0), Vec3(-0.05, 0, 0), color.blue)

balls = [b1, b2]

def update():
    # Sphere collision
    pos1 = b1.position
    pos2 = b2.position

    distance = distance_xz = (pos1 - pos2).length()

    if distance <= 1:  # radii = 0.5 each
        b1.velocity, b2.velocity = b2.velocity, b1.velocity

app.run()
