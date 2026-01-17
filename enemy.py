import pygame
from constants import *


class Enemy:
    def __init__(self, x, y, patrol_distance):
        self.rect = pygame.Rect(x, y, ENEMY_SIZE, ENEMY_SIZE)
        self.start_x = x
        self.patrol_distance = patrol_distance
        self.speed = 2
        self.direction = 1
        self.vertical_offset = 0

    def update(self):
        self.rect.x += self.speed * self.direction

        if self.rect.x >= self.start_x + self.patrol_distance:
            self.direction = -1
        elif self.rect.x <= self.start_x:
            self.direction = 1

    def draw(self, screen):
        pygame.draw.rect(screen, PURPLE, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)

        eye_offset = 6
        pygame.draw.circle(screen, WHITE, (self.rect.x + 8, self.rect.y + 10), 3)
        pygame.draw.circle(screen, WHITE, (self.rect.x + 17, self.rect.y + 10), 3)
        pygame.draw.circle(screen, BLACK, (self.rect.x + 8, self.rect.y + 10), 1)
        pygame.draw.circle(screen, BLACK, (self.rect.x + 17, self.rect.y + 10), 1)
