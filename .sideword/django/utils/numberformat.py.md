---
style: plain
---

## format {doc}

    Gets a number (as a number or string), and returns it as a string,
    using formats defined as arguments:

    * decimal_sep: Decimal separator symbol (for example ".")
    * decimal_pos: Number of decimal positions
    * grouping: Number of digits in every group limited by thousand separator.
        For non-uniform digit grouping, it can be a sequence with the number
        of digit group sizes following the format used by the Python locale
        module in locale.localeconv() LC_NUMERIC grouping (e.g. (3, 2, 0)).
    * thousand_sep: Thousand separator symbol (for example ",")
    

## format#if:isinstance(number, int) and not use_grouping and not decimal_pos {lead}
Make the common case fast

## format#assign:sign {lead}
sign

## format#if:'.' in str_number {lead}
decimal part

## format#if:use_grouping {lead}
grouping

## format#if:use_grouping/try/assign:intervals {lead}
if grouping is a sequence

## format#if:use_grouping/try/except:TypeError/assign:intervals {lead}
grouping is a single value
