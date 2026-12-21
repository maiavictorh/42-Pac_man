from .Player import Player
from .Ghost import Ghost
from parser import Config


class Level:
    def __init__(self, config: Config) -> None:
        self.id = 0
        self.width = config.width
        self.height = 15
        self.player = Player(config)
        self.ghosts: list[Ghost] = []
        self.max_time = config.level_max_time
        self.pacgums = config.pacgums
        self.points_per_ghost = config.points_per_ghost
        self.points_per_pacgum = config.points_per_pacgum
        self.points_per_super_pacgum = config.points_per_super_pacgum
        self.highscore: dict[str, int] = {}
