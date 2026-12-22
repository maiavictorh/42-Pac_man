import json
from typing import Any
from .ParsingError import ParsingError


class Parser:
    def __init__(self) -> None:
        pass

    def parse_config(self, config_file: str) -> Any:
        clean_json = ""

        try:
            with open(config_file, "r") as file:
                for line in file:
                    if line.strip().startswith("#") \
                       or line.strip().startswith("//"):
                        continue
                    clean_json += line
        except OSError as err:
            raise ParsingError(f"Couldn't read {config_file}: {err.strerror}")

        if not config_file.endswith(".json"):
            raise ParsingError("Config file format must be .json")

        try:
            data = json.loads(clean_json)
        except json.JSONDecodeError as err:
            raise ParsingError(f"Invalid JSON [line {err.lineno}]")

        if isinstance(data, dict) is False:
            raise ParsingError("Config root must be a JSON object")

        return data
