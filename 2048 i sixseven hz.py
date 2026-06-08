import pygame
import random 

window_size = 400
grid_size = 4
cell_size = window_size // grid_size


screen_colors = {
    0: (205, 193, 180), 2: (238, 228, 218), 4: (237, 224, 200),
    8: (242, 177, 121), 16: (245, 149, 99), 32: (246, 124, 95),
    64: (246, 94, 59), 128: (237, 207, 114), 256: (237, 204, 97),
    512: (237, 200, 80), 1024: (237, 197, 63), 2048: (237, 194, 46)
}

class Game2048:
    def __init__(self):
        pygame.init()
        self.score = 0
        self.screen = pygame.display.set_mode((window_size, window_size))
        pygame.display.set_caption(f"Score:{self.score}")
        self.font = pygame.font.SysFont('Arial', 40, bold=True)
        self.grid = [[0] * grid_size for _ in range(grid_size)]
        self.spawn_tile()
        self.spawn_tile()
        self.game_over = False

    def spawn_tile(self):
        empty = [(r, c) for r in range(grid_size) for c in range(grid_size) if self.grid[r][c] == 0]
        if empty:
            r, c = random.choice(empty)
            self.grid[r][c] = 2 if random.random() < 0.9 else 4

    def compress(self, line):
        new_line = [i for i in line if i != 0]
        return new_line + [0] * (grid_size - len(new_line))
    
    def merge(self, line):
        for i in range(grid_size - 1):
            if line[i] == line[i+1] and line[i] != 0:
                line[i] *= 2
                self.score += line[i]
                line[i+1] = 0
        return line
    
    def reverse(self):
        self.grid = [row[::-1] for row in self.grid]

    def transpose(self):
        self.grid = [list(row) for row in zip(*self.grid)]
    
    def move_left(self):
        moved = False
        new_grid = []
        for line in self.grid:
            temp = self.compress(line)
            temp = self.merge(temp)
            temp = self.compress(temp)
            new_grid.append(temp)
            if temp != line:
                moved = True
        self.grid = new_grid
        if moved:
            self.spawn_tile()
    
    def move_right(self):
        self.reverse()
        self.move_left()
        self.reverse()
    
    def move_up(self):
        self.transpose()
        self.move_left()
        self.transpose()

    def move_down(self):
        self.transpose()
        self.move_right()
        self.transpose()
    
    def draw_game_over(self):
        overlay = pygame.Surface((window_size, window_size), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
    
        game_over_font = pygame.font.SysFont('Arial', 60, bold=True)
        text = game_over_font.render("GAME OVER", True, (255, 255, 255))
        text_rect = text.get_rect(center=(window_size // 2, window_size // 2 - 20))
    
        score_text = self.font.render(f"Score: {self.score}", True, (200, 200, 200))
        score_rect = score_text.get_rect(center=(window_size // 2, window_size // 2 + 40))
    
        self.screen.blit(overlay, (0, 0))
        self.screen.blit(text, text_rect)
        self.screen.blit(score_text, score_rect)
        pygame.display.flip()

    def draw(self):
        pygame.display.set_caption(f"2048 | Score: {self.score}")
    
        self.screen.fill((187, 173, 160))
        self.screen.fill((187, 173, 160))
        for r in range(grid_size):
            for c in range(grid_size):
                val = self.grid[r][c]
                color = screen_colors.get(val, (60, 58, 50))
                rect = pygame.Rect(c * cell_size + 5, r * cell_size + 5, cell_size - 10, cell_size - 10)
                pygame.draw.rect(self.screen, color, rect, border_radius=5)
                if val != 0:
                    text_color = (119, 110, 101) if val < 8 else (249, 246, 242)
                    text = self.font.render(str(val), True, text_color)
                    text_rect = text.get_rect(center=rect.center)
                    self.screen.blit(text, text_rect)
        pygame.display.flip()

    
    def run(self):
        running = True
        while running:
            self.draw()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                    self.move_left()
                elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                    self.move_right()
                elif keys[pygame.K_UP] or keys[pygame.K_w]:
                    self.move_up()
                elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                    self.move_down()
            if self.game_over:
                self.draw_game_over()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                continue

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:  self.move_left()
                    if event.key == pygame.K_RIGHT: self.move_right()
                    if event.key == pygame.K_UP:    self.move_up()
                    if event.key == pygame.K_DOWN:  self.move_down()

                    if not self.can_move():
                        self.game_over = True
                    
        pygame.quit()
    
    def can_move(self):
        for r in range(grid_size):
            for c in range(grid_size):
                if self.grid[r][c] == 0:
                    return True
        
        for r in range(grid_size):
            for c in range(grid_size):
                val = self.grid[r][c]
                if c < grid_size - 1 and val == self.grid[r][c+1]:
                    return True
                if r < grid_size - 1 and val == self.grid[r+1][c]:
                    return True
                    
if __name__ == "__main__":
    Game2048().run()