from pydantic import BaseModel, Field, ValidationError
from .ParsingError import ParsingError


class Parser(BaseModel):
    def parse_config(self, config_file: str) -> None:
        try:
            with open(config_file, "r"):
                ...
        except FileNotFoundError:
            raise ParsingError("No such file")
