import sys

import pygame

from logger import log_state
from logger import log_event

from constants import SCREEN_HEIGHT, SCREEN_WIDTH

from player import Player

from asteroid import Asteroid

from asteroidfield import AsteroidField

from circleshape import CircleShape

from shot import Shot

def main():
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (updatable, drawable, asteroids)
    Shot.containers = (updatable, drawable, shots)
    asteroid_field = AsteroidField()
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
        updatable.update(dt)
        for obj in drawable:
            obj.draw(screen)
        for danger in asteroids:
            if danger.collides_with(spaceship):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(danger):
                    log_event("asteroid_shot")
                    danger.split()
                    shot.kill()
        pygame.display.flip()
        dt = clock.tick(60) / 1000
    print("Starting Asteroids with pygame version: 2.6.1")
    print(
        f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}"
            )


if __name__ == "__main__":
    main()