PY=python3

.PHONY: install test lint format demo ui

install:
	$(PY) -m pip install -U pip
	$(PY) -m pip install -e .[dev]

test:
	$(PY) -m pytest -q

lint:
	ruff check .
	mypy src || true

format:
	black .

demo:
	$(PY) scripts/run_demo.py

ui:
	@test -d .venv || $(PY) -m venv .venv
	.venv/bin/python -m pip install -U pip
	.venv/bin/python -m pip install -e .[ui]
	.venv/bin/python scripts/run_ui.py
