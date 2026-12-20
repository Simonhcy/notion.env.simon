"""SCRUM-9: Move usage tracking to the new (v2) data format.

The data team signed off the v2 format on 20 Dec.
Still to do: a side-by-side report comparing old and new numbers for one
week. Blocked until we get read access to the old usage table.
"""


def to_v2(event):
    """Convert an old usage event into the v2 format."""
    return {
        "user_id": event["user"],
        "company_id": event["org"],
        "feature": event["type"],
        "count": event.get("n", 1),
        "recorded_at": event["ts"],
    }
