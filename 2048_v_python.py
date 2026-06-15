import pygame
import random 

window_size = 400
grid_size = 4
cell_size = window_size // grid_size
animation_speed = 0.15

screen_colors = {
    0: (205, 193, 180), 2: (238, 228, 218), 4: (237, 224, 200),
    8: (242, 177, 121), 16: (245, 149, 99), 32: (246, 124, 95),
    64: (246, 94, 59), 128: (237, 207, 114), 256: (237, 204, 97),
    512: (237, 200, 80), 1024: (237, 197, 63), 2048: (237, 194, 46)
}

class AnimatedTile:
    def __init__(self, val, from_pos, to_pos, is_new=False):
        self.val = val
        self.from_pos = pygame.Vector2(from_pos)  
        self.to_pos = pygame.Vector2(to_pos)      
        self.current_pos = pygame.Vector2(from_pos)
        self.is_new = is_new

    def update(self, progress):
        self.current_pos[0] = self.from_pos[0] + (self.to_pos[0] - self.from_pos[0]) * progress
        self.current_pos[1] = self.from_pos[1] + (self.to_pos[1] - self.from_pos[1]) * progress


class Game2048:
    def __init__(self):
        pygame.init()
        self.score = 0
        self.screen = pygame.display.set_mode((window_size, window_size))
        pygame.display.set_caption(f"Score:{self.score}")
        self.font = pygame.font.SysFont('Arial', 40, bold=True)
        self.clock = pygame.time.Clock()
        self.grid = [[0] * grid_size for _ in range(grid_size)]
        self.animated_tiles = []
        self.is_animating = False
        self.animation_start_time = 0
        self.game_over = False

        self.spawn_tile()
        self.spawn_tile()

    def spawn_tile(self):
        empty = [(r, c) for r in range(grid_size) for c in range(grid_size) if self.grid[r][c] == 0]
        if empty:
            r, c = random.choice(empty)
            self.grid[r][c] = 2 if random.random() < 0.9 else 4

    def can_move(self):
        for r in range(grid_size):
            for c in range(grid_size):
                if self.grid[r][c] == 0:
                    return True
        for r in range(grid_size):
            for c in range(grid_size):
                if r < grid_size - 1 and self.grid[r][c] == self.grid[r + 1][c]:
                    return True
                if c < grid_size - 1 and self.grid[r][c] == self.grid[r][c + 1]:
                    return True
        return False

    def move(self, direction):
        if self.is_animating or self.game_over:
            return

        moved = False
        new_grid = [[0] * grid_size for _ in range(grid_size)]
        merged_positions = set()
        tiles_to_animate = []

        rows = range(grid_size)
        cols = range(grid_size)
        if direction == 2: 
            cols = list(reversed(cols))
        if direction == 3: 
            rows = list(reversed(rows))

        dr, dc = {0: (0, -1), 1: (-1, 0), 2: (0, 1), 3: (1, 0)}[direction]

        for r in rows:
            for c in cols:
                if self.grid[r][c] == 0:
                    continue

                curr_r, curr_c = r, c
                while True:
                    next_r, next_c = curr_r + dr, curr_c + dc
                    if not (0 <= next_r < grid_size and 0 <= next_c < grid_size):
                        break
                    
                    if new_grid[next_r][next_c] == 0:
                        curr_r, curr_c = next_r, next_c
                    elif new_grid[next_r][next_c] == self.grid[r][c] and (next_r, next_c) not in merged_positions:
                        curr_r, curr_c = next_r, next_c
                        break
                    else:
                        break

                if (curr_r, curr_c) != (r, c):
                    moved = True
                    if new_grid[curr_r][curr_c] == self.grid[r][c]:
                        new_grid[curr_r][curr_c] *= 2
                        self.score += new_grid[curr_r][curr_c]
                        merged_positions.add((curr_r, curr_c))
                    else:
                        new_grid[curr_r][curr_c] = self.grid[r][c]
                    tiles_to_animate.append(AnimatedTile(self.grid[r][c], (r, c), (curr_r, curr_c)))
                else:
                    new_grid[r][c] = self.grid[r][c]
                    tiles_to_animate.append(AnimatedTile(self.grid[r][c], (r, c), (r, c)))

        if moved:
            self.animated_tiles = tiles_to_animate
            self.is_animating = True
            self.animation_start_time = pygame.time.get_ticks()
            self.next_grid = new_grid
            self.grid = [[0] * grid_size for _ in range(grid_size)]
        else:
            if not self.can_move():
                self.game_over = True

    def update_animation(self):
        if not self.is_animating:
            return

        now = pygame.time.get_ticks()
        elapsed = (now - self.animation_start_time) / 1000.0  # в секунди
        progress = elapsed / animation_speed

        if progress >= 1.0:
            self.is_animating = False
            self.grid = self.next_grid
            self.animated_tiles = []
            self.spawn_tile()
            if not self.can_move():
                self.game_over = True
        else:
            for tile in self.animated_tiles:
                tile.update(progress)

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

    def draw(self):
        pygame.display.set_caption(f"2048 | Score: {self.score}")
    
        self.screen.fill((187, 173, 160))
        for r in range(grid_size):
            for c in range(grid_size):
                rect = pygame.Rect(c * cell_size + 5, r * cell_size + 5, cell_size - 10, cell_size - 10)
                pygame.draw.rect(self.screen, screen_colors[0], rect, border_radius=5)

            if self.is_animating:
                for tile in self.animated_tiles:
                    r_pos, c_pos = tile.current_pos
                    rect = pygame.Rect(c_pos * cell_size + 5, r_pos * cell_size + 5, cell_size - 10, cell_size - 10)
                    self.draw_tile_rect(tile.val, rect)
            else:
                for r in range(grid_size):
                    for c in range(grid_size):
                        val = self.grid[r][c]
                        if val != 0:
                            rect = pygame.Rect(c * cell_size + 5, r * cell_size + 5, cell_size - 10, cell_size - 10)
                            self.draw_tile_rect(val, rect)
            if self.game_over:
                self.draw_game_over()

        pygame.display.flip()

    def draw_tile_rect(self, val, rect):
        color = screen_colors.get(val, (60, 58, 50))
        pygame.draw.rect(self.screen, color, rect, border_radius=5)
        text_color = (119, 110, 101) if val < 8 else (249, 246, 242)
        text = self.font.render(str(val), True, text_color)
        text_rect = text.get_rect(center=rect.center)
        self.screen.blit(text, text_rect)

    def run(self):
        running = True
        while running:
            self.clock.tick(60)
            self.update_animation()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        self.move(0)
                    if event.key == pygame.K_UP:
                        self.move(1)
                    if event.key == pygame.K_RIGHT:
                        self.move(2)
                    if event.key == pygame.K_DOWN:
                        self.move(3)

            self.draw()
                    
        pygame.quit()
                    
if __name__ == "__main__":
    game = Game2048()
    game.run()