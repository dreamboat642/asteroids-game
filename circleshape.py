from typing import override

from pygame.math import Vector2
from pygame.sprite import Sprite
from pygame.surface import Surface


# Base class for game objects
class CircleShape(Sprite):
    def __init__(self, x: float, y: float, radius: float):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position: Vector2 = Vector2(x, y)
        self.velocity: Vector2 = Vector2(0, 0)
        self.radius: float = radius

    def collides_with(self, other):
        return self.position.distance_to(other.position) <= self.radius + other.radius

    def draw(self, screen: Surface):
        # must override
        _ = screen
        pass

    @override
    def update(self, dt: float):
        # must override
        pass
