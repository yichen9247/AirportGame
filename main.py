import os
import sys
import random
import warnings
os.environ['SDL_IME_SHOW_UI'] = '0'
warnings.filterwarnings('ignore', message='pkg_resources is deprecated as an API.*', category=UserWarning)
import pygame
from game.constants import *
from game.enemy import Enemy
from game.player import Player
from game.game_ui import GameUI
from game.powerup import Powerup
from game.background import Background
from game.bomb_effect import BombEffect
from game.font_manager import font_manager
from game.music_manager import music_manager


class Game:
    def __init__(self):
        pygame.init()
        pygame.key.stop_text_input()
        font_manager.init_fonts()
        pygame.display.set_caption(GAME_TITLE)

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        music_manager.play_background_music()
        self.clock = pygame.time.Clock()

        self.background = Background()
        self.game_ui = GameUI()
        self.player = None
        self.enemies = []
        self.player_bullets = []
        self.enemy_bullets = []
        self.powerups = []
        self.bomb_effects = []

        self.last_enemy_spawn_small = 0
        self.last_enemy_spawn_medium = 0
        self.last_enemy_spawn_large = 0
        self.last_bomb_time = 0

        self.running = True

    def init_game(self):
        self.player = Player()
        self.enemies = []
        self.player_bullets = []
        self.enemy_bullets = []
        self.powerups = []
        self.bomb_effects = []

        self.last_enemy_spawn_small = pygame.time.get_ticks()
        self.last_enemy_spawn_medium = pygame.time.get_ticks()
        self.last_enemy_spawn_large = pygame.time.get_ticks()

        self.game_ui.set_score(0)
        self.game_ui.set_lives(self.player.lives)
        self.game_ui.set_game_state('playing')

    def spawn_enemies(self):
        current_time = pygame.time.get_ticks()

        if current_time - self.last_enemy_spawn_small >= ENEMY_SPAWN_INTERVAL_SMALL:
            self.enemies.append(Enemy('small'))
            self.last_enemy_spawn_small = current_time

        if current_time - self.last_enemy_spawn_medium >= ENEMY_SPAWN_INTERVAL_MEDIUM:
            self.enemies.append(Enemy('medium'))
            self.last_enemy_spawn_medium = current_time

        if current_time - self.last_enemy_spawn_large >= ENEMY_SPAWN_INTERVAL_LARGE:
            self.enemies.append(Enemy('large'))
            self.last_enemy_spawn_large = current_time

    def use_bomb(self):
        for enemy in self.enemies:
            self.player.add_score(enemy.score)

        self.game_ui.set_score(self.player.score)
        self.enemies = []
        self.enemy_bullets = []

        self.bomb_effects.append(BombEffect())

    def spawn_powerup(self, x, y):
        if random.random() < POWERUP_DROP_RATE:
            powerup_type = random.choice(['bomb', 'life'])
            self.powerups.append(Powerup(x, y, powerup_type))

    def handle_input(self):
        pygame.event.pump()

        # 每帧都阻止 IME，防止输入法自动恢复
        pygame.key.stop_text_input()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # 直接丢弃 IME 相关的所有事件，防止触发系统打字候选框
            elif event.type in (pygame.TEXTEDITING, pygame.TEXTINPUT):
                pass

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_ui.game_state == 'playing':
                        self.game_ui.set_game_state('pause')
                        music_manager.pause_music()
                    elif self.game_ui.game_state == 'pause':
                        self.game_ui.set_game_state('playing')
                        music_manager.resume_music()

                elif event.key == pygame.K_1:
                    if self.player:
                        self.player.set_skin('blue')
                elif event.key == pygame.K_2:
                    if self.player:
                        self.player.set_skin('red')
                elif event.key == pygame.K_3:
                    if self.player:
                        self.player.set_skin('green')
                elif event.key == pygame.K_4:
                    if self.player:
                        self.player.set_skin('purple')
                elif event.key == pygame.K_5:
                    if self.player:
                        self.player.set_skin('orange')

                elif event.key == pygame.K_TAB:
                    if self.player:
                        next_skin = self.player.get_next_skin()
                        self.player.set_skin(next_skin)
                
                elif event.key == pygame.K_b:
                    if self.player and self.game_ui.game_state == 'playing':
                        if self.player.bombs > 0:
                            self.player.bombs -= 1
                            for enemy in self.enemies:
                                self.player.add_score(enemy.score)
                            self.game_ui.set_score(self.player.score)
                            self.enemies = []
                            self.enemy_bullets = []
                            from game.bomb_effect import BombEffect
                            self.bomb_effects.append(BombEffect())

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                buttons = None

                if self.game_ui.game_state == 'menu':
                    buttons = self.game_ui.draw_menu(self.screen)
                elif self.game_ui.game_state == 'game_over':
                    buttons = self.game_ui.draw_game_over(self.screen)
                elif self.game_ui.game_state == 'pause':
                    buttons = self.game_ui.draw_pause(self.screen)

                if buttons:
                    if 'start' in buttons and buttons['start'].collidepoint(mouse_pos):
                        self.init_game()
                    elif 'restart' in buttons and buttons['restart'].collidepoint(mouse_pos):
                        self.init_game()
                    elif 'resume' in buttons and buttons['resume'].collidepoint(mouse_pos):
                        self.game_ui.set_game_state('playing')
                        music_manager.resume_music()
                    elif 'quit' in buttons and buttons['quit'].collidepoint(mouse_pos):
                        music_manager.stop_music()
                        self.running = False

        keys = pygame.key.get_pressed()

        if self.player and self.game_ui.game_state == 'playing':
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.player.move_left()
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.player.move_right()
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.player.move_up()
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.player.move_down()
            if keys[pygame.K_SPACE]:
                bullet = self.player.fire()
                if bullet:
                    self.player_bullets.append(bullet)
            
            if keys[pygame.K_b]:
                if self.player.bombs > 0:
                    current_time = pygame.time.get_ticks()
                    if current_time - self.last_bomb_time > 500:
                        self.player.bombs -= 1
                        for enemy in self.enemies:
                            self.player.add_score(enemy.score)
                        self.game_ui.set_score(self.player.score)
                        self.enemies = []
                        self.enemy_bullets = []
                        from game.bomb_effect import BombEffect
                        self.bomb_effects.append(BombEffect())
                        self.last_bomb_time = current_time

    def update(self):
        self.background.update()

        if self.game_ui.game_state != 'playing':
            return

        self.spawn_enemies()

        for bullet in self.player_bullets:
            bullet.update()

        self.player_bullets = [b for b in self.player_bullets if not b.is_off_screen()]

        for enemy in self.enemies:
            enemy.update()

            bullet = enemy.fire()
            if bullet:
                self.enemy_bullets.append(bullet)

        self.enemies = [e for e in self.enemies if not e.is_off_screen()]

        for bullet in self.enemy_bullets:
            bullet.update()

        self.enemy_bullets = [b for b in self.enemy_bullets if not b.is_off_screen()]

        for powerup in self.powerups:
            powerup.update()

        self.powerups = [p for p in self.powerups if not p.is_off_screen()]

        self.bomb_effects = [e for e in self.bomb_effects if not e.is_finished()]

        self.check_collisions()
        self.check_powerup_collisions()

        if self.player.lives <= 0:
            self.game_ui.set_game_state('game_over')

    def check_collisions(self):
        player_rect = self.player.get_rect()

        for bullet in self.enemy_bullets:
            if bullet.get_rect().colliderect(player_rect):
                self.player.take_damage()
                self.game_ui.set_lives(self.player.lives)
                self.enemy_bullets.remove(bullet)
                break

        for enemy in self.enemies:
            if enemy.get_rect().colliderect(player_rect):
                self.player.take_damage()
                self.game_ui.set_lives(self.player.lives)
                self.enemies.remove(enemy)
                break

        for bullet in self.player_bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.get_rect().colliderect(enemy.get_rect()):
                    if enemy.take_damage():
                        self.player.add_score(enemy.score)
                        self.game_ui.set_score(self.player.score)
                        self.spawn_powerup(enemy.x + enemy.width // 2 - 15, enemy.y + enemy.height // 2)
                        self.enemies.remove(enemy)
                    self.player_bullets.remove(bullet)
                    break

    def check_powerup_collisions(self):
        player_rect = self.player.get_rect()

        for powerup in self.powerups[:]:
            if powerup.get_rect().colliderect(player_rect):
                if powerup.type == 'bomb':
                    self.player.add_bomb()
                elif powerup.type == 'life':
                    self.player.add_life()
                    self.game_ui.set_lives(self.player.lives)

                self.powerups.remove(powerup)

    def draw(self):
        self.background.draw(self.screen)

        for bullet in self.player_bullets:
            bullet.draw(self.screen)

        for bullet in self.enemy_bullets:
            bullet.draw(self.screen)

        for enemy in self.enemies:
            enemy.draw(self.screen)

        for powerup in self.powerups:
            powerup.draw(self.screen)

        if self.player:
            self.player.draw(self.screen)

        self.game_ui.draw(self.screen)

        if self.game_ui.game_state == 'playing':
            skin_name = self.player.skin['name']
            skin_text = font_manager.render_text(f"皮肤: {skin_name}", COLOR_WHITE, 24)
            skin_rect = skin_text.get_rect()
            skin_rect.centerx = SCREEN_WIDTH // 2
            skin_rect.top = 10
            self.screen.blit(skin_text, skin_rect)

            bomb_text = font_manager.render_text(f"炸弹: {self.player.bombs}", COLOR_YELLOW, 24)
            bomb_rect = bomb_text.get_rect()
            bomb_rect.centerx = SCREEN_WIDTH // 2
            bomb_rect.top = 60
            self.screen.blit(bomb_text, bomb_rect)

        for effect in self.bomb_effects:
            effect.draw(self.screen)

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == '__main__':
    game = Game()
    game.run()
