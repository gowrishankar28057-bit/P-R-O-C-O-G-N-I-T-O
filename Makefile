.PHONY: install lint typecheck test check serve build compose-check
PYTHON ?= python

install:
	$(PYTHON) -m pip install -e ".[dev]"

lint:
	$(PYTHON) -m ruff check .
	$(PYTHON) -m ruff format --check .

typecheck:
	$(PYTHON) -m mypy

test:
	$(PYTHON) -m pytest

check: lint typecheck test
	$(PYTHON) scripts/check_foundation.py

serve:
	$(PYTHON) -m uvicorn procognito.main:app --host 127.0.0.1 --port 8000 --no-access-log

build:
	$(PYTHON) -m build

compose-check:
	docker compose config --quiet
