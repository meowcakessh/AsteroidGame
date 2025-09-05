import pygame, sys
from constants import * #only import necessary constants in larger projects
from player import *
from asteroid import *
from asteroidfield import *
from shot import Shot

def main():
    print("Starting Asteroids!")
 
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group() 
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable) 
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable) 

    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField() #why is this needed if its unused variable; bc no super init?

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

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

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides(shot): #will call split if medium/lg
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()

        clock.tick(60) 
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
