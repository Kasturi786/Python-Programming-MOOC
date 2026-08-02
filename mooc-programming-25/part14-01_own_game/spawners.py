from typing import Optional
from entities import Coin, Monster, Door


class Spawn:
    def __init__(self, spawn_interval: int = 500, min_spawn_interval: int = 300):
        self.spawn_counter = 0
        self.spawn_interval = spawn_interval
        self.min_spawn_interval = min_spawn_interval
        self.spawn_position = 0

    def update(self) -> None:
        self.spawn_counter += 1


class CoinSpawn(Spawn):
    def __init__(self):
        super().__init__(spawn_interval=1200, min_spawn_interval=600)
        self.spawn_position = 0

    def generate(self, window, image, robot, **kwargs) -> Optional[Coin]:
        if self.spawn_counter >= self.spawn_interval:
            self.spawn_interval = max(
                self.min_spawn_interval,
                self.spawn_interval - 5
            )
            self.spawn_counter = 0

            self.spawn_position = (self.spawn_position * 3 + robot.x + 150) % (window.get_width() - image.get_width())

            return self._create_object(
                self.spawn_position,
                0,
                image,
                window,
                **kwargs
            )
        return None

    def _create_object(self, x, y, image, window) -> Coin:
        return Coin(x, y, image, window)


class MonsterSpawn(Spawn):
    def __init__(self):
        super().__init__(spawn_interval=1600, min_spawn_interval=800)
        self.spawn_position = 300

    def generate(self, window, image, robot, **kwargs) -> Optional[Monster]:
        if self.spawn_counter >= self.spawn_interval:
            self.spawn_interval = max(
                self.min_spawn_interval,
                self.spawn_interval - 100
            )
            self.spawn_counter = 0

            self.spawn_position = (self.spawn_position * 2 + robot.x + 200) % (window.get_width() - image.get_width())

            return self._create_object(
                self.spawn_position,
                0,
                image,
                window,
                **kwargs
            )
        return None

    def _create_object(self, x, y, image, window) -> Monster:
        return Monster(x, y, image, window)


class DoorSpawn(Spawn):
    def __init__(self):
        super().__init__(spawn_interval=20000, min_spawn_interval=15000)
        self.spawn_position = 0

    def generate(self, window, image, robot, **kwargs) -> Optional[Door]:
        if self.spawn_counter >= self.spawn_interval:
            self.spawn_interval = max(
                self.min_spawn_interval,
                self.spawn_interval - 200
            )
            self.spawn_counter = 0

            self.spawn_position = (self.spawn_position * 2 + robot.x + 250) % (window.get_width() - image.get_width())

            return self._create_object(
                self.spawn_position,
                0,
                image,
                window,
                **kwargs
            )
        return None

    def _create_object(self, x, y, image, window) -> Door:
        return Door(x, y, image, window)
