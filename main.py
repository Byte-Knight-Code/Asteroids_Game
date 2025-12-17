import pygame
from logger import log_state
from constants import *

_pygame_version = pygame.version.ver
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


def main():
    pygame.init()
    while (True):
       log_state(),
       for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
       screen.fill("black"),
       pygame.display.flip()
       
    print(f"Starting Asteroids with pygame version: {_pygame_version}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()

