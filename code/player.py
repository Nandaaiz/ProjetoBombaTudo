import pygame


class Player:
    def __init__(self, x, ground_y):
        self.image = pygame.image.load('./asset/player.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (60, 90))
        self.rect = self.image.get_rect(midbottom=(x, ground_y))
        self.hitbox = self.rect.inflate(-25, -15)

        self.vel_y = 0
        self.gravity = 0.8
        self.jump_strength = -15

        self.jump_count = 0
        self.max_jumps = 2
        self.on_ground = True

    def jump(self):
        if self.jump_count < self.max_jumps:
            self.vel_y = self.jump_strength
            self.jump_count += 1

    def update(self, ground_y):
        self.vel_y += self.gravity  #reduz velocidade de acordo com a gravidade
        self.rect.y += self.vel_y # atualiza a posicao de acordo com a velocidade

        # o jogador nao pula fora da tela
        if self.rect.top < 0:
            self.rect.top = 0
            self.vel_y = 0

        if self.rect.bottom >= ground_y:
            self.rect.bottom = ground_y
            self.vel_y = 0
            self.jump_count = 0 #recomeca a contar quando esta no chao
            self.on_ground = True
        else:
            self.on_ground = False

        self.hitbox.midbottom = self.rect.midbottom

    def draw(self, window):
        window.blit(self.image, self.rect)