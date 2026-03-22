import pygame

class Enemy:
    def __init__(self, x, ground_y, image, speed):
        self.image = image
        self.rect = self.image.get_rect(midbottom=(x, ground_y))
        self.hitbox = self.rect.inflate(-20, -10)
        self.speed = speed

    def update(self):
        self.rect.x -= self.speed
        self.hitbox.midbottom = self.rect.midbottom

    def draw(self, window):
        window.blit(self.image, self.rect)

    def move(self, ):
        pass