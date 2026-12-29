"""Utility functions for date operations."""

import logging
import re
from datetime import datetime, timezone
from typing import Any

import dateutil.parser

logger = logging.getLogger("mcp-atlassian")


def parse_date(date_str: str | int | None) -> datetime | None:
    """
    Parse a date string from any format to a datetime object for type consistency.

    The input string `date_str` accepts:
    - None
    - Epoch timestamp (only contains digits and is in milliseconds)
    - Other formats supported by `dateutil.parser` (ISO 8601, RFC 3339, etc.)

    Args:
        date_str: Date string

    Returns:
        Parsed date string or None if date_str is None / empty string
    """

    if not date_str:
        return None
    if isinstance(date_str, int) or date_str.isdigit():
        return datetime.fromtimestamp(int(date_str) / 1000, tz=timezone.utc)
    return dateutil.parser.parse(date_str)


_ISO_DATE = re.compile(r"(\d{4})-(\d\d)-(\d\d)(?:[T ]\d\d:\d\d.*)?")


def german_date(value: Any) -> Any:
    """An ISO date or timestamp as DD.MM.YYYY, in the time zone it came in; anything else unchanged."""
    match = _ISO_DATE.fullmatch(value) if isinstance(value, str) else None
    return f"{match[3]}.{match[2]}.{match[1]}" if match else value
