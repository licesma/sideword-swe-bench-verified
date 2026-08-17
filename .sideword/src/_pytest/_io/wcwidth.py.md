---
style: plain
---

## wcwidth {doc}
Determine how many columns are needed to display a character in a terminal.

    Returns -1 if the character is not printable.
    Returns 0, 1 or 2 for other characters.
    

## wcwidth#if:0x20 <= o < 0x07F {lead}
ASCII fast path.

## wcwidth#if:o == 0x0000 or 0x200B <= o <= 0x200F or 0x2028 <= o <= 0x202E or 0x2060 <= o <= 0x2063 {lead}
Some Cf/Zp/Zl characters which should be zero-width.

## wcwidth#if:category == "Cc" {lead}
Control characters.

## wcwidth#if:category in ("Me", "Mn") {lead}
Combining characters with zero width.

## wcwidth#if:unicodedata.east_asian_width(c) in ("F", "W") {lead}
Full/Wide east asian characters.

## wcswidth {doc}
Determine how many columns are needed to display a string in a terminal.

    Returns -1 if the string contains non-printable characters.
    
