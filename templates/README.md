# <Project name>

<One sentence: what this project does and who uses it.>

## Start working
1. In VS Code: File, Open Folder, and pick this folder.
2. Open the terminal (Ctrl+`) and turn on this project's Python:
   - Mac: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
3. Start Claude: `claude`

## What's in this folder
```
my-project/
├── CLAUDE.md        Claude's instructions for this project (loads every session)
├── SESSION_LOG.md   What was done, decided and left open (Claude adds an entry with each commit)
├── SPEC.md          The project brief, written by Claude after it interviews you
├── README.md        This file, for people
├── .gitignore       Files Git never uploads
├── .env             Your API keys and passwords (never uploaded)
└── venv/            This project's own copy of Python and its packages
```

Your own working preferences, for every project, live in `~/.claude/CLAUDE.md`.
