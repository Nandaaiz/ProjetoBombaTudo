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
        self.spawn_delay = 2000  #time between one rock and another

        self.elapsed_time = 0

    def get_phase(self):
        if self.elapsed_time < 40:
            return [3, 2]       # small rocks
        elif self.elapsed_time < 50:
            return [1, 0]       # medium and big rocks
        else:
            return [0, 1, 2, 3] # all rocks

    def spawn_enemy(self):
        # chooses the rock based on the current phase
        phase = self.get_phase()
        index = random.choice(phase)
        image = self.rocks[index]

        # speed based on time
        if self.elapsed_time < 20:
            speed = random.randint(2, 3)
        elif self.elapsed_time < 35:
            speed = random.randint(3, 4)
        else:
            speed = random.randint(4, 5)

        # initial position outside the screen
        spawn_x = WIN_WIDTH + 50

        # controls the space between rocks
        if len(self.obstacles) > 0:
            last_enemy = self.obstacles[-1]

            # bigger rocks need more distance from each other
            if index in [0, 1]:  # big rocks
                min_distance = 500
            else:                # small rocks
                min_distance = 400

            # ensures rocks spawn with enough space between them
            spawn_x = max(WIN_WIDTH + 50, last_enemy.rect.right + min_distance)

        # creates the rocks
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

            keys = pygame.key.get_pressed()
            if keys[pygame.K_RIGHT]:
                self.player.rect.x += 3
            if keys[pygame.K_LEFT]:
                self.player.rect.x -= 3
                # prevents the player from going off screen
                if self.player.rect.left < 0:
                    self.player.rect.left = 0

            self.player.update(self.ground_y)

            for obs in self.obstacles:
                obs.update()

            # end of the game if the player hits a rock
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

            font = pygame.font.SysFont("Arial", 20)
            time_text = font.render(f"Time: {int(self.elapsed_time)}s", True, (0, 0, 0))
            self.window.blit(time_text, (10, 10))

            pygame.display.flip()