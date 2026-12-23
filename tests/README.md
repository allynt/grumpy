# Project Test Suite

This project uses `pytest` & `pytest-django` and `factory-boy` & `pytest-factoryboy` for testing. I prefer this to the standard Django Testing Framework because of its clever use of fixtures.  

Tests are split across individual Django apps and this top-level `tests/` directory based on their scope.

## Where to Put New Tests

* **App-Specific Tests (`<app_name>/tests/`):** Unit tests, model/form validation, and single-app view tests belong inside the relevant app's own `tests/` folder.
* **Cross-App & Integration Tests (`tests/`):** End-to-end workflows, multi-app interactions, and system-level tests belong here in the top-level `tests/` directory.

## Project-Wide Fixtures (`conftest.py`)

`conftest.py` provides shared fixtures available to the entire test suite (including app-level tests). Before creating a new fixture in an app-level `conftest.py`, check if it already exists here.
