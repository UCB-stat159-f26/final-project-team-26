.ONESHELL:
SHELL = /bin/bash
.DEFAULT_GOAL := all

## env : Creates and configures the project environment

.PHONY: env
env:
	set -e
	source /srv/conda/etc/profile.d/conda.sh
	if conda env list | grep -q '^bpd-analysis[[:space:]]'; then
		conda env update -f environment.yml
	else
		conda env create -f environment.yml
	fi

## setup : Installs the project Python modules

.PHONY: setup
setup:
	python -m pip install -e .

## all : Runs all analysis notebooks and the main report

.PHONY: all
all: setup
	set -e
	cd notebooks
	jupyter execute 01_traffic_safety_cleaning.ipynb
	jupyter execute 01_traffic_safety_analysis.ipynb
	jupyter execute 02_crime_trend_analysis.ipynb
	jupyter execute 03_use_of_force.ipynb
	jupyter execute 04_calls_for_service.ipynb
	cd ..
	jupyter execute main.ipynb
	jupyter execute contributions.ipynb

## test : Runs all project unit tests

.PHONY: test
test: setup
	python -m pytest tests/ -v

## help : Displays available Makefile commands

.PHONY: help
help: Makefile
	@sed -n 's/^##//p' $<