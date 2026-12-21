from sys import argv, exit
from pydantic import ValidationError
from parser import Parser, Config, ParsingError


def main() -> None:
    if len(argv) != 2:
        print("\n\33[1;33mUsage: python3 main.py config.json\33[0m\n")
        exit(1)

    try:
        parser = Parser()
        config = Config(**parser.parse_config(argv[1]))
        print(config.highscore_filename)

    except ParsingError as err:
        print(f"[\33[31mERROR\33[0m] {err}")
    except ValidationError as err:
        print("[\33[93mWARNING\33[0m]", end=" ")
        print(f"{err.error_count()} validation errors for Config")
        for error in err.errors():
            location = ".".join(error['loc'])
            print(f"  Invalid {location}: {error['msg']}")
    finally:
        exit()


if __name__ == "__main__":
    main()
