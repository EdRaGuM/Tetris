from Ajustes import *
from random import choice
from Temporizador import Temporizador
from os import path

class Juego:
    def __init__(self, get_next_shape, update_score):
        self.surface = pygame.Surface((GAME_WIDTH, GAME_HEIGHT))
        self.display_surface = pygame.display.get_surface()
        self.rect = self.surface.get_rect(topleft = (PADDING, PADDING))
        self.sprites = pygame.sprite.Group()

        self.get_next_shape = get_next_shape
        self.update_score = update_score

        self.explosion_sound = pygame.mixer.Sound(path.join('Imagenes', 'explosion.mp3'))

        self.line_surface = self.surface.copy()
        self.line_surface.fill((0, 255, 0))
        self.line_surface.set_colorkey((0, 255, 0))
        self.line_surface.set_alpha(120)

        self.field_data = [[0 for x in range(COLUMNS)] for y in range(ROWS)]
        self.tetromino = Tetromino(self.get_next_shape(), self.sprites, self.create_new_tetromino, self.field_data)  

        self.down_speed = UPDATE_START_SPEED
        self.down_speed_faster = UPDATE_START_SPEED * 0.3
        self.down_preseed = False
        self.timers = {
            'vertical move' : Temporizador(UPDATE_START_SPEED, True, self.move_down),
            'horizontal move' : Temporizador(MOVE_WAIT_TIME),
            'rotate' : Temporizador(ROTATE_WAIT_TIME)
        }
        self.timers['vertical move'].activated()

        self.current_level = 1
        self.current_score = 0
        self.current_lines = 0
    
    def calculate_score(self, num_lines):
        self.current_lines += num_lines
        self.current_score += SCORE_DATA[num_lines] * self.current_level

        if self.current_lines / 10 > self.current_level:
            self.current_level += 1
            self.down_speed *= 0.75
            self.down_speed_faster = self.down_speed * 0.3
            self.timers['vertical move'].duration = self.down_speed
        self.update_score(self.current_lines, self.current_score, self.current_level)

        self.current_level

    def create_new_tetromino(self):
        self.check_finish_rows()
        self.tetromino = Tetromino(self.get_next_shape(), self.sprites, self.create_new_tetromino, self.field_data)

    def timer_update(self):
        for timer in self.timers.values():
            timer.update() 

    def move_down(self): 
        self.tetromino.move_down()

    def draw_grid(self):
        for col in range(1, COLUMNS):
            x = col * CELL_SIZE
            pygame.draw.line(self.surface, WHITE, (x, 0), (x, self.surface.get_height()), 1)

        for row in range(1, ROWS):
            y = row * CELL_SIZE
            pygame.draw.line(self.surface, WHITE, (0, y), ( self.surface.get_width(), y))

        self.surface.blit(self.line_surface, (0, 0))

    def input(self):
        keys = pygame.key.get_pressed()

        if not self.timers['horizontal move'].active:
            if keys[pygame.K_LEFT]:
                self.tetromino.move_horizontal(-1)
                self.timers['horizontal move'].activated()
            if keys[pygame.K_RIGHT]:
                self.tetromino.move_horizontal(1)
                self.timers['horizontal move'].activated()
    
        if not self.timers['rotate'].active:
            if keys[pygame.K_UP]:
                self.tetromino.rotate()
                self.timers['rotate'].activated()

        if not self.down_preseed and keys[pygame.K_DOWN]:
            self.down_preseed = True
            self.timers['vertical move'].duration = self.down_speed_faster

        if self.down_preseed and not keys[pygame.K_DOWN]:
            self.down_preseed = False
            self.timers['vertical move'].duration = self.down_speed

    def check_finish_rows(self):
        delete_rows = []
        for i, row in enumerate(self.field_data):
            if all(row):
                delete_rows.append(i)
        
        if delete_rows:
            for delete_row in delete_rows:
                for block in self.field_data[delete_row]:
                    block.kill()
                    self.explosion_sound.play()
                for row in self.field_data:
                    for block in row:
                        if block and block.position.y < delete_row:
                            block.position.y += 1
            self.field_data = [[0 for x in range(COLUMNS)] for y in range(ROWS)]
            for block in self.sprites:
                self.field_data[int(block.position.y)][int(block.position.x)] = block
        
            self.calculate_score(len(delete_rows))

    def run(self):
        self.input()
        self.timer_update()
        self.sprites.update()

        self.surface.fill(GRAY)
        self.sprites.draw(self.surface)
        self.draw_grid()
        self.display_surface.blit(self.surface, (PADDING, PADDING))
        pygame.draw.rect(self.display_surface, WHITE, self.rect, 2, 2) 

class Tetromino():
    def __init__(self, shape, group, create_new_tetromino, field_data):
        self.shape = shape
        self.blocks_positions = TETROMINOS[shape]['shape']
        self.color = TETROMINOS[shape]['color']
        self.create_new_tetromino = create_new_tetromino
        self.field_data = field_data

        self.blocks = [Bloque(group, position, self.color) for position in self.blocks_positions]

    def next_move_horizontal_collide(self, blocks, amount):
        collision_list = [block.horizontal_collide(int(block.position.x + amount), self.field_data) for block in self.blocks]
        return True if any(collision_list) else False
    
    def next_move_vertical_collide(self, blocks, amount):
        collision_list = [block.vertical_collide(int(block.position.y + amount), self.field_data) for block in self.blocks]
        return True if any(collision_list) else False

    def move_down(self):
        if not self.next_move_vertical_collide(self.blocks, 1):
            for block in self.blocks:
                block.position.y += 1
        else: 
            for block in self.blocks:
                self.field_data[int(block.position.y)][int(block.position.x)] = block
            self.create_new_tetromino()    

    def move_horizontal(self, amount):
        if not self.next_move_horizontal_collide(self.blocks, amount):
            for block in self.blocks:
                block.position.x += amount        

    def rotate(self):
        if self.shape != 'O':
            pivot_pos = self.blocks[0].position
            new_block_positions = [block.rotate(pivot_pos) for block in self.blocks]
            for position in new_block_positions:
                if position.x < 0 or position.x >= COLUMNS:
                    return
                if self.field_data[int(position.y)][int(position.x)]:
                    return
                if position.y >= ROWS:
                    return
            for i, block in enumerate(self.blocks):
                block.position = new_block_positions[i]

class Bloque(pygame.sprite.Sprite):
    def __init__(self, group, position, color):
        super().__init__(group)
        self.image = pygame.Surface((CELL_SIZE, CELL_SIZE))
        self.image.fill((color))
        
        self.position = pygame.Vector2(position) + BLOCK_OFFSET
        self.rect = self.image.get_rect(topleft = self.position * CELL_SIZE) 
    
    def rotate(self, pivot_pos):
        return pivot_pos + (self.position - pivot_pos).rotate(90)

    def horizontal_collide(self, x, field_data):
        if not (0 <= x < COLUMNS):
            return True
        
        if field_data[int(self.position.y)][x]:
            return True
    
    def vertical_collide(self, y, field_data):
        if y >= ROWS:
            return True
        
        if y >= 0 and field_data[y][int(self.position.x)]:
            return True

    def update(self):
        self.rect.topleft = self.position * CELL_SIZE
