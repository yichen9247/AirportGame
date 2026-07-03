import pygame
from game.constants import SCREEN_WIDTH, SCREEN_HEIGHT, BOMB_RADIUS, BOMB_EXPLOSION_DURATION, COLOR_YELLOW, COLOR_ORANGE, COLOR_RED


class BombEffect:
    def __init__(self):
        self.start_time = pygame.time.get_ticks()
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2
        self.max_radius = BOMB_RADIUS
        self.duration = BOMB_EXPLOSION_DURATION
    
    def update(self):
        pass
    
    def is_finished(self):
        elapsed = pygame.time.get_ticks() - self.start_time
        return elapsed >= self.duration
    
    def draw(self, screen):
        elapsed = pygame.time.get_ticks() - self.start_time
        progress = elapsed / self.duration
        
        current_radius = self.max_radius * progress
        alpha = int(255 * (1 - progress))
        
        if current_radius > 0 and alpha > 0:
            for i in range(3):
                radius = current_radius * (1 - i * 0.3)
                if radius <= 0:
                    continue
                color = [COLOR_YELLOW, COLOR_ORANGE, COLOR_RED][i]
                surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(surf, (color[0], color[1], color[2], alpha // (i + 1)), 
                                 (radius, radius), radius)
                screen.blit(surf, (self.center_x - radius, self.center_y - radius))