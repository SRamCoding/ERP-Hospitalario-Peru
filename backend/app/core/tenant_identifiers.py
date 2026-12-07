"""Validate identifiers before building URLs or executing tenant DDL."""

import re


def validate_tenant_database_name(name: str) -> str:
    if (
        not isinstance(name, str)
        or not re.fullmatch(r"his_[a-z0-9_]+", name)
        or len(name) > 63
    ):
        raise ValueError("Nombre de base hospitalaria invalido")
    return name
