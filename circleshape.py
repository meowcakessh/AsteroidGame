import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite): #i did not build this (except vvv) it was copy pasta from boot.dev
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # sub-classes must override
        pass

    def update(self, dt):
        # sub-classes must override
        pass

    def collides(self, other_circle): #i did build this tho; pass a CircleShape obj
        return self.radius + other_circle.radius >= self.position.distance_to(other_circle.position)
            

        