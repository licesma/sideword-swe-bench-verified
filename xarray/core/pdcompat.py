






from __future__ import annotations


def count_not_none(*args) -> int:
    return sum(arg is not None for arg in args)
