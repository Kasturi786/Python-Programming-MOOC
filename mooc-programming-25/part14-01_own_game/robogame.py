import os
import sys
from typing import Dict, List

import pygame

from entities import Coin, Door, Monster, Robot
from spawners import CoinSpawn, DoorSpawn, MonsterSpawn
 
class RobotGame:
    def __init__(self):
        pygame.init()
        self.window_height: int = 600
        self.window_width: int = 800
        self.window: pygame.Surface = pygame.display.set_mode((self.window_width, self.window_height))
        pygame.display.set_caption("Robot Game")

        self.images: Dict[str, pygame.Surface] = {}
        self.load_images()

        robot_image = self.images["robot"]
        robot_width = robot_image.get_width()
        robot_height = robot_image.get_height()

        robot_x = max(0, min(self.window_width // 2, self.window_width - robot_width))
        robot_y = max(0, min(self.window_height - robot_height - 10, self.window_height - robot_height))

        self.robot: Robot = Robot(
            robot_x,
            robot_y,
            robot_image,
            self.window
        )
        # Debug info: print robot initial position and image size
        try:
            print(
                f"Robot image size: {self.images['robot'].get_width()}x{self.images['robot'].get_height()}, initial pos=({self.robot.x},{self.robot.y})"
            )
        except Exception:
            print("Robot created but image info unavailable.")

        self.coins: List[Coin] = []
        self.monsters: List[Monster] = []
        self.doors: List[Door] = []

        self.spawn_coins: CoinSpawn = CoinSpawn()
        self.spawn_monsters: MonsterSpawn = MonsterSpawn()
        self.spawn_doors: DoorSpawn = DoorSpawn()

        self.score: int = 0
        self.health: int = 3
        self.total_coins: int = 3
        self.total_health: int = 3
        self.font: pygame.font.Font = pygame.font.SysFont("Arial", 30)
        self.clock = pygame.time.Clock()
        self.auto_follow: bool = False

        self.main_loop()
 
    def load_images(self):
        base_dir = os.path.dirname(__file__)
        assets_dir = os.path.join(base_dir, "assets")
        for name in ["door", "coin", "robot", "monster"]:
            loaded = None
            # try assets/ first
            asset_path = os.path.join(assets_dir, f"{name}.png")
            try:
                if os.path.exists(asset_path):
                    loaded = pygame.image.load(asset_path)
                else:
                    # fallback to project root next to script
                    local_path = os.path.join(base_dir, f"{name}.png")
                    if os.path.exists(local_path):
                        loaded = pygame.image.load(local_path)
            except pygame.error:
                loaded = None

            if loaded:
                loaded = loaded.convert_alpha()
                if name == "robot" and (
                    loaded.get_width() < 16
                    or loaded.get_height() < 16
                    or not self._surface_has_visible_pixels(loaded)
                ):
                    print(
                        f"Warning: robot asset is too small or transparent; using visible placeholder."
                    )
                    loaded = None
                elif not self._surface_has_visible_pixels(loaded):
                    print(f"Warning: asset for '{name}' has no visible pixels; using placeholder.")
                    loaded = None

            if loaded:
                self.images[name] = loaded
                continue

            if name == "robot":
                print("Using robot placeholder sprite.")
            elif loaded is None:
                print(f"Warning: asset for '{name}' not found; using placeholder.")

            self.images[name] = self._create_placeholder(name)

    def _surface_has_visible_pixels(self, surface: pygame.Surface) -> bool:
        if surface.get_bitsize() < 8:
            return True
        for x in range(surface.get_width()):
            for y in range(surface.get_height()):
                if surface.get_at((x, y)).a != 0:
                    return True
        return False

    def _create_placeholder(self, name: str) -> pygame.Surface:
        placeholder = pygame.Surface((64, 64), pygame.SRCALPHA)
        color = (0, 100, 0, 255) if name == "robot" else (150, 150, 150, 255)
        placeholder.fill(color)
        try:
            font = pygame.font.SysFont("Arial", 14)
            text = font.render(name, True, (255, 255, 255))
            tx = (placeholder.get_width() - text.get_width()) // 2
            ty = (placeholder.get_height() - text.get_height()) // 2
            placeholder.blit(text, (tx, ty))
        except Exception:
            pass
        return placeholder
 
    def main_loop(self):
        while True:
            self.check_events()
            self.generate()
            self.update()
            self.draw_window()
 
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit(0)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.robot.set_movement("left", True)
                if event.key == pygame.K_RIGHT:
                    self.robot.set_movement("right", True)
                if event.key == pygame.K_f:
                    # toggle auto-follow mode
                    self.auto_follow = not getattr(self, "auto_follow", False)
                    print(f"Auto-follow {'ON' if self.auto_follow else 'OFF'}")
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.robot.set_movement("left", False)
                if event.key == pygame.K_RIGHT:
                    self.robot.set_movement("right", False)
            elif event.type == pygame.FINGERDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                if event.type == pygame.FINGERDOWN:
                    x, y = event.x * self.window_width, event.y * self.window_height
                else:
                    x, y = pygame.mouse.get_pos()
                column_width = self.window_width // 3
                if x < column_width:
                    self.robot.set_movement("left", True)
                elif x > 2 * column_width:
                    self.robot.set_movement("right", True)
            elif event.type == pygame.FINGERUP or event.type == pygame.MOUSEBUTTONUP:
                self.robot.set_movement("left", False)
                self.robot.set_movement("right", False)
 
    def generate(self):
        # Generate coins
        coin = self.spawn_coins.generate(
            self.window,
            self.images["coin"],
            robot=self.robot
        )
        if coin:
            self.coins.append(coin)
        # Generate monsters
        monster = self.spawn_monsters.generate(
            self.window,
            self.images["monster"],
            robot=self.robot
        )
        if monster:
            self.monsters.append(monster)
        # Generate doors
        door = self.spawn_doors.generate(
            self.window,
            self.images["door"],
            robot=self.robot
        )
        if door:
            self.doors.append(door)
 
    def update(self):
        self.spawn_coins.update()
        self.spawn_monsters.update()
        self.spawn_doors.update()
        # Auto-follow logic: move robot toward nearest falling coin when enabled
        if getattr(self, "auto_follow", False) and self.coins:
            # choose the coin closest to the bottom (largest y)
            target_coin = max(self.coins, key=lambda c: c.y)
            robot_center = self.robot.x + self.images["robot"].get_width() / 2
            coin_center = target_coin.x + target_coin.image.get_width() / 2
            # small deadzone to avoid jitter
            if coin_center < robot_center - 5:
                self.robot.set_movement("left", True)
                self.robot.set_movement("right", False)
            elif coin_center > robot_center + 5:
                self.robot.set_movement("right", True)
                self.robot.set_movement("left", False)
            else:
                self.robot.set_movement("left", False)
                self.robot.set_movement("right", False)
        self.robot.update()
 
        self.coins = [coin for coin in self.coins if coin.y < self.window_height]
        for coin in self.coins[:]:
            coin.update()
            if self.robot.get_rect().colliderect(coin.get_rect()):
                self.coins.remove(coin)
                self.score += 1
                print(f"Coin collected! Score: {self.score}")
                if self.score >= self.total_coins:
                    self.show_popup("You Win!")
            elif coin.y >= self.window_height:
                self.coins.remove(coin)
                self.health -= 1
                print(f"Coin missed! Health: {self.health}")
                if self.health <= 0:
                    self.show_popup("Game Over!")
 
        self.monsters = [monster for monster in self.monsters if monster.y < self.window_height]
        for monster in self.monsters[:]:
            monster.update()
            if self.robot.get_rect().colliderect(monster.get_rect()):
                self.monsters.remove(monster)
                self.health -= 1
                print(f"Monster hit! Health: {self.health}")
                if self.health <= 0:
                    self.show_popup("Game Over!")
            elif monster.y > self.window_height:
                self.monsters.remove(monster)
 
        self.doors = [door for door in self.doors if door.y < self.window_height]
        for door in self.doors[:]:
            door.update()
            if self.robot.get_rect().colliderect(door.get_rect()):
                self.doors.remove(door)
                self.health = min(self.total_health, self.health + 1)
                print(f"Health restored! Health: {self.health}")
            elif door.y > self.window_height:
                self.doors.remove(door)
 
    def draw_window(self):
        self.window.fill((255, 255, 255))
        self.draw_objects()
        coin_text = self.font.render(f"{self.score} / {self.total_coins}", True, (0, 0, 0))
        self.window.blit(self.images['coin'], (self.window.get_width() - 180, 19))
        self.window.blit(coin_text, (self.window_width - coin_text.get_width() - 20, 20))
        door_text = self.font.render(f"{self.health} / {self.total_health}", True, (0, 0, 0))
        self.window.blit(self.images['door'], (self.window.get_width() - 184, 65))
        self.window.blit(door_text, (self.window_width - door_text.get_width() - 37, 83))
        pygame.display.flip()
        self.clock.tick(60)
 
    def draw_objects(self):
        self.robot.draw(self.window)
        for coin in self.coins:
            coin.draw(self.window)
        for monster in self.monsters:
            monster.draw(self.window)
        for door in self.doors:
            door.draw(self.window)
 
    def show_popup(self, message):
        popup_font = pygame.font.SysFont('Arial', 50)
        button_font = pygame.font.SysFont('Arial', 30)
 
        popup_surface = pygame.Surface((600, 300))
        popup_surface.fill((200, 200, 200))
        popup_rect = popup_surface.get_rect(center=(self.window_width // 2, self.window_height // 2))
 
        text = popup_font.render(message, True, (0, 0, 0))
        text_rect = text.get_rect(center=(300, 100))
        popup_surface.blit(text, text_rect)
 
        quit_button_rect = pygame.Rect(120, 180, 160, 60)
        start_button_rect = pygame.Rect(320, 180, 160, 60)

        pygame.draw.rect(popup_surface, (100, 100, 100), quit_button_rect)
        pygame.draw.rect(popup_surface, (60, 140, 60), start_button_rect)

        quit_text = button_font.render("Quit", True, (255, 255, 255))
        quit_text_rect = quit_text.get_rect(center=quit_button_rect.center)
        popup_surface.blit(quit_text, quit_text_rect)

        start_text = button_font.render("Start", True, (255, 255, 255))
        start_text_rect = start_text.get_rect(center=start_button_rect.center)
        popup_surface.blit(start_text, start_text_rect)

        self.window.blit(popup_surface, popup_rect)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()
                    local_mouse_pos = (mouse_pos[0] - popup_rect.left, mouse_pos[1] - popup_rect.top)
                    if quit_button_rect.collidepoint(local_mouse_pos):
                        pygame.quit()
                        exit()
                    if start_button_rect.collidepoint(local_mouse_pos):
                        waiting = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()

        self.score = 0
        self.health = self.total_health
        self.coins.clear()
        self.monsters.clear()
        self.doors.clear()
        self.spawn_coins = CoinSpawn()
        self.spawn_monsters = MonsterSpawn()
        self.spawn_doors = DoorSpawn()
        self.robot.x = max(0, min(self.window_width // 2, self.window_width - self.images["robot"].get_width()))
        self.robot.y = max(0, min(self.window_height - self.images["robot"].get_height() - 10, self.window_height - self.images["robot"].get_height()))
        
def main() -> None:
    RobotGame()


if __name__ == "__main__":
    main()