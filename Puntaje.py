from Ajustes import *
from os.path import join

class Puntaje:
    def __init__(self):
        self.surface = pygame.Surface((SIDEBAR_WIDTH, GAME_HEIGHT * SCORE_HEIGHT_FRACTION - PADDING))
        self.rect = self.surface.get_rect(bottomright = (WINDOW_WIDTH - PADDING, WINDOW_HEIGHT - PADDING))
        self.display_surface = pygame.display.get_surface()

        self.font = pygame.font.Font(join('Imagenes', 'Russo_One.ttf'), 30)

        self.increment_height = self.surface.get_height() / 3

        self.score = 0
        self.level = 1
        self.lines = 0
    
    def display_text(self, position, text):
        text_surface = self.font.render(f'{text[0]}: {text[1]}', True, WHITE)
        text_rect = text_surface.get_rect(center = position)
        self.surface.blit(text_surface, text_rect)

    def run(self):
        self.surface.fill(GRAY)
        for i, text in enumerate([('Puntaje', self.score),( 'Nivel', self.level), ('Lineas', self.lines)]):
            x = self.surface.get_width() / 2
            y = self.increment_height / 2 + i * self.increment_height
            self.display_text((x, y), text)
            
        self.display_surface.blit(self.surface, self.rect)
        pygame.draw.rect(self.display_surface, WHITE, self.rect, 2, 2) 
