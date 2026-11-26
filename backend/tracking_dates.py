from datetime import date
import math
import re


class TrackingNotFound(ValueError):
    pass


def validate_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("Choose a date in YYYY-MM-DD format.")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValueError("Choose a valid calendar date.") from None


def positive_id(value):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError("Provide a valid saved item.")
    return value


def number(value, label, minimum=0, integer=False):
    try:
        finite = math.isfinite(value)
    except (TypeError, OverflowError):
        finite = False
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not finite or value < minimum or (integer and int(value) != value)):
        raise ValueError(f"Provide a valid {label}.")
    return int(value) if integer else float(value)
