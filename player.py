import pygame
from constants import *


class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PLAYER_SIZE, PLAYER_SIZE)
        self.velocity_x = 0
        self.velocity_y = 0
        self.is_jumping = False
        self.is_on_ground = False

    def move(self, platforms):
        keys = pygame.key.get_pressed()
        self.velocity_x = 0
        jumped = False

        if keys[pygame.K_LEFT]:
            self.velocity_x = -PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            self.velocity_x = PLAYER_SPEED

        self.rect.x += self.velocity_x
        self.check_horizontal_collision(platforms)

        if keys[pygame.K_SPACE] and self.is_on_ground:
            self.jump()
            jumped = True

        return jumped

    def jump(self):
        self.velocity_y = PLAYER_JUMP_FORCE
        self.is_jumping = True
        self.is_on_ground = False

    def apply_gravity(self):
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y
        self.is_on_ground = False

    def check_horizontal_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_x > 0:
                    self.rect.right = platform.rect.left
                elif self.velocity_x < 0:
                    self.rect.left = platform.rect.right

    def check_vertical_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.is_on_ground = True
                    self.is_jumping = False
                elif self.velocity_y < 0:
                    self.rect.top = platform.rect.bottom
                    self.velocity_y = 0

    def check_enemy_collision(self, enemies):
        for enemy in enemies:
            if self.rect.colliderect(enemy.rect):
                return True
        return False

    def check_fall_off_screen(self):
        return self.rect.top > SCREEN_HEIGHT

    def draw(self, screen):
        pygame.draw.rect(screen, RED, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
