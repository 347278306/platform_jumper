import pygame
import logging
from pathlib import Path


class AudioManager:
    """音频管理器 - 处理游戏中的所有音效和背景音乐"""

    def __init__(self):
        """初始化音频管理器"""
        pygame.mixer.init()

        # 音量设置 (0.0-1.0)
        self.sfx_volume = 0.7
        self.music_volume = 0.5

        # 当前播放的背景音乐
        self.current_music = None

        # 获取项目根目录（音频文件在platform_jumper/sounds/）
        self.project_root = Path(__file__).parent

        # 加载所有音效
        self.sounds = {}
        self.load_sounds()

        logging.info("音频管理器初始化完成")

    def load_sounds(self):
        """加载所有音效文件"""
        sound_files = {
            "jump": "sounds/sfx/jump.wav",
            "coin": "sounds/sfx/coin.wav",
            "hurt": "sounds/sfx/hurt.wav",
            "enemy_die": "sounds/sfx/enemy_die.wav",
            "level_complete": "sounds/sfx/level_complete.wav",
            "button_click": "sounds/sfx/button_click.wav",
        }

        for name, path in sound_files.items():
            full_path = self.project_root / path
            if full_path.exists():
                try:
                    self.sounds[name] = pygame.mixer.Sound(str(full_path))
                    self.sounds[name].set_volume(self.sfx_volume)
                    logging.debug(f"加载音效: {name} ({full_path})")
                except pygame.error as e:
                    logging.warning(f"无法加载音效 {name}: {e}")
            else:
                logging.warning(f"音效文件不存在: {full_path}")

    def play_sound(self, sound_name):
        """播放音效"""
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
                logging.debug(f"播放音效: {sound_name}")
            except pygame.error as e:
                logging.warning(f"播放音效失败 {sound_name}: {e}")
        else:
            logging.warning(f"音效不存在: {sound_name}")

    def play_music(self, music_name, loop=True):
        """播放背景音乐"""
        music_files = {
            "menu": "sounds/music/menu.ogg",
            "level1": "sounds/music/level1.ogg",
            "level2": "sounds/music/level2.ogg",
            "level3": "sounds/music/level3.ogg",
            "victory": "sounds/music/victory.ogg",
            "gameover": "sounds/music/gameover.ogg",
        }

        if music_name in music_files:
            music_path = self.project_root / music_files[music_name]
            if not music_path.exists():
                logging.warning(f"音乐文件不存在: {music_path}")
                return

            try:
                pygame.mixer.music.load(str(music_path))
                pygame.mixer.music.set_volume(self.music_volume)
                pygame.mixer.music.play(-1 if loop else 0)
                self.current_music = music_name
                logging.info(f"播放背景音乐: {music_name}")
            except (pygame.error, Exception) as e:
                logging.warning(
                    f"播放音乐失败 {music_name}: {e}. 背景音乐将不可用，但音效仍可正常工作。"
                )
                self.current_music = None
        else:
            logging.warning(f"未知音乐名称: {music_name}")

    def stop_music(self):
        """停止背景音乐"""
        pygame.mixer.music.stop()
        self.current_music = None
        logging.debug("停止背景音乐")

    def set_sfx_volume(self, volume):
        """设置音效音量 (0.0-1.0)"""
        self.sfx_volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sfx_volume)
        logging.info(f"音效音量设置为: {self.sfx_volume}")

    def set_music_volume(self, volume):
        """设置音乐音量 (0.0-1.0)"""
        self.music_volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.music_volume)
        logging.info(f"音乐音量设置为: {self.music_volume}")

    def toggle_mute(self):
        """切换静音状态"""
        if self.sfx_volume > 0 or self.music_volume > 0:
            self.set_sfx_volume(0.0)
            self.set_music_volume(0.0)
            logging.info("音频已静音")
        else:
            self.set_sfx_volume(0.7)
            self.set_music_volume(0.5)
            logging.info("音频已取消静音")

    def get_current_music(self):
        """获取当前播放的音乐名称"""
        return self.current_music
