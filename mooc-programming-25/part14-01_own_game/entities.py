import pygame
from typing import Tuple


class Robot:
    def __init__(self, x: float, y: float, image: pygame.Surface, window: pygame.Surface):
        self.x = x
        self.y = y
        self.image = image
        self.to_left = False
        self.to_right = False
        self.window = window
        self.color = (0, 128, 0)

    def set_movement(self, direction: str, is_pressed: bool) -> None:
        if direction == "left":
            self.to_left = is_pressed
        if direction == "right":
            self.to_right = is_pressed

    def update(self) -> None:
        if self.to_left and self.x > 0:
            self.x -= 1.5
        if self.to_right and self.x < self.window.get_width() - self.image.get_width():
            self.x += 1.5

        self.x = max(0, min(self.x, self.window.get_width() - self.image.get_width()))
        self.y = max(0, min(self.y, self.window.get_height() - self.image.get_height()))

    def draw(self, surface: pygame.Surface) -> None:
        rect = pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
        pygame.draw.rect(surface, self.color, rect, 2)
        pygame.draw.rect(surface, (255, 255, 255), rect, 0)
        surface.blit(self.image, (self.x, self.y))
    
    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())

    @property
    def get_position(self) -> Tuple[float, float]:
        return self.x, self.y


class Coin:
    def __init__(self, x: float, y: float, image: pygame.Surface, window: pygame.Surface):
        self.x = x
        self.y = y
        self.image = image
        self.velocity = 2.0
        self.window = window

    def draw(self, surface: pygame.Surface) -> None:
        surface.blit(self.image, (self.x, self.y))

    def update(self) -> None:
        self.y += self.velocity

    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())


class Monster:
    def __init__(self, x: float, y: float, image: pygame.Surface, window: pygame.Surface):
        self.x = x
        self.y = y
        self.image = image
        self.window = window
        self.speed = 1.8

    def update(self) -> None:
        self.y += self.speed

    def draw(self, surface: pygame.Surface) -> None:
        surface.blit(self.image, (self.x, self.y))

    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
    

class Door:
    def __init__(self, x: float, y: float, image: pygame.Surface, window: pygame.Surface):
        self.x = x
        self.y = y
        self.image = image
        self.window = window
        self.speed = 0.9

    def update(self) -> None:
        self.y += self.speed

    def draw(self, surface: pygame.Surface) -> None:
        surface.blit(self.image, (self.x, self.y))

    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
