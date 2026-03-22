#!/usr/bin/python
# -*- coding: utf-8 -*-
import random
import pygame

from code.const import WIN_WIDTH, WIN_HEIGHT
from code.enemy import Enemy
from code.player import Player


class Level:
    def __init__(self, window, name):
        self.window = window
        self.name = name
        self.clock = pygame.time.Clock()

        # BACKGROUND
        self.bg = pygame.image.load('./asset/level11.png')
        self.bg = pygame.transform.scale(self.bg, (WIN_WIDTH, WIN_HEIGHT))

        # GROUND
        self.ground_y = WIN_HEIGHT - 60

        # PLAYER
        self.player = Player(70, self.ground_y)

        # PEDRAS
        self.rocks = [
            pygame.image.load('./asset/grandemedia.png').convert_alpha(),
            pygame.image.load('./asset/media.png').convert_alpha(),
            pygame.image.load('./asset/mediapequena.png').convert_alpha(),
            pygame.image.load('./asset/pequena.png').convert_alpha()
        ]

        self.obstacles = []
        self.spawn_timer = 0
        self.spawn_delay = 2500  # aumentado para dar mais espaço entre spawns

        self.elapsed_time = 0

    def get_phase(self):
        if self.elapsed_time < 40:
            return [3, 2]       # pedras pequenas
        elif self.elapsed_time < 50:
            return [1, 0]       # pedras grandes
        else:
            return [0, 1, 2, 3] # todas

    def spawn_enemy(self):
        # escolhe a pedra baseada na fase
        phase = self.get_phase()
        index = random.choice(phase)
        image = self.rocks[index]

        # velocidade baseada no tempo
        if self.elapsed_time < 20:
            speed = random.randint(2, 3)
        elif self.elapsed_time < 35:
            speed = random.randint(3, 4)
        else:
            speed = random.randint(4, 5)

        # posição inicial fora da tela
        spawn_x = WIN_WIDTH + 50

        # se já existe pedra, controla o espaçamento
        if len(self.obstacles) > 0:
            last_enemy = self.obstacles[-1]

            # as pedras que sao maiores precisam de maior espaçamento
            if index in [0, 1]:  # pedras grandes
                min_distance = 500
            else:                # pedras pequenas
                min_distance = 400

            # faz com que a proxima pedra nao nasça grudada na anterior
            spawn_x = max(WIN_WIDTH + 50, last_enemy.rect.right + min_distance)

        # cria a pedra
        enemy = Enemy(spawn_x, self.ground_y, image, speed)
        self.obstacles.append(enemy)

    def run(self):
        while True:
            dt = self.clock.tick(60)
            self.elapsed_time += dt / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                        self.player.jump()

            self.spawn_timer += dt
            if self.spawn_timer >= self.spawn_delay:
                self.spawn_timer = 0
                self.spawn_enemy()

            self.player.update(self.ground_y)

            for obs in self.obstacles:
                obs.update()

            # colisão = fim de jogo
            for obs in self.obstacles:
                if self.player.hitbox.colliderect(obs.hitbox):
                    return "MENU"

            self.obstacles = [o for o in self.obstacles if o.rect.right > 0]

            # draw background
            self.window.blit(self.bg, (0, 0))


            # update player
            self.player.draw(self.window)

            for obs in self.obstacles:
                obs.draw(self.window)

            pygame.display.flip()