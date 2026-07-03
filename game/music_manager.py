import pygame
import os
from game.constants import resource_path

class MusicManager:
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        self._initialized = True
        self._mixer_initialized = False
        self._music_loaded = False
        self._music_playing = False
        self._sfx_shoot = None
    
    def _init_mixer(self):
        if self._mixer_initialized:
            return True
        
        try:
            pygame.mixer.init()
            self._mixer_initialized = True
            return True
        except Exception as e:
            print(f"Warning: Failed to initialize mixer: {e}")
            self._mixer_initialized = False
            return False
    
    def play_background_music(self):
        if not self._init_mixer():
            return
        
        if self._music_playing:
            return
        
        music_path = resource_path(os.path.join('assets', 'background.mp3'))
        
        try:
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.set_volume(0.5)
            pygame.mixer.music.play(-1)
            self._music_loaded = True
            self._music_playing = True
        except Exception as e:
            print(f"Warning: Failed to load or play background music: {e}")
            print(f"Trying path: {music_path}")
            self._music_loaded = False
            self._music_playing = False
    
    def stop_music(self):
        if self._mixer_initialized and self._music_playing:
            try:
                pygame.mixer.music.stop()
                self._music_playing = False
            except Exception as e:
                print(f"Warning: Failed to stop music: {e}")
    
    def pause_music(self):
        if self._mixer_initialized and self._music_playing:
            try:
                pygame.mixer.music.pause()
            except Exception as e:
                print(f"Warning: Failed to pause music: {e}")
    
    def resume_music(self):
        if self._mixer_initialized and self._music_loaded:
            try:
                pygame.mixer.music.unpause()
                self._music_playing = True
            except Exception as e:
                print(f"Warning: Failed to resume music: {e}")
    
    def play_shoot_sfx(self):
        if not self._init_mixer():
            return
        
        if self._sfx_shoot is None:
            sfx_path = resource_path(os.path.join('assets', 'shoot.wav'))
            try:
                self._sfx_shoot = pygame.mixer.Sound(sfx_path)
                self._sfx_shoot.set_volume(0.3)
            except Exception as e:
                print(f"Warning: Failed to load shoot sound: {e}")
                print(f"Trying path: {sfx_path}")
                self._sfx_shoot = None
                return
        
        try:
            self._sfx_shoot.play()
        except Exception as e:
            print(f"Warning: Failed to play shoot sound: {e}")


music_manager = MusicManager()