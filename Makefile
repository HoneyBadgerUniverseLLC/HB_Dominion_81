.PHONY: test demo
PYTHON ?= python3
test:
	$(PYTHON) -m unittest discover -s tests -v
demo:
	$(PYTHON) -m gateway.mock
