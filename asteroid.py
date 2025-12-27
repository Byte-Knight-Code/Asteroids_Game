import pygame
import random
from circleshape import *
from constants import ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_angles = random.uniform(20, 50)
            asteroid_one = Asteroid(self.position[0], self.position[1], self.radius / 2)
            asteroid_two = Asteroid(self.position[0], self.position[1], self.radius / 2)
            asteroid_one.velocity = (
                pygame.math.Vector2.rotate(self.velocity, new_angles) * 1.2
            )
            asteroid_two.velocity = (
                pygame.math.Vector2.rotate(self.velocity, -new_angles) * 1.2
            )
