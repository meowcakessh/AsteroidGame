import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS

class Shot(CircleShape): #drawn, updated, super is CircleShape which inherits sprite
    def __init__(self, position):
        super().__init__(0, 0, SHOT_RADIUS) 
        self.position = pygame.Vector2(position)   
        #self.position = position  #LOL this sends player
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    #def collides(self, asteroid):