from sys import argv, exit
from mazegenerator import MazeGenerator
from parser import Parser


def main() -> None:
    Parser.parse_config(argv[1])


if __name__ == "__main__":
    main()
