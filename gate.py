import pygame
from constants import *


class Gate:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, GATE_WIDTH, GATE_HEIGHT)

    def check_collision(self, player):
        return self.rect.colliderect(player.rect)

    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)

        door_width = 10
        pygame.draw.line(
            screen,
            BLACK,
            (self.rect.centerx, self.rect.top),
            (self.rect.centerx, self.rect.bottom),
            2,
        )
        pygame.draw.circle(
            screen, YELLOW, (self.rect.centerx - 12, self.rect.centery), 3
        )
        pygame.draw.circle(
            screen, YELLOW, (self.rect.centerx + 12, self.rect.centery), 3
        )
