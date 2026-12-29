#
# Task runners for this project's development lifecycle.
#

.PHONY: test version format help

help:
	@echo "Available targets:"
	@echo "  test     - Run the tests"
	@echo "  version  - Tag a release point"
	@echo "  format   - Format the Markdown files"
	@echo "  help     - Show this help message"

test:
	python3 -B -m unittest discover test

version:
	./run/version

format:
	./run/format
