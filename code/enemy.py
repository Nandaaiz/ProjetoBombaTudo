import pygame

class Enemy:
    def __init__(self, x, ground_y, image, speed):
        self.image = image
        self.rect = self.image.get_rect(midbottom=(x, ground_y)) #faz o inimigo ficar alinhado no chao
        self.hitbox = self.rect.inflate(-20, -10)
        self.speed = speed

    def update(self):
        self.rect.x -= self.speed #faz a pedra se mover para a esquerda
        self.hitbox.midbottom = self.rect.midbottom #the hitbox continua seguindo a pedra enquando essa se move

    def draw(self, window):
        window.blit(self.image, self.rect)

    def move(self, ):
        pass