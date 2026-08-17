---
style: plain
---

## <module> {doc}
Functions to parse datetime objects.

## <module>#import:datetime {lead}
We're using regular expressions rather than time.strptime because:
- They provide both validation and parsing.
- They're more flexible for datetimes.
- The date/datetime/time constructors produce friendlier error messages.

## iso8601_duration_re {lead}
Support the sections of ISO 8601 date representation that are accepted by
timedelta

## postgres_interval_re {lead}
Support PostgreSQL's day-time interval format, e.g. "3 days 04:05:06". The
year-month and mixed intervals cannot be converted to a timedelta and thus
aren't accepted.

## parse_date {doc}
Parse a string and return a datetime.date.

    Raise ValueError if the input is well formatted but not a valid date.
    Return None if the input isn't well formatted.
    

## parse_time {doc}
Parse a string and return a datetime.time.

    This function doesn't support time zone offsets.

    Raise ValueError if the input is well formatted but not a valid time.
    Return None if the input isn't well formatted, in particular if it
    contains an offset.
    

## parse_time#try/return {lead}
The fromisoformat() method takes time zone info into account and
returns a time with a tzinfo component, if possible. However, there
are no circumstances where aware datetime.time objects make sense, so
remove the time zone offset.

## parse_datetime {doc}
Parse a string and return a datetime.datetime.

    This function supports time zone offsets. When the input contains one,
    the output uses a timezone with a fixed offset from UTC.

    Raise ValueError if the input is well formatted but not a valid datetime.
    Return None if the input isn't well formatted.
    

## parse_duration {doc}
Parse a duration string and return a datetime.timedelta.

    The preferred format for durations in Django is '%d %H:%M:%S.%f'.

    Also supports ISO 8601 representation and PostgreSQL's day-time interval
    format.
    
