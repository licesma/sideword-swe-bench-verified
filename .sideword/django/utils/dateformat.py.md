---
style: plain
---

## TimeFormat.__init__#if:isinstance(obj, datetime.datetime) {lead}
We only support timezone when formatting datetime objects,
not date objects (timezone information not appropriate),
or time objects (against established django policy).

## TimeFormat.a {doc}
'a.m.' or 'p.m.'

## TimeFormat.A {doc}
'AM' or 'PM'

## TimeFormat.B {doc}
Swatch Internet time

## TimeFormat.e {doc}

        Timezone name.

        If timezone information is not available, this method returns
        an empty string.
        

## TimeFormat.e#try/if:hasattr(self.data, 'tzinfo') and self.data.tzinfo/return {lead}
Have to use tzinfo.tzname and not datetime.tzname
because datatime.tzname does not expect Unicode

## TimeFormat.f {doc}

        Time, in 12-hour hours and minutes, with minutes left off if they're
        zero.
        Examples: '1', '1:30', '2:05', '2'
        Proprietary extension.
        

## TimeFormat.g {doc}
Hour, 12-hour format without leading zeros; i.e. '1' to '12'

## TimeFormat.G {doc}
Hour, 24-hour format without leading zeros; i.e. '0' to '23'

## TimeFormat.h {doc}
Hour, 12-hour format; i.e. '01' to '12'

## TimeFormat.H {doc}
Hour, 24-hour format; i.e. '00' to '23'

## TimeFormat.i {doc}
Minutes; i.e. '00' to '59'

## TimeFormat.O {doc}

        Difference to Greenwich time in hours; e.g. '+0200', '-0430'.

        If timezone information is not available, this method returns
        an empty string.
        

## TimeFormat.P {doc}

        Time, in 12-hour hours, minutes and 'a.m.'/'p.m.', with minutes left off
        if they're zero and the strings 'midnight' and 'noon' if appropriate.
        Examples: '1 a.m.', '1:30 p.m.', 'midnight', 'noon', '12:30 p.m.'
        Proprietary extension.
        

## TimeFormat.s {doc}
Seconds; i.e. '00' to '59'

## TimeFormat.T {doc}

        Time zone of this machine; e.g. 'EST' or 'MDT'.

        If timezone information is not available, this method returns
        an empty string.
        

## TimeFormat.T#try/except:Exception/pass {lead}
pytz raises AmbiguousTimeError during the autumn DST change.
This happens mainly when __init__ receives a naive datetime
and sets self.timezone = get_default_timezone().

## TimeFormat.u {doc}
Microseconds; i.e. '000000' to '999999'

## TimeFormat.Z {doc}

        Time zone offset in seconds (i.e. '-43200' to '43200'). The offset for
        timezones west of UTC is always negative, and for those east of UTC is
        always positive.

        If timezone information is not available, this method returns
        an empty string.
        

## TimeFormat.Z#try/except:Exception/return {lead}
pytz raises AmbiguousTimeError during the autumn DST change.
This happens mainly when __init__ receives a naive datetime
and sets self.timezone = get_default_timezone().

## TimeFormat.Z#return {lead}
`offset` is a datetime.timedelta. For negative values (to the west of
UTC) only days can be negative (days=-1) and seconds are always
positive. e.g. UTC-1 -> timedelta(days=-1, seconds=82800, microseconds=0)
Positive offsets have days=0

## DateFormat.b {doc}
Month, textual, 3 letters, lowercase; e.g. 'jan'

## DateFormat.c {doc}

        ISO 8601 Format
        Example : '2008-01-02T10:30:00.000123'
        

## DateFormat.d {doc}
Day of the month, 2 digits with leading zeros; i.e. '01' to '31'

## DateFormat.D {doc}
Day of the week, textual, 3 letters; e.g. 'Fri'

## DateFormat.E {doc}
Alternative month names as required by some locales. Proprietary extension.

## DateFormat.F {doc}
Month, textual, long; e.g. 'January'

## DateFormat.I {doc}
'1' if Daylight Savings Time, '0' otherwise.

## DateFormat.I#try/except:Exception/return {lead}
pytz raises AmbiguousTimeError during the autumn DST change.
This happens mainly when __init__ receives a naive datetime
and sets self.timezone = get_default_timezone().

## DateFormat.j {doc}
Day of the month without leading zeros; i.e. '1' to '31'

## DateFormat.l {doc}
Day of the week, textual, long; e.g. 'Friday'

## DateFormat.L {doc}
Boolean for whether it is a leap year; i.e. True or False

## DateFormat.m {doc}
Month; i.e. '01' to '12'

## DateFormat.M {doc}
Month, textual, 3 letters; e.g. 'Jan'

## DateFormat.n {doc}
Month without leading zeros; i.e. '1' to '12'

## DateFormat.N {doc}
Month abbreviation in Associated Press style. Proprietary extension.

## DateFormat.o {doc}
ISO 8601 year number matching the ISO week number (W)

## DateFormat.r {doc}
RFC 5322 formatted date; e.g. 'Thu, 21 Dec 2000 16:01:07 +0200'

## DateFormat.S {doc}
English ordinal suffix for the day of the month, 2 characters; i.e. 'st', 'nd', 'rd' or 'th'

## DateFormat.S#if:self.data.day in (11, 12, 13) {trail}
Special case

## DateFormat.t {doc}
Number of days in the given month; i.e. '28' to '31'

## DateFormat.U {doc}
Seconds since the Unix epoch (January 1 1970 00:00:00 GMT)

## DateFormat.w {doc}
Day of the week, numeric, i.e. '0' (Sunday) to '6' (Saturday)

## DateFormat.W {doc}
ISO-8601 week number of year, weeks starting on Monday

## DateFormat.W#assign:week_number {lead}
Algorithm from http://www.personal.ecu.edu/mccartyr/ISOwdALG.txt

## DateFormat.y {doc}
Year, 2 digits; e.g. '99'

## DateFormat.Y {doc}
Year, 4 digits; e.g. '1999'

## DateFormat.z {doc}
Day of the year; i.e. '0' to '365'

## format {doc}
Convenience function

## time_format {doc}
Convenience function
