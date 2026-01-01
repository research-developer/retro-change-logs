"""
Changelog entries template.

Copy this file to changelog_entries.py and populate with your commit data.

Structure follows Keep a Changelog format:
- Added: for new features
- Changed: for changes in existing functionality
- Fixed: for bug fixes
- Removed: for removed features
- Deprecated: for soon-to-be removed features
- Security: for security improvements
"""

CHANGELOG_ENTRIES = {
    # Example entry - replace with your actual commits
    "abc1234": {
        "date": "2025-01-01",
        "title": "Short description of the change",
        "type": "Added",  # Added, Changed, Fixed, Removed, Deprecated, Security
        "entries": [
            "First change in this commit",
            "Second change in this commit"
        ],
        "breaking": False,
        "pr_number": None,  # Optional: PR number if applicable
    },
    # Add more entries here...
}

# Commits to skip (merge commits, trivial updates, etc.)
SKIPPED_COMMITS = [
    # "merge123",  # Merge PR #X
]

# Version mapping for releases (optional, for generating versioned changelog)
VERSION_MAPPING = {
    # "1.0.0": {
    #     "date": "2025-01-01",
    #     "commits": ["abc1234", "def5678"],
    #     "description": "Initial release"
    # },
}


def get_entries_by_type(entry_type: str) -> dict:
    """Get all entries of a specific type (Added, Changed, Fixed, etc.)."""
    return {
        hash_: entry for hash_, entry in CHANGELOG_ENTRIES.items()
        if entry["type"] == entry_type
    }


def get_breaking_changes() -> dict:
    """Get all entries marked as breaking changes."""
    return {
        hash_: entry for hash_, entry in CHANGELOG_ENTRIES.items()
        if entry.get("breaking", False)
    }


def get_entries_by_date_range(start_date: str, end_date: str) -> dict:
    """Get entries within a date range (YYYY-MM-DD format)."""
    return {
        hash_: entry for hash_, entry in CHANGELOG_ENTRIES.items()
        if start_date <= entry["date"] <= end_date
    }


def get_entries_by_pr(pr_number: int) -> dict:
    """Get all entries associated with a specific PR."""
    return {
        hash_: entry for hash_, entry in CHANGELOG_ENTRIES.items()
        if entry.get("pr_number") == pr_number
    }
