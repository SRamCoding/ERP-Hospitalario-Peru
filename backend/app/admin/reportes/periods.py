"""Calendar rules shared by HTTP and background report generation."""

import re
from datetime import UTC, datetime, timedelta, timezone


def monthly_bounds(month: str) -> tuple[datetime, datetime]:
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", month):
        raise ValueError("El mes debe tener el formato YYYY-MM")
    year, number = map(int, month.split("-"))
    if not 1 <= year <= 9998:
        raise ValueError("El anio debe estar entre 1 y 9998")
    lima = timezone(timedelta(hours=-5))
    start = datetime(year, number, 1, tzinfo=lima)
    end = datetime(
        year + (number == 12), 1 if number == 12 else number + 1, 1, tzinfo=lima
    )
    return tuple(value.astimezone(UTC).replace(tzinfo=None) for value in (start, end))
