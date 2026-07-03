import pygame
from game.constants import SCREEN_WIDTH, SCREEN_HEIGHT, POWERUP_SPEED, POWERUP_SIZE, COLOR_YELLOW, COLOR_GREEN, COLOR_BLUE


class Powerup:
    def __init__(self, x, y, powerup_type):
        self.x = x
        self.y = y
        self.width = POWERUP_SIZE
        self.height = POWERUP_SIZE
        self.speed = POWERUP_SPEED
        self.type = powerup_type
        
        self.surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_powerup()
    
    def _draw_powerup(self):
        self.surface.fill((0, 0, 0, 0))
        
        if self.type == 'bomb':
            color = COLOR_YELLOW
            icon = 'B'
        elif self.type == 'life':
            color = COLOR_GREEN
            icon = '+'
        else:
            color = COLOR_BLUE
            icon = 'S'
        
        pygame.draw.circle(self.surface, color, (self.width // 2, self.height // 2), self.width // 2)
        
        pygame.draw.circle(self.surface, (255, 255, 255), 
                          (self.width // 2, self.height // 2), self.width // 2, 2)
        
        font = pygame.font.Font(None, 20)
        text = font.render(icon, True, (0, 0, 0))
        text_rect = text.get_rect(center=(self.width // 2, self.height // 2))
        self.surface.blit(text, text_rect)
    
    def update(self):
        self.y += self.speed
    
    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT
    
    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)