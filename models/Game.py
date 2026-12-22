from parser import Config


class Game:
    def __init__(self, config: Config) -> None:
        self.levels = config.levels
