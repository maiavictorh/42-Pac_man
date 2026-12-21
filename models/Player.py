from parser import Config


class Player:
    def __init__(self, config: Config):
        self.lives = config.lives
