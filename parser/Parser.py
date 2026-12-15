import json
from pydantic import BaseModel, Field, ValidationError
from .ParsingError import ParsingError


class Parser(BaseModel):
    level: list[str]
    width: int = Field(gt=3, default=20)
    height: int = Field(gt=3, default=15)
    lives: int = Field(gt=0, default=3)
    pacgums: int = Field(gt=0, default=42)
    points_per_super_pacgum: int = Field(gt=0, default=10)
    points_per_pacgum: int = Field(gt=0, default=50)
    points_per_ghost: int = Field(gt=0, default=200)
    seed: int = Field(default=42)
    level_max_time: int = Field(default=90)

    @classmethod
    def parse_config(cls, config_file: str) -> "Parser":
        try:
            if not config_file.endswith(".json"):
                raise ParsingError("Config file must be .json format")
            with open(config_file, "r") as file:
                data = json.load(file)
            return cls(**data)
        except FileNotFoundError:
            raise ParsingError("No such file")
        except ValidationError as err:
            raise ParsingError(f"Invalid JSON: {err}")
