---
style: plain
---

## <module> {doc}
Strptime-related classes and functions.

CLASSES:
    LocaleTime -- Discovers and stores locale-specific time information
    TimeRE -- Creates regexes for pattern matching a string of text containing
                time information

FUNCTIONS:
    _getlang -- Figure out what language is being used for the locale
    strptime -- Calculates the time struct represented by the passed-in string



## <module>#import:time {lead}
-----------------------------------------------------------------------------
_strptime.py

Licensed under PYTHON SOFTWARE FOUNDATION LICENSE
See licenses/PYTHON.rst

Copied from https://github.com/python/cpython/blob/3.5/Lib/_strptime.py
-----------------------------------------------------------------------------

## _getlang#return {lead}
Figure out what the current language is set to.

## LocaleTime {doc}
Stores and handles locale-specific information related to time.

    ATTRIBUTES:
        f_weekday -- full weekday names (7-item list)
        a_weekday -- abbreviated weekday names (7-item list)
        f_month -- full month names (13-item list; dummy value in [0], which
                    is added by code)
        a_month -- abbreviated month names (13-item list, dummy value in
                    [0], which is added by code)
        am_pm -- AM/PM representation (2-item list)
        LC_date_time -- format string for date/time representation (string)
        LC_date -- format string for date representation (string)
        LC_time -- format string for time representation (string)
        timezone -- daylight- and non-daylight-savings timezone representation
                    (2-item list of sets)
        lang -- Language used by instance (2-item tuple)
    

## LocaleTime.__init__ {doc}
Set all attributes.

        Order of methods called matters for dependency reasons.

        The locale language is set at the offset and then checked again before
        exiting.  This is to make sure that the attributes were not set with a
        mix of information from more than one locale.  This would most likely
        happen when using threads where one thread calls a locale-dependent
        function while another thread changes the locale while the function in
        the other thread is still running.  Proper coding would call for
        locks to prevent changing the locale while locale-dependent code is
        running.  The check here is done in case someone does not think about
        doing this.

        Only other possible issue is if someone changed the timezone and did
        not call tz.tzset .  That is an issue for the programmer, though,
        since changing the timezone is worthless without that call.

        

## LocaleTime.__pad#assign:seq {lead}
Add '' to seq to either the front (is True), else the back.

## LocaleTime.__calc_weekday#assign:a_weekday {lead}
Set self.a_weekday and self.f_weekday using the calendar
module.

## LocaleTime.__calc_month#assign:a_month {lead}
Set self.f_month and self.a_month using the calendar module.

## LocaleTime.__calc_am_pm#param:self {post}
Set self.am_pm by using time.strftime().

## LocaleTime.__calc_am_pm#assign:am_pm {lead}
The magic date (1999,3,17,hour,44,55,2,76,0) is not really that
magical; just happened to have used it everywhere else where a
static date was needed.

## LocaleTime.__calc_date_time#param:self {post}
Set self.date_time, self.date, & self.time by using
time.strftime().

## LocaleTime.__calc_date_time#assign:time_tuple {lead}
Use (1999,3,17,22,44,55,2,76,0) for magic date because the amount of
overloaded numbers is minimized.  The order in which searches for
values within the format string is very important; it eliminates
possible ambiguity for what something represents.

## LocaleTime.__calc_date_time#assign:replacement_pairs/item:('2', '%w') {lead}
'3' needed for when no leading zero.

## LocaleTime.__calc_date_time#for:offset,directive in ((0,'%c'), (1,'%x'), (2,'%X'))/for:old, new in replacement_pairs/if:old {lead}
Must deal with possible lack of locale info
manifesting itself as the empty string (e.g., Swedish's
lack of AM/PM info) or a platform returning a tuple of empty
strings (e.g., MacOS 9 having timezone as ('','')).

## LocaleTime.__calc_date_time#for:offset,directive in ((0,'%c'), (1,'%x'), (2,'%X'))/assign:time_tuple {lead}
If %W is used, then Sunday, 2005-01-03 will fall on week 0 since
2005-01-03 occurs before the first Monday of the year.  Otherwise
%U is used.

## LocaleTime.__calc_timezone#try {lead}
Set self.timezone by using time.tzname.
Do not worry about possibility of time.tzname[0] == time.tzname[1]
and time.daylight; handle that in strptime.

## TimeRE {doc}
Handle conversion from format directives to regexes.

## TimeRE.__init__ {doc}
Create keys/values.

        Order of execution is important for dependency reasons.

        

