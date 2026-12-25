# AI Coding Lab

`disk_detective.py` tells you how many files are inside a specific directory, and their types. Then it tells you how many subfolders there are, how many files are inside them, and which file is the biggest and which is the smallest.

Calculates each extension's percentage of total directory size and displays a bar graph with the numeric value.

The list of biggest files shows where each file is, starting from the folder you typed. For example: `1. work/2024/report.txt (4.10 MB)`.

Run it: `.venv/bin/python disk_detective.py`

Type the full path of the folder, for example `/Users/you/Pictures`. Shortcuts such as `~/Downloads` do not work.

Show all files, not only the top 5: `.venv/bin/python disk_detective.py --full-list`

Test it: `.venv/bin/pytest`

Tools: Python 3.15, ruff, pytest

Status: Day 8, the program works and has tests
