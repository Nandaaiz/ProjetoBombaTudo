import sys

import pygame

from code.const import WIN_WIDTH, WIN_HEIGHT, MENU_OPTION
from code.level import Level
from code.menu import Menu


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))

    def run(self):
        while True:
            menu = Menu(self.window)
            menu_return = menu.run()

            if menu_return == MENU_OPTION[0]:   # novo jogo
                level = Level(self.window, 'Level1')
                level.run()

            elif menu_return == MENU_OPTION[1]: # EXIT
                pygame.quit()
                quit()

            else:
                pygame.quit()
                sys.exit()