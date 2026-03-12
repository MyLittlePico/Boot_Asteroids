import pygame
from logger import log_event
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid (CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position[0] += self.velocity[0] * dt
        self.position[1] += self.velocity[1] * dt
        
    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        log_event("asteroid_split")

        angle = random.uniform(20,50)
        rotated_velocity_0 = self.velocity.rotate(angle) 
        rotated_velocity_1 = self.velocity.rotate(-angle)

        new_asteroid0= Asteroid(self.position[0], self.position[1], self.radius-ASTEROID_MIN_RADIUS)
        new_asteroid1= Asteroid(self.position[0], self.position[1], self.radius-ASTEROID_MIN_RADIUS)

        new_asteroid0.velocity = rotated_velocity_0
        new_asteroid1.velocity = rotated_velocity_1
        
        self.kill()