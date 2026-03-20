import pygame


class Player:
    def __init__(self, x, ground_y):
        self.image = pygame.Surface((40,50))
        self.image.fill((255, 80, 80))
        self.rect = self.image.get_rect(midbottom=(x, ground_y))

        self.vel_y = 0
        self.gravity = 0.8
        self.jump_strength = -13
        self.on_ground = True

    def jump(self):
        if self.on_ground:
            self.vel_y = self.jump_strength
            self.on_ground = False

    def update(self, ground_y):
        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        if self.rect.bottom >= ground_y:
            self.rect.bottom = ground_y
            self.vel_y = 0
            self.on_ground = True

    def draw(self, window):
        window.blit(self.image, self.rect)

