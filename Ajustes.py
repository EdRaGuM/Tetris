import pygame

# Tamaños
COLUMNS = 10
ROWS = 20
CELL_SIZE = 36
GAME_WIDTH, GAME_HEIGHT = COLUMNS * CELL_SIZE, ROWS * CELL_SIZE

# Tamaño de barra lateral
SIDEBAR_WIDTH = 200
PREVIEW_HEIGHT_FRACTION = 0.7
SCORE_HEIGHT_FRACTION = 1 - PREVIEW_HEIGHT_FRACTION

# Ventana
PADDING = 10
WINDOW_WIDTH = GAME_WIDTH + SIDEBAR_WIDTH + PADDING * 3
WINDOW_HEIGHT = GAME_HEIGHT + PADDING * 2

# Comportamiento del juego
UPDATE_START_SPEED = 800
MOVE_WAIT_TIME = 200
ROTATE_WAIT_TIME = 200
BLOCK_OFFSET = pygame.Vector2(COLUMNS // 2, -1)

# Colores
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
GRAY = (34, 34, 34)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)
GREEN = (0, 255, 0)
ROSE = (255, 192, 203)

# Tetrominos
TETROMINOS = {
    'T' : {'shape': [(0, 0), (-1, 0), (1, 0), (0, -1)], 'color': PURPLE},
    'O' : {'shape': [(0, 0), (0, -1), (1, 0), (1, -1)], 'color': YELLOW},
    'J' : {'shape': [(0, 0), (0, -1), (0, 1), (-1, 1)], 'color': BLUE},
    'L' : {'shape': [(0, 0), (0, -1), (0, 1), (1, 1)], 'color': ORANGE},
    'I' : {'shape': [(0, 0), (0, -1), (0, -2), (0, 1)], 'color': CYAN},
    'S' : {'shape': [(0, 0), (-1, 0), (0, -1), (1, -1)], 'color': GREEN},
    'Z' : {'shape': [(0, 0), (1, 0), (0, -1), (-1, -1)], 'color': RED},
}

SCORE_DATA = {1: 40, 2: 100, 3: 300, 4: 1200}
