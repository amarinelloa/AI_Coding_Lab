# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Current state

AI Coding Lab has no source code, build system, linter, or tests yet. When the first code is added, record its build, lint, and test commands (including how to run a single test) and its architecture here.

## Files

- `LEARNING.md` is a learning log about using Claude Code, with entries in the form `Day N: <what was learned>`.

## Rules

- Python 3.15. Format with `ruff format .` and lint with `ruff check .`.
- Tests use pytest (`pytest`). Run them after each change.
- Tools are in `.venv`: run `.venv/bin/ruff` and `.venv/bin/pytest`.
- I am learning: before each edit, explain in 2–3 simple sentences what you will change and why. Use short, simple English.
- Make small changes, one step at a time.
