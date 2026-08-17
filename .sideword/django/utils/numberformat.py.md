---
style: plain
---

## format {doc}

    Get a number (as a number or string), and return it as a string,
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

## format#if:isinstance(number, float) and 'e' in str(number).lower() {lead}
Treat potentially very large/small floats as Decimals.

## format#if:isinstance(number, Decimal)/if:decimal_pos is not None/assign:cutoff {lead}
If the provided number is too small to affect any of the visible
decimal places, consider it equal to '0'.

## format#if:isinstance(number, Decimal)/assign:_, digits, exponent {lead}
Format values with more than 200 digits (an arbitrary cutoff) using
scientific notation to avoid high memory usage in {:f}'.format().

## format#if:isinstance(number, Decimal)/if:abs(exponent) + len(digits) > 200/assign:coefficient {lead}
Format the coefficient.

## format#if:'.' in str_number {lead}
decimal part

## format#if:use_grouping {lead}
grouping

## format#if:use_grouping/try/assign:intervals {lead}
if grouping is a sequence

## format#if:use_grouping/try/except:TypeError/assign:intervals {lead}
grouping is a single value
