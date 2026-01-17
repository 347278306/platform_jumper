import pygame
from constants import *


class PlatformBlock:
    def __init__(self, x, y, width, height=PLATFORM_HEIGHT):
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, screen):
        pygame.draw.rect(screen, GREEN, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
