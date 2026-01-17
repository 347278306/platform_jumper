import pygame
import logging
import sys
from constants import *
from player import Player
from level import get_level
from audio_manager import AudioManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)


class Game:
    def __init__(self, debug=False):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("平台跳跃游戏")
        self.clock = pygame.time.Clock()

        available_fonts = pygame.font.get_fonts()
        chinese_font = None
        for font_name in ["microsoftyahei", "simhei", "dengxian", "kaiti"]:
            if font_name in available_fonts:
                chinese_font = font_name
                break

        if chinese_font:
            self.font = pygame.font.SysFont(chinese_font, 28)
            self.large_font = pygame.font.SysFont(chinese_font, 56)
        else:
            self.font = pygame.font.Font(None, 28)
            self.large_font = pygame.font.Font(None, 56)

        self.debug = debug
        if self.debug:
            logging.getLogger().setLevel(logging.DEBUG)
            logging.info("调试模式已启用")

        # 初始化音频管理器
        self.audio_manager = AudioManager()

        self.game_state = "start"
        self.current_level = 1
        self.lives = MAX_LIVES
        self.score = 0
        self.total_coins = 0

        self.init_game_objects()

        # 暂时跳过背景音乐（文件不可用）
        self.audio_manager.play_music("menu")

        logging.info("游戏初始化完成")

    def init_game_objects(self):
        level_data = get_level(self.current_level)
        if level_data:
            self.platforms = level_data["platforms"]
            self.coins = level_data["coins"]
            self.enemies = level_data["enemies"]
            self.gate = level_data["gate"]
            self.player = Player(*level_data["player_start"])
            self.total_coins = len([c for c in self.coins])
            logging.info(
                f"初始化关卡 {self.current_level} - 金币: {self.total_coins}, 敌人: {len(self.enemies)}"
            )
        else:
            self.game_state = "victory"
            logging.info("所有关卡完成！游戏胜利")

    def reset_level(self):
        level_data = get_level(self.current_level)
        if level_data:
            self.platforms = level_data["platforms"]
            self.coins = level_data["coins"]
            self.enemies = level_data["enemies"]
            self.gate = level_data["gate"]
            self.player = Player(*level_data["player_start"])

    def reset_game(self):
        self.current_level = 1
        self.lives = MAX_LIVES
        self.score = 0
        self.init_game_objects()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if self.game_state == "start":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                        self.reset_game()
                        self.game_state = "playing"
                        # 暂时跳过关卡音乐
                        self.audio_manager.play_music(f"level{self.current_level}")
                        logging.info("游戏开始")
                elif self.game_state == "playing":
                    if event.key == pygame.K_ESCAPE:
                        self.game_state = "start"
                        logging.info("返回主菜单")
                elif self.game_state == "victory":
                    if event.key in (pygame.K_r, pygame.K_RETURN):
                        self.reset_game()
                        self.game_state = "playing"
                    elif event.key == pygame.K_q:
                        return False
                elif self.game_state == "gameover":
                    if event.key in (pygame.K_r, pygame.K_RETURN):
                        self.reset_game()
                        self.game_state = "playing"
                    elif event.key == pygame.K_m:
                        self.game_state = "start"
                    elif event.key == pygame.K_q:
                        return False

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                center_x = SCREEN_WIDTH // 2
                center_y = SCREEN_HEIGHT // 2

                if self.game_state == "start":
                    start_btn = pygame.Rect(center_x - 100, center_y + 50, 200, 50)
                    if start_btn.collidepoint(mouse_pos):
                        self.audio_manager.play_sound("button_click")
                        self.reset_game()
                        self.game_state = "playing"
                        self.audio_manager.play_music(f"level{self.current_level}")
                elif self.game_state == "victory":
                    restart_btn = pygame.Rect(center_x - 100, center_y + 60, 200, 45)
                    quit_btn = pygame.Rect(center_x - 100, center_y + 115, 200, 45)
                    if restart_btn.collidepoint(mouse_pos):
                        self.audio_manager.play_sound("button_click")
                        self.reset_game()
                        self.game_state = "playing"
                        self.audio_manager.play_music(f"level{self.current_level}")
                    elif quit_btn.collidepoint(mouse_pos):
                        self.audio_manager.play_sound("button_click")
                        pygame.quit()
                        exit()
                elif self.game_state == "gameover":
                    self.handle_gameover_click(mouse_pos)

        return True

    def check_menu_buttons(self, pos):
        return False

    def update(self):
        if self.game_state == "playing":
            jumped = self.player.move(self.platforms)
            if jumped:
                self.audio_manager.play_sound("jump")
            self.player.apply_gravity()
            self.player.check_vertical_collision(self.platforms)

            if self.debug:
                logging.debug(
                    f"玩家位置: ({self.player.rect.x}, {self.player.rect.y}), 速度: ({self.player.velocity_x}, {self.player.velocity_y})"
                )

            for enemy in self.enemies:
                enemy.update()

            for coin in self.coins:
                if coin.check_collision(self.player):
                    self.score += COIN_SCORE
                    self.audio_manager.play_sound("coin")
                    remaining_coins = len([c for c in self.coins if not c.collected])
                    logging.info(
                        f"收集金币！分数: {self.score}，剩余金币: {remaining_coins}"
                    )

            if self.player.check_enemy_collision(self.enemies):
                self.audio_manager.play_sound("hurt")
                self.lives -= 1
                if self.lives > 0:
                    self.reset_level()
                    logging.warning(f"碰到敌人！剩余生命: {self.lives}")
                else:
                    self.game_state = "gameover"
                    logging.error("生命耗尽，游戏结束")

            if self.player.check_fall_off_screen():
                self.audio_manager.play_sound("hurt")
                self.lives -= 1
                if self.lives > 0:
                    self.reset_level()
                    logging.warning(f"掉出屏幕！剩余生命: {self.lives}")
                else:
                    self.game_state = "gameover"
                    logging.error("生命耗尽，游戏结束")

            if self.gate.check_collision(self.player):
                self.audio_manager.play_sound("level_complete")
                if self.current_level < 3:
                    self.current_level += 1
                    # 切换到下一关的音乐
                    self.audio_manager.play_music(f"level{self.current_level}")
                    logging.info(
                        f"关卡 {self.current_level - 1} 完成！进入关卡 {self.current_level}"
                    )
                    self.init_game_objects()
                else:
                    self.game_state = "victory"
                    self.audio_manager.play_music("victory")
                    logging.info(f"🎉 恭喜通关！最终得分: {self.score}")

    def draw_start_screen(self):
        self.screen.fill(DARK_GRAY)
        title = self.large_font.render("平台跳跃游戏", True, WHITE)
        subtitle = self.font.render("点击下方按钮开始游戏", True, YELLOW)

        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        subtitle_rect = subtitle.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20)
        )

        self.screen.blit(title, title_rect)
        self.screen.blit(subtitle, subtitle_rect)

        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2 + 50

        start_btn = pygame.Rect(center_x - 100, center_y, 200, 50)

        pygame.draw.rect(self.screen, GREEN, start_btn)
        pygame.draw.rect(self.screen, BLACK, start_btn, 2)
        start_text = self.font.render("开始游戏", True, BLACK)
        start_text_rect = start_text.get_rect(center=start_btn.center)
        self.screen.blit(start_text, start_text_rect)

        controls = self.font.render(
            "← → 移动 | 空格 跳跃 | ESC 返回主菜单", True, LIGHT_GRAY
        )
        controls_rect = controls.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50)
        )
        self.screen.blit(controls, controls_rect)

        credits = self.font.render("Music: patrickdearteaga.com", True, DARK_GRAY)
        credits_rect = credits.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 20))
        self.screen.blit(credits, credits_rect)

    def draw_victory_screen(self):
        self.screen.fill(DARK_GRAY)
        title = self.large_font.render("恭喜通关！", True, YELLOW)
        score_text = self.font.render(f"最终得分: {self.score}", True, WHITE)

        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

        self.screen.blit(title, title_rect)
        self.screen.blit(score_text, score_rect)

        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2 + 60

        restart_btn = pygame.Rect(center_x - 100, center_y, 200, 45)
        quit_btn = pygame.Rect(center_x - 100, center_y + 55, 200, 45)

        pygame.draw.rect(self.screen, GREEN, restart_btn)
        pygame.draw.rect(self.screen, BLACK, restart_btn, 2)
        restart_text = self.font.render("再玩一次", True, BLACK)
        restart_text_rect = restart_text.get_rect(center=restart_btn.center)
        self.screen.blit(restart_text, restart_text_rect)

        pygame.draw.rect(self.screen, RED, quit_btn)
        pygame.draw.rect(self.screen, BLACK, quit_btn, 2)
        quit_text = self.font.render("退出游戏", True, WHITE)
        quit_text_rect = quit_text.get_rect(center=quit_btn.center)
        self.screen.blit(quit_text, quit_text_rect)

    def draw_gameover_screen(self):
        self.screen.fill(DARK_GRAY)
        title = self.large_font.render("游戏结束", True, RED)
        score_text = self.font.render(f"最终得分: {self.score}", True, WHITE)
        level_text = self.font.render(f"到达关卡: {self.current_level}", True, WHITE)

        title_rect = title.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100)
        )
        score_rect = score_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30)
        )
        level_rect = level_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10)
        )

        self.screen.blit(title, title_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(level_text, level_rect)

        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2

        restart_btn = pygame.Rect(center_x - 100, center_y + 50, 200, 45)
        menu_btn = pygame.Rect(center_x - 100, center_y + 100, 200, 45)
        quit_btn = pygame.Rect(center_x - 100, center_y + 150, 200, 45)

        pygame.draw.rect(self.screen, GREEN, restart_btn)
        pygame.draw.rect(self.screen, BLACK, restart_btn, 2)
        restart_text = self.font.render("重新开始", True, BLACK)
        restart_text_rect = restart_text.get_rect(center=restart_btn.center)
        self.screen.blit(restart_text, restart_text_rect)

        pygame.draw.rect(self.screen, BLUE, menu_btn)
        pygame.draw.rect(self.screen, BLACK, menu_btn, 2)
        menu_text = self.font.render("返回主菜单", True, WHITE)
        menu_text_rect = menu_text.get_rect(center=menu_btn.center)
        self.screen.blit(menu_text, menu_text_rect)

        pygame.draw.rect(self.screen, RED, quit_btn)
        pygame.draw.rect(self.screen, BLACK, quit_btn, 2)
        quit_text = self.font.render("退出游戏", True, WHITE)
        quit_text_rect = quit_text.get_rect(center=quit_btn.center)
        self.screen.blit(quit_text, quit_text_rect)

    def draw_game(self):
        self.screen.fill(DARK_GRAY)

        for platform in self.platforms:
            platform.draw(self.screen)

        for coin in self.coins:
            coin.draw(self.screen)

        for enemy in self.enemies:
            enemy.draw(self.screen)

        self.gate.draw(self.screen)
        self.player.draw(self.screen)

        lives_text = self.font.render(f"生命: {self.lives}", True, RED)
        score_text = self.font.render(f"分数: {self.score}", True, YELLOW)
        level_text = self.font.render(f"关卡: {self.current_level}/3", True, BLUE)

        self.screen.blit(lives_text, (20, 20))
        self.screen.blit(score_text, (20, 55))
        self.screen.blit(level_text, (20, 90))

    def draw(self):
        if self.game_state == "start":
            self.draw_start_screen()
        elif self.game_state == "playing":
            self.draw_game()
        elif self.game_state == "victory":
            self.draw_victory_screen()
        elif self.game_state == "gameover":
            self.draw_gameover_screen()

        pygame.display.flip()

    def handle_gameover_click(self, pos):
        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2

        restart_btn = pygame.Rect(center_x - 100, center_y + 50, 200, 45)
        menu_btn = pygame.Rect(center_x - 100, center_y + 100, 200, 45)
        quit_btn = pygame.Rect(center_x - 100, center_y + 150, 200, 45)

        if restart_btn.collidepoint(pos):
            self.audio_manager.play_sound("button_click")
            self.reset_game()
            self.game_state = "playing"
            self.audio_manager.play_music(f"level{self.current_level}")
        elif menu_btn.collidepoint(pos):
            self.audio_manager.play_sound("button_click")
            self.game_state = "start"
            self.audio_manager.play_music("menu")
        elif quit_btn.collidepoint(pos):
            self.audio_manager.play_sound("button_click")
            pygame.quit()
            exit()

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
