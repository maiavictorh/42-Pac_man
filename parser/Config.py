from pydantic import BaseModel, Field


class Config(BaseModel):
    highscore_filename: str = Field(default="highscores.json")
    levels: list[dict[str, int]] = Field(min_length=10)
    width: int = Field(gt=3, default=20)
    height: int = Field(gt=3, default=15)
    lives: int = Field(gt=0, default=3)
    pacgums: int = Field(gt=0, default=42)
    points_per_super_pacgum: int = Field(gt=0, default=10)
    points_per_pacgum: int = Field(gt=0, default=50)
    points_per_ghost: int = Field(gt=0, default=200)
    seed: int = Field(default=42)
    level_max_time: int = Field(default=90)
