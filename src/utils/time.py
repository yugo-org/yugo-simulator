from datetime import datetime, timezone


def now_iso() -> str:
    """Current UTC time as ISO-8601 string — matches yugo-tracking expectation."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
