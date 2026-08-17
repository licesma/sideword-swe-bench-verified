---
style: plain
---

## ordinal {doc}

    Convert an integer to its ordinal as a string. 1 is '1st', 2 is '2nd',
    3 is '3rd', etc. Works for any integer.
    

## ordinal#return {lead}
Mark value safe so i18n does not break with <sup> or <sub> see #19988

## intcomma {doc}

    Convert an integer to a string containing commas every three digits.
    For example, 3000 becomes '3,000' and 45000 becomes '45,000'.
    

## intword_converters {lead}
A tuple of standard large number to their converters

## intword {doc}

    Convert a large integer to a friendly text representation. Works best
    for numbers over 1 million. For example, 1000000 becomes '1.0 million',
    1200000 becomes '1.2 million' and '1200000000' becomes '1.2 billion'.
    

## apnumber {doc}

    For numbers 1-9, return the number spelled out. Otherwise, return the
    number. This follows Associated Press style.
    

## naturalday#decorator:register.filter {lead}
Perform the comparison in the default time zone when USE_TZ = True
(unless a specific time zone has been applied with the |timezone filter).

## naturalday {doc}

    For date values that are tomorrow, today or yesterday compared to
    present day return representing string. Otherwise, return a string
    formatted according to settings.DATE_FORMAT.
    

## naturalday#try/except:AttributeError/return {lead}
Passed value wasn't a date object

## naturaltime#decorator:register.filter {lead}
This filter doesn't require expects_localtime=True because it deals properly
with both naive and aware datetimes. Therefore avoid the cost of conversion.

## naturaltime {doc}

    For date and time values show how many seconds, minutes, or hours ago
    compared to current timestamp return representing string.
    

## NaturalTimeFormatter.time_strings#key:past-hour {lead}
and time unit.

## NaturalTimeFormatter.time_strings#key:past-minute {lead}
and time unit.

## NaturalTimeFormatter.time_strings#key:past-second {lead}
and time unit.

## NaturalTimeFormatter.time_strings#key:future-second {lead}
and time unit.

## NaturalTimeFormatter.time_strings#key:future-minute {lead}
and time unit.

## NaturalTimeFormatter.time_strings#key:future-hour {lead}
and time unit.

## NaturalTimeFormatter.string_for#if:not isinstance(value, date) {trail}
datetime is a subclass of date
