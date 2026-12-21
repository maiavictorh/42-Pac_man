from .Level import Level


class Highscore:
    def __init__(self, level: Level, highscore_file: str) -> None:
        self.level = level
        self.highscore_file = highscore_file
