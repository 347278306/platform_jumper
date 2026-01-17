import pygame
from constants import *


class Coin:
    def __init__(self, x, y):
        self.rect = pygame.Rect(
            x - COIN_RADIUS, y - COIN_RADIUS, COIN_RADIUS * 2, COIN_RADIUS * 2
        )
        self.collected = False

    def check_collision(self, player):
        if not self.collected and self.rect.colliderect(player.rect):
            self.collected = True
            return True
        return False

    def draw(self, screen):
        if not self.collected:
            pygame.draw.circle(screen, YELLOW, self.rect.center, COIN_RADIUS)
            pygame.draw.circle(screen, BLACK, self.rect.center, COIN_RADIUS, 2)
