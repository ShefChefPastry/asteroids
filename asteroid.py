import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH

# asteroid class
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius) 
        
    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    # movement goes here
    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt) 