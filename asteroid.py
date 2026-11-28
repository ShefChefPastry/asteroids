import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH
import random
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

# asteroid class
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius) 
        
    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    # movement goes here
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt) 

    def split(self, asteroids):
        self.kill()
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        new_vector_1 = self.velocity.rotate(angle)
        new_vector_2 = self.velocity.rotate(-angle)

        old_radius = self.radius
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        
        new_asteroid_1 = Asteroid(
                self.position.x,
                self.position.y,
                new_radius
            )
        new_asteroid_2 = Asteroid(
                self.position.x,
                self.position.y,
                new_radius
            )
        
        new_asteroid_1.velocity = new_vector_1 * 1.2
        new_asteroid_2.velocity = new_vector_2 * 1.2

        asteroids.add(new_asteroid_1)
        asteroids.add(new_asteroid_2)