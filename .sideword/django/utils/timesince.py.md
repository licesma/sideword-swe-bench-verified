---
style: plain
---

## timesince {doc}

    Take two datetime objects and return the time between d and now as a nicely
    formatted string, e.g. "10 minutes". If d occurs after now, return
    "0 minutes".

    Units used are years, months, weeks, days, hours, and minutes.
    Seconds and microseconds are ignored. Up to `depth` adjacent units will be
    displayed.  For example, "2 weeks, 3 days" and "1 year, 3 months" are
    possible outputs, but "2 weeks, 3 hours" and "1 year, 5 days" are not.

    `time_strings` is an optional dict of strings to replace the default
    TIME_STRINGS dict.

    `depth` is an optional integer to control the number of adjacent time
    units returned.

    Adapted from
    https://web.archive.org/web/20060617175230/http://blog.natbat.co.uk/archive/2003/Jun/14/time_since
    

## timesince#if:not isinstance(d, datetime.datetime) {lead}
Convert datetime.date to datetime.datetime for comparison.

## timesince#assign:leapdays {lead}
Deal with leapyears by subtracing the number of leapdays

## timesince#assign:since {lead}
ignore microseconds

## timesince#if:since <= 0/return {lead}
d is in the future compared to now, stop processing.

## timeuntil {doc}

    Like timesince, but return a string measuring the time until the given time.
    
