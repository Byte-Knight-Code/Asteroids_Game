import pygame
import sys
from logger import *
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
import shot


# _pygame_version = pygame.version.ver


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    Player.update
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return pygame.QUIT
            for comet in asteroids:
                if comet.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
            for comet in asteroids:
                for shot in shots:
                    if comet.collides_with(shot):
                        log_event("asteroid_shot")
                        comet.split()
                        shot.kill()
        updatable.update(dt)
        screen.fill("black")

        for drawables in drawable:
            drawables.draw(screen)
        pygame.display.flip()
        # player.draw(screen)
        # player.update(dt)
        dt = pygame.time.Clock.tick(clock, 60) / 1000
        # keys = pygame.key.get_pressed()
        # if keys[pygame.KSCAN_ESCAPE]:


#    print(f"Starting Asteroids with pygame version: {_pygame_version}\n")
#    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
if __name__ == "__main__":
    main()
