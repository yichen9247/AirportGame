import pygame
from game.font_manager import font_manager
from game.constants import *
from game.background import Background


class GameUI:
    def __init__(self):
        self.score = 0
        self.lives = INITIAL_LIVES
        self.game_state = 'menu'
        self.background = Background()
    
    def set_score(self, score):
        self.score = score
    
    def set_lives(self, lives):
        self.lives = lives
    
    def set_game_state(self, state):
        self.game_state = state
    
    def draw_menu(self, screen):
        self.background.draw(screen)
        
        title_surface = font_manager.render_text(GAME_TITLE, COLOR_YELLOW, 48)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 5))
        screen.blit(title_surface, title_rect)
        
        start_surface = font_manager.render_text(START_TEXT, COLOR_WHITE, 32)
        start_rect = start_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(start_surface, start_rect)
        
        quit_surface = font_manager.render_text(QUIT_TEXT, COLOR_GRAY, 28)
        quit_rect = quit_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        screen.blit(quit_surface, quit_rect)
        
        instructions = [
            "移动: 方向键 / WASD",
            "射击: 空格键",
            "炸弹: B",
            "暂停: ESC",
            "切换皮肤: TAB / 1-5"
        ]
        
        y_offset = SCREEN_HEIGHT // 2 + 120
        for i, text in enumerate(instructions):
            text_surface = font_manager.render_text(text, COLOR_GRAY, 18)
            text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset + i * 25))
            screen.blit(text_surface, text_rect)
        
        return {
            'start': start_rect,
            'quit': quit_rect
        }
    
    def draw_game_over(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        
        game_over_surface = font_manager.render_text(GAME_OVER_TEXT, COLOR_RED, 48)
        game_over_rect = game_over_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(game_over_surface, game_over_rect)
        
        score_text = f"{SCORE_TEXT}{self.score}"
        score_surface = font_manager.render_text(score_text, COLOR_YELLOW, 32)
        score_rect = score_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(score_surface, score_rect)
        
        restart_surface = font_manager.render_text(RESTART_TEXT, COLOR_WHITE, 32)
        restart_rect = restart_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        screen.blit(restart_surface, restart_rect)
        
        quit_surface = font_manager.render_text(QUIT_TEXT, COLOR_GRAY, 28)
        quit_rect = quit_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))
        screen.blit(quit_surface, quit_rect)
        
        return {
            'restart': restart_rect,
            'quit': quit_rect
        }
    
    def draw_pause(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))
        screen.blit(overlay, (0, 0))
        
        pause_surface = font_manager.render_text(PAUSE_TEXT, COLOR_YELLOW, 48)
        pause_rect = pause_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(pause_surface, pause_rect)
        
        resume_surface = font_manager.render_text(RESUME_TEXT, COLOR_WHITE, 32)
        resume_rect = resume_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(resume_surface, resume_rect)
        
        quit_surface = font_manager.render_text(QUIT_TEXT, COLOR_GRAY, 28)
        quit_rect = quit_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        screen.blit(quit_surface, quit_rect)
        
        return {
            'resume': resume_rect,
            'quit': quit_rect
        }
    
    def draw_hud(self, screen):
        score_text = f"{SCORE_TEXT}{self.score}"
        score_surface = font_manager.render_text(score_text, COLOR_WHITE, 24)
        screen.blit(score_surface, (10, 10))
        
        lives_text = f"{LIVES_TEXT}{self.lives}"
        lives_surface = font_manager.render_text(lives_text, COLOR_RED, 24)
        lives_rect = lives_surface.get_rect()
        lives_rect.right = SCREEN_WIDTH - 10
        lives_rect.top = 10
        screen.blit(lives_surface, lives_rect)
    
    def draw(self, screen):
        if self.game_state == 'menu':
            return self.draw_menu(screen)
        elif self.game_state == 'game_over':
            return self.draw_game_over(screen)
        elif self.game_state == 'pause':
            return self.draw_pause(screen)
        else:
            self.draw_hud(screen)
            return None