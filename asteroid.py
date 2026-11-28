import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        angle_delta = random.uniform(20, 50)
        new_angle_1 = self.velocity.rotate(angle_delta)
        new_angle_2 = self.velocity.rotate(0 - angle_delta)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        new_asteroid_1: Asteroid = Asteroid(self.position[0], self.position[1], new_radius)
        new_asteroid_1.velocity = pygame.Vector2(0, 1)
        new_asteroid_1.velocity = new_angle_1
        new_asteroid_1.velocity *= 1.2

        new_asteroid_2: Asteroid = Asteroid(self.position[0], self.position[1], new_radius)
        new_asteroid_2.velocity = pygame.Vector2(0, 1)
        new_asteroid_2.velocity = new_angle_2
        new_asteroid_1.velocity *= 1.2
