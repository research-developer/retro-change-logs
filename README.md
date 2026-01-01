# Retro Change Logs

A tool for retroactively adding changelog entries to git commits using git notes.

## Features

- Attach structured changelog entries to existing commits via git notes
- Generate consolidated CHANGELOG.md from entries
- Query and filter entries by type, date, PR, or version
- Dry-run mode for safe previewing
- Breaking change tracking

## Usage

### 1. Create your changelog entries

Copy `changelog_entries_template.py` to `changelog_entries.py` and populate with your commit data:

```python
CHANGELOG_ENTRIES = {
    "abc1234": {
        "date": "2025-01-01",
        "title": "Add new feature",
        "type": "Added",  # Added, Changed, Fixed, Removed, Deprecated, Security
        "entries": [
            "Add feature X",
            "Add feature Y"
        ],
        "breaking": False,
        "pr_number": 42,  # Optional
    },
    # ... more entries
}
```

### 2. Apply git notes to commits

```bash
# Preview what would be added
python apply_changelog_notes.py notes --dry-run

# Actually add the notes
python apply_changelog_notes.py notes
```

### 3. Generate CHANGELOG.md

```bash
python apply_changelog_notes.py changelog
```

### 4. Push notes to remote

```bash
git push origin refs/notes/commits
```

## Commands

| Command | Description |
|---------|-------------|
| `notes` | Attach changelog entries to commits via git notes |
| `notes --dry-run` | Preview without making changes |
| `changelog` | Generate CHANGELOG.md |
| `changelog -o FILE` | Generate to custom file |
| `all` | Add notes + generate changelog |
| `stats` | Show changelog statistics |
| `list` | List commits with notes attached |
| `show <hash>` | View note for specific commit |

## Fetching notes from remote

To see notes when cloning or fetching:

```bash
git fetch origin refs/notes/*:refs/notes/*
git log --show-notes
```

## Version Mapping

Define versions in `VERSION_MAPPING` to group commits:

```python
VERSION_MAPPING = {
    "1.0.0": {
        "date": "2025-01-01",
        "commits": ["abc1234", "def5678"],
        "description": "Initial release"
    },
}
```

## License

MIT
