import pygame, sys
from constants import * #only import necessary constants in larger projects
from player import *
from asteroid import *
from  asteroidfield import *

def main():
    print("Starting Asteroids!")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group() #how does each group know what parts of Player are which? assigned by usage?
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    asteroid_unit = Asteroid(2, 2, 1) #what vals am i supposed to set this to 

    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()

    while True: 
        for event in pygame.event.get(): #this specific loop was copy pasta from boot.dev
            if event.type == pygame.QUIT:
                return
    
        screen.fill("black")

        for item in drawable:
            item.draw(screen)
        updatable.update(dt)
    
        for asteroid in asteroids: 
            if asteroid.collides(player):
                print("Game over!")
                sys.exit()

        pygame.display.flip()

        clock.tick(60) 
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
