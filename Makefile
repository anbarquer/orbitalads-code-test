# Makefile for OrbitalAds
# Copyright orbitalads.com
# Licence MIT

# Variables
SHELL := /bin/bash
UNAME		:= $(shell uname -s)
.PHONY: help shakespeare backend
.EXPORT_ALL_VARIABLES:

define BROWSER_PYSCRIPT
import os, webbrowser, sys

try:
	from urllib import pathname2url
except:
	from urllib.request import pathname2url

webbrowser.open("file://" + pathname2url(os.path.abspath(sys.argv[1])))
endef
define PRINT_HELP_PYSCRIPT
import re, sys

for line in sys.stdin:
	match = re.match(r'^([a-zA-Z_-]+):.*?## (.*)$$', line)
	if match:
		target, help = match.groups()
		print("* %-20s %s" % (target, help))
endef

BROWSER := python3 -c "$$BROWSER_PYSCRIPT"

# Targets

help:
	@python -c "$$PRINT_HELP_PYSCRIPT" < $(MAKEFILE_LIST)

shakespeare: ## Run Shakespeare analysis
	@python3 -m test_shakespeare --download --wc; \

backend:  ## Run backend tests
	cd ./test_backend/tests; \
	./tests.sh; \

