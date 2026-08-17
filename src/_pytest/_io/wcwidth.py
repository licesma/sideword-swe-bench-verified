import unicodedata
from functools import lru_cache


@lru_cache(100)
def wcwidth(c: str) -> int:
    o = ord(c)

    if 0x20 <= o < 0x07F:
        return 1

    if (
        o == 0x0000
        or 0x200B <= o <= 0x200F
        or 0x2028 <= o <= 0x202E
        or 0x2060 <= o <= 0x2063
    ):
        return 0

    category = unicodedata.category(c)

    if category == "Cc":
        return -1

    if category in ("Me", "Mn"):
        return 0

    if unicodedata.east_asian_width(c) in ("F", "W"):
        return 2

    return 1


def wcswidth(s: str) -> int:
    width = 0
    for c in unicodedata.normalize("NFC", s):
        wc = wcwidth(c)
        if wc < 0:
            return -1
        width += wc
    return width
