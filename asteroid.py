import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        #self.x = x
        #self.y = y
        #self.radius = radius
        #self.pos = (x, y)
        #ไม่ต้องใส่เพราะมีแล้วใน circleshape

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position), self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

'''
    def collides_with(self, other):
        for self in self.position:
            if self.position.distance_to(other.position) < (self.radius + other.radius):
                log_event("asteroid_shot")
                #self.kill()
                #other.kill()
                pygame.sprite.Sprite.kill(self)
                pygame.sprite.Sprite.kill(other)
'''
