import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH


def wrapped_delta(start: pygame.Vector2, end: pygame.Vector2) -> pygame.Vector2:
    """Shortest vector from start to end, accounting for screen wrap."""
    return pygame.Vector2(
        (end.x - start.x + SCREEN_WIDTH / 2) % SCREEN_WIDTH - SCREEN_WIDTH / 2,
        (end.y - start.y + SCREEN_HEIGHT / 2) % SCREEN_HEIGHT - SCREEN_HEIGHT / 2,
    )


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    def collides_with(self, other: "CircleShape") -> bool:
        return (
            wrapped_delta(self.position, other.position).length()
            <= self.radius + other.radius
        )

    def wrap(self) -> None:
        self.position.x %= SCREEN_WIDTH
        self.position.y %= SCREEN_HEIGHT

    def wrap_offsets(self) -> list[pygame.Vector2]:
        # Copies of this shape needed to draw it across the screen seams.
        # The extra margin covers outlines (and the player's triangle).
        margin = self.radius + 5
        offsets: list[pygame.Vector2] = []
        for dx in (-SCREEN_WIDTH, 0, SCREEN_WIDTH):
            for dy in (-SCREEN_HEIGHT, 0, SCREEN_HEIGHT):
                x = self.position.x + dx
                y = self.position.y + dy
                if (
                    -margin <= x <= SCREEN_WIDTH + margin
                    and -margin <= y <= SCREEN_HEIGHT + margin
                ):
                    offsets.append(pygame.Vector2(dx, dy))
        return offsets
