import pygame
import random
from game.constants import *


class Enemy:
    def __init__(self, enemy_type):
        self.enemy_type = enemy_type
        
        if enemy_type == 'small':
            self.width = ENEMY_SMALL_WIDTH
            self.height = ENEMY_SMALL_HEIGHT
            self.speed = ENEMY_SMALL_SPEED
            self.score = ENEMY_SMALL_SCORE
            self.bullet_speed = ENEMY_SMALL_BULLET_SPEED
            self.color = ENEMY_SMALL_COLOR
            self.max_health = 1
        elif enemy_type == 'medium':
            self.width = ENEMY_MEDIUM_WIDTH
            self.height = ENEMY_MEDIUM_HEIGHT
            self.speed = ENEMY_MEDIUM_SPEED
            self.score = ENEMY_MEDIUM_SCORE
            self.bullet_speed = ENEMY_MEDIUM_BULLET_SPEED
            self.color = ENEMY_MEDIUM_COLOR
            self.max_health = 2
        else:
            self.width = ENEMY_LARGE_WIDTH
            self.height = ENEMY_LARGE_HEIGHT
            self.speed = ENEMY_LARGE_SPEED
            self.score = ENEMY_LARGE_SCORE
            self.bullet_speed = ENEMY_LARGE_BULLET_SPEED
            self.color = ENEMY_LARGE_COLOR
            self.max_health = 3
        
        self.health = self.max_health
        self.x = random.randint(0, SCREEN_WIDTH - self.width)
        self.y = -self.height
        
        self.move_direction = random.choice([-1, 0, 1])
        self.change_direction_time = pygame.time.get_ticks()
        
        self.last_fire_time = 0
        self.fire_interval = random.randint(1000, 3000)
        
        self.surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_plane()
    
    def _draw_plane(self):
        if self.enemy_type == 'small':
            pygame.draw.polygon(
                self.surface, self.color,
                [
                    (self.width // 2, self.height),
                    (self.width, 0),
                    (self.width // 2, self.height * 0.3),
                    (0, 0)
                ]
            )
            pygame.draw.circle(self.surface, (255, 255, 255), (self.width // 2, self.height // 2), 3)
        elif self.enemy_type == 'medium':
            pygame.draw.polygon(
                self.surface, self.color,
                [
                    (self.width // 2, self.height),
                    (self.width, self.height * 0.2),
                    (self.width * 0.7, 0),
                    (self.width * 0.3, 0),
                    (0, self.height * 0.2)
                ]
            )
            pygame.draw.circle(self.surface, (255, 255, 255), (self.width // 2, self.height // 2), 4)
        else:
            pygame.draw.polygon(
                self.surface, self.color,
                [
                    (self.width // 2, self.height),
                    (self.width, self.height * 0.3),
                    (self.width * 0.8, 0),
                    (self.width * 0.2, 0),
                    (0, self.height * 0.3)
                ]
            )
            pygame.draw.circle(self.surface, (255, 255, 255), (self.width // 2, self.height // 2), 6)
            pygame.draw.rect(self.surface, (100, 50, 0), 
                           (self.width * 0.3, self.height * 0.4, self.width * 0.4, self.height * 0.3))
    
    def update(self):
        self.y += self.speed
        
        current_time = pygame.time.get_ticks()
        if current_time - self.change_direction_time > 1000:
            self.move_direction = random.choice([-1, 0, 1])
            self.change_direction_time = current_time
        
        self.x += self.move_direction * (self.speed * 0.5)
        self.x = max(0, min(SCREEN_WIDTH - self.width, self.x))
    
    def fire(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_fire_time >= self.fire_interval:
            self.last_fire_time = current_time
            bullet_x = self.x + self.width // 2 - BULLET_WIDTH // 2
            bullet_y = self.y + self.height
            return EnemyBullet(bullet_x, bullet_y, self.bullet_speed)
        return None
    
    def take_damage(self, damage=1):
        self.health -= damage
        return self.health <= 0
    
    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT
    
    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))
        
        if self.max_health > 1:
            health_bar_width = self.width
            health_bar_height = 4
            health_ratio = self.health / self.max_health
            
            pygame.draw.rect(screen, COLOR_RED, 
                           (self.x, self.y - 8, health_bar_width, health_bar_height))
            pygame.draw.rect(screen, COLOR_GREEN, 
                           (self.x, self.y - 8, health_bar_width * health_ratio, health_bar_height))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


class EnemyBullet:
    def __init__(self, x, y, speed):
        self.x = x
        self.y = y
        self.width = BULLET_WIDTH
        self.height = BULLET_HEIGHT
        self.speed = speed
        self.damage = BULLET_ENEMY_DAMAGE
        
        self.surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_bullet()
    
    def _draw_bullet(self):
        pygame.draw.rect(self.surface, ENEMY_BULLET_COLOR, (0, 0, self.width, self.height))
        
        glow = pygame.Surface((self.width + 4, self.height + 4), pygame.SRCALPHA)
        pygame.draw.rect(glow, (255, 0, 0, 100), (2, 2, self.width, self.height))
        self.surface.blit(glow, (-2, -2))
    
    def update(self):
        self.y += self.speed
    
    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT
    
    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)