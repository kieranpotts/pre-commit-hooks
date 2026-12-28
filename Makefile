#
# Task runners for this project's development lifecycle.
#

.PHONY: test version help

help:
	@echo "Available targets:"
	@echo "  test     - Run the tests"
	@echo "  version  - Tag a release point"
	@echo "  help     - Show this help message"

test:
	python3 -B -m unittest discover test

version:
	./run/version
