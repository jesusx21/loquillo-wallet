PYTHON ?= python
ALEMBIC ?= $(PYTHON) -m alembic -c alembic.ini
REVISION ?= -1
PIP ?= $(PYTHON) -m pip
UVICORN ?= $(PYTHON) -m uvicorn
UVICORN_DEV_FLAGS ?= --reload

INSTALL_TARGETS := install install-dev install-prod

ifneq ($(filter $(firstword $(MAKECMDGOALS)),$(INSTALL_TARGETS)),)
ifneq ($(word 3,$(MAKECMDGOALS)),)
$(error Specify only one package at a time)
endif

PACKAGE := $(word 2,$(MAKECMDGOALS))

ifneq ($(PACKAGE),)
ifneq ($(filter $(PACKAGE),$(INSTALL_TARGETS) run test lint lint-fixes clean migration-create migration-run rollback-run),)
$(error Package name conflicts with a make target: $(PACKAGE))
endif

.PHONY: $(PACKAGE)
$(PACKAGE):
	@:
endif
endif

ifeq ($(PACKAGE),)
install: install-dev
else
install:
	$(PYTHON) scripts/add_requirement.py requirements/common.txt '$(PACKAGE)' $(PIP)
endif

install-prod:
ifeq ($(PACKAGE),)
	$(PIP) install --upgrade pip setuptools wheel
	if [ -f requirements/production.txt ]; then $(PIP) install -r requirements/production.txt; fi
else
	$(PYTHON) scripts/add_requirement.py requirements/production.txt '$(PACKAGE)' $(PIP)
endif

install-dev:
ifeq ($(PACKAGE),)
	@echo "Installing development dependencies from requirements/dev.txt"
	$(PIP) install --upgrade pip setuptools wheel
	if [ -f requirements/dev.txt ]; then $(PIP) install -r requirements/dev.txt; fi
else
	$(PYTHON) scripts/add_requirement.py requirements/dev.txt '$(PACKAGE)' $(PIP)
endif

run:
	@mkdir -p .build/pycache
	PYTHONPYCACHEPREFIX=$$(pwd)/.build/pycache $(PYTHON) -m run_script

start-dev:
	@$(UVICORN) $(UVICORN_DEV_FLAGS) main:app

test:
	@mkdir -p .build/pycache
	PYTHONPYCACHEPREFIX=$$(pwd)/.build/pycache $(PYTHON) -m nose2

lint:
	@mkdir -p .build/pycache
	PYTHONPYCACHEPREFIX=$$(pwd)/.build/pycache $(PYTHON) -m flake8 .

lint-fixes:
	@echo "Manual review only. Flake8 reports issues but does not rewrite files."
	@echo "Use: $(PYTHON) -m flake8 ."

clean:
	@rm -rf .build

migration-create:
	@mkdir -p .build/pycache
	@read -p "Enter migration message: " msg; \
	PYTHONPYCACHEPREFIX=$$(pwd)/.build/pycache $(ALEMBIC) revision --autogenerate -m "$$msg"

migration-run:
	@mkdir -p .build/pycache
	PYTHONPYCACHEPREFIX=$$(pwd)/.build/pycache $(ALEMBIC) upgrade head

rollback-run:
	@mkdir -p .build/pycache
	PYTHONPYCACHEPREFIX=$$(pwd)/.build/pycache $(ALEMBIC) downgrade $(REVISION)
