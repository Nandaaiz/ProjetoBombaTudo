import pygame
import pygame.image
from pygame import Surface, Rect
from pygame.font import Font

from code.const import WIN_WIDTH, WIN_HEIGHT, COLOR_BLACK, COLOR_WHITE, MENU_OPTION, COLOR_YELLOW


class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/backgroundMenu.png')
        self.rect = self.surf.get_rect(left=0, top=0)
        # Resize the image to fit the window size
        self.surf = pygame.transform.scale(self.surf, (WIN_WIDTH, WIN_HEIGHT))
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        pygame.mixer.music.load('./asset/menusong.wav')
        pygame.mixer.music.play(-1)  # -1 faz a musica tocar sem parar
        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            # shade
            self.menu_text(50, "Jumping", COLOR_BLACK, ((WIN_WIDTH / 2 + 3), 73))
            self.menu_text(50, "Moose", COLOR_BLACK, ((WIN_WIDTH / 2 + 3), 123))

            # main text
            self.menu_text(50, "Jumping", COLOR_WHITE, ((WIN_WIDTH / 2), 70))
            self.menu_text(50, "Moose", COLOR_WHITE, ((WIN_WIDTH / 2), 120))

            # Check for all events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()  # fecha a janela
                    quit()  # finaliza o pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:  # DOWN KEY
                        menu_option = (menu_option + 1) % len(MENU_OPTION)
                    if event.key == pygame.K_UP:  # UP KEY
                        menu_option = (menu_option - 1) % len(MENU_OPTION)
                    if event.key == pygame.K_RETURN:  # ENTER
                        return MENU_OPTION[menu_option]

            # MENU OPTIONS:
            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(20, MENU_OPTION[i], COLOR_YELLOW, ((WIN_WIDTH / 2), 165 + 24 * i))
                else:
                    self.menu_text(20, MENU_OPTION[i], COLOR_WHITE, ((WIN_WIDTH / 2), 165 + 24 * i))

            # controls
            self.menu_text(16, "UP / SPACE - Jump  |  SPACE 2x - Double Jump | LEFT / RIGHT - Move", COLOR_WHITE, ((WIN_WIDTH / 2), 255))
            self.menu_text(16, "ENTER - Select", COLOR_WHITE, ((WIN_WIDTH / 2), 273))

            pygame.display.flip()

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Arial", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)