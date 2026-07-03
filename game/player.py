import pygame
from game.constants import *
from game.skins import SKINS, SKIN_KEYS
from game.music_manager import music_manager


class Player:
    def __init__(self, skin_key='blue'):
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.x = (SCREEN_WIDTH - self.width) // 2
        self.y = SCREEN_HEIGHT - self.height - 20
        self.speed = PLAYER_SPEED
        self.lives = INITIAL_LIVES
        self.score = 0
        self.bombs = INITIAL_BOMBS
        self.last_fire_time = 0
        
        self.skin_key = skin_key
        self.skin = SKINS.get(skin_key, SKINS['blue'])
        self.surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_plane()
    
    def set_skin(self, skin_key):
        if skin_key in SKINS:
            self.skin_key = skin_key
            self.skin = SKINS[skin_key]
            self._draw_plane()
    
    def get_next_skin(self):
        current_index = SKIN_KEYS.index(self.skin_key)
        next_index = (current_index + 1) % len(SKIN_KEYS)
        return SKIN_KEYS[next_index]
    
    def get_prev_skin(self):
        current_index = SKIN_KEYS.index(self.skin_key)
        prev_index = (current_index - 1) % len(SKIN_KEYS)
        return SKIN_KEYS[prev_index]
    
    def _draw_plane(self):
        self.surface.fill((0, 0, 0, 0))
        
        primary = self.skin['primary_color']
        secondary = self.skin['secondary_color']
        accent = self.skin['accent_color']
        
        pygame.draw.polygon(
            self.surface, primary,
            [
                (self.width // 2, 0),
                (self.width, self.height),
                (self.width // 2, self.height * 0.7),
                (0, self.height)
            ]
        )
        
        pygame.draw.polygon(
            self.surface, secondary,
            [
                (self.width // 2, self.height * 0.3),
                (self.width * 0.7, self.height),
                (self.width // 2, self.height * 0.8),
                (self.width * 0.3, self.height)
            ]
        )
        
        pygame.draw.circle(self.surface, accent, (self.width // 2, self.height // 2), 5)
    
    def move_left(self):
        self.x = max(0, self.x - self.speed)
    
    def move_right(self):
        self.x = min(SCREEN_WIDTH - self.width, self.x + self.speed)
    
    def move_up(self):
        self.y = max(0, self.y - self.speed)
    
    def move_down(self):
        self.y = min(SCREEN_HEIGHT - self.height, self.y + self.speed)
    
    def fire(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_fire_time >= PLAYER_FIRE_INTERVAL:
            self.last_fire_time = current_time
            bullet_x = self.x + self.width // 2 - BULLET_WIDTH // 2
            bullet_y = self.y
            music_manager.play_shoot_sfx()
            return PlayerBullet(bullet_x, bullet_y, self.skin['bullet_color'])
        return None
    
    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def take_damage(self):
        self.lives -= 1
    
    def add_score(self, points):
        self.score += points
    
    def add_life(self):
        if self.lives < MAX_LIVES:
            self.lives += 1
    
    def add_bomb(self):
        if self.bombs < MAX_BOMBS:
            self.bombs += 1
    
    def use_bomb(self):
        if self.bombs > 0:
            self.bombs -= 1
            return True
        return False


class PlayerBullet:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.width = BULLET_WIDTH
        self.height = BULLET_HEIGHT
        self.speed = PLAYER_BULLET_SPEED
        self.damage = BULLET_PLAYER_DAMAGE
        self.color = color
        
        self.surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_bullet()
    
    def _draw_bullet(self):
        pygame.draw.rect(self.surface, self.color, (0, 0, self.width, self.height))
        
        r, g, b = self.color
        glow = pygame.Surface((self.width + 4, self.height + 4), pygame.SRCALPHA)
        pygame.draw.rect(glow, (r, g, b, 100), (2, 2, self.width, self.height))
        self.surface.blit(glow, (-2, -2))
    
    def update(self):
        self.y -= self.speed
    
    def is_off_screen(self):
        return self.y + self.height < 0
    
    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)