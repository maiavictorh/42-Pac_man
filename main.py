from sys import argv, exit
from parser import Parser, ParsingError


def main() -> None:
    if len(argv) != 2:
        print("\n\33[1;33mUsage: python3 main.py config.json\33[0m\n")
        exit(1)

    try:
        parser = Parser.parse_config(argv[1])
        print(parser.pacgums)
    except (ParsingError) as err:
        print(f"\33[31m{err}\33[0m")
    finally:
        exit(1)


if __name__ == "__main__":
    main()
