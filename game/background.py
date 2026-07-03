import pygame
import os

from game.constants import SCREEN_WIDTH, SCREEN_HEIGHT, BG_COLOR, resource_path


class Background:
    def __init__(self):
        self.bg_image = None
        self._load_background()
    
    def _load_background(self):
        asset_path = resource_path(os.path.join('assets', 'background.png'))
        
        try:
            self.bg_image = pygame.image.load(asset_path).convert()
            self.bg_image = pygame.transform.smoothscale(self.bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        except Exception as e:
            print(f"Warning: Failed to load background image: {e}")
            print(f"Trying default path: {asset_path}")
            self.bg_image = None
    
    def update(self):
        pass
    
    def draw(self, screen):
        if self.bg_image:
            screen.blit(self.bg_image, (0, 0))
        else:
            screen.fill(BG_COLOR)