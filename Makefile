VENV = .venv
PIP = $(VENV)/bin/pip
P3 = $(VENV)/bin/python3
FLAKE8 = $(VENV)/bin/flake8
MYPY = $(VENV)/bin/mypy
RM = rm -rf

MAIN = pac-man.py
DEFAULT_CONFIG = config.json

run: $(VENV)
	clear
	uv run $(MAIN) $(DEFAULT_CONFIG)

$(VENV): pyproject.toml
	uv sync

install: .venv

debug:
	$(P3) -m pdb $(MAIN)

clean:
	$(RM) .mypy_cache
	$(RM) .idea
	$(RM) .vscode
	find . -type d -name "__pycache__" -exec rm -rf {} +

fclean: clean
	$(RM) $(VENV) uv.lock

re: fclean install run

lint:
	clear
	$(FLAKE8) . --exclude $(VENV)
	$(MYPY) . \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	clear
	$(FLAKE8) . --exclude $(VENV)
	$(MYPY) . --strict

.PHONY: run install debug clean fclean re lint lint-strict