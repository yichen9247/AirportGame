import pygame
import os
import sys

class FontManager:
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        self._initialized = True
        
        self.font_cn = None
        self.font_en = None
        self.font_path_cn = None
        self._fonts_loaded = False
    
    def init_fonts(self):
        if self._fonts_loaded:
            return
        
        try:
            self._load_fonts()
            self._fonts_loaded = True
        except Exception as e:
            print(f"Warning: Failed to load fonts: {e}")
            self._fonts_loaded = False
    
    def _get_system_font_paths(self):
        font_paths = []
        
        if sys.platform == 'win32':
            font_dirs = [
                os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts'),
                os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Microsoft', 'Windows', 'Fonts')
            ]
            
            cjk_fonts = [
                'msyh.ttc',      
                'msyhbd.ttc',    
                'msyhl.ttc',     
                'simhei.ttf',    
                'simsun.ttc',    
                'simkai.ttf',    
                'simfang.ttf',   
                'simli.ttf',     
                'youyuan.ttf',   
                'stfangso.ttf',  
                'stkaiti.ttf',   
                'stsong.ttf',    
                'stxihei.ttf',   
                'stxingkai.ttf', 
                'stxinwei.ttf',  
                'stzhongsong.ttf',
                'stziti.ttf',    
                'msjh.ttc',      
                'msjhbd.ttc',    
                'msjhl.ttc',     
                'mingliu.ttc',   
                'pmingliu.ttc',  
            ]
            
            for font_dir in font_dirs:
                if os.path.exists(font_dir):
                    for font_name in cjk_fonts:
                        font_path = os.path.join(font_dir, font_name)
                        if os.path.exists(font_path):
                            font_paths.append(font_path)
        
        elif sys.platform == 'darwin':
            font_dirs = [
                '/System/Library/Fonts',
                '/Library/Fonts',
                os.path.expanduser('~/Library/Fonts')
            ]
            cjk_fonts = [
                'PingFang.ttc',
                'Hiragino Sans GB.ttc',
                'Songti.ttc',
                'Kaiti.ttc',
                'Yuanti.ttc',
                'STHeiti Medium.ttc',
                'STSong.ttf',
                'STKaiti.ttf',
                'STFangsong.ttf',
                'STXihei.ttf',
            ]
            for font_dir in font_dirs:
                if os.path.exists(font_dir):
                    for font_name in cjk_fonts:
                        font_path = os.path.join(font_dir, font_name)
                        if os.path.exists(font_path):
                            font_paths.append(font_path)
        
        elif sys.platform.startswith('linux'):
            font_dirs = [
                '/usr/share/fonts',
                '/usr/local/share/fonts',
                os.path.expanduser('~/.fonts')
            ]
            cjk_fonts = [
                'NotoSansCJK-Regular.ttc',
                'NotoSansCJK-Bold.ttc',
                'NotoSerifCJK-Regular.ttc',
                'wqy-microhei.ttc',
                'wqy-zenhei.ttc',
                'wqy-microhei-lite.ttc',
                'wqy-zenhei-lite.ttc',
                'wqy-song.ttc',
                'wqy-kai.ttc',
                'uming.ttc',
                'ukai.ttc',
            ]
            for font_dir in font_dirs:
                if os.path.exists(font_dir):
                    for root, dirs, files in os.walk(font_dir):
                        for font_name in cjk_fonts:
                            font_path = os.path.join(root, font_name)
                            if os.path.exists(font_path):
                                font_paths.append(font_path)
        
        return font_paths
    
    def _load_fonts(self):
        font_paths = self._get_system_font_paths()
        
        for font_path in font_paths:
            try:
                test_font = pygame.font.Font(font_path, 24)
                test_surface = test_font.render('测试中文', True, (255, 255, 255))
                if test_surface:
                    self.font_cn = test_font
                    self.font_path_cn = font_path
                    break
            except Exception:
                continue
        
        if self.font_cn is None:
            print("Warning: No CJK font found, using default font")
            try:
                self.font_cn = pygame.font.Font(None, 24)
            except Exception:
                pass
        
        try:
            self.font_en = pygame.font.Font(None, 24)
        except Exception:
            self.font_en = self.font_cn
    
    def _ensure_loaded(self):
        if not self._fonts_loaded:
            self.init_fonts()
    
    def get_font(self, text=None, size=24, is_cn=None):
        self._ensure_loaded()
        
        if is_cn is None and text is not None:
            is_cn = self._contains_cjk(text)
        
        font = self.font_cn if is_cn else self.font_en
        
        if font is None:
            try:
                return pygame.font.Font(None, size)
            except Exception:
                return None
        
        if self.font_path_cn and (is_cn or text is not None and self._contains_cjk(text)):
            try:
                return pygame.font.Font(self.font_path_cn, size)
            except Exception:
                pass
        
        try:
            return pygame.font.Font(None, size)
        except Exception:
            return font
    
    def _contains_cjk(self, text):
        if not isinstance(text, str):
            return False
        
        for char in text:
            if '\u4e00' <= char <= '\u9fff':
                return True
            if '\u3040' <= char <= '\u30ff':
                return True
            if '\uac00' <= char <= '\ud7af':
                return True
        
        return False
    
    def render_text(self, text, color, size=24, antialias=True):
        self._ensure_loaded()
        
        is_cn = self._contains_cjk(text)
        font = self.get_font(text, size, is_cn)
        
        if font is None:
            print(f"Warning: No font available for text '{text}'")
            return pygame.Surface((100, size))
        
        try:
            return font.render(text, antialias, color)
        except Exception as e:
            print(f"Warning: Failed to render text '{text}': {e}")
            return pygame.Surface((100, size))


font_manager = FontManager()