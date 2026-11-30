.PHONY: help test run install clean

help:
	@echo "Usage: make <target>"
	@echo ""
	@echo "  test     Run the test suite"
	@echo "  run      Show a demo slug"
	@echo "  install  Install locally with pipx"
	@echo "  clean    Remove caches and build artifacts"

test:
	python -m pytest tests -v

run:
	python slug.py "Моя статья: Привет, мир!"

install:
	pipx install .

clean:
	rm -rf __pycache__ tests/__pycache__ .pytest_cache build dist *.egg-info