## TimeRE.__init__#call:base.__init__/arg:{ 'd': r"(?P<d>3[0-1]|[1-2]\d|0[1-9]|[1-9]| [1-9])", 'f': r"(?P<f>[0-9]{1,6})", 'H': r"(?P<H>2[0-3]|[0-1]\d|\d)", 'I': r"(?P<I>1[0-2]|0[1-9]|[1-9])", 'j': r"(?P<j>36[0-6]|3[0-5]\d|[1-2]\d\d|0[1-9]\d|00[1-9]|[1-9]\d|0[1-9]|[1-9])", 'm': r"(?P<m>1[0-2]|0[1-9]|[1-9])", 'M': r"(?P<M>[0-5]\d|\d)", 'S': r"(?P<S>6[0-1]|[0-5]\d|\d)", 'U': r"(?P<U>5[0-3]|[0-4]\d|\d)", 'w': r"(?P<w>[0-6])", 'y': r"(?P<y>\d\d)", 'Y': r"(?P<Y>\d\d\d\d)", 'z': r"(?P<z>[+-]\d\d[0-5]\d)", 'A': self.__seqToRE(self.locale_time.f_weekday, 'A'), 'a': self.__seqToRE(self.locale_time.a_weekday, 'a'), 'B': self.__seqToRE(self.locale_time.f_month[1:], 'B'), 'b': self.__seqToRE(self.locale_time.a_month[1:], 'b'), 'p': self.__seqToRE(self.locale_time.am_pm, 'p'), 'Z': self.__seqToRE((tz for tz_names in self.locale_time.timezone for tz in tz_names), 'Z'), '%': '%'}/key:d {lead}
The " \d" part of the regex is to make %c from ANSI C work

## TimeRE.__init__#call:base.__init__/arg:{ 'd': r"(?P<d>3[0-1]|[1-2]\d|0[1-9]|[1-9]| [1-9])", 'f': r"(?P<f>[0-9]{1,6})", 'H': r"(?P<H>2[0-3]|[0-1]\d|\d)", 'I': r"(?P<I>1[0-2]|0[1-9]|[1-9])", 'j': r"(?P<j>36[0-6]|3[0-5]\d|[1-2]\d\d|0[1-9]\d|00[1-9]|[1-9]\d|0[1-9]|[1-9])", 'm': r"(?P<m>1[0-2]|0[1-9]|[1-9])", 'M': r"(?P<M>[0-5]\d|\d)", 'S': r"(?P<S>6[0-1]|[0-5]\d|\d)", 'U': r"(?P<U>5[0-3]|[0-4]\d|\d)", 'w': r"(?P<w>[0-6])", 'y': r"(?P<y>\d\d)", 'Y': r"(?P<Y>\d\d\d\d)", 'z': r"(?P<z>[+-]\d\d[0-5]\d)", 'A': self.__seqToRE(self.locale_time.f_weekday, 'A'), 'a': self.__seqToRE(self.locale_time.a_weekday, 'a'), 'B': self.__seqToRE(self.locale_time.f_month[1:], 'B'), 'b': self.__seqToRE(self.locale_time.a_month[1:], 'b'), 'p': self.__seqToRE(self.locale_time.am_pm, 'p'), 'Z': self.__seqToRE((tz for tz_names in self.locale_time.timezone for tz in tz_names), 'Z'), '%': '%'}/key:y {lead}
W is set below by using 'U'

## TimeRE.__init__#call:base.__init__/arg:{ 'd': r"(?P<d>3[0-1]|[1-2]\d|0[1-9]|[1-9]| [1-9])", 'f': r"(?P<f>[0-9]{1,6})", 'H': r"(?P<H>2[0-3]|[0-1]\d|\d)", 'I': r"(?P<I>1[0-2]|0[1-9]|[1-9])", 'j': r"(?P<j>36[0-6]|3[0-5]\d|[1-2]\d\d|0[1-9]\d|00[1-9]|[1-9]\d|0[1-9]|[1-9])", 'm': r"(?P<m>1[0-2]|0[1-9]|[1-9])", 'M': r"(?P<M>[0-5]\d|\d)", 'S': r"(?P<S>6[0-1]|[0-5]\d|\d)", 'U': r"(?P<U>5[0-3]|[0-4]\d|\d)", 'w': r"(?P<w>[0-6])", 'y': r"(?P<y>\d\d)", 'Y': r"(?P<Y>\d\d\d\d)", 'z': r"(?P<z>[+-]\d\d[0-5]\d)", 'A': self.__seqToRE(self.locale_time.f_weekday, 'A'), 'a': self.__seqToRE(self.locale_time.a_weekday, 'a'), 'B': self.__seqToRE(self.locale_time.f_month[1:], 'B'), 'b': self.__seqToRE(self.locale_time.a_month[1:], 'b'), 'p': self.__seqToRE(self.locale_time.am_pm, 'p'), 'Z': self.__seqToRE((tz for tz_names in self.locale_time.timezone for tz in tz_names), 'Z'), '%': '%'}/key:Y {lead}
XXX: Does 'Y' need to worry about having less or more than
    4 digits?

## TimeRE.__seqToRE {doc}
Convert a list to a regex string for matching a directive.

        Want possible matching values to be from longest to shortest.  This
        prevents the possibility of a match occurring for a value that also
        a substring of a larger value that should have matched (e.g., 'abc'
        matching when 'abcdef' should have been the match).

        

