Day 1: claude works inside one folder. /help, ! and /btw.
Day 2: agentic loop (context → action → verify). Manual mode + read each permission. CLAUDE.md rules, /btw, steer Claude, .venv + .gitignore.
Day 3: permission modes (Shift+Tab: auto → manual → accept edits → plan).
- Plan mode: Claude reads and plans, no file changes. Check: which file, what change, how to verify.
- Manual: read the diff before yes. Accept edits: no question, so I run git diff after.
- Claude did commit + push + PR in one chained command (PR #2). Read every part, push too.
- New words: PATH, deactivate, 2>&1 (errors too, mainly for pipes |).
Day 4: A precise prompt = goal, file, input → output, limits, check. Writing my own expected output (5 files, 509.24 KB, 3.85 KB) found hidden guesses: input style, d vs - in ls -l, 1000 vs 1024, unit rule. /plan opens plan mode. I said yes to Bash commands that wrote code without a diff, and told my teacher but not Claude Code: a decision only counts if I tell the tool. Added .DS_Store and test_folder/ to .gitignore (public repo).
Day 5: /clear starts a new chat (Claude rebuilt context from my files); /compact keeps a summary. Read all of claude_detailed.py: os.walk is a house tour, (size, name) so max/min compare size first, dict tally with .get, list comprehension = sieve, [:] changes the same list. I said "I don't get it" and learned it with tiny examples. Copy numbers, don't type them from memory.
Day 5 (part 2): Claude Code did commit, push and PR #4, and I checked every step: each claim in the commit and PR text, pytest -v with my own eyes, and a fact I asked the AI to remove from CLAUDE.md (Python 3.15). Tests check edges (MB - 1, MB). monkeypatch = stunt double for input(), capsys = microphone for print. ; runs the next command even after a failure, && only after a success.
