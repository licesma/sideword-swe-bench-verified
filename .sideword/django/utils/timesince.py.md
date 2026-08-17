---
style: plain
---

## timesince {doc}

    Takes two datetime objects and returns the time between d and now
    as a nicely formatted string, e.g. "10 minutes".  If d occurs after now,
    then "0 minutes" is returned.

    Units used are years, months, weeks, days, hours, and minutes.
    Seconds and microseconds are ignored.  Up to two adjacent units will be
    displayed.  For example, "2 weeks, 3 days" and "1 year, 3 months" are
    possible outputs, but "2 weeks, 3 hours" and "1 year, 5 days" are not.

    Adapted from
    http://web.archive.org/web/20060617175230/http://blog.natbat.co.uk/archive/2003/Jun/14/time_since
    

## timesince#if:not isinstance(d, datetime.datetime) {lead}
Convert datetime.date to datetime.datetime for comparison.

## timesince#assign:delta~2 {lead}
Deal with leapyears by subtracing the number of leapdays

## timesince#assign:since {lead}
ignore microseconds

## timesince#if:since <= 0/return {lead}
d is in the future compared to now, stop processing.

## timesince#if:i + 1 < len(TIMESINCE_CHUNKS)/assign:seconds2, name2 {lead}
Now get the second item

## timeuntil {doc}

    Like timesince, but returns a string measuring the time until
    the given time.
    