## TimeRE.pattern {doc}
Return regex pattern for the format string.

        Need to make sure that any characters that might be interpreted as
        regex syntax are escaped.

        

## TimeRE.pattern#assign:regex_chars {lead}
The sub() call escapes all characters that might be misconstrued
as regex syntax.  Cannot use re.escape since we have to deal with
format directives (%m, etc.).

## TimeRE.compile {doc}
Return a compiled re object for the format string.

## _TimeRE_cache {lead}
DO NOT modify _TimeRE_cache or _regex_cache without acquiring the cache lock
first!

## _CACHE_MAX_SIZE {trail}
Max number of regexes stored in _regex_cache

## _calc_julian_from_U_or_W {doc}
Calculate the Julian day based on the year, week of the year, and day of
    the week, with week_start_day representing whether the week of the year
    assumes the week starts on Sunday or Monday (6 or 0).

## _calc_julian_from_U_or_W#if:not week_starts_Mon {lead}
If we are dealing with the %U directive (week starts on Sunday), it's
easier to just shift the view to Sunday being the first day of the
week.

## _calc_julian_from_U_or_W#assign:week_0_length {lead}
Need to watch out for a week 0 (when the first day of the year is not
the same as that specified by %U or %W).

## _strptime {doc}
Return a 2-tuple consisting of a time struct and an int containing
    the number of microseconds based on the input string and the
    format string.

## _strptime#with:_cache_lock/if:not format_regex/try/except:KeyError {lead}
KeyError raised when a bad format is found; can be specified as
\\, in which case it was a stray % but with a space after it

## _strptime#with:_cache_lock/if:not format_regex/try/except:IndexError {lead}
IndexError only occurs when the format string is "%"

## _strptime#assign:week_of_year {lead}
Default to -1 to signify that values not known; not critical to have,
though

## _strptime#assign:weekday {lead}
weekday and julian defaulted to None so as to signal need to calculate
values

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y' {lead}
Directives not explicitly handled below:
  c, x, X
     handled by making out of other directives
  U, W
     worthless without day of the week

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/if:year <= 68 {lead}
Open Group specification for strptime() states that a %y
value in the range of [00, 68] is in the century 2000, while
[69,99] is in the century 1900

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key == 'I'/if:ampm in ('', locale_time.am_pm[0]) {lead}
If there was no AM/PM indicator, we'll treat this like AM

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key == 'I'/if:ampm in ('', locale_time.am_pm[0])/if:hour == 12 {lead}
We're in AM so the hour is correct unless we're
looking at 12 midnight.
12 midnight == 12 AM == hour 0

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key == 'I'/if:ampm in ('', locale_time.am_pm[0])/elif:ampm == locale_time.am_pm[1]/if:hour != 12 {lead}
We're in PM so we need to add 12 to the hour unless
we're looking at 12 noon.
12 noon == 12 PM == hour 12

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key == 'f'/assign:s~2 {lead}
Pad to always return microseconds.

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key in ('U', 'W')/if:group_key == 'U'/assign:week_of_year_start {lead}
U starts week on Sunday.

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key in ('U', 'W')/if:group_key == 'U'/else/assign:week_of_year_start {lead}
W starts week on Monday.

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key == 'Z'/assign:found_zone {lead}
Since -1 is default value only need to worry about setting tz if
it can be something other than -1.

## _strptime#for:group_key in found_dict.keys()/if:group_key == 'y'/elif:group_key == 'Z'/for:value, tz_values in enumerate(locale_time.timezone)/if:found_zone in tz_values/if:time.tzname[0] == time.tzname[1] and time.daylight and found_zone not in ("utc", "gmt") {lead}
Deal with bad locale setup where timezone names are the
same and yet time.daylight is true; too ambiguous to
be able to tell what timezone has daylight savings

## _strptime#if:year is None and month == 2 and day == 29/assign:year {trail}
1904 is first leap year of 20th century

## _strptime#if:julian is None and week_of_year != -1 and weekday is not None {lead}
If we know the week of the year and what day of that week, we can figure
out the Julian day of the year.

## _strptime#if:julian is None {lead}
Cannot pre-calculate datetime_date() since can change in Julian
calculation and thus could have different value for the day of the week
calculation.

## _strptime#if:julian is None/assign:julian {lead}
Need to add 1 to result since first day of the year is 1, not 0.

## _strptime#if:julian is None/else {trail}
Assume that if they bothered to include Julian day it will

## _strptime#if:julian is None/assign:julian {post}
be accurate.

## _strptime#assign:tzname {lead}
Add timezone info

## _strptime#if:leap_year_fix/assign:year {lead}
the caller didn't supply a year but asked for Feb 29th. We couldn't
use the default of 1900 for computations. We set it back to ensure
that February 29th is smaller than March 1st.

## _strptime_time {doc}
Return a time struct based on the input string and the
    format string.

## _strptime_datetime {doc}
Return a class cls instance based on the input string and the
    format string.
