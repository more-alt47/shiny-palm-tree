PYTHON ?= python3
EXPORT ?= examples/month-end.json
SERVICE ?= storage

.PHONY: report service
report:
	$(PYTHON) app.py "$(EXPORT)"

service:
	$(PYTHON) app.py "$(EXPORT)" --service "$(SERVICE)"
