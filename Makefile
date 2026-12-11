.PHONY: docs check-docs

docs:
	uv run python tools/diagram.py system/components.yaml docs/data-flows.md

check-docs: docs
	git diff --exit-code docs/data-flows.md
