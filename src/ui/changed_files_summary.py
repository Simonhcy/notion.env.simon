"""SCRUM-16: After "Accept all", show a summary of every changed file.

Decided at standup on 20 Dec: show the summary instead of running tests
automatically, so people can see what changed before they commit.
"""


def summarise_changes(changes):
    """Return one line per changed file: name, lines added and removed."""
    lines = []
    for change in changes:
        lines.append(
            f"{change['path']}: +{change['added']} / -{change['removed']}"
        )
    total = len(changes)
    lines.append(f"{total} file{'s' if total != 1 else ''} changed")
    return "\n".join(lines)
