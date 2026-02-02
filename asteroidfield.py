import random
from typing import override

import pygame
from pygame.math import Vector2

from asteroid import Asteroid
from constants import (
    ASTEROID_KINDS,
    ASTEROID_MAX_RADIUS,
    ASTEROID_MIN_RADIUS,
    ASTEROID_SPAWN_RATE_SECONDS,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)


class AsteroidField(pygame.sprite.Sprite):
    edges = [
        [
            Vector2(1, 0),
            lambda yy: Vector2(-ASTEROID_MAX_RADIUS, yy * SCREEN_HEIGHT),
        ],
        [
            Vector2(-1, 0),
            lambda yy: Vector2(SCREEN_WIDTH + ASTEROID_MAX_RADIUS, yy * SCREEN_HEIGHT),
        ],
        [
            Vector2(0, 1),
            lambda xx: Vector2(xx * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ],
        [
            Vector2(0, -1),
            lambda xx: Vector2(xx * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS),
        ],
    ]

    def __init__(self):
        pygame.sprite.Sprite.__init__(self, self.containers)
        self.spawn_timer = 0.0

    def spawn(self, radius: float, position: Vector2, velocity: Vector2):
        asteroid = Asteroid(position.x, position.y, radius)
        asteroid.velocity = velocity

    @override
    def update(self, dt: float):
        self.spawn_timer += dt
        if self.spawn_timer > ASTEROID_SPAWN_RATE_SECONDS:
            self.spawn_timer = 0

            # spawn a new asteroid at a random edge
            edge = random.choice(self.edges)
            speed = random.randint(40, 100)
            velocity = edge[0] * speed
            velocity = velocity.rotate(random.randint(-30, 30))
            position = edge[1](random.uniform(0, 1))
            kind = random.randint(1, ASTEROID_KINDS)
            self.spawn(ASTEROID_MIN_RADIUS * kind, position, velocity)
