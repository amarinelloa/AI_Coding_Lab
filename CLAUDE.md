# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Current state

AI Coding Lab has one program, `disk_detective.py`. It asks for a folder path and prints a report about it. There is no build step.

## Commands

- Run the program: `.venv/bin/python disk_detective.py`
- Run all tests: `.venv/bin/pytest`
- Run one test: `.venv/bin/pytest disk_detective_test.py::test_main_wrong_path`
- Format and lint only the project files, because `ruff format .` can also rewrite files in `test_folder`: `.venv/bin/ruff format disk_detective.py disk_detective_test.py` and `.venv/bin/ruff check disk_detective.py disk_detective_test.py`

## Files

- `disk_detective.py` has three main parts: `scan_folder` collects the data with `os.walk` (it skips hidden items and links), `format_size` turns bytes into KB, MB or GB, and `main` asks for the path and prints the report.
- `disk_detective_test.py` has the tests. They use temporary folders.
- `test_folder/` holds sample files for checking the program by hand. Do not modify it.
- `LEARNING.md` is a learning log about using Claude Code, with entries in the form `Day N: <what was learned>`.

## Rules

- Format and lint with ruff, only on the project files (see Commands).
- Tests use pytest (`pytest`). Run them after each change.
- Tools are in `.venv`: run `.venv/bin/ruff` and `.venv/bin/pytest`.
- I am learning: before each edit, explain in 2–3 simple sentences what you will change and why. Use short, simple English.
- Make small changes, one step at a time.
