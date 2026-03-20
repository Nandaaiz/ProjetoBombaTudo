#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame
import pygame.time

from code.const import WIN_WIDTH, WIN_HEIGHT
from code.player import Player


class Level:
    def __init__(self, window, name):
        self.window = window
        self.name = name
        self.clock = pygame.time.Clock()

        # BACKGROUND
        self.bg = pygame.image.load('./asset/level1.png')
        self.bg = pygame.transform.scale(self.bg, (WIN_WIDTH, WIN_HEIGHT))

        # GROUND
        self.ground_y = WIN_HEIGHT - 60

        # PLAYER
        self.player = Player(100, self.ground_y)

    def run(self):
        while True:
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                        self.player.jump()

            # draw background
            self.window.blit(self.bg, (0, 0))

            # draw ground
            pygame.draw.rect(self.window, (0, 0, 0), (0, self.ground_y, WIN_WIDTH, 2))

            # update player
            self.player.update(self.ground_y)
            self.player.draw(self.window)

            pygame.display.flip()