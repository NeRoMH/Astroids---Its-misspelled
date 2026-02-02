import pygame

from logger import log_state

from constants import SCREEN_HEIGHT, SCREEN_WIDTH

from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    spaceship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    clock = pygame.time.Clock()
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        spaceship.update(dt)
        spaceship.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
    print("Starting Asteroids with pygame version: 2.6.1")
    print(
        f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}"
            )


if __name__ == "__main__":
    main()