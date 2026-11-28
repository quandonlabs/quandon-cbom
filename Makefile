.PHONY: measure test
measure:
	python3 scripts/measure_recall.py
test:
	pytest -q
